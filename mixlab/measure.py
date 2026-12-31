"""Loudness, tone and per-bus measurements for one aligned excerpt."""

import math
import re
import sys

import numpy as np
import pyloudnorm
import yaml
from scipy.signal import resample_poly

from . import SKILLS

sys.path.insert(0, str(SKILLS / "mix-render-diagnostics" / "scripts"))

from render_diagnostic_report import Section, analyze_section, compare_section  # noqa: E402

# Checked in order. Effects come first so "Vocal Delay" is not read as a vocal stem.
BUSES = {
    "fx": ["reverb", "verb", "delay", "echo", "fx"],
    "bgv": ["bgv", "backing", "background", "choir", "harmony"],
    "speech": ["pastor", "speech", "speaker", "host", "pulpit"],
    "vocals": ["vocal", "vox", "lead vox", "singer", "leader"],
    "drums": ["drum", "kick", "snare", "tom", "toms", "hat", "overhead", "oh", "cymbal", "perc"],
    "bass": ["bass", "sub"],
    "keys": ["key", "piano", "synth", "pad", "organ", "rhodes"],
    "guitars": ["guitar", "gtr", "acoustic", "electric", "eg", "ag"],
    "tracks": ["track", "loop", "click"],
    "room": ["room", "audience", "crowd", "ambient"],
}

# A master band this much louder than its target, relative to overall loudness, is worth tracing.
RAISED_DB = 1.5
ISSUES = {
    "low_end_excess": (30, 120),
    "low_mid_buildup": (200, 500),
    "high_frequency_harshness": (7000, 10000),
}


def decibels(value):
    return 20 * math.log10(max(float(value), 1e-12))


def loudness(samples, sr):
    """Integrated loudness in LUFS, or None when the excerpt is too quiet to measure."""
    value = float(pyloudnorm.Meter(sr).integrated_loudness(np.asarray(samples, dtype=np.float64)))
    return value if math.isfinite(value) else None


def true_peak(samples):
    """Estimated true peak in dBTP from 4x oversampling."""
    raised = resample_poly(np.asarray(samples, dtype=np.float64), 4, 1, axis=0)
    return decibels(max(np.abs(raised).max(), np.abs(samples).max()))


def measure(samples, sr):
    report = analyze_section(np.asarray(samples, dtype=np.float64), sr, Section("excerpt", None, None))
    return {
        "sample_rate": sr,
        "lufs": loudness(samples, sr),
        "true_peak_dbtp": true_peak(samples),
        **{k: v for k, v in report.items() if k not in {"section", "purpose", "start_s", "end_s"}},
    }


def compare(metrics, target):
    """Changes from the target. Tone deltas have the loudness difference taken out."""
    level = metrics["lufs"] - target["lufs"]
    changes = compare_section(metrics, target, "target")
    bands = changes.pop("target_band_deltas_db")
    return {
        "lufs_delta": round(level, 2),
        "tone_deltas_db": {k: None if v is None else round(v - level, 2) for k, v in bands.items()},
        **changes,
    }


def band_power(samples, sr, band):
    mono = np.asarray(samples, dtype=np.float64).mean(axis=1)
    power = np.abs(np.fft.rfft(mono)) ** 2 / len(mono) ** 2
    freqs = np.fft.rfftfreq(len(mono), 1 / sr)
    return float(power[(freqs >= band[0]) & (freqs < band[1])].sum())


def load_topology(path):
    rules = yaml.safe_load(path.read_text(encoding="utf-8-sig"))
    if not isinstance(rules, dict) or not all(
        isinstance(bus, str) and isinstance(names, list) and names
        and all(isinstance(name, str) and name.strip() for name in names)
        for bus, names in rules.items()
    ):
        raise ValueError("Write the topology as 'bus: [name, name]' lines")
    return rules


def match_buses(name, rules=BUSES):
    """Every bus whose rule fits the name, in rule order. Use the first and report the rest."""
    text = re.sub(r"[\W_]+", " ", name.lower())
    return [
        bus
        for bus, words in rules.items()
        if any(re.search(rf"\b{re.escape(re.sub(r'[\W_]+', ' ', w.lower()).strip())}s?\d*\b", text)
               for w in words)
    ]


def group_stems(stems, sr, rules):
    """Assign stems to buses by name and share out the energy in each issue band."""
    buses, unmatched, ambiguous = {}, [], []
    for name, samples in stems.items():
        found = match_buses(name, rules)
        if not found:
            unmatched.append(name)
            continue
        if len(found) > 1:
            ambiguous.append({"stem": name, "used": found[0], "also_matches": found[1:]})
        buses.setdefault(found[0], []).append((name, samples))
    shares = {}
    for issue, band in ISSUES.items():
        power = {b: sum(band_power(s, sr, band) for _, s in group) for b, group in buses.items()}
        total = sum(power.values())
        shares[issue] = [
            {"bus": b, "share": round(p / total, 3)}
            for b, p in sorted(power.items(), key=lambda row: -row[1])
        ] if total > 0 else []
    return {
        "buses": {b: [name for name, _ in group] for b, group in buses.items()},
        "unmatched": unmatched,
        "ambiguous": ambiguous,
        "shares": shares,
    }


def raised_issues(samples, metrics, target_samples, target, grouped):
    """Bands where this mix sits above its target, with the buses to check first."""
    level = metrics["lufs"] - target["lufs"]
    result = []
    for issue, band in ISSUES.items():
        here = band_power(samples, metrics["sample_rate"], band)
        there = band_power(target_samples, target["sample_rate"], band)
        excess = 10 * math.log10(max(here, 1e-24) / max(there, 1e-24)) - level
        if excess >= RAISED_DB and here > 1e-12:
            result.append(
                {"issue": issue, "excess_db": round(excess, 1), "contributors": grouped["shares"][issue]}
            )
    return result
