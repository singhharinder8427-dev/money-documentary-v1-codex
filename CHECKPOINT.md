# Checkpoint • 29 Nov 2026

## Active project · LiveWire (29 Nov 2026)

- **Working title.** Harley’s Electric Motorcycle Bet: 53,000 Projected, 653 Sold.
- **Locked production files.** The 90-line English script, the painted asset library with 33 approved assets, and the 151-shot build are saved in [videos/livewire](videos/livewire/).
- **Cloud review complete.** The full-motion review runs 7:04 using temporary voices, with captions, music, sound effects and an eight-second Case File end screen. It features *The Nvidia Files, Part 3* and Dirty Dollar Subscribe. [Motion review](videos/livewire/review/LiveWire-review-480p.mp4) · [Visual QA](videos/livewire/review/visual-qa.pdf)
- **Resume with narration.** Record the 68 Narrator lines from the [voice script](videos/livewire/voice_script.md), align the clips, rerun QA and export the final cut within eight minutes. Use the [production handoff](videos/livewire/README.md).

## Latest owner decision · Painted asset workflow (28 Nov 2026)

- **Style and workflow approved.** Use the owner's future reference images for the subject and the painted **SAME DAY** artwork for the finish. The [Part 3 experiment](experiments/part3-painted-style/review.html) illustrates the approved treatment across characters, backgrounds, and props.
- **Reuse first.** Check existing painted art, confirm consent and call count for any fresh image generation, then save the new art as reusable background or transparent layers for code-based staging and animation. The full workflow is in `CLAUDE.md` §3e and `BRAND.md`.

## The Nvidia Files, Part 3 closeout

- **Production complete and uploaded.** The owner confirmed that Part 3 is live.
- Working repo is `singhharinder8427-dev/money-documentary-v1-codex` on `main`. The original `money-documentary-v1` is a read-only reference.
- The approved cut ran **7:21.23** at **1920×1080, 30 fps**, with 159 shots. The **Case File** end screen starts at **7:13.23** and holds for exactly **8 seconds**. It shows Part 2 on the left and the Dirty Dollar logo on the right.
- The Windows render is ready at `videos/nvidia-files-part3/out/final.mp4` (1.40 GB). Full video and audio decoding passed, and the end screen matched all 240 frames. Whisper matched 96.6% of the script. The isolated “Kress” line at 1:14 still needs a listening check.
- Part 3 files are under `videos/nvidia-files-part3/`. The checkout includes the script, shot plan, ending artwork, 71 Kokoro voice clips and their measured cues, plus the verified `captions.srt`.
- **Publishing package.** [youtube.md](videos/nvidia-files-part3/youtube.md) contains the recommended title, three alternatives, description, verified chapter times, tags, upload settings, and the approved **LEARN** pinned comment.
- **The painted thumbnail style is approved and locked.** The owner favored the original **SAME DAY** image with Jensen gripping the chair and requested a seated crown variant. Both are in the [SAME DAY comparison](videos/nvidia-files-part3/thumbnails/painted/same-day-comparison.jpg). The four painted options, upload JPEGs, PNG masters, and exact generation prompts are saved in `videos/nvidia-files-part3/thumbnails/painted/`.
- Use the painted set for future thumbnails per `BRAND.md` and the `thumbnail-prompt` skill.
- The 1.5 GB cloud master is in `videos/nvidia-files-part3/out/final.mp4` on the cloud workspace. GitHub’s standard file cap keeps the rendered master out of the checkout.
- The owner gave five production notes for future videos after watching Part 3. Apply the standing rules in `CLAUDE.md` §4a and `QA_CHECKLIST.md`, with the feedback recorded in `.claude/skills/documentary-animator/FIXES.md` (Round 4).

### Rebuild the upload MP4 on Windows if needed

Open PowerShell in your existing `money-documentary-v1-codex` checkout. Use the project’s installed Python packages, fonts and FFmpeg. The bundled voice clips already contain the narration and dialogue used in the cloud cut.

```powershell
git pull --ff-only origin main
```

```powershell
Set-Location .\videos\nvidia-files-part3
```

```powershell
python ..\..\.claude\skills\documentary-animator\make_video.py render
```

```powershell
python ..\..\.claude\skills\documentary-animator\make_video.py audio
```

```powershell
python ..\..\.claude\skills\documentary-animator\make_video.py final
```

The resulting upload file is `out/final.mp4`. In YouTube Studio, add the Part 2 video and the subscribe element over the final 8 seconds to make the end screen clickable.

## 0. Part 2 handoff (24 Nov 2026)
- **The Nvidia Files - Part 2** ("Who Warned Trump About Nvidia's CEO?", 6:10) is **DONE and LIVE on YouTube** (category
  Education). Rendered on the owner's PC; the owner made the thumbnail. Details: `videos/nvidia-files-part2/CHECKPOINT.md`.
- All Part 1 + Part 2 assets are LOCKED in `ASSET_LIBRARY.md`.
- **New standing rule (CLAUDE.md step 2):** every next video is about what people are actively SEARCHING for - show the search
  evidence before picking the topic and title.
