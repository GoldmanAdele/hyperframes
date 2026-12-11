---
name: untold-economics-african-art
description: Edit style for the @goldmanadele "The Untold Economics of African Art" series — documentary voiceover reels on African artists, markets, collectors and institutions (60–90s, 1080×1920). Use when building one of these episodes in HyperFrames. Encodes full-bleed artwork backgrounds with slow pushes, a huge artist-name title hook, word-by-word captions, stacked institution lists and an optional keyed presenter bust. Read docs/style_guide.md for the research behind it.
metadata:
  internal: true
---

# The Untold Economics of African Art

This series lets the work fill the frame and the economics ride on top. It is modelled on theartmarketguy's Amoako Boafo reel: full-bleed paintings, a huge name title, word-by-word captions, stacked lists, and a keyed presenter bust when you appear. It keeps **artandfortunes' restraint**: gold numbers, no clutter. Load `/hyperframes` first. The house tokens are in `docs/style_guide.md` §4.

## Spec

| Item | Value |
|---|---|
| Canvas | 1080×1920, 30 fps, 60–90 s |
| Cut rate | 12–17 cuts/min, median ~3.3 s. Each background holds 3–6 s, which is longer than the talking-head series: the art has to breathe. |
| Grade | Keep the paintings **saturated and true**. Never tint the artwork. **No grain**. |

## Structure

| Beat | Time | What happens |
|---|---|---|
| **0 · Name hook** | 0–3 s | A photo of the artist, or the signature painting, full-bleed with a 30% bottom gradient. The **name title** sits over it, Montserrat ExtraBold, 2 lines (first / last), 170–200 px, white. It is on screen from frame 1. |
| **1 · The number** | 3–10 s | The headline economics, e.g. "$50 → $3.4M in 6 years". Cormorant 600 gold, centred at 35%. |
| **2 · The story** | 10–60 s | Origin, the market, the institutions, the speculation risk. Full-bleed works and process B-roll. |
| **3 · Institutions list** | inside 2 | Stacked white ExtraBold "Guggenheim / Hirshhorn / Tate", one line per beat. |
| **4 · What it means** | 60–80 s | Yellow outlined caps list, "DEPTH / PROVENANCE / REAL WEIGHT". |
| **5 · CTA / loop** | last 3 s | A comment keyword CTA ("comment ARTIST for the full data"), or the loop question. |

## Backgrounds and camera

- **Artworks** are full-bleed, `object-fit: cover`. Every one moves:
  - A push-in of 6–8% over its hold, or
  - A slow pan of 80–160 px along the painting's main direction.
  - Use `none` (linear) easing so nothing settles before the cut.
- Frame the **face or focal point** in the top 55%, away from captions.
- **Process B-roll** (hands, brushwork, studio, macro texture of the paint) 1.5–3 s each, presenter-free.
- **Gallery walkthroughs** use smooth forward-moving footage only (gimbal-like). Never handheld shake.

## Presenter (optional)

- A green-screen or AI-matted **cut-out bust with no box**, about 45% of the frame wide, anchored at the bottom edge (bottom 30–35% of the frame).
- Shift it **left, right or centre per shot** so the painting's focal point stays clear.
- The bust cuts with the background; it never slides.

## Type and captions

- **Name title.**
  - Montserrat 800, white, leading 0.9.
  - Enters by word (first name, then last name 0.25 s later) with scale 1.08→1.0 and opacity 0→1 over 0.2 s.
  - Exits by hard cut.
- **Captions** (theartmarketguy).
  - Montserrat 700, 58 px, white, shadow `0 3px 10px rgba(0,0,0,.6)`.
  - Centred at **48% height**, 2–5 words.
  - Built **word by word**, typewriter style: each word cuts on at its timestamp with no tween.
  - Lines hard-swap on phrase ends.
- **Institution stack.** Montserrat 800 96 px white, one line per beat, cut on. It stays until the section ends.
- **Quality list.** Montserrat 800 caps 90 px, fill `#FFD84A` with a 4 px ink stroke, one per beat.
- **Numbers.** Cormorant Garamond 600 gold `#C8A96A`, with an odometer count-up of 1.5–2 s `expo.in` for big jumps.
- **Glow.** One caption per episode may get a white glow bloom on its key word: `text-shadow 0 0 24px #fff` over 0.3 s.
- **Stickers.** Reaction stickers are allowed at most twice per episode. They pop in with `back.out(3)` overshoot (scale 0→1.1→1 over 0.35 s) and hold ~1 s.

## Transitions

- Straight cuts on phrase ends only.
- No crossfades and no special transitions. The paintings are the spectacle.

## Brand: logo and watermark (every episode)

Use the same files and rules as `/art-market-news` (section "Brand"). The files are `.claude/skills/art-market-news/brand/logo.png` (the mask with the signature) and `brand/icon.png` (the mask alone). Copy both into the project's `assets/brand/`.

- **Opening:** the full logo, top-left at x 120, y 300, about 200–230 px tall. It shows over the first beat (the first 2–5 s), entering at 0.1 s with opacity 0→1 and y 8→0. It fades out over 0.2 s at the cut. Start the opening text at y ≥ 560, or below the series badge if there is one.
- **Watermark:** from the second beat until the end card. Use `icon.png` at 70 px tall and 40% opacity. It moves corner every 3 scenes: top-right (x 833, y 300) → bottom-right (x 833, y 1100) → top-left (x 120, y 300). Each move is a 0.15 s fade out, a set on the cut, then a 0.25 s fade in. Never place it bottom-left (labels and credits) or over a face or a caption.
- **End card:** the full logo centred (about 260 px tall) above "NOT FINANCIAL ADVICE" (Inter 700 30 px, 80% white). Hold it ≥ 1.4 s past the last word. No watermark on the opening beat or the end card.

## Ethics and sourcing

- Name the artist, the work, the year and the source for every price on screen (Inter 400, 22 px, 60% white).
- Use only images you have rights to use, or clearly attributed press images.

## Checklist

- [ ] The artist's name is readable on frame 1.
- [ ] Every artwork moves (push or pan); none are static.
- [ ] Captions never cover the painting's focal point. Move the bust or the caption instead.
- [ ] Prices are sourced on screen.
- [ ] `npx hyperframes lint` and `npx hyperframes check` pass.
- [ ] Logo on the opening beat and the end card; watermark moving corner every 3 scenes.
- [ ] **Frame approval before render.** Send labelled contact sheets (one frame per beat, plus opening and end close-ups) with any facts to flag, then stop. Render only after the person approves.
