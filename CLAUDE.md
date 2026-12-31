# Worship audio agent skills

Skills that give Claude the judgment of an experienced worship sound engineer: find what is wrong or could be better, suggest a change, and explain why. This repository is the brain, not the hands. Controlling a console or plug-in host belongs to separate tools.

## Rules for this repository

- **It stands on its own.** No submodules or code from other repositories. Python packages go in `pyproject.toml`.
- **The core needs no specific hardware.** The core skills are `worship-sound-coach`, `live-worship-mix-engineering`, `band-sound-aimpoint`, `mix-render-diagnostics` and `mix-critical-listening`. They describe processing by role and never require a product. Product knowledge goes in the gear skills, which stay optional.
- **Claude cannot hear audio.** Never write a skill, tool or result that implies it did. The engineer listens. Claude measures, asks and records.
- **Explain the why** in every suggestion, in words a volunteer can follow.
- **The engineer decides.** Suggestions are the default. Listening results and measurements never authorize a live change. Don't prescribe one mixing order.
- **Nothing private in Git.** This repository is public. Recordings, sessions, presets, taste notes, church names and workstation paths stay in the ignored `.mixlab/` folder or outside the repository.

## Using the skills here

- For a live question or a general "check my mix", start with `worship-sound-coach`.
- For Mix Lab trials read [workflows/mix-lab.md](workflows/mix-lab.md). For vocals its [vocal decision authority](workflows/mix-lab.md#vocal-decision-authority) settles conflicts between skills.
- Run `mixlab` from the repository root with the project's own Python: `.venv\Scripts\python.exe` on Windows, `.venv/bin/python` elsewhere. REAPER work uses its own configured Python.
- Commands in the documents are written for PowerShell.

## Changing the skills

- Each skill is a folder in `.claude/skills/` with a `SKILL.md`. Keep that file short and move detail to `references/`, linked with a note on when to read it.
- The description decides when a skill loads. Say what it does, in the words people would actually use.
- Write `${CLAUDE_SKILL_DIR}/scripts/...` in `SKILL.md` commands, because commands run from the user's folder.
- A new skill also goes in `.claude-plugin/marketplace.json`, under the core or the gear plugin, and in the README.
- Run `python -m pytest -q` afterwards. It also checks links, script paths and that the core doesn't depend on gear skills.
