---
name: rotating-slot
description: Edit style for the @goldmanadele rotating fifth slot — interview / podcast clips (the "60 seconds with" blueprint: guest hook, title card, host question, answer), FinArt build diary, comment-reply videos and FinArt waitlist videos (30–60s, 1080×1920). Use when cutting any of those four formats in HyperFrames. Encodes podcast label captions with serif-italic blur-in emphasis, split-screen B-roll on names, the two-character skit cut for comment replies, and the waitlist CTA. Read docs/style_guide.md for the research behind it.
metadata:
  internal: true
---

# Rotating slot

This skill covers four formats that share one caption language. The main model is the bigdeal.podcast / everette clip:

- Label captions as the default.
- A **serif-italic blur-in** for emphasis.
- A split screen when a name is spoken.

Comment replies borrow chriskohlernews's one-actor, two-character skit and karaoke highlight. Load `/hyperframes` first. The house tokens are in `docs/style_guide.md` §4.

## Shared spec

| Item | Value |
|---|---|
| Canvas | 1080×1920, 30 fps, 30–60 s |
| Grain | **None** |
| Watermark | The mask icon, per "Brand" below (moves corner every 3 scenes). |
| Loop | Formats B–D: move the best line to the front (0–1.5 s) and repeat it at the end. Format A opens on the guest instead (see its blueprint). |

## Caption system

1. **Default label.**
   - Inter 400, 44 px, ink `#121212`, on a tight **white rectangle** (radius 2 px, padding 6/14 px).
   - 1–3 words, centred at ~50% height.
   - Hard swap every 0.5–1 s.
2. **Emphasis** (used 2–4 times per clip on the money line).
   - Instrument Serif white, 2 lines: a roman line at 92 px over an *italic* line at 100 px, centred at ~45%.
   - Each word enters with **blur 16 px→0 + opacity 0→1 over 0.3 s**, staggered 0.12 s.
   - The label caption hides while emphasis is up.
   - Use the ALL CAPS serif variant for one shouted phrase per clip ("ALL THAT STUFF").
3. **Karaoke** (comment replies only).
   - Inter 800, 60 px, white.
   - The active word sits on a `#2F6BFF` rounded highlight that hops word to word.

## Format A: Interview / podcast clip ("60 seconds with")

This is the blueprint for every interview clip. The pilot was "60 seconds with Ibrahim Mahama" (2026-12-11, approved by the person). `interview/cut.py` and `interview/build.py` are its working scripts: copy them into the new project and change the source paths, the cut list and the names.

### Running order

| Beat | Time | What |
|---|---|---|
| 1. Guest hook | 0 – ~4.5 s | The guest's single most surprising sentence, lifted from later in the answer. Shown as emphasis lines (one pair per clause, 2 pairs at most). No logo, no label captions. |
| 2. Title card | 2.0 s | Over the guest's footage at half speed, muted, under a 62% ink dim. Full logo (~230 px) centred at y 400, "60 SECONDS WITH" (Inter 700 30 px, 0.24em, gold-bright), the guest's name (Instrument Serif 128 px, white), their Instagram handle on a gold-bright tag (Inter 600 34 px, ink). Items rise in with blur 12→0, staggered 0.12 s. No location unless the person asks for one. |
| 3. Host question | ~4–6 s | The host's question, trimmed to one or two sentences. Its sound starts 0.8 s before the card ends (J-cut); its picture starts on the card's end. Label captions start after the card. |
| 4. Answer | the rest | The guest's answer in source order, jump-cut at every pause over 0.4 s. It may replay the hook sentence in context. End on the line that gives the story its meaning. |
| 5. End card | 1.5 s | Full logo only, centred (~300 px tall) on ink. **No "NOT FINANCIAL ADVICE" on interviews.** |

Aim for 45–58 s, so "60 seconds with" stays true.

### Picture

