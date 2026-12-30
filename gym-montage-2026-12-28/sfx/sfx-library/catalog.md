# SFX library: catalog

Built 2026-10-18 (America/Chicago) from three Instagram reference reels Jason sent. Every file is a **real recorded SFX cut from the reels, not synthesized**: 48 kHz, 24-bit stereo WAV, peak-normalized to **-3.0 dBFS**, with a 5 ms fade-in at the true attack and a cosine fade-out (≤250 ms) on the natural tail.

Method: I extracted the audio and ran demucs htdemucs on CPU (stems are in `_work/sep/`). Then I set boundaries from a 5–20 ms RMS envelope and onset detection, cross-checked against the on-screen labels and scrolling waveforms. Clips are trimmed at peak -45 dB. Cleanliness was graded from voice-stem overlap, a pyin check for leftover speaker pitch (95–170 Hz) in separated clips, pre/post context level, and a spectrogram review (`_work/specs.png`).

**Counts:** impacts 5, whooshes 3, risers 3, ui 7, camera 4, comedy 3, misc 4. **Total 29.**

**Corrections to the vision-model timestamps:** they were off by 0.2–0.9 s, and some were for the wrong sound. All times below are measured from the audio. @vishu_edit2's on-screen labels change *ahead* of the audio by 0.2–0.8 s. @lorenzoadams_photography is **not** under music: its sounds are isolated, with digital-silence gaps, so all 12 are clean. Its "noxtal chime" is actually labelled **Nextel** (the walkie-talkie chirp).

## Library

