import json
import shutil
import sqlite3
import sys
from pathlib import Path

import numpy as np
import pytest
import soundfile as sf

from mixlab.__main__ import inspect, main
from mixlab.demo import demo
from mixlab.measure import match_buses
from mixlab.prepare import prepare, save
from mixlab.review import review
from mixlab.session import session as inspect_reaper


@pytest.fixture(scope="module")
def trial(tmp_path_factory):
    folder = tmp_path_factory.mktemp("music") / "demo"
    demo(folder)
    return folder / "trial"


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def test_blind_pack(trial):
    manifest = read(trial / "blind/manifest.json")
    key = read(trial / "private/key.json")
    assert set(manifest) == {
        "run_id", "question", "labels", "duration", "reference", "aimpoint", "hidden_repeat"
    }
    assert (
        manifest["aimpoint"]
        == key["aimpoint"]
        == {"mode": "language-first", "brief": manifest["question"]}
    )
    assert not manifest["reference"]
    assert not (trial / "blind/Reference.wav").exists()
    assert manifest["labels"] == list("AB")
    assert manifest["hidden_repeat"] is key["hidden_repeat"] is False
    assert "matching_pair" not in read(trial / "notes.json")
    assert set(key["labels"].values()) == {0, 1}
    assert len({p.read_bytes() for p in (trial / "blind").glob("*.wav")}) == 2
    for source in key["sources"]:
        assert source["gate"] == "PASS"
        assert source["matched_lufs"] == pytest.approx(key["target_lufs"], abs=0.1)
        assert source["matched_dbtp"] <= -1
        assert (trial / "private" / source["report"]).is_file()
        assert source["comparison"]["target"] == "Baseline"


def test_reference_and_aligned_stereo(tmp_path, trial):
    before, sr = sf.read(trial.parent / "tone-0.wav")
    paths = [tmp_path / f"stereo-{i}.wav" for i in range(2)]
    for i, p in enumerate(paths):
        sf.write(p, np.column_stack([before, before * (1.0 - 0.3 * i)]), sr, subtype="FLOAT")
    originals = [p.read_bytes() for p in paths]
    run = tmp_path / "test"
    manifest = prepare(run, paths[0], [paths[1]], "Check balance", trial.parent / "tone-1.wav", 45)
    assert manifest["reference"]
    assert manifest["aimpoint"]["mode"] == "reference-driven"
    assert (run / "blind/Reference.wav").is_file()
    assert [p.read_bytes() for p in paths] == originals
    key = read(run / "private/key.json")
    assert key["sources"][0]["comparison"]["target"] == "Reference"
    assert key["start_seconds"] == 45
    with pytest.raises(ValueError, match="fresh run"):
        prepare(run, paths[0], [paths[1]], "Retry")


@pytest.mark.parametrize(
    "fault", ["silence", "clip", "mono", "nan", "duration", "hash", "duplicate"]
)
def test_bad_inputs_stop_before_listening(tmp_path, trial, fault):
    base = trial.parent / "tone-0.wav"
    y, sr = sf.read(base)
    bad = {
        "silence": np.zeros_like(y),
        "clip": y * 10,
        "mono": np.column_stack([y, -y]),
        "nan": y * np.nan,
        "duration": y[:-8],
        "hash": np.random.default_rng(42).normal(0, 0.03, len(y)),
        "duplicate": y,
    }[fault]
    problem = tmp_path / "candidate.wav"
    sf.write(problem, bad, sr, subtype="FLOAT")
    with pytest.raises(ValueError):
        prepare(tmp_path / "run", base, [problem], "Check")
    assert not (tmp_path / "run/blind/manifest.json").exists()


def fill(run):
    notes = read(run / "notes.json")
    notes.update(
        listener="human",
        confidence="low",
        preferred="A",
        reason="Test judgment",
        next_test="Try a different section",
    )
    for label in notes["observations"]:
        notes["observations"][label] = {"second": 0.5, "heard": "Soft tone"}
    return notes


@pytest.fixture(scope="module")
def repeated(tmp_path_factory, trial):
    run = tmp_path_factory.mktemp("repeat") / "run"
    result = prepare(run, trial.parent / "tone-0.wav", [trial.parent / "tone-1.wav"],
                     "Which rises?", hidden_repeat=True)
    assert result["labels"] == list("ABC") and result["hidden_repeat"]
    assert "matching_pair" in read(run / "notes.json")
    return run


