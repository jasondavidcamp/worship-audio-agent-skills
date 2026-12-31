# Worship audio agent skills

Skills that give an AI agent, such as Claude or Codex, the judgment of an experienced worship sound engineer: find what is wrong or could be better, suggest a change, and explain why. This repository is the brain, not the hands. Controlling a console or plug-in host belongs to separate tools.

## Rules for this repository

- **It stands on its own.** No submodules or code from other repositories. Python packages go in `pyproject.toml`.
- **The core needs no specific hardware.** The core skills are `worship-sound-coach`, `live-sound-troubleshooting`, `live-worship-mix-engineering`, `band-sound-aimpoint`, `mix-render-diagnostics` and `mix-critical-listening`. They describe processing by role and never require a product. Product knowledge goes in the gear skills, which stay optional.
- **It works in any agent.** Write "the agent" or "you", never one assistant's name, unless the text is about installing in that assistant. Don't rely on a feature only one has, or say what to do without it.
- **Never claim to have heard what you didn't.** Some agents can take audio in and some can't. A file path, a meter or a spectrum is not listening. The engineer is the default listener. The rules for an agent that can hear are in [Who listens](workflows/mix-lab.md#who-listens).
- **Explain the why** in every suggestion, in words a volunteer can follow.
- **The engineer decides.** Suggestions are the default. Listening results and measurements never authorize a live change. Don't prescribe one mixing order.
- **Nothing private in Git.** This repository is public. Recordings, sessions, presets, taste notes, church names and workstation paths stay in the ignored `.mixlab/` folder or outside the repository.

## Using the skills here

- The skills are in `skills/`. If they aren't already in your skill list, read `skills/<name>/SKILL.md` for the one that fits. The [README](README.md) lists them.
- When they are installed as well as checked out here, use the copies in this checkout.
- For a live question or a general "check my mix", start with `worship-sound-coach`. When something has failed, such as feedback or a dead mic, use `live-sound-troubleshooting`.
- For Mix Lab trials read [workflows/mix-lab.md](workflows/mix-lab.md). For vocals its [vocal decision authority](workflows/mix-lab.md#vocal-decision-authority) settles conflicts between skills.
- Run `mixlab` from the repository root with the project's own Python: `.venv\Scripts\python.exe` on Windows, `.venv/bin/python` elsewhere. REAPER work uses its own configured Python.
- Commands in the documents are written for PowerShell.

## Changing the skills

- Each skill is a folder in `skills/` with a `SKILL.md`. Keep that file short and move detail to `references/`, linked with a note on when to read it.
- The description decides when a skill loads. Say what it does, in the words people would actually use.
- Write `<skill-dir>/scripts/...` in `SKILL.md` commands and say there that it means the folder holding that file, because commands run from the user's folder.
- A new skill also goes in `.claude-plugin/marketplace.json`, under the core or the gear plugin, and in the README. Claude Code and Codex both read that file.
- This file holds the instructions for every agent. `CLAUDE.md` only imports it.
- Run `python -m pytest -q` afterwards. It also checks links, script paths and that the core doesn't depend on gear skills.

## Commits

- Commit straight to `main`. No pull request is needed.
- End every commit an agent makes with `Co-authored-by: jasondavidcamp <29484218+jasondavidcamp@users.noreply.github.com>`, next to the agent's own attribution, so the maintainer is credited. Never use a personal email address.
