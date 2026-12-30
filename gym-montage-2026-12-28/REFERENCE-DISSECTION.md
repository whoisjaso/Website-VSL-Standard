# Deep Reference Dissection — Car + Workout Montage (16:9)

Dissected frame-by-frame (30 fps native, 10–15 fps around every cut & text event) and audio-analyzed (Whisper word-level timestamps, 50 ms spectral-flux transient detection, sub-bass/mid/high band RMS) from Jason's two locked 16:9 style references:
1. **`Df7j97Hux5C.mp4`** — Shami (@shami.mp4), 24.77 s, 30 fps (cropped 16:9 "Final edit" canvas: `957x539` at `(61, 359, 1018, 898)`; "Before" canvas below for exact grade delta).
2. **`DhFzORZur2h.mp4`** — Sujeet Patel (@_sujeet.edits), 38.04 s, 30 fps (cropped 16:9 "After" canvas: `859x477` at `(107, 766, 966, 1243)`; "Before" canvas above at `(319, 263, 761, 579)` for exact grade delta).

*(Checked `/workspace/video-psychology/index.md`, `references/ig/`, and `edits/car-workout-montage/`: these two reels are the only style references for this gym/car montage.)*

---

## 1. Reference A — `Df7j97Hux5C.mp4` (24.77 s, 30 fps)

### Spoken Thought & Breathing Structure (Zero Mid-Thought Cuts)
| Thought | Time (s) | Dur (s) | Breath Gap After | Transcript |
|---|---|---|---|---|
| S1 | 00.00–04.96 | 4.96 s | 0.30 s | "If intelligence is automated, what is left for humans to make money with?" |
| S2 | 05.26–08.36 | 3.10 s | 0.30 s | "AI is going to have intelligence on demand." |
| S3 | 08.66–11.70 | 3.04 s | 0.36 s | "So one thing that's going to be more valuable is initiative or agency." |
| S4 | 12.06–16.12 | 4.06 s | 0.32 s | "Whenever they hear the words AI, they should think of amplifying intention," |
| S5 | 16.44–17.54 | 1.10 s | 0.40 s | "not artificial intelligence." |
| S6 | 17.94–22.00 | 4.06 s | end card | "Because what it does is it takes your agency, your intention, and it amplifies it." |

**Key takeaway:** Every single sentence finishes completely (mean 3.39 s per thought, 0.30–0.40 s natural breath between sentences). Visuals and B-roll change *inside* a complete thought without ever chopping the voice.

