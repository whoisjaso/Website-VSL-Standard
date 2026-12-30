# Gym & Car Montage (16:9) — Cloud Edit Brief

**Current version: v5.** v5 replaces the rushed v4 cut. Follow PACING-MAP-v5.md, TIMELINE-v5.json and CLOUD-PROMPT-v5.txt. Planned runtime: 251.65 s (4:11.65), including the 1.85 s outro. Edit and render in the cloud and attach the master and preview in the chat. Do not commit or push rendered videos to this public repo.

**Owner:** Jason Obawemimo (`olaceo`, always lowercase; when writing about God/Lord, capitalize He/His/Him/Lord)
**Format:** 16:9 landscape — deliver BOTH:
1. **4K 59.94 fps Master:** `out/MASTER-4K5994.mp4` (3840x2160, `60000/1001` fps, high-quality H.265 10-bit or H.264 crf 16, stereo 48 kHz AAC 320k / PCM)
2. **1080p Preview:** `out/PREVIEW-1080p.mp4` (1920x1080, `60000/1001` fps, H.264 crf 17–18, phone/web friendly)

**Environment note:** Python 3 and `ffmpeg` are available in your cloud environment; if `ffmpeg` or any Python package (`opencv-python`, `pillow`, `numpy`, `scipy`, `soundfile`, `faster-whisper`) is missing, install it (`apt-get install -y ffmpeg` or a static `ffmpeg` build + `pip install`).

---

## 1. Read First — Reference Dissection & Assets in This Folder
Read `REFERENCE-DISSECTION.md` completely before touching any code. Everything you need is inside `gym-montage-2026-12-28/`:
- `footage-4k/` — All **89 4K 59.94 fps master chunks** (`0021`, `0025`, `0027`, `0028`, `0030`, `0031`, including the 10 extra K Moolah coaching & intro chunks `*_e01..e06` and 41 added `*_v5_*` pieces) + `manifest.json`. **`0025` and `0031` carry a 180° rotation tag — verify every output frame is upright!**
- `REFERENCE-DISSECTION.md` + `references/Df7j97Hux5C.mp4` & `references/DhFzORZur2h.mp4` (plus their `.info.json`).
- `transcripts/` — Full word-level transcripts (`.json` + `.txt`) for all 6 sources + `README.md` on chunk-to-source time mapping.
- `frame-sheets/` — 1 fps upright JPG contact sheets for the original 48 chunks so you can visually inspect every shot.
- `sfx/` — Real recorded SFX library ONLY: `sfx/sfx-library/` (with `catalog.md`). **Do not use `sfx/rajbanik-sfx/`**: those are another creator's unlicensed sounds. v4 used two of them; replace both.
- `music/SADE-ffawty-loe-shimmy.mp3` — Jason's staple track (`SADE` by ffawty feat. Loe Shimmy).
- `outro/outro_4k_x265.mov` — The real `olaceo` 4K 59.94 fps outro (1.85 s / 111 frames, fades in 9 frames, holds, fades out 12 frames).
- `captions/` — `CAPTION-SPEC-weed.md`, `engine.py` (the exact `olaceo` cinema engine from `whoisjaso/video-editing-standard`), `fonts/` (`InterDisplay-Medium.otf`, `InterDisplay-ExtraBold.otf`, `InstrumentSerif-Regular.ttf`), and `weedref/` reference frames.

---

