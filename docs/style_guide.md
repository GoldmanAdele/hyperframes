# @goldmanadele Reels Style Guide

How the five daily series should look, move and read. It is built from a study of seven reference reels.

**Umbrella:** WHERE FINANCE MEETS ART. **Running hook:** *"Day X of treating the art world like the stock market."*

The five series edit skills in `.claude/skills/` implement this guide in HyperFrames:

| # | Series | Skill | Main reference |
|---|---|---|---|
| 1 | Art Market News ("Day X") | `/art-market-news` | chloe.shih + chriskohlernews |
| 2 | The Money Behind It | `/the-money-behind-it` | artandfortunes + thoughtfully_designed hook |
| 3 | Where Finance Meets Art | `/where-finance-meets-art` | thoughtfully_designed + maisonrickie |
| 4 | The Untold Economics of African Art | `/untold-economics-african-art` | theartmarketguy + artandfortunes restraint |
| 5 | Rotating (interview, build diary, comment reply, waitlist) | `/rotating-slot` | bigdeal.podcast + chriskohlernews |

---

## 1. Method

The method had three parts, one per row below.

| Part | What it measured | How |
|---|---|---|
| **Every 0.5 s** | Layout, type, text in/out, B-roll, camera | Each reel (screen recordings, 1180×2556, ~60 fps) became 2 fps contact sheets of 24 frames, each frame timestamped. Every sheet was read: 57 sheets, about 1,170 frames. |
| **Every frame** | Cut timing | ffmpeg `scdet` scene-change scores on every frame of a crop that excludes the Instagram UI. A cut is a score of 10 or more, at least 0.15 s after the previous cut. A soft transition is a run of mid scores with no cut. |
| **Full resolution** | Typefaces, rules, outlines, colours | Full-resolution crops. Typefaces are identified by eye, so each comes with a free look-alike. |
| **Grain** | Added film grain | The noise level in flat 8×8 blocks after a high-pass filter. |

**Grain result: none of the reels adds film grain.** The noise level was 0.11–0.61 on a 0–255 scale. Visible film grain measures about 2–5. Every reference is clean digital.

---

## 2. Reel-by-reel breakdown

### 2.1 artandfortunes: "$19,000 → $110.5M Basquiat" (50 s)

**Pacing**
- No hard cuts. All seven scene changes are ~0.5 s crossfades, and the loop point fades to black over ~1 s.
- Median scene length is about 6 s. This is the slowest, most premium-feeling reel of the set.

**Layout and colour**
- Charcoal background `#141414`.
- The artwork sits in the top ~45% of the frame, or as a small centred thumbnail.
- The text stack is centred below the artwork.

**Type**

| Role | Face | Free alternative | Treatment |
|---|---|---|---|
| Display | Old-style display serif with old-style figures | Cormorant Garamond 500–600 | Muted gold `#C8A96A` |
| Eyebrow | Tracked caps sans, " · " separators | Inter 500, tracking +0.2em | Small |
| Sub-labels | Same sans | Inter | Tiny, tracked |
| Captions | Semibold sans | Inter | White, at ~72% height |

**Ornament**
- Short gold hairline rules.
- A thin gold frame that *draws itself* around the painting (4.5–6 s).

**Number animation**
- An odometer counts up for ~3 s on an ease-in / exponential curve: slow at first, then racing. It then swaps to the final string "$110.5 MILLION".
- A multiplier counter runs from ×3.9 to ×5,815 in 1.5 s.

**Text in and out**
- Text fades in on a stagger: eyebrow, then the number 0.5–1 s later, then the sub-label 0.5 s after that. Each fade is 0.4–0.5 s.
- The payoff lines are revealed one per voice beat, and the last line is in gold.
- Text exits with the scene crossfade.

**Camera:** a Ken Burns push-in of ~10% on every still, and a slow downward drift on the full-bleed darkened painting.

**Ending:** a seamless loop.

### 2.2 theartmarketguy: Amoako Boafo (94.5 s)

**Pacing:** 27 straight cuts on phrase ends, 17 per minute, median 3.3 s.

**Presenter**
- A green-screen presenter keyed as a **cut-out bust with no box**, in the bottom 30–35% of the frame and about 45% of its width.
- The bust jumps left, right or centre per shot to keep the painting's face clear.

**Backgrounds and B-roll**
- The backgrounds are full-bleed artworks with a slow push or pan, or gimbal walkthroughs of galleries. Each lasts 3–6 s.
- Presenter-free B-roll covers process (finger painting) and macro detail.

**Hook:** a photo of the artist under a huge white geometric heavy sans title, "Amoako / Boafo" (Montserrat ExtraBold-like).

