"""Read track names, media, markers and routing from a saved REAPER project."""

import shlex
from pathlib import Path

from .measure import match_buses


def fields(line):
    """Split one project line. REAPER quotes with ", ' or ` depending on the text."""
    lexer = shlex.shlex(line, posix=True)
    lexer.whitespace_split = True
    lexer.commenters = ""
    lexer.escape = ""
    lexer.quotes = "\"'`"
    try:
        return list(lexer)
    except ValueError:  # an unbalanced quote inside plug-in data
        return line.split()


def read_project(path):
    tracks, markers, blocks = [], [], []
    for line in path.read_text(encoding="utf-8-sig", errors="replace").splitlines():
        line = line.strip()
        if line.startswith("<"):
            blocks.append(line[1:].split(" ", 1)[0])
            if blocks[-1] == "TRACK":
                tracks.append(dict(name="", files=[], receives=[], depth=0, main_send=True, outputs=0))
            continue
        if line == ">":
            if blocks:
                blocks.pop()
            continue
        inside = blocks[-1] if blocks else ""
        if inside not in {"TRACK", "SOURCE", "REAPER_PROJECT"} or not line:
            continue
        key, *values = fields(line) or [""]
        if inside == "REAPER_PROJECT" and key == "MARKER" and len(values) >= 3 and values[2]:
            markers.append({"start_seconds": float(values[1]), "name": values[2]})
        elif inside == "SOURCE" and key == "FILE" and values and tracks:
            tracks[-1]["files"].append(values[0])
        elif inside == "TRACK" and values:
            track = tracks[-1]
            if key == "NAME":
                track["name"] = values[0]
            elif key == "AUXRECV":
                track["receives"].append(int(values[0]))
            elif key == "ISBUS" and len(values) > 1:
                track["depth"] = int(values[1])
            elif key == "MAINSEND":
                track["main_send"] = values[0] != "0"
            elif key == "HWOUT":
                track["outputs"] += 1
    return tracks, markers


def session(project: Path):
    if project.suffix.lower() != ".rpp":
        raise ValueError("Select a saved REAPER .rpp file")
    project = project.resolve(strict=True)
    tracks, markers = read_project(project)
    if not tracks:
        raise ValueError("No tracks found. Verify the saved project in REAPER")
    members = [set(t["receives"]) for t in tracks]
    evidence = [["receives"] if t["receives"] else [] for t in tracks]
    parents = []
    for i, track in enumerate(tracks):
        if parents:
            members[parents[-1]].add(i)
        if track["depth"] > 0:
            parents.append(i)
            evidence[i].append("folder")
        elif track["depth"] < 0:
            del parents[track["depth"]:]
    feeds = {source for t in tracks for source in t["receives"]}
    buses, notes = [], []
    for i, track in enumerate(tracks):
        roles = match_buses(track["name"])
        if members[i]:
            buses.append(
                {
                    "number": i + 1,
                    "name": track["name"],
                    "role": roles[0] if roles else None,
                    "members": sorted(m + 1 for m in members[i]),
                    "evidence": evidence[i],
                }
            )
        reasons = []
        if len(roles) > 1:
            reasons.append(f"The name fits several roles: {', '.join(roles)}")
        if not track["main_send"] and not track["outputs"] and i not in feeds:
            reasons.append("No master send, hardware output or send to another track")
        notes += [{"number": i + 1, "name": track["name"], "reason": r} for r in reasons]
    media = [[(project.parent / name.replace("\\", "/")) for name in t["files"]] for t in tracks]
    return {
        "project": str(project),
        "markers": markers,
        "buses": buses,
        "routing_notes": notes,
        "tracks": [
            {
                "number": i + 1,
                "name": track["name"],
                "media": len(media[i]),
                "missing": [str(f) for f in media[i] if not f.is_file()],
            }
            for i, track in enumerate(tracks)
        ],
    }