- **Source.** Work from the original call recording, not a screen-share or an earlier export, so no Zoom/Teams name tag shows. A host question re-recorded later (on a phone) is fine. Bring its loudness near the call's (`loudnorm I=-16` on that piece) before the master pass at -14 LUFS.
- **Vertical crop.** Find the face every 0.2 s (OpenCV Haar, `opencv-python-headless<5`; drop false hits, such as window frames, by position). Then crop 9:16 per piece around the median face centre, with the face centre at ~36% of the crop height.
- **Punch-in.** 100% and 108% alternate piece by piece, which hides the jump cuts. Shoot for ~17–20 cuts/min.
- **Host shots.** Crop the host's phone pickup tighter (115%), so the face sits above the label row.
- **Sharpen.** A webcam enlarged ~1.8× is soft: add `unsharp=5:5:0.5` after scaling.
- **Cut on silence, never on transcript times.** Whisper word times run up to ~0.25 s off, which clips sentence ends ("…whatever", "…example", "…by myself" in the pilot's first render). Read a 10 ms RMS envelope of the source. Move each out-point forward to the first 120 ms below -40 dB, plus 0.05 s. Move each in-point back to the last 60 ms gap below -38 dB, but never into the previous word. When a speaker has a constant noise bed (a phone pickup near a window), there is no such gap: end before the next word's start and fade in over 0.08 s.
- **Complete sentences.** Every piece starts at a sentence or clause start ("So I even almost…", not "even almost…") and ends on the sentence's last word. Jump cuts inside a sentence are only for pauses.
- **Verify by ear-proxy.** After rendering, transcribe the finished file and read it top to bottom. Every sentence must read complete, and every cut's 60 ms before the cut must be under about -35 dB. Re-run Whisper with a prompt holding the expected words before calling a word clipped (it heard "a present" for "percentage" without context).
- **Noisy pickups.** Run `afftdn=nr=14:nf=-32` on a re-recorded question with background hiss before its loudness pass.
- **Sync.** Snap every piece to whole output frames (30 fps) and build picture and sound as two concat chains of equal length. Otherwise sound drifts ~0.5 s over 14 cuts.

### Text on screen

- **Label captions.**
  - Group the words, never across a sentence end.
  - Break at a comma when the group spans ≥ 0.5 s, at 3 words when it spans ≥ 0.75 s, and always at 4 words or a pause over 0.3 s.
  - Hold each group 0.35 s into the pause.
  - Labels sit at y 1120. Give the labels host `data-track-kind="captions"`.
- **Emphasis.**
  - Besides the hook: 3 moments on the answer's money lines (for the pilot: "I bought back / my own work", "starting to build / Red Clay", "building in Ghana / for future generations").
  - Put a dark gradient scrim behind them from y 700 to the bottom, so the edge never shows.
  - Words that the speaker reaches during an emphasis hold get their label right after it, never dropped.
- **Exact words.** Captions follow the speaker's words. Correct proper names (Whisper hears "Sachi" for Saatchi). Where the two transcription passes disagree, keep the one that matches the audio.
- **Names: split-screen B-roll.**
  - **When.** Cut on a spoken name only with images the person supplied or openly licensed ones. Without them, skip the split rather than invent one.
  - **Layout.** Speaker on top, media in the bottom half (y 960–1920), a 3 px gold edge on the seam, hard cuts in and out.
  - **Length.** Hold each shot 1.1–1.8 s; two shots can chain on one phrase ("Red Clay… and all these other projects").
  - **Keep the face in frame.** While a split is up, lift the a-roll `y: -240` on the main timeline so the whole face sits in the top half.
  - **Stills.** Push 1.00→1.06.
  - **Video.** Pre-trim and crop each clip with ffmpeg (1080×960 for a split, 1080×1920 full-screen, 30 fps, muted). Place it as a timed `<video class="clip" muted>` on the main timeline, not inside a sub-composition.
  - **Credit tag.** Inter 500, 20 px, on a 70% ink tag at the top-left of the media (y 976). Use "Place · Photo: Creator, licence, via Wikimedia Commons" or "Place · Footage: @handle". Keep the credit layer above the emphasis scrim.
  - **Ending.** Footage that shows the closing line's meaning (the pilot: schoolchildren on the Red Clay train under "for future generations") can run full-screen behind the last emphasis.
  - **Sourcing.** Ask Perplexity for a moment-by-moment table of direct file links, creators and licences, and ask the guest's studio for real footage. Download Wikimedia files through `upload.wikimedia.org/wikipedia/commons/thumb/<a>/<ab>/<File>/1280px-<File>` (falling back to 960px). Full-size files return 429 to automated clients. Don't use generic look-alikes (sack piles) where viewers would read them as the actual work.
  - **Caption credits.** List every credit in the post caption too. Note that credit is not permission for footage copied from someone else's video.

### Before publishing

Remind the person to send the clip to the guest first if they promised to in the interview.

## Format B: FinArt build diary

- Screen recordings and the desk at work: 1.5–3 s shots, with a punch-in on the UI detail being discussed (115–130%, 0.4 s `power2.inOut`).
- A "Day X of building FinArt" badge (the gold hairline box from `/art-market-news`).
- One metric per episode as a number stack (waitlist count, users, $ volume), counting up over 1.2 s.

## Format C: Comment reply

- **Opening card (0–2 s).**
  - An IG-style comment card: white, 24 px radius, avatar, handle in Inter 600 28 px, comment in Inter 500 36 px.
  - Pinned top-left, with a 2° tilt.
  - It enters with a 0.25 s scale 0.9→1 `back.out(2)` and stays for ~3 s.
  - Then it shrinks to a 40% corner thumbnail and stays.
- **The skit (optional, the chriskohlernews model).**
  - One actor plays the commenter (casual, lying down, cool light, wide low angle) and you (selfie, warm light).
  - Cut shot / reverse-shot every line, at 24–28 cuts/min.
  - Include 0.5 s reaction cuts.
  - Karaoke captions only, no other graphics.

## Format D: Waitlist video

- **Structure.**
  - Problem (0–5 s): an emphasis caption.
  - What FinArt does (5–20 s): 3 benefit lines, stacked one per beat.
  - Proof (20–30 s): a waitlist number counting up.
  - CTA (last 5 s).
- **CTA card.**
  - Paper `#F4EFE6` card, centred at 40%.
  - "Join the FinArt waitlist" in Cormorant 600, 84 px, ink.
  - "Comment FINART for the link" in Inter 700, 40 px, `#2F6BFF`.
  - A 2 px gold rule between the two lines draws in 0.4 s.
  - Hold the card ≥3 s.

## Brand: logo and watermark (every episode)

Use the same files and rules as `/art-market-news` (section "Brand"). The files are `.claude/skills/art-market-news/brand/logo.png` (the mask with the signature) and `brand/icon.png` (the mask alone). Copy both into the project's `assets/brand/`.

- **Opening:** the full logo, top-left at x 120, y 300, about 200–230 px tall. It shows over the first beat (the first 2–5 s), entering at 0.1 s with opacity 0→1 and y 8→0. It fades out over 0.2 s at the cut. Start the opening text at y ≥ 560, or below the series badge if there is one.
- **Watermark:** from the second beat until the end card. Use `icon.png` at 70 px tall and 40% opacity. It moves corner every 3 scenes: top-right (x 833, y 300) → bottom-right (x 833, y 1100) → top-left (x 120, y 300). Each move is a 0.15 s fade out, a set on the cut, then a 0.25 s fade in. Never place it bottom-left (labels and credits) or over a face or a caption.
- **End card:** the full logo centred (about 260 px tall) above "NOT FINANCIAL ADVICE" (Inter 700 30 px, 80% white). Hold it ≥ 1.4 s past the last word. No watermark on the opening beat or the end card.
- **Format A differs:** the title card carries the opening logo (the hook stays clean), the watermark starts on the host question, its corners run top-right (833, 300) → top-left (120, 300) → bottom-right (833, 1178) so it clears the labels, and the end card is the logo alone.

## Transitions

- Hard cuts only.
- Split screens and full-screen portraits cut on; they never slide.

## Checklist

- [ ] Clean the take first, with the two-pass method in `/art-market-news` ("Clean the take"). Keep the last complete attempt, report the cut list, and build the captions from the second-pass words.
- [ ] Format A follows the blueprint order: guest hook → title card (name + handle) → host question → answer → logo end card. Formats B–D: the best line is first and last, so the clip loops.
- [ ] A spoken name shows a picture within 0.2 s when the person has supplied licensed images.
- [ ] There are at most 4 emphasis moments besides a Format A hook, so each one stays special.
- [ ] The waitlist CTA appears only in Format D, or as a single end line elsewhere.
- [ ] No clipped words: cuts snapped to silence, and the render's own transcript reads as complete sentences.
- [ ] `npx hyperframes lint` and `npx hyperframes check` pass.
- [ ] Logo on the opening beat (Format A: the title card) and the end card; watermark moving corner every 3 scenes; no "NOT FINANCIAL ADVICE" on interviews.
- [ ] **Frame approval before render.** Send labelled contact sheets (one frame per beat, plus opening and end close-ups) with any facts to flag, then stop. Render only after the person approves.
