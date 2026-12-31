---
name: live-sound-troubleshooting
description: Find and fix live sound failures fast, during a service, soundcheck or setup. Covers feedback, ringing and squealing, a dead or intermittent mic, no sound from a channel, the mains or the livestream, hum, buzz, hiss, crackle and pops, distortion, thin or hollow sound from polarity, wireless dropouts and interference, in-ear problems, batteries, and a frozen console. Also covers ringing out monitors and the pre-service line check that prevents most of these. Use for "the mic is feeding back", "the pastor's mic died", "there's no sound", "what's that hum", "the wireless keeps cutting out" or "how do I ring out the room".
---

# Live sound troubleshooting

Something has stopped working or is making a noise it should not. Get the service back first, then find the cause. Works with any console. When the sound works but could be better, use `worship-sound-coach` instead.

## Mid-service or not?

This decides everything, so work it out from the message. "Help, it's squealing" is mid-service. If you can't tell, assume it is.

| | During the service | Rehearsal, setup or afterwards |
|---|---|---|
| Goal | Restore sound with the least disruption | Find the real cause so it doesn't return |
| Reply | One move, in one or two short sentences. Then "did that do it?" | The likely causes, the check that separates them, and why |
| Swap or repair? | Swap to the spare. Diagnose the broken one later | Test one thing at a time |
| Never | Rescan wireless, re-patch live, reboot, ring out, or try unproven changes | Ring out while anyone wears in-ears |

Give the fix first and the reason once the trouble is over. If the fix would disturb people more than the fault does, say so and leave it until a break.

## First moves

These are for the moment it happens. Open the reference when the first move fails or there is time to find the cause.

| What is happening | First move | Then read |
|---|---|---|
| Squeal, howl or ringing | Pull back whatever was just turned up, by a few dB. If that isn't it, lower the likeliest open mic. If it is running away, pull the mains down now | [Feedback](references/feedback.md) |
| The speaker's or lead singer's mic died | Mute that channel and get the spare to them. Bring the spare up only once it is in their hand | [Wireless and in-ears](references/wireless-and-in-ears.md) |
| One channel is silent | Look at its input meter. That one look halves the problem | [No sound](references/no-sound.md) |
| Everything is silent | Look at the main bus meter, then the main mute and fader | [No sound](references/no-sound.md) |
| Only the stream is silent | Leave the room mix alone. Follow the stream bus to the computer to the encoder | [No sound](references/no-sound.md) |
| Loud crackle or pops | Mute the channel it is on. If you don't know which, mute unused channels first | [Noise and distortion](references/noise-and-distortion.md) |
| Hum or buzz | Mute channels nobody is using, one at a time, until it stops. Leave the ones in use for a break | [Noise and distortion](references/noise-and-distortion.md) |
| Distorted channel | Lower its input gain, not its fader. Warn that this also turns it down in monitors and the stream | [Noise and distortion](references/noise-and-distortion.md) |
| Thin or hollow only when two mics are up | Mute the one that is needed least | [Noise and distortion](references/noise-and-distortion.md#polarity-and-phase) |
| Musician has a problem in their in-ears | Have them take the earphones out or turn the pack down before anyone touches anything | [Wireless and in-ears](references/wireless-and-in-ears.md#in-ears) |
| Console screen frozen, audio still passing | Leave the power alone. The mix is still running | [No sound](references/no-sound.md#frozen-console) |

**A shock or tingle from a mic, guitar or stand is an electrical emergency, not a noise problem.** Nobody touches it again. Keep people clear, turn off the power to it if that can be done safely, and call an electrician.

## How to find a cause

1. **Ask what changed.** The last thing plugged in, turned up, moved or recalled is the first suspect.
2. **How far does it reach?** One channel points to its source, cable or input. Several at once points to what they share: a stage box, a network cable, a bus, a clock. Everything points to the outputs or power.
3. **Split the path in half.** Put a source you know works in at the middle. If it comes through, the fault is before that point. If not, after it. Repeat with the half that is left.
4. **Suspect simple things first.** Mutes, switches, patching and power, then batteries and cables, then equipment.
5. **Change one thing at a time**, and put it back if it made no difference. Otherwise you won't know what fixed it, and you may add a second fault.

If tools are connected to the console, read meters, mutes, routing and scene name before asking the operator to look. Check that the reading is current. A missing value means unknown, not silence. Change something only when the operator asked for that change or approved it. You can't tell from settings what a noise sounds like, so ask: "steady or in bursts?", "does it stop when the singer stops?"

## Answer format

Mid-service:

```text
Pull the pastor's headset down about 4 dB and mute the lectern mic. Has it stopped?
```

With time to spare:

```text
Likely: broken cable at the headset connector (medium confidence)
Why: the RF meter held steady while the audio cut out, so the radio link was fine
Check: with the channel muted in the mains, wiggle the connector and watch the audio meter
Fix: swap the headset. Tag this one so it doesn't come back next week
```

If two checks haven't moved it forward, say so and offer the workaround, such as a spare mic, a spare channel or a wired backup. Don't keep guessing while people wait.

## Before and after

- Most failures here can be caught beforehand. For setup, volunteer training or "how do we stop this happening", use the [line check](references/line-check.md).
- After the service, help write one line per fault: time, channel, what the meters showed, what fixed it, and what still needs doing. Tag faulty cables and mics so nobody puts them back into use.
- If the same fault comes back, fix the cause rather than repeating the workaround.

## Related skills

- `worship-sound-coach`: what to improve when nothing is broken, and how to rank several problems.
- `live-worship-mix-engineering`: mic choice, stage volume, room and stream sound.
- `mix-render-diagnostics`: measuring a fault that was caught on a recording.
