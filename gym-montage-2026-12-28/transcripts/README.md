# Transcripts & Chunk Time Mapping

This folder contains the full word-level transcripts (`.json` with per-word timestamps + human-readable `.txt`) for all six DJI 4K source recordings from December 28, 2026:
- `DJI_20261228190511_0021_D` — Car drive (night interior, Jason talking to camera)
- `DJI_20261228192942_0025_D` — Arrival at parking lot & walking into K Moolah's gym (RossFit) *(carries 180° rotation metadata)*
- `DJI_20261228193624_0027_D` — Gym setup
- `DJI_20261228193807_0028_D` — Hang cleans & K Moolah coaching
- `DJI_20261228194847_0030_D` — Workout sets, Jason's yells, K Moolah motivation, "New Year's Revolution" thesis
- `DJI_20261228200154_0031_D` — Footwork & quickness coaching, lunges, peak yell, "yo break is my turn" partner ethos *(carries 180° rotation metadata)*

## v5
For v5, use ../TIMELINE-v5.json and the aligned offsets in ../footage-4k/manifest.json (aligned_source_start_sec). chunk time = source time - aligned_source_start_sec. The notes below describe the earlier approximate mapping.

## How `footage-4k/*.mp4` Chunk Times Map to Source Times

Each chunk in `footage-4k/` was stream-copied (`-c copy`) from the full 4K 59.94 fps master using:
```bash
ffmpeg -ss <requested_start_sec> -i <master.MP4> -t <dur> -c copy <chunk.mp4>
```

Because `-c copy` snaps to the nearest preceding keyframe (typically 0.0–0.8 s before `requested_start_sec`):
1. **Approximate mapping:** `chunk_time ≈ source_time - requested_start_sec` (values in `footage-4k/manifest.json`).
2. **Exact 0-frame A/V mapping:** Before cutting or placing word-synced captions, inspect the chunk's actual audio (or run `whisper` / envelope onset detection directly on the extracted chunk WAV, or check `ffprobe -show_entries stream=start_time`). Because each chunk has its own embedded 48 kHz audio stream copied verbatim from the 4K master, running word-level alignment directly on the chunk's audio (or matching the first spoken phrase against the source transcript) guarantees **exact 0-frame sync** for both cuts and captions!
3. **Overlap:** Consecutive chunks from the same take overlap by ~0.5–1.0 s (e.g., `0021_c04` ends at 77.23 s and `0021_c05` starts at 76.64 s) so you can seamlessly cut or join longer continuous thoughts without losing any frames.
