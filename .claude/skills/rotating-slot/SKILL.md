---
name: rotating-slot
description: Edit style for the @goldmanadele rotating fifth slot — interview / podcast clips, FinArt build diary, comment-reply videos and FinArt waitlist videos (30–60s, 1080×1920). Use when cutting any of those four formats in HyperFrames. Encodes podcast label captions with serif-italic blur-in emphasis, split-screen B-roll on names, the two-character skit cut for comment replies, and the waitlist CTA. Read docs/style_guide.md for the research behind it.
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
| Watermark | "goldmanadele" in a script or italic serif, 30 px at 60% white, top-right inside the safe area. Always on. |
| Loop | Move the best question to the front (0–1.5 s) and repeat it at the end. |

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

## Format A: Interview / podcast clip

- **Cameras.** Two angles (host MCU, guest MCU), cut on speaker turns and reactions: 18–20 cuts/min, median ~1.9 s.
- **Punch-in.** Add a 108% punch-in on alternate cuts of the same angle.
- **Names on screen.** When a name is spoken, **split** the frame:
  - Speaker in the top half, portrait or artwork in the bottom half.
  - Hard cut on the name's first syllable, held 1–3 s.
  - Use a full-screen portrait for the most important name. B&W portraits are fine.
- **Hook.** The interviewer's question (0–1.5 s) in emphasis style.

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

## Transitions

- Hard cuts only.
- Split screens and full-screen portraits cut on; they never slide.

## Checklist

- [ ] Clean the take first, with the two-pass method in `/art-market-news` ("Clean the take"). Keep the last complete attempt, report the cut list, and build the captions from the second-pass words.
- [ ] The question is first and the question is last, so the clip loops.
- [ ] Every spoken name shows a picture within 0.2 s.
- [ ] There are at most 4 emphasis moments, so each one stays special.
- [ ] The waitlist CTA appears only in Format D, or as a single end line elsewhere.
- [ ] `npx hyperframes lint` and `npx hyperframes check` pass.
- [ ] Logo on the opening beat and the end card; watermark moving corner every 3 scenes.
- [ ] **Frame approval before render.** Send labelled contact sheets (one frame per beat, plus opening and end close-ups) with any facts to flag, then stop. Render only after the person approves.
