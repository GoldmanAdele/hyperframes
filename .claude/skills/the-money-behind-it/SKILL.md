---
name: the-money-behind-it
description: Edit style for the @goldmanadele "The Money Behind It" series — documentary voiceover reels about record sales, celebrity collectors, heists, forgeries and tax tricks (45–60s, 1080×1920). Use when building one of these episodes in HyperFrames. Encodes the charcoal-and-gold look, odometer price count-ups, Ken Burns stills, crossfade-only transitions and staggered text fades. Read docs/style_guide.md for the research behind it.
metadata:
  internal: true
---

# The Money Behind It

This series is documentary voiceover, with no face on screen, built on one big number per story. It is modelled on artandfortunes ($19,000 → $110.5M Basquiat): charcoal background, gold serif, odometer counts and crossfades only. The hook borrows thoughtfully_designed's **escalating price reveals**. Load `/hyperframes` first. The house tokens are in `docs/style_guide.md` §4.

## Spec

| Item | Value |
|---|---|
| Canvas | 1080×1920, 30 fps, 45–60 s |
| Background | `#121212` flat. No gradient noise, **no grain**. |
| Scenes | 7–9 scenes, median ~6 s. **No hard cuts**: every scene change is a 0.5 s crossfade. The loop point is a 1.0 s fade through black. |
| Pace | 8–12 scene changes/min. The VO carries the speed; the picture stays calm. |

## Structure

| Beat | Time | What happens |
|---|---|---|
| **0 · Price ladder hook** | 0–4 s | Three prices escalate (thoughtfully_designed): "$19,000 … $1.2M … **$110.5M**". Each sits on its own still, 1.2 s apart, and the last one is gold. |
| **1 · Origin** | 4–12 s | Who, when, where. The artwork sits in the top 45%, with an eyebrow and a sub-label below. |
| **2 · The turn** | 12–30 s | The event: sale, heist, forgery, tax move. A full-bleed darkened image (40% black overlay) drifts slowly. |
| **3 · The math** | 30–45 s | **Odometer count-up** to the final number, then a multiplier counter ("×5,815"). |
| **4 · Payoff** | 45–55 s | 2–4 short lines revealed one per voice beat. The last line is gold. |
| **5 · Loop** | last 1 s | Fade through black back into the hook frame. |

## Layout

- **Artwork card.**
  - The image fills the top 45% (y 160–1020) or sits as a centred thumbnail at 560 px wide.
  - A **gold frame draws itself** around it: a 1.5 px `#C8A96A` stroke traced clockwise over 1.2 s, starting 0.5 s after the image appears (SVG `stroke-dashoffset`).
- **Text stack.** Centred, starting 80 px under the image:
  1. Eyebrow: Inter 500 caps, 28 px, +0.2em, 70% white, with " · " separators: "NEW YORK · 1982 · CHRISTIE'S".
  2. A 120 px gold hairline rule that draws in 0.4 s.
  3. The number in Cormorant Garamond 600, 180–220 px, gold, old-style figures.
  4. Sub-label: Inter 500 caps, 24 px, +0.25em, 55% white.
- **Captions** (for the VO): Inter 600, 52 px, white, centred at **72% height**, 3–6 words, swapped on phrases.

## Motion

- **Text entry.** The stack fades up in sequence, never all at once:
  - eyebrow at t
  - number at t + 0.6 s
  - sub-label at t + 1.1 s
  - Each element: opacity 0→1 and y 14 px→0 over **0.45 s** `power2.out`.
- **Odometer.**
  - Count from the start price to the end price over **3.0 s** with ease `expo.in`: slow, then racing.
  - Format with `Intl.NumberFormat` and tabular figures while counting.
  - At the end, **swap** to the formatted string ("$110.5 MILLION"): a 0.2 s crossfade with scale 1.06→1.0.
- **Multiplier.** "×3.9" to "×5,815" in **1.5 s** `power3.in`, Inter 700 96 px, gold-bright `#E3C27A`.
- **Payoff lines.** One per beat, at the same 0.45 s fade-up. The last line is gold.
- **Text exit.** Text never animates out on its own; it leaves with the scene crossfade.
- **Camera.**
  - Every still gets a **Ken Burns push-in of 8–10%** across its whole hold (`none` / linear ease, so it never settles).
  - Full-bleed paintings **drift downward** 60–120 px instead of zooming.
- **Determinism.** Odometer values come from the timeline position only, never from `Date.now()`.

## Brand: logo and watermark (every episode)

Use the same files and rules as `/art-market-news` (section "Brand"). The files are `.claude/skills/art-market-news/brand/logo.png` (the mask with the signature) and `brand/icon.png` (the mask alone). Copy both into the project's `assets/brand/`.

- **Opening:** the full logo, top-left at x 120, y 300, about 200–230 px tall. It shows over the first beat (the first 2–5 s), entering at 0.1 s with opacity 0→1 and y 8→0. It fades out over 0.2 s at the cut. Start the opening text at y ≥ 560, or below the series badge if there is one.
- **Watermark:** from the second beat until the end card. Use `icon.png` at 70 px tall and 40% opacity. It moves corner every 3 scenes: top-right (x 833, y 300) → bottom-right (x 833, y 1100) → top-left (x 120, y 300). Each move is a 0.15 s fade out, a set on the cut, then a 0.25 s fade in. Never place it bottom-left (labels and credits) or over a face or a caption.
- **End card:** the full logo centred (about 260 px tall) above "NOT FINANCIAL ADVICE" (Inter 700 30 px, 80% white). Hold it ≥ 1.4 s past the last word. No watermark on the opening beat or the end card.

## Sound

- A low piano or string bed.
- A soft cash-register or tick texture under the odometer, rising in pitch over the 3 s.
- Silence for 0.3 s before the final number lands.

## Checklist

- [ ] There are no hard cuts anywhere: crossfades only, and a fade through black at the loop.
- [ ] The final number is on screen ≥2 s after the odometer stops.
- [ ] Every figure has a source line (Inter 400, 20 px, 50% white, bottom of the stack).
- [ ] Gold is used for numbers, rules, the frame and the last line only.
- [ ] `npx hyperframes lint` and `npx hyperframes check` pass.
- [ ] Logo on the opening beat and the end card; watermark moving corner every 3 scenes.
- [ ] **Frame approval before render.** Send labelled contact sheets (one frame per beat, plus opening and end close-ups) with any facts to flag, then stop. Render only after the person approves.