## 2. Jason's Direct Feedback on Draft 2 (In His Words — Every Single Point Is a Hard Gate)
Jason rejected draft 2 hard. Fix EVERY ONE of these:
1. **Missing `olaceo` outro:** Long-form MUST end with the real `olaceo` outro: `outro/outro_4k_x265.mov` (3840x2160, 59.94 fps, 1.85 s; scale cleanly to 1920x1080 for the preview). Hard cut onto it after the final spoken line's breath, with `SADE` fading/reverb-tailing cleanly out — just like his "How To Be Grateful Yet Striving" video.
2. **Car color grade was "absolutely terrible":** Draft 2 did NOT feel like 4K 60 fps studio quality. Root cause: draft 2 ran `gain=4.5` plus a green shadow/midtone push (`gs=0.07, gm=0.06, gg=1.03`) on dark 720p proxies, turning Jason's skin purple/green and the car interior radioactive swamp-green. **The 4K master (`0021_*.mp4`, raw P2=3, P50=8, P95=38) is clean and sharp.** Use a **restrained, filmic 4K night lift**:
   - Light denoise (`hqdn3d=2.5:2.0:4.0:3.5`), effective exposure gain **1.8–2.2 max** (NEVER 4.5!), **ZERO green push (`gs=0, gm=0, gg=1.0`)**.
   - Keep night blacks deep and clean (**P2 = 8–14, P5 = 12–20**), face/skin warm & natural (**P50 = 35–55**, R > G > B cleanly), soft highlight roll-off (**P95 = 165–205**), subtle saturation (`1.08–1.12`), gentle vignette (`0.22`).
   - For gym (`0027`, `0028`, `0030`, `0031`) and lot (`0025`), match the measured `DhFzORZur2h` After profile in `REFERENCE-DISSECTION.md`: clean blacks (**P2 = 14–18, P5 = 24–30**), rich midtones (**P50 = 115–140**), soft highlight roll-off (**P95 = 215–228**), +18–22% saturation (`1.18–1.22`), warm skin/highlights, cool-neutral shadows (no green cast).
   - **Judge the grade on actual 4K frames**, not low-res proxies!
3. **Gym-reveal SFX felt cheap and AI-generated:** NEVER synthesize SFX or use any `orig_*` sounds. Use **ONLY** the real recorded WAVs in `sfx/sfx-library/`. Never use `sfx/rajbanik-sfx/`. Keep SFX sparse and earned (only a few across the whole edit; none are required), sitting -12 to -18 dB under voice, never repeating the same sound back-to-back. **Captions are ALWAYS silent.**
4. **Put in MORE of K Moolah / Kavion actually coaching him and talking:** Draft 2 barely showed K Moolah coaching. Use the dedicated K Moolah 4K coaching chunks we pulled (`0028_e01..e03`, `0028_c02`, `0030_c05`, `0031_e01..e06`) so K Moolah is a real co-star:
   - Hang cleans: *"So you know how it was kind of slow when you caught it? You gotta make this quick — you want it to be rapid, rapid!"* / *"Drop your hips now too."*
   - Pushing through pain: *"I know your body telling you no. I got your back. Come on, I got you."*
   - Footwork quickness: *"Cuz that's how you know you still have quickness — if both your feet come at the same time after you push off one, you're generating force. There you go, yes!"*
   - Quickness vs power: *"You see how heavy you are right now? Be more quicker — you're trying to go power right now, it's still a quick movement. Good!"*
   - Partner ethos: *"Yo break is my turn! That's how we do it over here. You got a partner, yo break is the other person's turn!"*
5. **Thoughts cut off too fast / incomplete:** Let **EVERY sentence finish completely**. ZERO cutting mid-thought. Minimum 60 ms pre-pad before speech onset, 150–300 ms tail pad after the final syllable, 10–20 ms audio crossfades. This v5 cut is talk-led: use long holds for whole thoughts, as laid out in PACING-MAP-v5.md, and keep the natural pauses. Do not break a beat up to match the faster reference reels.
6. **Overall messy & incoherent -> Clear story arc, premium feel, NOTHING extra:**
   - Build a clean 4-act story arc (~4:12 total, 251.65 s including the outro):
     * **Act 1 (Car / Mindset, `0021`):** Opening greeting → linking up with K Moolah → GPS interruption (road name muted) → reflection on the year & what it takes to become successful → heading to get this lift in.
     * **Act 2 (Arrival & RossFit Reveal, `0025`):** Arriving ("We here, yes Lord, K Moolah in the cut, look at the whip") → gym reveal ("The playground" with a real recorded bass impact / cinematic whoosh) → "He got his own gym, RossFit, y'all go ahead and tap in bro."
     * **Act 3 (K Moolah Coaching & The Work, `0028`, `0030`, `0031`):** Real coaching exchanges (hang cleans, footwork quickness, quickness vs power) + Jason's **loud workout yells kept raw and impactful** (`0030`, `0031`) + K Moolah pushing him ("I know your body telling you no, I got your back") + partner ethos ("Yo break is my turn!").
     * **Act 4 (Thesis, Punchline & Outro, `0030`, `0021`, `outro`):** "It's called the New Year's Revolution right here man. You gotta start before New Year's. That's how you really reach your goals." → "Damn, I worked out today?" → "Stop being a bitch and get your money up." → clean breath → **real `olaceo` outro (`outro/outro_4k_x265.mov`)**.
   - **Nothing extra Jason didn't ask for:** NO added headlines, NO title strips, NO split-screen gimmicks, NO end cards besides the `olaceo` outro.