@pytest.mark.parametrize("legacy", [False, True])
@pytest.mark.parametrize("mode", ["pass", "miss", "inconclusive"])
def test_review_once(tmp_path, repeated, mode, legacy):
    run = Path(shutil.copytree(repeated, tmp_path / "run"))
    notes = fill(run)
    if legacy:
        del notes["uncertain"]
        for file in ("private/key.json", "blind/manifest.json"):
            data = read(run / file)
            del data["hidden_repeat"]
            save(run / file, data)
    mapping = read(run / "private/key.json")["labels"]
    if mode != "inconclusive":
        notes["matching_pair"] = next(
            [a, b]
            for a in mapping
            for b in mapping
            if a != b and (mapping[a] == mapping[b]) == (mode == "pass")
        )
    save(run / "notes.json", notes)
    result = review(run)
    assert result["repeat_check"] == mode
    assert result["outcome"] == ("provisional_preference" if mode == "pass" else "inconclusive")
    assert (result["decision"] == "human_review") == (mode == "pass")
    with pytest.raises(FileExistsError):
        review(run)


@pytest.mark.parametrize("uncertain", [False, True])
def test_direct_review(tmp_path, trial, uncertain):
    run = Path(shutil.copytree(trial, tmp_path / "run"))
    notes = fill(run)
    notes["matching_pair"] = ["A", "B"]
    save(run / "notes.json", notes)
    with pytest.raises(ValueError, match="no hidden repeat"):
        review(run)
    del notes["matching_pair"]
    if uncertain:
        notes.update(uncertain=True, preferred=None)
    save(run / "notes.json", notes)
    result = review(run)
    assert result["repeat"] is None and result["repeat_check"] == "not_requested"
    assert result["outcome"] == ("inconclusive" if uncertain else "provisional_preference")
    assert result["decision"] == ("retest_or_tie" if uncertain else "human_review")


@pytest.mark.parametrize("hidden", [False, True])
def test_brief_reaches_listener_and_review(tmp_path, trial, monkeypatch, hidden):
    brief = tmp_path / "private-name.txt"
    brief.write_text(
        "Warm vowels. Clear endings. Keep the singer’s phrasing.\n", encoding="utf-8-sig"
    )
    run = tmp_path / "run"
    monkeypatch.setattr(
        sys,
        "argv",
        [
            "mixlab",
            "prepare",
            str(run),
            "--brief-file",
            str(brief),
            "--focus",
            "Diction",
            "--question",
            "Which ending carries?",
            "--baseline",
            str(trial.parent / "tone-0.wav"),
            "--candidate",
            str(trial.parent / "tone-1.wav"),
            *(["--hidden-repeat"] if hidden else []),
        ],
    )
    main()
    manifest = read(run / "blind/manifest.json")
    expected = {
        "mode": "language-first",
        "focus": "Diction",
        "brief": brief.read_text(encoding="utf-8-sig").strip(),
    }
    assert manifest["aimpoint"] == expected
    assert brief.name not in json.dumps(manifest)
    notes = fill(run)
    notes["preferred"] = None
    mapping = read(run / "private/key.json")["labels"]
    assert manifest["hidden_repeat"] is hidden
    if hidden:
        notes["matching_pair"] = next(
            [a, b] for a in mapping for b in mapping if a != b and mapping[a] == mapping[b]
        )
    save(run / "notes.json", notes)
    result = review(run)
    assert result["aimpoint"] == expected
    assert result["outcome"] == "tie"


def test_hybrid_reference_is_audible_only(tmp_path, trial):
    run = tmp_path / "trial"
    base = trial.parent / "tone-0.wav"
    manifest = prepare(
        run,
        base,
        [trial.parent / "tone-1.wav"],
        "How does the note end?",
        reference=base,
        brief="Listen for taper only.",
    )
    assert manifest["aimpoint"]["mode"] == "hybrid"
    assert (run / "blind/Reference.wav").is_file()
    for source in read(run / "private/key.json")["sources"]:
        assert source["comparison"]["target"] == "Baseline"


@pytest.mark.parametrize(
    "options",
    [
        {"mode": "hybrid"},
        {"mode": "reference-driven"},
        {"brief": " "},
        {"focus": " "},
        {"mode": "unknown"},
        {"mode": "language-first", "reference": Path("unwanted.wav")},
    ],
)
def test_invalid_brief_stops_before_reading_audio(tmp_path, options):
    with pytest.raises(ValueError):
        prepare(tmp_path / "run", Path("missing.wav"), [Path("other.wav")], "Listen", **options)
    assert not (tmp_path / "run").exists()


