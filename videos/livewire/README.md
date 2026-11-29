# LiveWire

*Harley’s Electric Motorcycle Bet: 53,000 Projected, 653 Sold*

| Production item | Status |
|---|---|
| Script | Owner-locked English script with 68 narration lines and 22 dramatized dialogue lines |
| Artwork | 33 locked painted assets, their source masters and a SHA-256 manifest |
| Animation | 150 story shots and an eight-second Case File end screen |
| Cloud review | 7:04 full-motion cut with temporary voices, captions, music and sound effects |

## Review files

- [480p motion review](review/LiveWire-review-480p.mp4)
- [Visual QA contact sheets](review/visual-qa.pdf)
- [Painted asset lock sheet](review/painted-asset-lock-sheet.pdf)
- [End screen](review/end-screen.jpg)
- [Preview captions](captions.srt)

## Production sources

The [locked script](script.locked.json), [recording script](voice_script.md), [source notes](sources.md), [shot plan](shot_plan.md) and [shot specifications](shot_specs.json) are in this folder. `shots.py` runs on the shared Dirty Dollar animator. The [asset manifest](assets/asset-manifest.json) tracks every approved PNG. The original generated sheets used for the approved layers are in [assets/source](assets/source/). The painted Analyst, Clerk, Evidence Desk, Framed Graphics Stage and Case File reuse the Part 3 artwork already in the repository.

Cloud visual QA covered 453 start, middle and end frames across all 151 shots. Corrections grounded showroom props, cleared the filing and chart labels, and improved the test-ride pose. The corrected cut passed full media decoding and audio timing checks against all 90 temporary clips. The end screen features *The Nvidia Files, Part 3* and Dirty Dollar Subscribe. The repository carries the smaller playback copy. The 720p cloud review exceeds GitHub’s per-file limit.

## Resume production

Record the Narrator section of [voice_script.md](voice_script.md) as one `narration.wav` or `narration.mp3` in this folder. The 90 review clips and their relative-path timing index are in `voices/`. The runner replaces the narrator clips when it finds the new recording.

From this folder, run the shared `make_video.py` pipeline in order with `voices`, `qa`, `render`, `audio`, `final`, and `check`. Recheck shot and caption timing against the recording and confirm the cut is at most 8:00 with the eight-second end screen. The [YouTube package](youtube.md) is a draft and its chapter timings need to match the final export.
