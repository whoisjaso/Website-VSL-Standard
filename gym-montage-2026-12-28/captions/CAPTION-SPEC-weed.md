# Caption spec: the weed video ("1 - Weed And Your I Am"), for the gym montage caption rebuild

Written Dec 29, 2026, about 9:10 PM CT, by Video Psychology. Nothing here is invented. Every value comes from the rendered weed video frames and/or the code that drew them.

## Where the style came from

- **Rendered reference (latest long-form cut):** `/workspace/weed-youtube/fixed/1-weed-and-your-i-am-v6.mp4` (1920x1080, 60 fps, 181.4 s, file dated Dec 23, 2026 12:18 PM CT). v5 is pixel-identical to v6 at the caption checked (20.45 s). v1, newer, v3 and v4 use the same caption look; only timing differs.
- **Code that drew it:** the Olaceo cinema engine in `whoisjaso/video-editing-standard`, `cinema/engine.py`, with the exact values written in `references/cinema-doctrine.md` ("Small captions", "Peak phrases"). Copies are at `/var/tmp/gym-edit/weedref/engine/engine.py` and `/var/tmp/gym-edit/weedref/engine/cinema-doctrine.md` (main @ 31104bf, Dec 27).
- **Which chat:** those cinema commits carry the Claude session trailer `https://claude.ai/code/session_01SHZmJwdqbUV9BcxFEWiJq1`. The "Video editing and sales messaging" chat is `session_01SHZmJyPo3tUAMTqEgvDNUR`, and its last commit in these repos is Dec 8, 2026. So the weed video's caption code was committed by a different Claude chat. The rendered look is still the one Jason pointed to.
- **Fonts on this box:** `/var/tmp/gym-edit/weedref/fonts/InterDisplay-Medium.otf`, `InterDisplay-ExtraBold.otf`, `InstrumentSerif-Regular.ttf` (originals in `/workspace/fonts/Inter/extras/otf/` and `/usr/share/fonts/truetype/sand-box/google/Instrument Serif/`).

## Reference frames (look at these)

- `/var/tmp/gym-edit/weedref/ref-cap-20.45s.jpg`: small caption "you a bitch", all three words fully in.
- `/var/tmp/gym-edit/weedref/ref-cap-19.85s.jpg`: small caption "you" (first word of a group).
- `/var/tmp/gym-edit/weedref/seq-sheet.png`: 19.70 to 20.80 s, showing the word-by-word rise-in ("you" then "you a" with "bitch" mid-rise and dimmer, then all three).
- `/var/tmp/gym-edit/weedref/ref-peak-31s.jpg`: peak phrase, "the Bible says" / "I Am that I Am." / "(Exodus 3:14)", left side.
- `/var/tmp/gym-edit/weedref/ref-peak-65s.jpg`: peak phrase, "it determines" / "the way you act.", left side.
- `/var/tmp/gym-edit/weedref/glyph-compare.png`: weed caption vs Inter Display Medium 56 px render. The letterforms match (y tail, double-story a, b, t).
- `/var/tmp/gym-edit/weedref/refs.jpg`: contact of the frames above.

## Small captions (the base layer, runs the whole video)

| Item | Value (1920x1080) |
|---|---|
| Font | Inter Display Medium, 56 px. Measured fit against the v6 frame at 20.45 s: best match size 56, baseline 948, center x 960 |
| Color | White (255,255,255) |
| Outline | None. No black stroke |
| Shadow | Soft shadow only: `shadowed()` in engine.py, Gaussian blur 9 px at 62% opacity plus a tighter 2.5 px blur at 50%, shifted 2 px down. Reads as shade, never an edge |
| Position | Horizontally centered (x 960). Baseline y 948 (about 88% of frame height). One fixed position |
| Lines | One line, one size |
| Words per group | One to three words, at most about 21 characters. Grouped by sense |
| Casing | **Lower case**, except names and "I". "I Am" is written with a capital A. No punctuation |
| Animation | Each word appears on its own spoken onset (starts 1 frame early at most). It rises 7 px into place over 0.10 s with ease-out cubic, alpha rising with the same curve. Words already shown stay put; the group is laid out at its final centered position, so earlier words do not shift when a new word arrives. No pop, no bounce, no scale, no karaoke color |
| Hold | A group stays until the next group starts, or up to 0.45 s after its last word ends |
| Sound | Captions are silent |

Engine reference: `cf=F("Medium",56)`, `CAPY=858`, baseline = CAPY + 90 = 948, `cap_art()`, and the caption loop in `over()` (`put(..., CAPY-(CP-40)+7*(1-e), a=e)`).

## Peak phrases (occasional emphasis layer)

| Item | Value |
|---|---|
| How many | Three to five in a 90 to 180 s video |
| Setup line | Instrument Serif Regular 84 px, lower case, two to five of the words said just before |
| Big phrase | Inter Display ExtraBold, up to 300 px, one or two lines, lower case except names and "I Am", ends with a full stop |
| Place | The empty side, 150 px from the edge, never over the face or hands. Setup and big phrase share one edge |
| Entrance | Big phrase scales 1.07 to 1.00 in 0.17 s, on the spoken word. Setup rises 10 px and fades in |
| Backing | Soft dark patch, 62%, behind the text only |
| Exit | 0.55 s after the last word, or when the next word starts; fades in 0.2 s |
| Rule | Small captions and a peak phrase are never on screen together |

## What the rejected gym draft did (draft-1080p.mp4)

`/var/tmp/gym-edit/work/render.py`: stacked lines mixing `light` (Inter Tight 600, 66 px, black stroke 5), `hero` (Barlow Condensed ExtraBold, 116 px, black stroke 7) and `accent` (Pinyon Script cursive, 150 px, black stroke 4), Title Case, spring pop. Examples: "What It Takes" over cursive "Successful", "Learned A Lot / About Myself". None of that is in the weed video.

## Flags for Jason (do not decide these)

1. **Casing.** The weed video's captions are lower case (except names, "I", and "I Am"). Jason's standing rule from Dec 28 is Title Case for all on-screen text. These conflict. draft2 keeps Title Case until Jason says otherwise.
2. **Profanity.** The weed video shows profanity uncensored ("you a bitch", "fucking know"). The gym draft stars it ("F*ck", "B*tch"). Left as in draft1 until Jason says otherwise.
3. **Vertical weed shorts.** `/home/box/Downloads/weed-1-relatable.mp4`, `weed-2-mystery.mp4`, `weed-3-challenge.mp4` (9:16, Dec 24) use **Instrument Serif** for their small captions, lower case, soft shadow (see `rel-crop.png`, `font-compare.png`). The 16:9 long-form uses Inter Display Medium. The gym montage is 16:9, so this spec uses the 16:9 long-form look. On Dec 25 the standard recorded that Jason chose "the clean 16:9 captions" for shorts too.