**Captions**
- Montserrat Bold-like, white with a drop shadow, centred at ~48% height.
- 2–5 words, built word by word like a typewriter, with hard swaps between lines.

**Emphasis**
- A stacked list in white ExtraBold: "Guggenheim / Hirshhorn / Tate".
- A yellow all-caps outlined list: "DEPTH / PROVIDENCE / REAL WEIGHT".
- Meme stickers pop in with overshoot (~1 s).
- One caption gets a white glow bloom.

**Look and ending**
- No grain; paintings stay saturated.
- Ends on a comment-to-DM CTA ("comment DATA") with no end card.

### 2.3 chloe.shih: "Lesson 28 of 30" (78 s of content)

**Pacing:** 26 cuts, 20 per minute, median 2.5 s (range 0.23–6.9 s). Punch-in jump cuts on the A-roll.

**Special transitions**
- A light-leak colour wash (11.5–12 s).
- A **fridge-door object wipe**, where a real object crossing the lens hides the cut (45–46 s).
- A whip-blur (61.5 s).

**Locations and look**
- 10+ locations: a ceiling-cam wide for the hook and ending, a restaurant, a staircase, night-market B-roll, outdoor tracking shots, and a POV from inside the fridge.
- Shallow depth of field, warm natural grade.

**Hook**
- A word-by-word build: "THE MOST / *Expensive* / Mistake / I MADE IN MY LIFE".
- A "Fear of Money" title set slanted, with a money-rain composite.

**Series badge:** a neon-script "30", plus "LESSONS BY 30 · LOVE, CHLOE · Lesson #28". This is the model for our **Day X badge**.

**Type system**

| # | Role | Look | Free alternative |
|---|---|---|---|
| 1 | Display | Condensed high-contrast serif, roman, with *italic* for the stressed word; acid yellow `#EEF23A` or white | Instrument Serif |
| 2 | Punch lines | Ultra-heavy grotesk caps, stacked one word per beat ("NO.", "DON'T SPEND MONEY", "PAY CHECK TO PAY CHECK") | Archivo Black / Anton |
| 3 | Kickers | Small tracked caps | |
| 4 | Tags | Outlined pill tags that pop in one by one | |
| 5 | Sources | Tiny source citation | |

**Text in and out**
- Words enter with a 0.15–0.25 s blur-to-sharp, or simply cut on.
- Text exits by hard cut.
- Some titles are depth-masked behind the subject.

**Overlays**
- A feathered B-roll window in the top half with a pill label.
- Neon PNG props and a chibi reaction sticker.
- A Notes-app checklist card as **save-bait**.

**Ending:** loops, because the last shot is the first shot.

### 2.4 thoughtfully_designed: why art is expensive (116 s)

**Pacing**
- 39 events in all: overlays switching on and off over **one continuous selfie take**, plus ~8 jump cuts.
- Median 2.3 s.

**A-roll:** a static handheld front camera, golden-hour window light, and a hard diagonal shadow on a white wall. Cheap, and beautiful.

**Hook:** three escalating price reveals in 10 s ($70M, then $98M, then $200M).

**Image cards**
- Cards sit in the top ~40% and are **cut on with the spoken noun**.
- Kinds of card: white-bordered print cards, a side-by-side collage, cut-out halftone collage illustrations, and an article screenshot with a highlight.
- Cards exit with a quick 0.25 s blur-out. There is one blocky glitch transition.

**Section headers**
- "#1 Status / #2 Perception / #3 Money".
- Bold old-style serif (DM Serif Display / Georgia Bold-like), yellow with a thin black outline and shadow.
- Placed in the top 15% and **held for the whole section**.

**Other type**
- Key terms pop in a white outlined serif, with a 0.3 s fade swap.
- Prices are set in serif over the images, including a "$1 → $100M" type-on.

**Captions:** small white regular sans, lowercase, 2–4 words, sitting just below the chin (~62% height).

**Sound and ending:** lo-fi music bed. Ends on a one-line thesis, with no CTA.

### 2.5 maisonrickie: "art is money laundering" myth (164 s)

**Pacing**
- 55 cuts, 20 per minute, median 1.8 s.
- There is also a ~26 s stretch of uncut A-roll with only caption swaps (137–163 s).

**A-roll**
- A seated talking head: white linen shirt, warm interior, dried flowers, art behind.
- Shallow depth of field and a slight handheld sway.
- Punch-in jump cuts for asides.

**Opening**

