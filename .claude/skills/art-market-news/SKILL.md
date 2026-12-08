---
name: art-market-news
description: Edit style for the @goldmanadele "Art Market News" series (the daily "Day X of treating the art world like the stock market" talking head + B-roll reel, 60–90s, 1080×1920). Use when cutting, captioning or building graphics for a Day X news episode in HyperFrames. Encodes the Day badge, karaoke captions, B-roll windows, jump-cut pacing and loop ending. Read docs/style_guide.md for the research behind it.
metadata:
  internal: true
---

# Art Market News ("Day X")

This skill builds the daily news reel. The talking head is the spine; B-roll and type do the selling. The edit is modelled on chloe.shih "Lesson 28 of 30" (badge, type system, B-roll window, special transitions) and chriskohlernews (karaoke captions, shot/reverse-shot pace). Load `/hyperframes` first for the render contract. The house tokens are in `docs/style_guide.md` §4.

## Spec

| Item | Value |
|---|---|
| Canvas | 1080×1920, 30 fps, 60–90 s |
| Safe area | 120 px top, 420 px bottom, 140 px right (IG UI) |
| Cut rate | 20–24 cuts/min, median shot ~2.2 s, range 0.3–6 s |
| Grade | Warm natural, shallow depth of field. **No grain**, no LUT crush. |

## Structure (beats)

| Beat | Time | What happens |
|---|---|---|
| **0 · Hook** | 0–3 s | Frame 1 already shows the hook line, built word by word (see Type). The first B-roll cutaway lands by 1.0 s. Spoken: "Day X of treating the art world like the stock market." |
| **1 · Headline** | 3–10 s | The news story in one sentence. The B-roll window opens on the key noun (the work, the auction house, the artist). |
| **2 · The numbers** | 10–40 s | 2–3 figures. Each gets a **number pop**: Archivo Black or Cormorant 600 in gold, centred at 30–40% height, 0.15 s scale 0.92→1.0 with a blur of 8 px→0. |
| **3 · Market read** | 40–70 s | The stock-market analogy, e.g. "this is a stock split", "this is an IPO". Stacked punch words, one per beat. |
| **4 · Save-bait** | 70–80 s | A 2–3 item checklist card (paper card, Inter 600, tick boxes that check off 0.25 s apart). |
| **5 · Loop line** | last 2 s | Re-ask the hook question. The last shot matches the first framing so the reel loops. |

## A-roll and camera

- One continuous take, cut into **punch-in jump cuts**. Alternate 100% and 112–118% scale on every other cut so no two neighbouring shots share a framing.
- Remove breaths and dead air. A cut lands 2–4 frames *before* the next word.
- The opening and closing shots use the same wide framing (the ceiling-cam idea from chloe.shih) so the loop is seamless.
- No virtual shake and no zoom ramps on the A-roll.

## B-roll

- **The window.** A feathered rectangle in the top half: 900×700 px, 24 px radius, 40 px edge feather, centred x, top edge at 180 px.
  - A pill label sits on its bottom edge: Inter 600 26 px, tracked +0.08em, paper `#F4EFE6` at 85% opacity, ink text. The label names the place or the work: "SOTHEBY'S · NOV 2026".
- **Timing.** The window opens on the **first syllable of the noun**: 0.2 s from opacity 0, scale 1.04, blur 6 px to 1 / 1 / 0. It holds 1.5–3 s, then hard-cuts out.
- **Full-screen B-roll.** 0.5–1.5 s each. Use full-screen cutaways for a list of 3+ items (a wealth or price montage).
- **Stills.** Every still pushes 6–10% over its hold (Ken Burns), with linear-ish ease `power1.inOut`.

## Type

1. **Hook build** (Instrument Serif + Archivo Black, from chloe.shih).
   - Lines stack one per beat, in a mix of roman serif, *italic serif* on the stressed word, and heavy grotesk caps. For example: "THE MOST / *Expensive* / Painting / SOLD THIS WEEK".
   - Each word enters with a **0.18 s blur-to-sharp** (blur 12 px→0, opacity 0→1, y 12 px→0), staggered to the voice.
   - The stressed word is gold `#C8A96A`; the rest are white.
   - On the cut to the next beat the whole stack exits by hard cut.
2. **Captions** (chriskohlernews karaoke).
   - Inter 800, 60 px, white, shadow `0 2px 8px rgba(0,0,0,.45)`.
   - 2–4 words, one line, centred at **66% height**.
   - The **active word** sits on a `#2F6BFF` rounded highlight (radius 10 px, padding 4/10 px) that **hops** word to word on the word timestamps, with no tween between words.
   - Lines hard-swap on phrase ends. Never split a name or a number across lines.
3. **Punch words** (Archivo Black, caps, 140 px, white).
   - One word per beat, stacked up to 3 lines: "NOT / A / BUBBLE."
   - Each word cuts on (no tween), with a 1-frame white flash at 20% opacity.
4. **Kickers and sources.**
   - Kickers: Inter 500 caps, 28 px, tracking +0.18em.
   - Source citation: Inter 400, 22 px, 60% white, bottom-left of the safe area, shown for ≥1.5 s with any figure.
5. **Tags.** Outlined pills (2 px white stroke, 999 px radius, Inter 600 30 px) that pop in one by one, 0.12 s apart, with scale 0.8→1.0 `back.out(2)`.

## Day badge (always on)

- Top-left at x 60, y 140.
- A 1.5 px gold hairline box with 12/18 px padding.
- Contents: "DAY 37" in Inter 600 30 px, tracking +0.2em, gold. Under it, "ART × MARKETS" in Inter 500 18 px at 70% white.
- It enters at 0.3 s with opacity 0→1 and y 8→0 over 0.3 s `power2.out`, then holds for the whole reel.
- It never animates again.

## Transitions

- Hard cuts by default.
- Use **one** special transition per episode, motivated by the footage:
  - An object wipe, where something crosses the lens.
  - A whip-blur: 0.2 s directional blur at 40 px across the cut.
  - A light-leak wash: a 0.4 s warm gradient overlay in `screen` blend at 60%.

## Sound

- The voice stays clear and forward.
- Music bed is lo-fi or minimal, ducked under the voice.
- A soft "tick" SFX on each number pop, and a whoosh only on the special transition.

## Checklist before render

- [ ] The hook is readable on frame 1, and the first visual change happens by 1.0 s.
- [ ] Day badge number is correct.
- [ ] Every $ figure is popped or stacked, and has a source on screen.
- [ ] Nothing important sits in the bottom 420 px or the right 140 px.
- [ ] The last line re-asks the hook, and the last framing matches the first.
- [ ] `npx hyperframes lint` and `npx hyperframes check` pass.
