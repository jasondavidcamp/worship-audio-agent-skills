# Feedback

Read this when something squeals, howls or rings, when a mic can't get loud enough, or to ring out monitors.

Feedback is a loop: a mic hears a speaker that is playing that same mic. It rings at the frequency where the loop is strongest. Anything that weakens the loop stops it: less level, a mic closer to the mouth, fewer open mics, or a speaker the mic can't hear.

Points marked † are field practice without a published source behind them. Trust the operator's experience over them.

## Stop it now

1. Pull back the last thing raised, by a few dB. †
2. If that isn't it, lower the likeliest open mic: one that is moving, cupped, far from a mouth, or unattended. †
3. If you can't tell which, dip the output that is ringing. Use the main fader only when it is running away. †
4. Bring the level back slowly, a little lower than before.

Lower the speaking mic, don't mute it, unless the ring is running away. A short dip is less noticeable than a missing sentence. Don't search through EQ while it squeals, and don't boost to find the frequency in front of people. If the person moves the mic away from their mouth, it gets worse, because they then need more gain.

## Which mic, which speaker?

- **Mic:** lower the suspects one at a time. The one that stops it is in the loop. Mute mics nobody is using while you are there.
- **Monitor or mains:** dip one monitor send briefly. If the ring stops, that monitor was in the loop. If lowering the channel fader changes nothing, suspect a monitor send taken before the fader. †
- **It rings with every mic muted:** the loop is electronic. Look for an effect return feeding its own send, or a video call or stream playing back into the console. † A call must be sent everything except its own return, which is called a mix-minus.

## Which frequency?

| Sounds like | Roughly |
|---|---|
| Hoot or howl | 250-500 Hz |
| Singing tone | around 1 kHz |
| Whistle or screech | above 2 kHz |

Feedback is rarely below 80 Hz or above 8 kHz.

An analyzer helps, but it shows level, not cause. A held note looks like a ring. Look for a narrow peak that keeps growing, or that stays when the music stops. † A narrow cut works only if it is exactly on the frequency, so read it from a fine display rather than guessing.

## Fix the cause

In this order, because each step costs less sound quality than the next:

1. **Mic closer to the source.** Halving the distance gives about 6 dB more before feedback.
2. **Fewer open mics.** Each doubling costs 3 dB: four open mics have 6 dB less room than one.
3. **Aim.** Put wedges where the mic hears least: directly behind a cardioid, but about 125 degrees off the front for a supercardioid and 110 for a hypercardioid, so off to each side.
4. **Speakers further from mics.** Mains go in front of the performers. Turn wedges down or use in-ears.
5. **Remove boosts.** An EQ boost or 6 dB of compressor make-up gain uses up the same amount of margin at that point.
6. **EQ cuts, last.** They gain 3-9 dB at the very most.

Automatic feedback suppressors are a safety net. They have a limited number of filters, can work on sustained music by mistake, and don't rescue a badly placed mic.

## Usual suspects in worship

- **Pastor's headset or lav:** put little or none of it in the stage monitors. If they walk in front of the mains, agree a line not to cross, or lower the mic before they do. † In rehearsal, try the channel's polarity switch and keep whichever position rings less.
- **Cupped mic:** a hand around the grille makes a directional mic hear from all sides. Ask the singer to hold the body.
- **Lectern mic left open** beside a worn mic: mute one. It cures hollow sound too.
- **Choir mics:** use as few as possible, and never send them to the choir's own monitors.
- **Acoustic guitar:** the speakers shake the body. Try a high-pass around 80 Hz, a narrow cut near 120 Hz, the polarity switch, or a soundhole cover, which costs some tone.
- **Reverb in the wedges:** adds gain to the loop. Take it out. †

## Ringing out

This finds the first few frequencies that ring and trims them, so there is margin on the day. Do it last, after mic and speaker placement. Never during a service.

**Before you start:** warn everyone, clear the stage, make sure nobody is wearing in-ears, protect your ears, and keep one hand on that output's fader. †

1. Set up the mics where they will be used, open, at their normal gain.
2. Raise one output slowly until it just begins to ring.
3. Find the frequency and cut it by about 3 dB.
4. Raise again and repeat.
5. Stop after 5-7 rounds, or when more than three frequencies ring at once. More cuts will take away tone without adding margin.
6. Lower the output well below the ringing point. Bypass the EQ to compare. If speech sounds worse than it did, undo some cuts.

Where the cut goes: if one mic rings in every speaker, cut that channel. If several mics ring in one speaker, cut that output. † A channel cut also changes the mic everywhere else it goes, usually including the stream.

Some guides boost 6-10 dB and sweep to find the ring. That can damage speakers and ears. Raise the level gently instead.

## How loud is too loud?

NIOSH's recommended limit for workers is 85 dBA averaged over 8 hours, halving the time for each 3 dB: 94 dBA for 1 hour, 100 dBA for 15 minutes. By that measure a 90-minute service reaches a full day's dose at about 92 dBA average. WHO's standard for venues is no more than 100 dB LAeq averaged over 15 minutes. These are limits, not targets. Children, and volunteers there for several services, need less. A phone app gives a rough idea only.

## Sources

Shure: [controlling feedback](https://www.shure.com/en-MEA/insights/how-to-control-feedback-in-a-sound-system), [feedback fact and fiction](https://www.shure.com/en-GB/insights/feedback-fact-and-fiction), [polar patterns](https://www.shure.com/en-GB/insights/microphone-directionality-polar-pattern-basics), [choirs](https://www.shure.com/en-GB/insights/of-mics-and-monitors-live-sound-reinforcement-tips-for-choirs). Yamaha: [fighting feedback](https://hub.yamaha.com/proaudio/pa-how-to/how-to-fight-feedback-part-1), [tuning a system](https://www.yamaha.com/US/houseofworship/downloadables/Audio-System-How-to-Guides/How-to-Tune-Sound-System-2024.pdf). ProSoundWeb: [gain before feedback](https://www.prosoundweb.com/church-sound-tame-that-squeal-improving-gain-before-feedback/), [stage monitor EQ](https://www.prosoundweb.com/tech-tip-of-the-day-eqing-stage-monitors/), [polarity and headset feedback](https://www.prosoundweb.com/ask-jonah-answering-reader-questions-about-feedback-acoustics-analyzers/), [suppressors](https://www.prosoundweb.com/understanding-acoustic-feedback-suppressors/4/). Others: [ringing out](https://www.livedesignonline.com/gear/dealing-feedback-ringing-out-microphones), [acoustic guitar](https://www.thomann.co.uk/onlineexpert_page_acoustic_guitar_amps_feedback_elimination.html), [compressor make-up gain](https://www.audiomasterclass.com/blog/q-how-should-i-set-the-compressor-in-a-live-stage-show), [mix-minus](https://en.wikipedia.org/wiki/Mix-minus), [NIOSH](https://cdc.gov/niosh/bulletin/2016/noise.html), [WHO](https://www.who.int/news-room/feature-stories/detail/who-hearing-guidelines-implemented-at-major-arts-festival).