| Time | What appears |
|---|---|
| 0–2 s | A picture-in-picture of his own earlier viral reel, as social proof |
| 2–4.5 s | A white rounded **quote box** with black bold sans in curly quotes, "Art is just for money laundering", over B-roll cutaways of 0.5–1.5 s each (Koons, Twombly, the banana, a Sotheby's rostrum). The same box returns at the end, so the reel loops. |
| 11–14 s | Stacked white YouTube-style comment cards, showing the myth is common |

**Captions**
- White bold sans on a tight dark translucent rounded backing.
- One line of 3–6 words, swapped at phrase level every 1–1.5 s, at ~62% height.
- No animation: they cut on and cut off.

**Quote cards (48–78 s)**
- Dimmed dark B-roll (auction rooms, galas, a chateau at night) panning slowly underneath.
- A centred white bold sans quote with **one italic serif phrase**: *"positional goods"*, *"untouchable"*.
- The attribution is in orange-gold bold (`#F0A020`).
- The quote swaps with a ~0.3 s crossfade, and each card is held 4–7 s.

**Data devices**
- A split screen, with labels in a white italic serif:
  - Top half: the buyer with the Basquiat, labelled "Percentage of Net Worth".
  - Bottom half: B&W supercars, labelled "What else to buy?". It crossfades to colour.
- A number stack ("Net Worth / $100,000", then "Spend / $3,000"): a small label over a big figure, cut on.

**Wealth montage:** supercars, a yacht and a jet, each 1–1.5 s, cut on the noun.

**Ending:** "I'll see you in the next one", then it loops to the hook box.

### 2.6 chriskohlernews: market bubble skit (56 s)

**Pacing:** the fastest reel, with 28 cuts per minute and a median of 1.9 s.

**The skit**
- One actor plays two characters, intercut shot / reverse-shot on every line.
- The "naive" character lies on a pink pillow tossing a ball, shot low and wide in cool window light.
- The "expert" is a low-angle front-camera selfie in a suit and glasses, under warm office light.
- There are 0.5 s reaction cuts ("What?", "Mate.").

**Graphics: there are none except the captions.**
- White heavy sans, 2–4 words, one line at ~70% height.
- The **active word sits on a solid blue rounded highlight** (~`#1A66FF`) that hops word to word at speech rate, karaoke style.
- Lines hard-swap.

**Ending:** loops, because the last line is the first line.

**Lesson:** finance jargon plus comedy holds people with zero design budget.

### 2.7 bigdeal.podcast / everette: art-backed loans (44 s)

**Pacing:** a two-camera podcast clip (host MCU and guest MCU) in front of a warm wood-slat wall. 19 cuts per minute, median 1.9 s.

**Hook:** the host's question is moved to the front (0–1.5 s) and repeated at the end, so the clip loops.

**Two caption modes**
1. **Default:** black regular sans in a tight white rectangular label, 1–3 words, at ~50% height, swapping every 0.5–1 s.
2. **Emphasis:** a big white condensed display serif, with a roman line over an *italic* line.
   - Each word enters with a **blur-to-sharp plus fade of ~0.3 s**. Frames caught mid-blur at 21.0 s, 25.5 s and 41.0 s confirm it.
   - There is an ALL CAPS serif variant ("ALL THAT STUFF").

**B-roll on names**
- When the guest names an artist, the frame splits on the name: speaker on top, artist portrait below.
- Some names get a full-screen portrait instead. Each name is held 1–3 s.

**Branding:** a script signature watermark in the top-right.

---

## 3. Cross-reel patterns (the rules)

| Dimension | What wins across the set | Our rule |
|---|---|---|
| **Cut rate** | 17–28 cuts/min, median 1.8–3.3 s; the documentary reel has 0 hard cuts and ~6 s scenes | Talking head 18–22/min (median ~2.2 s); documentary VO 8–12 scene changes/min with crossfades |
| **First 3 s** | A question or claim in big type plus a fast visual (price, quote box, word-by-word build) | Hook text on screen by **frame 1**; first visual change by 1.0 s |
| **Loop** | 5 of 7 reels loop the last line or shot back to the first | Every reel ends on a line that re-asks the opening question |
| **Transitions** | Hard cuts on phrase ends; 0.3–0.5 s crossfades for VO; one motivated "special" per reel (object wipe, whip, light leak, glitch) | At most **one** special transition per reel |
| **Camera** | Ken Burns 5–10% on every still; handheld A-roll; no virtual shake | Every still pushes 6–10% over its hold; never static, never shake |
| **Grain / texture** | None (measured) | No grain. Premium comes from colour, type and space, not texture. |
| **Caption position** | 48–72% height, never at the very bottom (IG UI) | Captions centred at 62–68%; safe area 120 px top, 420 px bottom, 140 px right (IG buttons) |
| **Caption chunking** | 2–6 words, phrase-level, hard swaps | 2–5 words; swap on the phrase, never mid-name or mid-number |
| **Emphasis** | Serif italic on the stressed word; colour on the key number | One italic or gold word per line, at most |
| **Text entry** | Blur-to-sharp 0.15–0.3 s; staggered fades 0.4–0.5 s; word-by-word builds | Talking head: blur-in 0.2 s; documentary: fade-up 0.45 s with a 0.12 s word stagger |
| **Text exit** | Hard cut (talking head); fade with the scene (VO); 0.25 s blur-out (overlays) | Exits are always faster than entries |
| **Numbers** | Odometer count-ups, multiplier counters, label-over-figure stacks | Every $ figure is animated or stacked; never buried in a caption |
| **Images** | Cut on with the spoken noun; top 40–45% while the face is on screen | B-roll lands on the **noun's first syllable** |
| **Social proof** | PiP of an earlier viral reel; comment cards; quote cards with attribution | Use comment-reply cards and sourced quote cards |
| **CTA** | Comment-to-DM keyword, or none | Rotating slot carries the FinArt waitlist CTA; others end on the loop line |

---

## 4. House brand system (applies to all five series)

### 4.1 Colour

| Token | Hex | Use |
|---|---|---|
| `--ink` | `#121212` | Documentary background, caption text on light labels |
| `--charcoal` | `#1C1B19` | Card backgrounds, split-screen gutters |
| `--paper` | `#F4EFE6` | Light cards, label backgrounds |
| `--gold` | `#C8A96A` | Numbers, hairlines, the payoff line, the Day badge |
| `--gold-bright` | `#E3C27A` | Gold on top of busy imagery |
| `--signal` | `#2F6BFF` | Karaoke active-word highlight, "market" accent (stock-ticker blue) |
| `--up` / `--down` | `#2BB673` / `#E5484D` | Price change arrows only |

### 4.2 Type (all free, Google Fonts)

| Role | Face | Weight / style | Size @1080×1920 |
|---|---|---|---|
| Display / numbers | **Cormorant Garamond** (old-style figures, `font-variant-numeric: oldstyle-nums`) | 600, italic for stress | 120–220 px |
| Editorial titles | **Instrument Serif** | 400 roman + italic | 96–140 px |
| Punch words | **Archivo Black** | caps, −1% tracking | 110–160 px |
| Captions / UI | **Inter** | 700 (captions), 500 tracked caps (eyebrows, +0.18em) | captions 58–64 px; eyebrows 30 px |
| Tabular figures in tickers | **Inter** | `tnum` | 40–56 px |

### 4.3 Recurring brand devices

- **Day badge.** Top-left, inside the safe area.
  - A gold hairline box holding "DAY 37" in tracked caps.
  - Under it, "ART × MARKETS" in small type.
  - It enters with a 0.3 s fade plus an 8 px rise, and stays on screen.
- **Ticker strip.** An optional 64 px band at the top with a scrolling art-index line ("BASQUIAT ▲ 4.2% · BOAFO ▼ 1.1%"), always in tabular figures.
- **Gold rule.** A 2 px gold rule, 120 px long, that draws left to right in 0.4 s under any eyebrow.
- **Loop line.** The last caption re-asks the opening question.

---

## 5. Series quick-reference

| | 1 Art Market News | 2 Money Behind It | 3 Finance Meets Art | 4 Untold Economics of African Art | 5 Rotating |
|---|---|---|---|---|---|
| Format | Talking head + B-roll | Documentary VO | Talking head + numbers | Documentary VO | Interview / diary / reply / waitlist |
| Length | 60–90 s | 45–60 s | 60–90 s | 60–90 s | 30–60 s |
| Cuts/min | 20–24 | 8–12 (crossfades) | 18–20 | 10–16 | 18–28 |
| Base | Day badge + karaoke captions | Charcoal + gold serif | Paper cards + section headers | Full-bleed artworks | Podcast labels / skit |
| Signature move | B-roll window on noun | Odometer count-up | Number stack and split screen | Huge artist-name title, slow push | Serif-italic blur-in emphasis |
| Text in | Blur 0.2 s | Fade 0.45 s, stagger | Cut on / 0.3 s fade swap | Word-by-word build | Blur-to-sharp 0.3 s |
| Text out | Hard cut | Scene crossfade | 0.25 s blur-out | Hard swap | Hard cut |
| Camera | Punch-in jump cuts | Ken Burns 10% | Static A-roll, push on stills | Slow push/pan 6–8% | Two-cam MCU |

The details are in each skill.
