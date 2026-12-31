# Worship Audio Agent Skills

Skills that let [Claude](https://claude.com/claude-code) work like an experienced worship sound engineer looking over your shoulder. It finds what is wrong or could be better, suggests what to change, and explains why, so a volunteer can learn along the way.

> "The vocals sound harsh in the chorus. What should I change?"
>
> "How do I get the bass and kick to lock together?"
>
> "Here is last Sunday's recording. What are the three things most worth fixing?"

This is the judgment only. It works with any console, and with none connected. If Claude also has tools that can read or control your console or plug-in host, the skills tell it how to use what those tools report, and to change something only when you ask.

**Claude cannot hear audio.** It works from what you describe, from settings and meters, and from measurements of recordings. When a choice needs ears, it sets up a fair blind comparison and you listen.

## Install

In Claude Code:

```text
/plugin install worship-audio --marketplace jasondavidcamp/worship-audio-agent-skills
```

Add the skills for specific products only if you use them:

```text
/plugin install worship-audio-gear --marketplace jasondavidcamp/worship-audio-agent-skills
```

Or clone this repository and open the folder in Claude Code, where all the skills load by themselves. The Mix Lab tools need this.

## The core skills

| Skill | What it does |
|---|---|
| `worship-sound-coach` | The place to start. Ranks problems by severity, suggests changes with the reason, and offers musical ideas |
| `live-worship-mix-engineering` | Detailed knowledge: vocals, low end, arrangement, stage volume, room, livestream, volunteers |
| `band-sound-aimpoint` | Puts the sound you want into words, uses reference recordings and keeps notes on your taste |
| `mix-render-diagnostics` | Measures recordings: clipping, tone, dynamics, mono, artifacts, streaming quality |
| `mix-critical-listening` | Runs blind A/B comparisons with you as the listener |

## Optional gear skills

| Skill | For |
|---|---|
| `behringer-wing-snap` | Reading Behringer WING snapshot files |
| `waves-live-plugin-chains` | Choosing Waves plug-ins that are safe to use live |
| `superrack-session-files` | Checking Waves SuperRack session and preset files |
| `reaper-session-automation` | Working in REAPER and rendering safely |
| `roland-tm6-pro-hybrid-drums` | Drum triggers with the Roland TM-6 PRO |

## Mix Lab

[Mix Lab](workflows/mix-lab.md) compares versions of the same recording. It matches loudness, hides which is which, records what you hear and only then shows the measurements. Your audio stays on your computer.

- [Headless Waves rendering](workflows/headless-waves.md): try Waves settings on a vocal without opening a DAW. Windows only, with your own licensed plug-ins
- [REAPER to SuperRack](workflows/reaper-to-superrack-iteration.md): design a chain in REAPER and move it to SuperRack
- [Backlog](BACKLOG.md): ideas that are not decided yet

## Privacy

This repository leaves out recordings, `.snap` and `.sprk` files, exported presets, purchased training material and personal taste notes. Keep yours in the ignored `.mixlab/` folder or outside the repository.

## License

MIT. See [LICENSE](LICENSE).

Waves, SuperRack, REAPER, Behringer WING, Roland TM-6 PRO and other product names are trademarks of their owners. This project is not affiliated with or endorsed by them.