| File | Category | Dur (s) | Source @ time (s) | Cleanliness | What it is | USAGE RULE |
|---|---|---|---|---|---|---|
| `impacts/bass-impact.wav` | impacts | 1.69 | @viewcci tutorial (ref_DdFMe6fuzGA) @ 13.68–15.37 (demucs novocals) | **slight bleed**: demucs no-vocals; tail extended under the voice (14.86 to 15.37 s), no speaker pitch left | Bass impact/808 hit | **Hype right before the payoff** (tutorial: "to build hype before your payoff"). Hit on the frame before the reveal, then let silence or VO land the payoff. |
| `impacts/hook-1.wav` | impacts | 3.09 | @vishu_edit2 (ref_DdVPA8NhuKY) @ 0.10–3.19 (original mix) | **clean**: isolated; ends at a real silence gap | Bright, busy hook hit that swells into a final slam (labelled 'Hook 1') | **Attention / hook open.** Put it on frame 1 of a hook card (alternative to fahhh when the tone shouldn't be comedic). |
| `impacts/hook-2.wav` | impacts | 5.76 | @vishu_edit2 (ref_DdVPA8NhuKY) @ 3.23–9.00 (original mix) | **clean**: isolated; long composite (several hits): trim to the hit you need | Long cinematic hook sequence, several hits then a tail (labelled 'Hook 2') | **Attention / hook open** for a longer animated title open. Use one hit, not the whole 5.8 s. |
| `impacts/impact-new.wav` | impacts | 4.75 | @vishu_edit2 (ref_DdVPA8NhuKY) @ 23.55–28.30 (original mix) | **clean**: isolated; ~3 s swell before the boom, so place the file ~3 s early or trim the front | Low swell that builds ~3 s into a heavy boom (labelled 'New Impact') | **Big statement after a build.** Its swell is built in, so the boom lands on the reveal frame. |
| `impacts/impact-one.wav` | impacts | 4.63 | @vishu_edit2 (ref_DdVPA8NhuKY) @ 9.21–13.85 (original mix) | **clean**: isolated; tail faded at 4.6 s where the blade starts (the tail is about -13 dB there) | Huge sub/bass drop boom with a long tail (labelled 'One Impact') | **Big statement.** The one line that matters, a title slam or a stat landing. Duck it under VO. |
| `whooshes/camera-whoosh.wav` | whooshes | 0.20 | @vishu_edit2 (ref_DdVPA8NhuKY) @ 16.12–16.32 (original mix) | **clean**: isolated; very short and tonal, more of a swipe blip than an air whoosh | Short, bright camera-move whoosh (labelled 'Camera sw..') | **Transition / scene change**, the quick version. Use for fast panel slides and swipe-ins. |
| `whooshes/cinematic-woosh.wav` | whooshes | 2.34 | @lorenzoadams_photography (ref_DeIFvqAtoMM) @ 4.15–6.49 (original mix) | **clean**: isolated | Big low cinematic woosh with tail | **Transition / scene change**, the heavy version. Use for a full-screen change such as the navy blank-out frame. |
| `whooshes/woosh.wav` | whooshes | 0.78 | @lorenzoadams_photography (ref_DeIFvqAtoMM) @ 18.59–19.36 (original mix) | **clean**: isolated | Mid quick woosh | **Transition / scene change**, the standard version. Use for card in or out and app-panel slide. |
| `risers/metallic-riser.wav` | risers | 1.55 | @viewcci tutorial (ref_DdFMe6fuzGA) @ 5.38–6.93 (demucs novocals) | **clean**: demucs no-vocals; ~12% voice overlap at the head only, no speaker pitch left | Short metallic riser into a hit | **Tension before a reveal**, short (1.5 s). The tutorial's own riser. |
| `risers/riser.wav` | risers | 4.00 | @lorenzoadams_photography (ref_DeIFvqAtoMM) @ 9.62–13.62 (original mix) | **clean**: isolated | Swelling riser that peaks ~1.9 s in, then falls away | **Tension before a reveal** (tutorial: "to build tension"). The peak is ~1.9 s in, so line the peak up with the reveal frame. |
| `risers/tension.wav` | risers | 4.83 | @vishu_edit2 (ref_DdVPA8NhuKY) @ 16.84–21.66 (original mix) | **clean**: isolated | 5 s tension riser/drone with a pulse (labelled 'Tension') | **Tension before a reveal.** A long build under a pause or question (5 s). Fade it out before it ends. |
| `ui/click-swell.wav` | ui | 2.60 | @vishu_edit2 (ref_DdVPA8NhuKY) @ 28.73–31.33 (original mix) | **clean**: isolated; the click is at ~2.6 s, after the swell. Trim the front for a dry click | Swell that builds ~2.7 s into a click hit (labelled 'Click SFX'); trim the front for a dry click | **UI tap / confirm** (use the trimmed click at the end), such as a button press or scrub-bar grab. |
| `ui/counter.wav` | ui | 0.88 | @lorenzoadams_photography (ref_DeIFvqAtoMM) @ 14.04–14.92 (original mix) | **clean**: isolated | Rapid counter/tick clicks (number count-up) | **Number count-up** (stats or timers ticking) and the scrub-bar rewind. |
| `ui/digital-text.wav` | ui | 0.53 | @lorenzoadams_photography (ref_DeIFvqAtoMM) @ 9.09–9.62 (original mix) | **clean**: isolated; abuts the riser, faded | Digital text typing / data chatter | **Typing / text drafting on screen**, for example the next question being drafted in the app. |
| `ui/nextel-chirp.wav` | ui | 0.39 | @lorenzoadams_photography (ref_DeIFvqAtoMM) @ 8.57–8.96 (original mix) | **clean**: isolated | Nextel walkie-talkie chirp, a short loud chime blip | **Notification / incoming message** chirp, or a call-connect beat. |
| `ui/right.wav` | ui | 0.51 | @viewcci tutorial (ref_DdFMe6fuzGA) @ 8.17–8.68 (demucs novocals) | **slight bleed**: demucs no-vocals; tail runs under the next word (~34% overlap), no speaker pitch left | 'Correct' ding | **Correct / positive** (tutorial: "more engaging"). Use for a good answer or a checkmark. |
| `ui/ui-pops.wav` | ui | 0.19 | @vishu_edit2 (ref_DdVPA8NhuKY) @ 21.91–22.10 (original mix) | **clean**: isolated; best pop in the library | Quick bright UI pop/blip (labelled 'UI SFX') | **Every text or word reveal.** A subtle pop for each kinetic-text word or chip, and for iOS bubble or notification pops. Keep it LOW. |
| `ui/wrong.wav` | ui | 0.70 | @viewcci tutorial (ref_DdFMe6fuzGA) @ 8.94–9.64 (demucs novocals) | **slight bleed**: demucs no-vocals; ~16% overlap, faint music bed underneath | 'Wrong' buzzer | **Wrong / mistake** (tutorial: "more engaging"). Use for a bad rep answer, an X, or "defended the price". |
| `camera/camera-click.wav` | camera | 0.68 | @lorenzoadams_photography (ref_DeIFvqAtoMM) @ 16.29–16.96 (original mix) | **clean**: isolated | Camera click (two-stage) | **Screenshot or capture**, or as a dry UI tap alternative. |
| `camera/camera-flash.wav` | camera | 0.71 | @viewcci tutorial (ref_DdFMe6fuzGA) @ 2.74–3.45 (demucs novocals) | **slight bleed**: demucs no-vocals (drums+bass+other). Speech overlaps about 50% of the span; no speaker pitch is left, but faint consonant residue is possible | Camera flash snap | **Transition / scene change** (tutorial: "to make your transitions smooth"). Use for a flash cut or white-flash transition. |
| `camera/old-flash.wav` | camera | 0.94 | @lorenzoadams_photography (ref_DeIFvqAtoMM) @ 2.67–3.62 (original mix) | **clean**: isolated | Old-camera flash bulb pop + whine | **Transition / freeze-frame** with a vintage-photo flash. Use for a memory or flashback beat. |
| `camera/shutter.wav` | camera | 1.24 | @vishu_edit2 (ref_DdVPA8NhuKY) @ 22.26–23.50 (original mix) | **clean**: isolated | Camera shutter snap with short room tail (labelled 'Shutter') | **Freeze-frame / snapshot / screenshot** moment. |
| `comedy/8bit-talking.wav` | comedy | 2.38 | @lorenzoadams_photography (ref_DeIFvqAtoMM) @ 0.11–2.49 (original mix) | **clean**: isolated (no music; silences are digital zero) | Retro 8-bit 'talking' blip loop (game-dialogue text) | **Comedy / character text.** Retro dialogue blips under text bubbles that "talk". Use for playful posts only. |
| `comedy/fahhh.wav` | comedy | 1.45 | @viewcci tutorial (ref_DdFMe6fuzGA) @ 0.00–1.45 (demucs vocals) | **slight bleed**: demucs vocals stem (the FAHHH is voice-like and steady at 121 Hz). It opens the video so nothing precedes it, but the speaker's next word starts at 1.45 s, so the reverb tail is cut and faded | 'FAHHH' meme reverse-cymbal/scream used to grab attention (sits in demucs vocals stem) | **Attention / hook open** (tutorial: "to get attention"). It reads as comedic or meme, so only use it on playful organic posts, never on Triple J or serious beats. |
| `comedy/vine-boom.wav` | comedy | 1.20 | @viewcci tutorial (ref_DdFMe6fuzGA) @ 11.46–12.65 (demucs novocals) | **slight bleed**: demucs no-vocals; boom tail extended under the voice (12.37 to 12.65 s), no speaker pitch left | Vine boom | **Comedy beat** (tutorial: "to add comedy"). Use for one deadpan reaction per video at most. |
| `misc/bicycle-chain.wav` | misc | 0.59 | @lorenzoadams_photography (ref_DeIFvqAtoMM) @ 15.07–15.66 (original mix) | **clean**: isolated | Bicycle-chain ratchet clicks | **Ratchet / mechanical tick.** A dial turning, a rewind scrub, or a gear or progress beat. |
| `misc/blade.wav` | misc | 1.94 | @vishu_edit2 (ref_DdVPA8NhuKY) @ 13.85–15.79 (original mix) | **clean**: isolated | Low metallic blade/scrape sweep (labelled 'Blade') | **Slice or wipe.** A blade or line-wipe transition, or a bar slicing across. Use sparingly. |
| `misc/night-vision.wav` | misc | 1.62 | @lorenzoadams_photography (ref_DeIFvqAtoMM) @ 6.71–8.34 (original mix) | **clean**: isolated | Night-vision power-on charge/whine | **Power-on / reveal of the app or a 'scan'** moment, such as the app-panel boot. |
| `misc/shine.wav` | misc | 0.84 | @lorenzoadams_photography (ref_DeIFvqAtoMM) @ 17.23–18.08 (original mix) | **clean**: isolated | Bright sparkle/shine glint | **Sparkle on a logo, pill, or CTA**, such as the obavia.co pill landing. |

### Dropped
- **`pop` (tutorial, 26 text-reveal pops).** These are unusable. The tutorial's pops sit roughly 28–40 dB under the voice (the drums stem peaks around -49 dBFS against speech around -15 dBFS). Even the clearest instance (0.51 s) needed +33 dB of gain and is 100% overlapped by speech, so it's dirty. Most of the 26 "pops" from the vision model don't show up as transients at all. **Use `ui/ui-pops.wav` instead** (clean and isolated). `camera/camera-click.wav` or the trimmed end of `ui/click-swell.wav` work as a drier alternative.

## Usage rules (house style for every motion graphic)
From the @viewcci tutorial, extended to the Obavia/Triple J motion language. Its caption sums it up: *pick two or three and use them the same way every time; consistency reads as a style.*

| Moment | Use | Notes |
|---|---|---|
| Attention / hook open (frame 1) | `impacts/hook-1` (default) · `comedy/fahhh` (playful posts only) | Fire it on frame 1, together with the first word on screen. |
| Transition / scene change | `whooshes/woosh` · `whooshes/camera-whoosh` (fast) · `whooshes/cinematic-woosh` (full-screen) · `camera/camera-flash` (flash cut) | Start the whoosh 2–4 frames *before* the cut so its peak lands on it. |
| Tension before a reveal | `risers/riser` · `risers/metallic-riser` (short) · `risers/tension` (long) | End or peak exactly on the reveal frame, then cut to silence or the hit. |
| Correct / positive | `ui/right` | e.g. "compared to what?" landing, a check mark |
| Wrong / mistake | `ui/wrong` | e.g. "you defended the price" |
| Comedy beat | `comedy/vine-boom` | At most once per video. Never on Triple J honesty beats. |
| Hype right before the payoff | `impacts/bass-impact` | One frame before the payoff, then let the payoff breathe. |
| Every text / word reveal | `ui/ui-pops` (subtle, low) · `ui/digital-text` for drafting or typing | Every Kenyset-style word or chip reveal gets a pop, very low in the mix. |
| Big statement | `impacts/impact-one` · `impacts/impact-new` (pre-built swell) | One per video, on the key line. |
| CTA / logo pill lands | `misc/shine` | Pairs with the obavia.co pill hold. |
| Stats / scrub / rewind | `ui/counter` · `misc/bicycle-chain` | Use for the "run it back" scrub-bar rewind. |
| Notification / message in | `ui/nextel-chirp` · `ui/ui-pops` | iOS-style notification pops. |

### Mixing guidance
- **Pops and clicks: -18 to -22 dB under the VO** (relative to VO level). Felt, not heard. If you notice them consciously, they're too loud.
- **Impacts and booms: duck under speech.** Sidechain or keyframe them about 6–10 dB down while a word is being spoken. Let the full hit land in the gap *before* or *after* the line, never on top of a stressed syllable.
- **Whooshes and risers:** about -10 to -14 dB under VO; roll off below about 80 Hz if the VO feels muddy.
- **Never stack more than 2 SFX at once** (e.g. riser into impact is fine; riser + whoosh + pop is not).
- **Leave the deliberate silences silent.** No SFX, no riser tail, and no reverb bleeding into the intentional pauses (e.g. the 1.2 s after "compared to what?", or the long pause after "ain't gonna break"). End or fade the SFX before the pause starts.
- Keep the master at about -14 LUFS / -1 dBTP after SFX are added. Every file peaks at -3 dBFS, so start each hit's fader at about -12 dB and adjust by ear.
- Comedy SFX (`fahhh`, `vine-boom`, `8bit-talking`) are for playful organic posts only. Don't use them on Triple J (radical-honesty tone) or on emotional narrator beats.
- No synthesized SFX. Everything here is a real recorded effect; if a moment needs something not in the library, flag it rather than generating one.

## Second section: Jason's Drive creative kit (`/workspace/assets/jason-kit/`)
I checked it: **no SFX folder and no audio files.** The kit ("Kenyset preset pack") holds 42 After Effects text-animator presets (`#1`–`#42 - (@kenyset preset).ffx`) plus my earlier `catalog.md`/`catalog.json`. It has no WAV, MP3, AIFF or M4A. If Jason has a curated SFX folder, it's in a different Drive folder from the one shared. Once he shares it, those files get listed here and run through the same trim, normalize and grade pipeline.

## Files
- Library: `/workspace/assets/sfx-library/<category>/<name>.wav`
- Work files: `_work/` (source WAVs, demucs stems in `_work/sep/htdemucs/`, `meta.json` with exact times and metrics, `specs.png` spectrogram sheet, scripts `cut.py`, `bleed.py`, `catalog.py`)