---

## 3. Captions (Exact Weed Video Style — Lowercase & Uncensored)
Follow `captions/CAPTION-SPEC-weed.md` and `captions/engine.py` (using the included fonts in `captions/fonts/`):
- **Small captions (base layer):** Inter Display Medium 56 px at 1080p (**112 px at 4K**, scaled by `H/1080`), pure white `#FFFFFF`, **NO outline**, soft Gaussian shadow (blur 9 px @ 62% + 2.5 px @ 50%, +2 px down, scaled by `H/1080`), centered `x=W/2`, baseline `y=88%H`, 1–3 words per group, **LOWERCASE** except proper names (`K Moolah`, `Kavion`, `RossFit`, `Lord`, `New Year's`, `YouTube`, `RDL`) and `I` / `I'm`, **UNCENSORED cuss words** (`fuck`, `bitch`, `shit`, `damn` — NO stars/asterisks!), no punctuation, word-synced onset (0–1 frame), 7 px ease-out rise over 0.10 s (scaled by `H/1080`). Captions are silent.
- **Peak phrases (3–4 max, ONLY on genuine story peaks):** Instrument Serif Regular setup + Inter Display ExtraBold peak line, Title Case, placed in clean negative space (e.g., **"Successful."**, **"New Year's Revolution."**, **"Reach Your Goals."**, **"Money Up."**), never colliding with faces or glasses.

---

## 4. Music Bed & Loud Yelling
- **Music:** `music/SADE-ffawty-loe-shimmy.mp3` runs throughout as the cohesive bed. Duck smoothly -14 to -18 dB under Jason & K Moolah's voices; bring it to full only at the yell peak (beat 12, `0031` 312.90–319.60); fade/reverb-tail cleanly into the `olaceo` outro.
- **Loud yelling:** Keep Jason's loud workout yells (`0030_c03`, `0030_c04`, `0031_c03`, `0031_c04`) raw, energetic, and peak-limited cleanly so they hit hard without clipping or getting squashed flat.

---

## 5. Privacy (Mapped to Source Times)
Verify and blur any of these if they appear in any selected frame:
1. **Spoken road name:** keep `0021` source 28.66–29.36 and 31.10–31.84 muted. Both are already silenced in `footage-4k/0021_v5_06.mp4` (chunk 1.13–1.83 and 3.57–4.31). Do not restore, write or caption the road name.
2. **Phone map at `0021` ~0:12–0:16** (`0021_v5_02.mp4`, `0021_v5_03.mp4`, and the end handle of `0021_e01.mp4`): blur the phone screen or frame it out if the map, a street, or a GPS location is readable. Keep the audio continuous. Check other car and dashboard screens too.
3. **License plate at `0025` 0:37–0:40:** never use this range. If any car license plate is readable elsewhere, including `0025_c01` or `0025_c02` ("look at the whip though"), cleanly track and blur the plate.

---

## 6. Mandatory Self-QA Against References Before Finishing
Before you consider the edit done, run all of these checks and iterate until they pass:
1. **Side-by-side frame comparison:** Extract graded 4K frames from our car (`0021`), lot (`0025`), and gym (`0028/0030/0031`) scenes and place them side-by-side with frames from `references/DhFzORZur2h.mp4` and `references/Df7j97Hux5C.mp4`, plus `captions/weedref/ref-cap-20.45s.jpg`. Verify luma/RGB/sat metrics match `REFERENCE-DISSECTION.md` targets, car has ZERO green cast, and captions match the weed video (lowercase, uncensored, soft shadow, no outline).
2. **Transcript integrity check:** Run Whisper on the rendered `PREVIEW-1080p.mp4` audio and verify **zero sentences are cut mid-thought** and K Moolah has substantial, clear coaching segments.
3. **SFX & audio check:** Verify every SFX cue uses a real file from `sfx/sfx-library/`, with none from `sfx/rajbanik-sfx/` (zero synthetic/AI sounds), no clipping (true peak ≤ -1.0 dBTP), yells are impactful, and `SADE` fades cleanly into the outro.
4. **Outro & orientation check:** Verify `outro/outro_4k_x265.mov` is cleanly appended at the end (1.85 s, visible `olaceo` mark), and verify EVERY `0025` and `0031` shot is upright (0 upside-down frames).
