---
name: where-finance-meets-art
description: Edit style for the @goldmanadele "Where Finance Meets Art" series — talking head + numbers on screen explaining art lending, valuation, liquidity and fractional ownership (60–90s, 1080×1920). Use when building one of these explainers in HyperFrames. Encodes held section headers, image cards cut on the noun, number stacks, split-screen comparisons, sourced quote cards and under-chin captions. Read docs/style_guide.md for the research behind it.
metadata:
  internal: true
---

# Where Finance Meets Art

This is the explainer series: one calm talking head and a lot of clear numbers. It is modelled on two reels:

- **thoughtfully_designed:** one continuous selfie take, image cards cut on the spoken noun, numbered section headers held for the whole section, and small captions under the chin.
- **maisonrickie:** the quote box hook, sourced quote cards, number stacks and labelled split screens.

Load `/hyperframes` first. The house tokens are in `docs/style_guide.md` §4.

## Spec

| Item | Value |
|---|---|
| Canvas | 1080×1920, 30 fps, 60–90 s |
| A-roll | **One continuous take**, static (phone on a stand). Window light from one side; a hard shadow on a plain wall is a plus. **No grain**. |
| Cut rate | 18–20 events/min. Most are overlays switching on and off; 6–10 are jump cuts. Median 2.2 s. |

## Structure

| Beat | Time | What happens |
|---|---|---|
| **0 · Myth box** | 0–3 s | A rounded paper quote box (`#F4EFE6`, 28 px radius, 36/44 px padding) with Inter 800 64 px ink text in curly quotes, e.g. "Art is a terrible asset", at y ≈ 260. Underneath it, 0.5–1.0 s B-roll cutaways. |
| **1 · Proof it's common** | 3–8 s | 2–3 stacked comment cards (white, 20 px radius, avatar circle, Inter 500 30 px) slide up 0.25 s apart. |
| **2–4 · Sections** | 8–75 s | "#1 Liquidity / #2 Valuation / #3 Leverage" (see below). |
| **5 · Thesis + loop** | last 4 s | One-line thesis, then the myth box comes back so the reel loops. |

## Section header (held)

- DM Serif Display 88 px, gold-bright `#E3C27A`, 3 px ink outline, shadow `0 4px 0 rgba(0,0,0,.35)`.
- Placed in the top 15% (y 150), centred.
- The format is "#1 Liquidity".
- It enters with a 0.25 s scale 0.9→1.0 `back.out(1.6)` and **holds for the whole section**.
- It hard-cuts to the next header.

## Image cards (cut on the noun)

- The card lands on the **first syllable** of the noun. Kinds of card:
  - A white-bordered print card (16 px white border, 2° rotation, soft shadow).
  - A side-by-side pair.
  - A cut-out collage figure.
  - An article screenshot with a yellow `#FFE66B` highlighter swipe that draws across the key phrase in 0.35 s.
- Cards live in the top ~40% (y 300–1000) while the face is on screen.
- Entry: hard cut-on (default), or 0.2 s scale 1.04→1.0.
- Exit: **0.25 s blur-out** (blur 0→14 px, opacity 1→0).
- Use one glitch exit (a 3-frame RGB-split block glitch) at most per episode.

## Numbers

- **Number stack.** A small label over a big figure, centred at 25–35% height:
  - Label: Inter 600 40 px.
  - Figure: Inter 800 110 px (or Cormorant 600 for a premium figure).
  - The second stack ("Borrow / $400,000") appears 0.8 s after the first ("Collection / $1,000,000").
  - Both cut on.
- **Percent / LTV bar.** A 6 px gold bar fills 0→x% over 0.8 s `power2.out` under the figure. The % counts in step with it.
- **Split screen.**
  - Top and bottom halves, with a 4 px charcoal gutter.
  - Each half has a white *italic* Instrument Serif label at 72 px ("Percentage of net worth" / "What else to buy?").
  - One half can go desaturated→colour over 0.6 s to reveal the answer.
- **Type-on.** Prices that grow ("$1 → $100M") type on character by character at ~25 chars/s, in serif.

## Quote cards (authority)

- A dimmed B-roll background (55% black overlay) that pans slowly, 40 px over the hold.
- The quote: Inter 700 50 px, white, centred, with **one phrase in Instrument Serif italic**.
- Attribution: Inter 700 34 px `#F0A020`, in the form "Author, *Book*".
- Each card is held 4–7 s. Cards swap with a **0.3 s crossfade**.

## Captions

- Inter 500, 44 px, **lowercase**, white, shadow `0 1px 6px rgba(0,0,0,.5)`.
- 2–4 words, centred **just below the chin (~62% height)**.
- Swapped on phrase ends, with no animation.
- Key terms pop instead: Instrument Serif 72 px white with a 2 px ink outline, 0.3 s fade swap. Their caption line is skipped.

## Sound

- Lo-fi bed at -24 LUFS under the voice.
- Paper or click SFX on cards, and a soft "pop" on section headers.

## Checklist

- [ ] There is always one section header on screen inside a section.
- [ ] Each figure appears as a stack, a bar or a type-on, never only in a caption.
- [ ] Each quote card carries its attribution.
- [ ] The myth box returns at the end so the reel loops.
- [ ] `npx hyperframes lint` and `npx hyperframes check` pass.