- **Next video:** start with CLAUDE.md step 2 (search-demand idea, script / length / PC-or-cloud questions). Also apply
  `research/APPLY_NEXT_VIDEO.md` (competitor-style research).
- PC note: the Parakeet speech-to-text model is not in `D:\models`, so `make_video.py check` fails on the PC (download it or check in the cloud).

## 1. Where we were (22 Nov 2026)
- **"The Nvidia Files - Part 1"** ("How Nvidia's CEO Ended Up at Dinner With a Suspected Spy", ~10 min, cloud render,
  no end screen, "subscribe for Part 2" card) - **the owner declared Part 1 done (22 Nov 2026).**
  - Script: `videos/nvidia-files-part1/script.json` (copy in `videos/nvidia-files-part1-draft/`). Shots: `videos/nvidia-files-part1/shots.py` (~173).
  - The last preview render (v2) was made BEFORE the final fixes (quieter sounds, "United States", the new real-colour sets). If the
    owner wants a final file with everything: ask first (cloud or PC), then delete `videos/nvidia-files-part1-draft/voices/` and
    `out/shot_*.mp4`, and run `make_video.py voices -> qa (QA_CHECKLIST.md) -> render -> audio -> final`.
  - ElevenLabs narration (if the owner sends it): `videos/nvidia-files-part1-draft/narration.mp3`, narrator only - character
    dialogue stays Kokoro. The text he records from: `videos/nvidia-files-part1/narrator_clean.txt`.
  - Still open for Part 1: thumbnails (ask for reference thumbnails -> 3 prompts with the `thumbnail-prompt` skill); check the
    unconfirmed facts in `videos/nvidia-files-part1/sources.md`.
- **Next video:** Part 2 (or a new story) - start with CLAUDE.md step 2 (script / length / PC-or-cloud questions).

## 2. Code-drawn real-colour night reference (locked 22 Nov 2026) - CLAUDE.md 3d
1. Draw the real place / office / street / company building / prop scene in **flat 2D with its REAL colours**, matching the real
   one (reference photos give layout + colours; draw fresh in code, never paste or trace a photo). Code goes in
   `engine/sets_src/real_places.py` as `draw_<name>(c)` + `<name>_night()` (light pools, lamp glows, logo colours to keep, which
   colours are light sources).
2. `looks.real_night` puts our brand on it: navy night sky with dots + stars, unlit parts on our 4 navies with a hint of real
   colour, light only from real sources, halftone dots in shadows, gold lamp heads, exact logo colours, **dark-navy dotted
   vignette from the BOTTOM edge only**, paper grain.
3. Register in `engine/sets.py` with `real=` + `night=` (+ `real_fg=` for tables in front of actors), preview with a character
   in front, owner approves, add to `ASSET_LIBRARY.md`, ask "save now or later?".
- Sets already in this look: `night/nvidia_hq`, `night/sg_street`, `night/megaspeed`, `night/diner93`, `night/restaurant`,
  `night/datacenter`, `night/nvidia_office`, `night/newsroom`, `night/desk_clean`. The old navy versions (`ng_scenes.py`) were deleted.
- The Ponzi-era night-print sets (`night/office`, `night/street`...) still work and stay LOCKED.
- Reference stills: `branding/real_night_look_step1_flat.png` (step 1) and `branding/real_night_look_nvidia_hq.png` (step 2,
  made with the earlier round vignette - the locked vignette is bottom-only).

## 3. Everything learned in this project (also FIXES.md 27-38, QA_CHECKLIST.md, CLAUDE.md)
- **QA every time** with `make_video.py qa` + `QA_CHECKLIST.md`, before a render and on the finished video. The owner checks every
  small detail: picture matches the line, props held / grounded, faces match the emotion, every movement has a sound, stamps gold,
  no text overflow, no repeated backdrops, the camera never crops a graphic, speech-to-text on every voice clip.
- **Sound levels:** ring, pops, chapter boom and card typing all stay soft under the voice.
- **Voices:** write "United States", not "U.S."; delete `voices/` after any script change; espeak-ng must be installed (Kokoro
  drops words without it).
- **Props** are built in `engine/props.py` and listed in the library; never drawn ad hoc inside a shot.
- **Real companies:** brand colours + a rough 2D logo drawn fresh (Nvidia green eye `#76B900`).
- **Synopsis hook** before chapter 1 (like Ponzi) builds suspense - keep doing it.
- **Use library modules** (maps, flags, calendars...) where the story fits, never many at once.
- **Owner workflow:** collect the full feedback list before changing anything; PowerShell commands one per block; never save or
  render without the owner's OK.

## 3b. Research to apply to the NEXT video (23 Nov 2026)
Read `research/APPLY_NEXT_VIDEO.md` (owner's competitor-style research, files in `research/competitor-style/`). Not applied to Nvidia Files Part 2. Nothing built, nothing rendered.

## 4. On the owner's PC
```
cd D:\money-documentary-v1-codex
git pull
claude
```
First message to Claude Code: "Read CHECKPOINT.md and continue."
