"""Command line for the project-local Mix Lab."""

import argparse
import json
import subprocess
import sys
from pathlib import Path

from . import SKILLS


def inspect(path, rack=""):
    """Read a saved SuperRack session with the superrack-session-files skill's own script."""
    sys.path.insert(0, str(SKILLS / "superrack-session-files" / "scripts"))
    import inspect_sprk

    path = path.resolve(strict=True)
    with path.open("rb") as source:
        if path.suffix.lower() != ".sprk" or source.read(16) != b"SQLite format 3\x00":
            raise ValueError("Provide a saved SQLite .sprk session copy")
    return inspect_sprk.inspect(path, rack)


def main():
    parser = argparse.ArgumentParser(prog="python -m mixlab")
    cmds = parser.add_subparsers(dest="action", required=True)
    cmds.add_parser(
        "session", help="Read track names, media and markers from a REAPER project"
    ).add_argument("project", type=Path)
    batch = cmds.add_parser(
        "render", help="Render 48 kHz mono WAV variants with local Waves VST3 plugins"
    )
    batch.add_argument("run", type=Path, help="New private output folder")
    batch.add_argument("--source", type=Path, required=True, help="Dry mono WAV")
    batch.add_argument("--recipe", type=Path, required=True, help="JSON chain and variants")
    pack = cmds.add_parser("prepare", help="Prepare a blind trial from aligned WAV excerpts")
    pack.add_argument("run", type=Path)
    pack.add_argument("--baseline", type=Path, required=True)
    pack.add_argument("--candidate", type=Path, required=True, action="append", dest="candidates")
    pack.add_argument(
        "--hidden-repeat", action="store_true",
        help="Add a duplicate for a consistency check. Default: one clip per input.",
    )
    brief = pack.add_mutually_exclusive_group()
    brief.add_argument("--brief", help="Blind-safe description of the desired sound")
    brief.add_argument("--brief-file", type=Path, help="Reusable UTF-8 text brief for the listener")
    pack.add_argument("--focus", help="One quality to assess, e.g. lyric clarity")
    pack.add_argument(
        "--mode",
        choices=["language-first", "hybrid", "reference-driven"],
        help="Inferred from the brief and optional reference when omitted",
    )
    pack.add_argument("--reference", type=Path, help="Optional authorized audio anchor")
    pack.add_argument(
        "--stems",
        action="append",
        nargs=2,
        metavar=("INDEX", "FOLDER"),
        help="Folder of aligned stem WAVs for baseline 0 or candidate 1, 2, etc. Repeat per mix.",
    )
    pack.add_argument(
        "--topology",
        type=Path,
        help="Optional YAML with your own stem names, as 'bus: [name, name]' lines",
    )
    pack.add_argument("--question", required=True)
    pack.add_argument(
        "--start", type=float, default=0, help="Excerpt start in the REAPER timeline (s)"
    )
    cmds.add_parser("review", help="Check notes and reveal identities once").add_argument(
        "run", type=Path
    )
    inspect = cmds.add_parser("inspect", help="Read a saved SuperRack session without changing it")
    inspect.add_argument("session", type=Path)
    inspect.add_argument("--rack", default="")
    args = vars(parser.parse_args())
    action = args.pop("action")
    if action == "session":
        from .session import session

        result = session(**args)
    elif action == "render":
        from .render import render

        result = render(**args)
    elif action == "prepare":
        from .prepare import prepare

        brief_file = args.pop("brief_file")
        if brief_file is not None:
            args["brief"] = brief_file.read_text(encoding="utf-8-sig")
        result = prepare(**args)
    elif action == "review":
        from .review import review

        result = review(**args)
    else:
        result = inspect(args["session"], args["rack"])
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, RuntimeError, subprocess.SubprocessError) as error:
        sys.exit(f"Mix Lab stopped. {error}")