def test_three_plus_one(tmp_path, trial):
    path = trial.parent / "tone-0.wav"
    x, sr = sf.read(path)
    other = tmp_path / "third.wav"
    sf.write(other, x[::-1], sr)
    run = tmp_path / "three"
    manifest = prepare(
        run, path, [trial.parent / "tone-1.wav", other], "Which rises?", hidden_repeat=True
    )
    assert manifest["labels"] == list("ABCD")
    assert len({p.read_bytes() for p in (run / "blind").glob("*.wav")}) == 3
    save(run / "notes.json", fill(run))
    manifest["hidden_repeat"] = False
    save(run / "blind/manifest.json", manifest)
    with pytest.raises(ValueError, match="repeat design"):
        review(run)


def test_changed_brief_and_legacy_run(tmp_path, trial):
    run = Path(shutil.copytree(trial, tmp_path / "run"))
    save(run / "notes.json", fill(run))
    manifest = read(run / "blind/manifest.json")
    manifest["aimpoint"]["brief"] = "Changed goal"
    save(run / "blind/manifest.json", manifest)
    with pytest.raises(ValueError, match="aimpoint changed"):
        review(run)
    assert not (run / "review.json").exists()
    for path in (run / "blind/manifest.json", run / "private/key.json"):
        data = read(path)
        del data["aimpoint"]
        save(path, data)
    assert review(run)["aimpoint"] is None


def test_integrity_and_incomplete_notes(tmp_path, trial):
    run = Path(shutil.copytree(trial, tmp_path / "run"))
    with pytest.raises(ValueError):
        review(run)
    notes = fill(run)
    notes["observations"]["A"]["second"] = 3
    save(run / "notes.json", notes)
    with pytest.raises(ValueError, match="timestamps"):
        review(run)
    save(run / "notes.json", fill(run))
    (run / "blind/A.wav").write_bytes(b"another recording")
    with pytest.raises(ValueError, match="changed"):
        review(run)
    assert not (run / "review.json").exists()


def test_track_label_is_not_the_last_take(tmp_path):
    file = tmp_path / "practice.rpp"
    file.write_text(
        '<REAPER_PROJECT 0.1\n  MARKER 1 12.5 "Chorus" 0 0\n'
        '  <TRACK\n    NAME "Lead"\n    <ITEM\n      NAME "Take 3"\n'
        '      <SOURCE WAVE\n        FILE "missing.wav"\n      >\n    >\n  >\n>\n',
        encoding="utf-8",
    )
    info = inspect_reaper(file)
    assert info["markers"] == [{"start_seconds": 12.5, "name": "Chorus"}]
    assert info["tracks"] == [
        {"number": 1, "name": "Lead", "media": 1, "missing": [str(tmp_path / "missing.wav")]}
    ]


def test_session_shows_one_based_routing_and_fx(tmp_path):
    path = tmp_path / "fx.rpp"
    path.write_text(
        '<REAPER_PROJECT\n <TRACK\n NAME "Vocal"\n >\n'
        ' <TRACK\n NAME "Vocal Reverb"\n AUXRECV 0 0\n >\n>\n',
        encoding="utf-8",
    )
    info = inspect_reaper(path)
    bus = info["buses"][0]
    assert (bus["number"], bus["role"], bus["members"]) == (2, "fx", [1])
    assert info["routing_notes"][0]["number"] == 2


def test_bus_evidence_appears_only_after_review(tmp_path):
    sr = 48_000
    t = np.arange(sr * 2) / sr
    voice = 0.15 * np.sin(2 * np.pi * 440 * t)
    bright = 0.06 * np.sin(2 * np.pi * 8000 * t)
    baseline = tmp_path / "baseline.wav"
    candidate = tmp_path / "candidate.wav"
    reference = tmp_path / "ref.wav"
    sf.write(baseline, voice + 1.05 * bright, sr)
    sf.write(candidate, voice + bright, sr)
    sf.write(reference, voice + 0.1 * bright, sr)
    folder = tmp_path / "stems"
    folder.mkdir()
    sf.write(folder / "Singer.wav", voice, sr)
    sf.write(folder / "Kit.wav", bright, sr)
    topology = tmp_path / "groups.yaml"
    topology.write_text("vocals: [Singer]\ndrums: [Kit]\n", encoding="utf-8")
    run = tmp_path / "trial"
    manifest = prepare(
        run,
        baseline,
        [candidate],
        "Listen to the top end",
        reference,
        stems=[("1", str(folder))],
        topology=topology,
    )
    assert set(p.name for p in (run / "blind").iterdir()) == {
        "A.wav",
        "B.wav",
        "Reference.wav",
        "manifest.json",
    }
    assert "drums" not in json.dumps(manifest)
    assert "Kit" not in (run / "notes.json").read_text(encoding="utf-8")
    save(run / "notes.json", fill(run))
    result = review(run)
    for source in result["sources"].values():
        if source["role"] == "baseline":
            assert "bus_analysis" not in source
            continue
        assert (run / source["bus_analysis"]).is_file()
        issue = next(i for i in source["bus_estimates"] if i["issue"] == "high_frequency_harshness")
        assert issue["contributors"][0]["bus"] == "drums"


