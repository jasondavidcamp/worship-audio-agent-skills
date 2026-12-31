---
name: mix-critical-listening
description: Run a blind A/B listening test on two or more versions of a worship mix or stem, with the engineer as the listener, or an agent that can hear audio when the engineer allows it. Use when choosing between renders by ear, checking whether a change is really audible, or judging lyric clarity, de-essing, room balance or processing artifacts without bias. Needs a checkout of the worship-audio-agent-skills repository for the trial tools.
---

# Mix critical listening

The engineer listens by default. You set up a fair test, ask the question, record the answer and only then open the measurements. If you can take audio in, read [Who listens](../../workflows/mix-lab.md#who-listens) before offering to listen.

Read the [Mix Lab workflow](../../workflows/mix-lab.md) for commands and run them from the checkout root. For vocals follow its [vocal decision authority](../../workflows/mix-lab.md#vocal-decision-authority).

1. **Write the brief.** One short description of the goal and one audible question. Default to language-first. Use hybrid to borrow one trait from an approved recording, or reference-driven for an explicit match. Compare the same phrase in every version. For de-essing, ask about the consonant and the vowel right after it.
2. **Prepare the trial** with `mixlab prepare` on aligned renders. If a trial already exists, continue it. Fix any failed check before anyone listens. Default to one level-matched A/B pair. Add `--hidden-repeat` only for a deliberate consistency check.
3. **Stay blind yourself.** Until the notes are saved, do not open `private/`, and do not tell the engineer which version you expect to win, what was changed or what the meters say. If you already gave that away, say so and treat the result as unblinded.
4. **Ask the engineer to listen.** Give them the paths to `A.wav`, `B.wav` and any `Reference.wav` in `blind/`, the brief and the question. Ask what they hear in each and roughly when, whether they prefer one, and how sure they are. "No difference" and "not sure" are good answers.
5. **Record their words** in `notes.json` with `listener` set to `human`, or to the exact model name if an agent listened. Do not sharpen a vague answer or fill in a missing one: ask. Use null for a tie, or null with `uncertain: true` if they could not judge. Fill in `matching_pair` only when it is present.
6. **Reveal once** with `mixlab review`. Relate what they heard to the measurements and, if stems were supplied, use the bus estimates to choose what to isolate. Report the time in the song, one concrete difference, their confidence and one reversible next test.
7. **Check a contrasting section** and the full mix before recommending the change. Keep the baseline on a tie, a missed repeat or doubt.

If nobody has listened yet, report the listening as pending. Never work out a listening result from meters, file names or settings, whoever the listener was meant to be. A preference from one trial is provisional, and it never authorizes a live change.