### Timestamped Frame-by-Frame Dissection Table (`Df7j97Hux5C`)
| Time (s) | Frame (30p) | Cut / Transition | Visual / Camera Move | Text Event (Font, Weight, Size %H, Color, Pos, Anim, Mask) | SFX & Music |
|---|---|---|---|---|---|
| 0.00–0.17 | f0–f5 | Cold open hard cut | Female speaker 16:9 medium shot, subtle slow push-in (~1.00→1.03x) | None yet — 0.25 s clean visual breathe before text | Lo-fi beat enters clean (not muffled), ~-14 dB under voice |
| 0.33–1.87 | f10–f56 | Mask wipe / split header | Top white band wipes in behind speaker's head/shoulders (person matte) | **"if"** (condensed high-contrast serif italic, ~5%H, orange `#E8751A`), **"intelligence"** (grotesque sans Bold, ~11%H, orange `#E8751A`, tight tracking -0.03em, masked behind head), **"is automated"** (condensed serif Regular, ~7%H, white `#FFFFFF`, soft shadow, fades/slides up over 6–8 frames / 200–260 ms) | Soft crisp click/whoosh at 0.33 s (-8 dB vs voice peak) synced to header reveal |
| 1.90–4.07 | f57–f122 | Fast B-roll montage (hard cuts on rhythm: 1.90, 2.37, 2.67, 3.03, 3.40 s — 0.37–0.70 s per B-roll shot) | 4 dark-graded urban/office B-roll shots (commuters, dark office, overhead office, B&W blurred crowd), slight 1.04x slow push | Centered editorial captions: **"what is left"** (Inter/Helvetica Medium, ~5.5%H, white `#FFFFFF`, subtle shadow) + **"for humans"** (high-contrast condensed serif, ~10%H, orange `#E8751A`, fade+rise 6 frames) | Subtle low whoosh at 1.90 s cut; B-roll cuts ride the beat cleanly without spamming SFX |
| 4.10–5.17 | f123–f155 | Hard cut to dark macro B-roll (2 shots: 4.10 s bill close-up, 4.77 s counting cash) | Dark moody macro money shots, P50 ~45–60 so centered text pops effortlessly | **"to make"** (serif italic, ~5%H, white) + **"money"** (serif Regular, ~10%H, orange `#E8751A`) + **"with?"** (serif italic, ~5%H, white), centered y=50%, word-synced reveal | Beat continues clean; subtle paper/whoosh texture under transition |
| 5.20–6.80 | f156–f204 | Hard cut to male speaker (A-roll) | Male speaker centered-left in warm studio, subtle orange accent bar masked behind left torso | **HERO MASKED TEXT:** huge **"AI"** (grotesque sans Bold, **~50%H**, pure white `#FFFFFF`, masked cleanly BEHIND speaker's head/shoulder) + vertical small yellow-orange **"is going to"** on right (~3.5%H). Appears in 5–6 frames (ease-out slide/opacity) | Low subtle hit on cut (5.20 s); voice sits crisp and dry at front |
| 6.83–8.53 | f205–f256 | Hard cut to clean white motion slide | Animated AI chip hub + 6 connected nodes popping in radially | Bottom centered **"have intelligence on demand."** (sans Regular ~4.5%H black `#111` + orange serif **"demand."**) | Light tactile UI pops at 7.35 s (~-10 dB under voice) |
| 8.57–10.20 | f257–f306 | Hard cut back to male speaker | Warm studio medium shot, subtle 1.0→1.05x push-in | Right-aligned negative space: **"So one thing that's gonna be more"** (sans Regular ~4.5%H white) + **"valuable"** (condensed serif ~9%H white inside orange `#E8751A` pill highlight box) | Clean cut, no loud SFX |
| 10.23–11.97 | f307–f359 | Hard cut to white editorial slide + horizontal slide transition at 11.40 s | Huge orange condensed serif **"initiative"** (~24%H) with paper collage below → slides left into **"agency"** (~24%H) | Editorial serif (Instrument Serif / Playfair Condensed feel), crisp wipe/slide over 8 frames | Subtle paper/whoosh slide on transition |
| 12.00–12.90 | f360–f387 | Hard cut to speaker + top white band reveal | Speaker framed left-center, top white band drops behind head | **"Whenever they hear the"** (sans Medium ~4.5%H dark `#111` on white band, word-synced) | Clean |
| 12.93–16.43 | f388–f493 | Hard cut to white editorial typographic frame | Huge orange **"AI"** (~36%H) + B&W ear cutout + stacked **"they should think of"** (sans/italic) + **"Amplifying Intention"** (orange condensed serif ~10%H) | Words land on spoken syllable (0–1 frame offset); subtle scale-in (6 frames ease-out) | Rhythmic low beat/percussion accents at 13.10, 14.15, 14.70, 15.15 s |
| 16.47–17.90 | f494–f537 | Hard cut to white minimal frame | **"Not"** (red-orange serif ~11%H) / **"Artificial Intelligence"** (orange serif ~10%H) with animated red strikethrough line | Strikethrough sweeps left-to-right in ~8 frames | Crisp brush/whoosh at 17.20 s |
| 17.93–21.13 | f538–f634 | Hard cut to white graphic (chess king + orange beam) | Centered 3D chess king, left **"it takes your"** (sans ~6%H), right **"agency / your / intention"** (bold sans ~9%H, orange on "intention") | Word-by-word onset sync (0–1 frame) | Low subtle hits at 18.55, 20.40, 21.07 s |
| 21.17–21.97 | f635–f659 | Hard cut back to male speaker (payoff) | Warm studio A-roll, clean negative space on right | **"and it"** (sans ~5%H white) / **"amplifies it."** (condensed serif ~13%H white, soft shadow), positioned right third | Voice lands firmly, beat prepares hard stop |
| 22.00–24.77 | f660–f742 | **Hard cut to pure black end card** | Solid `#000000` black screen (2.77 s hold) | Centered brand logo `shami.mp4` (white/violet accent) fades in at 22.25 s | Beat hard-stops on 22.00 s leaving clean reverb tail |

### Color Grade Measurements (`Df7j97Hux5C` — Before vs After, 0–255)
| Scene | Metric | Before (Raw/Flat) | After (Final Edit) | Delta / Grade Recipe |
|---|---|---|---|---|
| Female A-roll (0.5 s) | Luma P2 / P5 / P50 / P95 | 30 / 43 / 139 / 194 | 23 / 34 / 145 / 255 | Blacks pulled down -7 to -9 pts; midtones lifted +6; clean specular highlights |
| Male A-roll (5.5–9.5 s) | Luma P2 / P5 / P50 / P95 | 48–59 / 80–82 / 138 / 199 | 55–61 / 82–85 / 150–151 / 195–254 | Warm amber midtone push (+12 luma), zero crushed black mud |
| Male A-roll (9.5 s) | Mean RGB / Saturation | `[147, 147, 147]` / sat 0.8 (B&W ref) | `[162.5, 142.1, 129.8]` / sat 54.0 | Warm golden skin (R > G > B cleanly by +20/+12), warm cream highlights `[204, 194, 187]` |

---

## 2. Reference B — `DhFzORZur2h.mp4` (38.04 s, 30 fps)

### Spoken Thought & Breathing Structure (Zero Mid-Thought Cuts)
| Thought | Time (s) | Dur (s) | Breath Gap After | Transcript |
|---|---|---|---|---|
| S1 | 00.00–03.50 | 3.50 s | 0.36 s | "Six months ago, I left Big Pharma to start my own business." |
| S2 | 03.86–08.16 | 4.30 s | 0.14 s | "Now, I work a lot more, earn a lot less, and I absolutely love it." |
| S3 | 08.30–11.74 | 3.44 s | 0.32 s | "Here are seven things that I've learned from being a first-time founder." |
| S4 | 12.06–15.94 | 3.88 s | 0.34 s | "The first one is that you should absolutely just pick one business." |
| S5 | 16.28–22.26 | 5.98 s | 0.30 s | "When I started out, I had several options of things that I was considering for doing my own business." |
| S6 | 22.56–29.52 | 6.96 s | 0.00 s | "There was, on the one side, an agency model, which basically meant me starting a marketing agency" |
| S7 | 29.52–37.88 | 8.36 s | clip end | "and me just selling video slots on the channel to people who wanted to advertise and do marketing via an organic YouTube channel." |

**Key takeaway:** Average uninterrupted spoken thought is **5.20 s** (range 3.44–8.36 s), with 0.14–0.36 s natural breath gaps. Zero sentences are clipped or rushed.

### Timestamped Frame-by-Frame Dissection Table (`DhFzORZur2h`)
| Time (s) | Frame (30p) | Cut / Transition | Visual / Camera Move | Text Event (Font, Weight, Size %H, Color, Pos, Anim, Mask) | SFX & Music |
|---|---|---|---|---|---|
| 0.00–1.07 | f0–f32 | Cold open A-roll | Founder centered 16:9 medium shot, warm studio grade | **HERO MASKED TEXT:** **"SIX"** (left) + **"MONTH"** (bottom, ~22%H, white `#FFFFFF`, geometric sans Bold, tight tracking) + **"AGO"** (right) — cleanly masked BEHIND hands, arms, and torso! Pops in on exact spoken word (4–5 frames ease-out) | Low bass boom on frame 0 (-4 dB vs voice) + subtle whoosh on "AGO" |
| 1.10–2.53 | f33–f76 | Hard cut to 3D orange graphic | 3D corporate building on warm orange dotted background, gentle zoom-in | **"I LEFT / BIG PHARMA"** (geometric sans Bold, ~11%H, white `#FFFFFF`, word-synced fade/scale 5 frames) | Impact hit at 1.65 s (-6 dB vs voice) |
| 2.57–4.27 | f77–f128 | Hard cut back to A-roll | Founder centered, subtle 1.0→1.05x punch-in | Left: **"start / my own"** (~9%H / 4.5%H white sans); Right: **"Business"** (~11%H white sans, clean soft shadow, no harsh outline), placed in negative space beside shoulders | Clean low whoosh at 2.62 s on cut |
| 4.30–7.10 | f129–f213 | Smooth scale-down / frame-in-frame (8–10 frames ease-out) | 16:9 A-roll shrinks into square crop with orange corner handles on white dotted grid, slides left | Right negative space: **"I work a / LOT MORE"** + orange up-arrow; at 6.3 s slides into **"EARN A LOT LESS"** + scrolling huge negative dollar amounts (-`$753`, -`$679`, -`$256`) | Subtle ticks/whooshes synced to frame shrink & dollar scroll |
| 7.13–10.23 | f214–f307 | Smooth scale back to full 16:9 + soft bokeh overlay | Full-frame founder; at 7.5–8.8 s subtle bounding-box around **"I absolutely / Loved it"** (~13%H white sans, clean drop shadow); at 9.0–10.2 s white pill lower-third **"Here are 7 things that I've learned"** + soft colorful bokeh | Crisp word-by-word reveal (0–1 frame onset sync) | Soft whoosh at 7.13 s & 7.88 s |
| 10.27–12.47 | f308–f374 | Smooth shrink to centered square on white grid | Video shrinks to center square, orange staircase chart grows on right | Left: **"being a first-time / FOUNDER"** (sans Regular ~5%H black + Bold ~9%H orange `#E85D22`) | Ticks/pops at 10.55 s & 11.53 s |
| 12.50–16.23 | f375–f487 | Wipe/scale back to full 16:9 | Founder full-frame A-roll, slight punch-in (1.06x) | Lower-third card: orange badge **"1"** + white card **"You should absolutely just pick one business."** (clean sans Regular ~4%H, word-by-word reveal) | Clean UI pop at 13.62 s & 14.97 s |
| 16.27–17.80 | f488–f534 | Same shot (continuous thought) | Founder full-frame | Left: **"when i"** (~7%H white sans); **HERO MASKED TEXT:** **"started"** (~24%H white Bold sans, masked BEHIND head/shoulders!) + **"out"** (~6%H above right) | Clean hit at 17.32 s synced to "started" |
| 17.83–21.10 | f535–f633 | Orange pixel-mosaic wipe (10 frames) to white list slide | Vertical scrolling list (**Digital product / Consulting / Software / SaaS / E-commerce / Agency model / Community**) with orange left bar + right pointer arrow | Clean grotesque sans Medium/Bold ~6%H dark `#222` | Subtle whoosh on mosaic wipe + soft scroll tick at 19.65 s |
| 21.13–22.67 | f634–f680 | Hard cut back to A-roll | Founder full-frame, slight punch-in | **"Doing / my / own / Business"** (white sans ~8–13%H, orange on "own", positioned cleanly around face/chest) | Clean cut |
| 22.70–26.60 | f681–f798 | Hard cut to dark office B-roll (3.90 s hold!) | Wide dark cinematic office B-roll (P50 ~55, cool-neutral grade) | Lower-left: **"the one side an / AGENCY MODEL"** (white sans Regular ~4.5%H + Bold caps ~7%H, soft shadow) | Smooth whoosh at 22.70 s |
| 26.63–30.40 | f799–f912 | Shrink B-roll right onto white grid | Office B-roll framed right with orange corner handles | Left: **"Me starting a / Marketing Agency"** (black sans + orange Bold emphasis) | Subtle transition whoosh at 27.50 s |
| 30.43–33.53 | f913–f1006 | Frame-in-frame A-roll inside YouTube player bar | Centered rounded 16:9 A-roll with subtle red progress bar | Huge thin/light sans framing top/bottom: **"JUST SELLING / VIDEO SLOTS"** → **"ON THE / CHANNEL"** + YouTube mark | Clean beat |
| 33.57–38.04 | f1007–f1140 | Scale back to full 16:9 A-roll | Full-frame founder | Left & right floating clean callout boxes with orange icons (**"people who wanted to advertise"** / **"Do marketing via an organic YouTube channel"**) | Crisp pop at 35.25 s & 35.50 s |

### Color Grade Measurements (`DhFzORZur2h` — Before vs After, 0–255)
| Scene | Metric | Before (Raw Camera) | After (Final Edit) | Delta / Grade Recipe |
|---|---|---|---|---|
| Talking head (0.2–35.0 s, 6-frame avg) | Black level P2 / P5 | 19.3 / 30.0 | **17.8 / 27.8** | Deeper, cleaner blacks (-2 pts), NEVER lifted grey/green mud |
| Talking head | Midtone P50 | 150.5 | **142.2** | Slightly richer, denser midtones (-8 pts) — feels studio-lit, not overexposed |
| Talking head | Highlight P95 | 243.0 (clipped/harsh) | **222.4** | Smooth filmic highlight roll-off (-20 pts) — kills digital harshness |
| Talking head | Saturation (HSV S) | 43.8 | **53.8** | **+23% richer color** without neon oversaturation |
| Talking head | Shadow RGB (`<65`) | `[36.4, 34.6, 37.0]` | `[36.7, 32.8, 35.2]` | Clean neutral-cool shadows (NO green cast! G is lowest) |
| Talking head | Highlight RGB (`>180`) | `[221.6, 219.4, 212.1]` | `[212.0, 209.2, 198.2]` | Warm golden highlights (R > G > B by +14 pts) |
| Talking head | Skin RGB | `[146.5, 117.3, 102.2]` | `[145.6, 115.6, 99.6]` | Natural warm skin (R > G > B cleanly, zero green/magenta tint) |

---

## 3. Concrete Replication Rules (Numeric Spec for Claude)

1. **Complete Thoughts & Breathing (HARD RULE — NO EXCEPTIONS):**
   - **Zero mid-sentence cuts.** Every spoken clip in the EDL must start on a clean breath/phrase onset (≥60 ms pre-pad) and end AFTER the final syllable finishes (≥150–300 ms tail pad, 10–20 ms audio crossfade).
   - Target **3.0–6.5 s per spoken A-roll beat** (matching the references' 3.39 s / 5.20 s averages). Action/workout B-roll inserts may be **0.8–2.0 s** when cutting *over* a continuous spoken thought or music beat, never chopping speech.
   - Leave **0.15–0.35 s of natural breathing room** between major story beats so the edit feels confident and premium, not frantic.
2. **4K 59.94 Studio Color Grade (JUDGED ON REAL 4K FRAMES — NOT 720p PROXIES):**
   - **Car night footage (`0021`):** NEVER use `gain=4.5` or ANY green shadow/midtone push (`gs/gm > 0` turned the car radioactive green-purple!). On the real 4K master (raw P2=3, P50=8, P95=38), use a **clean, restrained moody night lift**: mild denoise (`hqdn3d=2.5:2.0:4.0:3.5`), gentle exposure curve (**effective gain 1.8–2.2 max**, NOT 4.5), keep true night blacks deep (**P2 = 8–14, P5 = 12–20**), target face/midtones natural (**P50 = 35–55**, highlights rolled off cleanly **P95 = 165–205**), **zero green tint** (keep `gs=0, gm=0`, clean neutral-cool night shadows `bs=+0.02`, warm natural skin midtones `rm=+0.03, bm=-0.02`), subtle saturation `1.08–1.12`, subtle vignette `0.22`. It must look like a real 4K cinema camera at night, NOT brightened CCTV!
   - **Parking lot / exterior (`0025`):** Moderate clean contrast, blacks P2=14–18, highlight roll-off P95≤225, warm skin, cool-neutral shadows, saturation ~1.12–1.15.
   - **Gym interior (`0027`, `0028`, `0030`, `0031`):** Match `DhFzORZur2h` After profile — rich studio contrast (blacks P2=14–18, P5=24–30, midtones P50=115–140, soft highlight roll-off P95=215–228), saturation +15–22% (`eq=saturation=1.18–1.22`), warm highlights/skin (R>G>B), clean cool-neutral shadows (G lowest, slight teal/blue in shadows `bs=+0.025, rs=-0.02`), light denoise only (`hqdn3d=1.2:1.2:2.5:2.5`).
   - **Rotation check:** `0025` and `0031` carry a 180° rotation tag — verify every single frame is upright!
3. **Typography & Captions (Locked to Jason's Weed Video + Reference Restraint):**
   - **Small captions (base layer):** Exact `CAPTION-SPEC-weed.md` — Inter Display Medium 56 px at 1080p (scaled by `H/1080`, so 112 px at 4K), pure white `#FFFFFF`, NO outline, soft Gaussian shadow (blur 9 px @ 62% + 2.5 px @ 50%, +2 px down), horizontally centered `x=W/2`, baseline `y=88%H`, 1–3 words per group, **LOWERCASE** except proper names (`K Moolah`, `Kavion`, `RossFit`, `Lord`, `New Year's`) and `I` / `I'm`, **UNCENSORED cuss words** (e.g. `fuck`, `bitch`, `shit`, `damn` — zero asterisks!), no punctuation, word-synced onset (0–1 frame), 7 px ease-out rise over 0.10 s (6 frames at 60 fps). **Captions are ALWAYS silent.**
   - **Peak phrases (max 3–4 moments, ONLY on genuine story peaks):** Instrument Serif Regular setup + Inter Display ExtraBold peak line, placed in clean negative space (or masked behind subject on a wide/clean shot), Title Case as in weed video.
   - **NO extra fluff:** No added headlines, no title strips, no split-screen gimmicks or boxes Jason didn't ask for.
4. **SFX & Music Rules (Real Library ONLY — Zero Cheap AI SFX):**
   - **Music bed:** `SADE` by ffawty feat. Loe Shimmy runs underneath as the emotional spine. Duck smoothly (-14 to -18 dB under voice) when Jason or K Moolah speaks; swell cleanly (+6 to +8 dB) during silent workout B-roll / yell payoffs; let it drop/tail cleanly into the `olaceo` outro.
   - **SFX density (per `video-editing-standard` §7b):** Music-led montage/vlog hybrid = **sparse, earned hits only** (0–2 SFX per 10 s, max ~8–12 total across the whole piece). Every SFX MUST come from the real approved library (`/workspace/social/editing-standard/sfx-library/`, `/workspace/sfx-open-library/`, or `/workspace/claude-edit-learn/UI_Tech_SFX_Pack/`) — **NEVER synthesize or use cheap AI gym-reveal sounds!**
   - **Sync & loudness:** Whoosh peak lands at **0 ms** on the cut frame (start 60–150 ms pre-cut); impacts land at **0 ms**; SFX sit **-12 to -18 dB under voice** (or -6 to -10 dB under music during non-VO workout beats). Never repeat the same `sound_group` back-to-back.
5. **Camera / Motion Polish:**
   - Subtle, motivated punch-ins (**1.00x → 1.05x–1.08x**) on key emotional beats or coaching lines, smooth ease-out, zero jerky zooms.
6. **Mandatory Outro (Hard Rule):**
   - End the edit with the **real `olaceo` outro** from `/workspace/vp5-grateful/work/chunks_v4/outro_4k_x265.mov` (3840x2160, 59.94 fps, 1.85 s / 111 frames, fades in 9 frames, holds, fades out 12 frames; scale cleanly to 1920x1080 for 1080p renders), just like Grateful Yet Striving — hard cut after the final line's breath + music fade/reverb tail.