def test_reject_unaligned_stems(tmp_path, trial):
    stems = tmp_path / "stems"
    stems.mkdir()
    sf.write(stems / "Kick.wav", np.ones(512) * 0.2, 44100)
    with pytest.raises(ValueError, match="same section"):
        prepare(
            tmp_path / "trial",
            trial.parent / "tone-0.wav",
            [trial.parent / "tone-1.wav"],
            "Check the attack",
            stems=[("0", str(stems))],
        )
    assert not (tmp_path / "trial").exists()


def test_harshness_estimate_needs_a_louder_band_not_a_louder_mix(tmp_path):
    sr = 48_000
    t = np.arange(sr * 2) / sr
    voice = 0.1 * np.sin(2 * np.pi * 440 * t) + 0.02 * np.sin(2 * np.pi * 8000 * t)
    sf.write(tmp_path / "base.wav", voice, sr)
    sf.write(tmp_path / "louder.wav", voice * 1.8, sr)
    folder = tmp_path / "stems"
    folder.mkdir()
    sf.write(folder / "Lead Vocal.wav", voice * 1.8, sr)
    run = tmp_path / "run"
    prepare(run, tmp_path / "base.wav", [tmp_path / "louder.wav"], "Same tone?",
            stems=[("1", str(folder))])
    candidate = read(run / "private/key.json")["sources"][1]["comparison"]
    assert candidate["bus_estimates"] == []
    assert candidate["changes"]["lufs_delta"] == pytest.approx(5.1, abs=0.1)
    assert candidate["changes"]["tone_deltas_db"]["low_mids"] == pytest.approx(0, abs=0.2)


@pytest.mark.parametrize(
    "name, bus",
    [("Lead Vocal", "vocals"), ("Vocal Delay", "fx"), ("BGV 2", "bgv"), ("Kick_In", "drums"),
     ("Toms", "drums"), ("Keys", "keys"), ("EG1", "guitars"), ("Pastor HH", "speech"),
     ("Bass DI", "bass"), ("Leg", None)],
)
def test_common_stem_names(name, bus):
    assert next(iter(match_buses(name)), None) == bus


def test_folders_and_unrouted_tracks(tmp_path):
    path = tmp_path / "band.rpp"
    path.write_text(
        '<REAPER_PROJECT\n <TRACK\n NAME "Drum Bus"\n ISBUS 1 1\n >\n'
        ' <TRACK\n NAME Kick\n ISBUS 0 0\n >\n <TRACK\n NAME "Snare"\n ISBUS 2 -1\n >\n'
        ' <TRACK\n NAME "Spare"\n MAINSEND 0 0\n >\n>\n', encoding="utf-8")
    info = inspect_reaper(path)
    assert [(b["name"], b["members"]) for b in info["buses"]] == [("Drum Bus", [2, 3])]
    assert [n["name"] for n in info["routing_notes"]] == ["Spare"]


def test_inspect_saved_superrack_copy(tmp_path):
    path = tmp_path / "test #1.sprk"
    db = sqlite3.connect(path)
    db.executescript("""
        create table snapshot(id, name); create table chainer(obj_id);
        create table cluster_type(id, name); create table object(id, obj_type, obj_index);
        create table snapshot_chainer(chainer_id, snapshot_id, name, preset_name);
        create table plug(id, chainer_id, slot, plugin_name, plugin_4cc, vendor_name, disabled,
                          recall_safe, side_chain, ignore_latency);
        create table snapshot_plugin(plug_id, snapshot_id, preset_id, bypass, mute);
        create table plugin_preset(id); create table plug_sidechain(plug_id);
        create table routes(src_asgn_type, dst_asgn_type);
        create table src_routing_type(id); create table dst_routing_type(id);
        insert into object values (1, 1, 0), (2, 1, 1);
        insert into snapshot_chainer values (1, -1, 'Lead Vocal', ''), (2, -1, 'Kick', '');
        insert into plug values (7, 1, 0, 'F6', '', '', 0, 0, 0, 0), (8, 2, 0, 'C1', '', '', 0, 0, 0, 0);
    """)
    db.close()
    original = path.read_bytes()
    assert len(inspect(path)["plugins_by_chainer"]) == 2
    kick = inspect(path, "kick")
    assert [b["name"] for b in kick["buses"]] == ["Kick"]
    assert [p["plugin_name"] for p in kick["plugins_by_chainer"]] == ["C1"]
    assert path.read_bytes() == original
    with pytest.raises(ValueError, match="sprk"):
        inspect(Path(__file__))
