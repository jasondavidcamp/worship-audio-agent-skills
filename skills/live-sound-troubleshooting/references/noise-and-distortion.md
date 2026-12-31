# Noise and distortion

Read this for hum, buzz, hiss, crackle, pops, clicks, distortion, or a sound that turns thin or hollow.

Points marked † are field practice without a published source behind them.

## Find where it comes in

In a break or rehearsal, mute channels one at a time. During a service, mute only the ones nobody is using. If the noise stops, it comes from that channel. If it continues with everything muted, lower the main fader. If it stops now, it comes from a bus or effect. If it still continues, it comes in after the console: outputs, processor, amplifiers, or the cables between. †

## What does it sound like?

| Sound | Usual cause | Quick test |
|---|---|---|
| **Hum**, a low steady note at 50 or 60 Hz | Ground loop, power supply, failing equipment | Unplug sources one by one, muted. Does it stop when the laptop runs on battery? † |
| **Buzz**, the same but raspy | Dimmers, LED or fluorescent lighting, unshielded or ungrounded gear, guitar pickups | Does it change with the lights, or when the guitarist turns around? † |
| **Hiss** | A weak source with too much gain, a pad left on, a mic plugged into a line input | Does it change with the gain? |
| **Crackle**, irregular | Cable or connector, failing pack or headset | Wiggle each end with the channel turned down † |
| **Clicks**, regular or on every channel | Digital clock or sample rate mismatch, network settings | Is one device, and only one, set as the clock source? † |
| **Rustle** that follows movement | Clothing on a lav or its cable | Watch the wearer † |
| **One pop** | Something was plugged or phantom switched while live | What changed at that moment? |

## Fix hum safely

1. Move audio cables away from power cables. Cross them at right angles where they must meet.
2. Use the ground lift switch on the DI.
3. Change the cable.
4. Put an audio isolation transformer in the signal line. A DI made for computers often includes one.
5. Power the connected audio gear from the same circuit, if an electrician confirms that it can carry the load. †

**Never remove or defeat the safety earth on a mains plug, and never use a three-to-two-prong adapter to cure hum.** The earth is what stops a fault from electrocuting the person holding the guitar. Lift the ground on the audio signal only. If a breaker or safety switch keeps tripping, don't bypass it. Call an electrician.

## Distortion

Lowering the fader makes a clipped channel quieter, but still distorted, because the damage was done before the fader. Find the first stage that is overloading. †

1. **Solo the channel before the fader.** If it is already dirty, the cause is the source, the wireless transmitter or the input gain. If it is clean, move on down the channel.
2. **How many are affected?** One channel: its input side. Every channel: a bus or anything later. One speaker only: that amplifier, speaker or cable.

| Where | How it shows | Move |
|---|---|---|
| Wireless transmitter | Dirty even when the console's meter is low | Lower the gain **on the transmitter**. Changing the receiver or console can't fix it. Check the battery |
| Mic or instrument itself | Dirty with low gain, on the loudest moments | Use the mic's pad, turn down the instrument, add distance |
| Console input | Red light at the input | Lower the gain, or use the pad if it is already at minimum |
| Channel processing | Input clean, red after EQ or compression | Remove EQ boosts, reduce make-up gain |
| Main bus | Many channels up, main meter in the red | Lower the channels or groups together, not just the main fader. On some digital consoles the bus itself doesn't clip and only the output does † |
| Speaker or amplifier | Console clean, limit light on | Turn the system down. Check that a powered speaker's input is set to line, not mic |

Lowering input gain also lowers that source in the monitors, the stream and any recording taken after the gain. Tell the musicians, or raise the sends by the same amount.

## Polarity and phase

**Polarity** is up swapped with down. **Phase** trouble here usually means time: the same sound arrives at two mics at different moments. The button marked "phase" or Ø swaps polarity only. It doesn't change time.

Suspect it when two sources that sound full alone sound thin, hollow or weak in the bass together. Common places: snare top and bottom, kick inside and outside, bass DI with an amp mic, two mics on one person, subs with mains.

**Test it in setup or rehearsal:**

1. Bring both up at equal level.
2. Flip polarity on one. Keep whichever setting has more low end and body.
3. If neither sounds full, the problem is time. Move a mic, use one fewer, or add a small delay to the earlier one. †
4. Check again with the whole kit up. The snare's bottom mic normally needs flipping, but the overheads have a say too.

**Subs and mains:** with the same music playing, flip the subs' polarity and compare the range where they hand over, from several seats. The best setting for one seat can be wrong for another, so aim for the best overall. Proper alignment needs measurement and belongs in a tuning session, not a Sunday.

## Sources

[Ground loops](https://www.soundonsound.com/sound-advice/understanding-solving-ground-loops?page=2) (Sound On Sound), [troubleshooting guide for hum and buzz](https://www.jensen-transformers.com/wp-content/uploads/2014/08/ts_guide.pdf) (Jensen), [electrical safety for entertainers](https://www.theatrecrafts.com/archive/documents/indg247.pdf) (UK safety guidance, archived copy), [dimmers and interference](https://www.sweetwater.com/insync/differentiating-rfi-emi-hum-buzz/) (Sweetwater), [clicks and pops on an audio network](https://www.getdante.com/blog/clicks-and-pops) (Audinate), [troubleshooting part 2](https://hub.yamaha.com/proaudio/livesound/tools-of-the-trade-live-sound-troubleshooting-tips-part-2/) and [gain staging](https://hub.yamaha.com/gain-staging) (Yamaha), [console gain staging](https://www.prosoundweb.com/setting-sound-system-and-mixing-console-gain-staging/3/) (ProSoundWeb), [common wireless mistakes](https://www.shure.com/en-US/insights/top-5-most-common-wireless-mistakes) (Shure), [polarity and phase](https://www.prosoundweb.com/are-you-confusing-polarity-with-phase/) (ProSoundWeb), [snare bottom mic](https://www.soundonsound.com/sound-advice/q-why-should-snare-bottom-mic-be-polarity-inverted) (Sound On Sound), [bass DI and amp](https://puremix.com/blog/bass-polarity-with-jacquire-king) (pureMix), [aligning mains and subs](https://www.prosoundweb.com/2-dont-fear-the-phase-gremlins-looking-further-into-alignment-between-mains-and-subs/) (ProSoundWeb).

One of these guides, Yamaha's, also suggests a hum eliminator at the power plug. Jensen warns against anything that lifts the mains ground, and this guide follows Jensen.
