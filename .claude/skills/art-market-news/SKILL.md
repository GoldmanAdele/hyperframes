---
name: art-market-news
description: Edit style for the @goldmanadele "Art Market News" series (the daily "Day X of treating the art world like the stock market" talking head + B-roll reel, 60–90s, 1080×1920). Use when cutting, captioning or building graphics for a Day X news episode in HyperFrames. Encodes the brand logo open and close, the moving logo watermark, the Day badge, karaoke captions, B-roll windows, jump-cut pacing, the voiceover-only variant and the frame-approval gate. Read docs/style_guide.md for the research behind it.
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
| **0 · Hook** | 0–3 s | Frame 1 already shows the full logo, the Day badge and the hook line, built word by word (see Type and Brand). The first B-roll cutaway lands by 1.0 s. Spoken: "Day X of treating the art world like the stock market." |
| **1 · Headline** | 3–10 s | The news story in one sentence. The B-roll window opens on the key noun (the work, the auction house, the artist). |
| **2 · The numbers** | 10–40 s | 2–3 figures. Each gets a **number pop**: Archivo Black or Cormorant 600 in gold, centred at 30–40% height, 0.15 s scale 0.92→1.0 with a blur of 8 px→0. |
| **3 · Market read** | 40–70 s | The stock-market analogy, e.g. "this is a stock split", "this is an IPO". Stacked punch words, one per beat. |
| **4 · Save-bait** | 70–80 s | A 2–3 item checklist card (paper card, Inter 600, tick boxes that check off 0.25 s apart). |
| **5 · End card** | last 2–4 s | The CTA ("Follow for your daily market read"), then the full logo, then "Not financial advice". Hold the card 1.4 s past the last word. Its background matches the first frame so the reel loops. |

## Clean the take (before any graphics)

A single whole-take Whisper pass **hides repeats and false starts**. It merges a repeated phrase into one stretched word, or drops it. Episode 15 shipped two of these:

- A 2.56 s "62" was really "long ago, 62… long ago, 62".
- A stray "The" was left before "These artifacts".

So every take gets this pass:

1. **First pass.** Transcribe the whole take with word timestamps. Cut silences of 0.35 s or more (`silencedetect=noise=-35dB:d=0.35`) to get the kept segments.
2. **Second pass, per segment.**
   - Re-transcribe **each kept segment on its own**, with `condition_on_previous_text=False` and a disfluency prompt such as `initial_prompt="Umm, let me think like, hmm... The the, these, uh, these artifacts."`.
   - Any words this pass adds, compared with the first pass, are a repeat or a false start.
3. **Flag the suspects.** In both passes, flag:
   - Any word longer than `0.11 s × letters + 0.25 s`.
   - Any 1–3-word phrase that appears twice within 4 s.
   - Any word cut off at a segment edge.
4. **Cut rule.**
   - On a repeat, keep the **last complete attempt** and cut every earlier attempt whole.
   - An abandoned phrase ("The artifacts will…") goes entirely, including a partial word at a segment edge.
   - Segments start 0.08 s before the first kept word and end 0.08 s after the last.
5. **Listen check.** Render the cut as audio only (ffmpeg `concat` of the kept segments) and re-transcribe it. The text must read as one clean sentence stream with no doubled words.
6. **Report.** Before the render, list each spot removed (output time, what was said, what was kept) in the reply, so the person can confirm by ear.

Build the captions **from the second-pass words**, never from the first pass.

## A-roll and camera

- One continuous take, cut into **punch-in jump cuts**. Alternate 100% and 112–118% scale on every other cut so no two neighbouring shots share a framing.
- Remove breaths, dead air, repeats and false starts (see above). A cut lands 2–4 frames *before* the next word.
- Punch in toward the face. Set the scale origin at the face's height (about 37% down in a seated selfie), not the frame centre.
- The opening and closing shots use the same wide framing (the ceiling-cam idea from chloe.shih) so the loop is seamless.
- No virtual shake and no zoom ramps on the A-roll.

## B-roll

- **The window.** A feathered rectangle between the Day badge and the top of the head. Size it from the footage, not a fixed box.
  - Measure where the head starts in a frame grab. Episode 15 (seated selfie): head top at about y 790, so the window was 840×380 at x 120, y 390.
  - It must never cover the face.
  - 24 px radius, 40 px edge feather.
  - A pill label sits on its bottom edge: Inter 600 30 px (28 px is the readable floor), tracked +0.08em, paper `#F4EFE6` at 90% opacity, ink text. The label names the place or the work: "SOTHEBY'S · NOV 2026".
- **Stand-in images.** If an image is not the actual object or event, its credit line starts with "Representative image · ". Every image carries its licence credit (Inter 400, 18–20 px, `data-layout-ignore` because it is attribution, not reading text).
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
   - Inter 800, 54–60 px, white, on a dark rounded backing (`rgba(18,18,18,.62)`, radius 14 px). The backing is needed because the A-roll is often a light wall and a white top.
   - 2–4 words, one line, at **68–70% height**, on the chest under the chin. The strict Reels line is 65%; accept that `outside_safe_zone` warning when the chin sits at 65%.
   - Never end a line on a weak word (a, the, of, to, and, for, over…): carry it to the next line. Keep names whole ("First Nations").
   - The **active word** sits on a `#2F6BFF` rounded highlight (radius 10 px, padding 4/10 px) that **hops** word to word on the word timestamps, with no tween between words.
   - Lines hard-swap on phrase ends. Never split a name or a number across lines.
3. **Punch words** (Archivo Black, caps, 140 px, white).
   - One word per beat, stacked up to 3 lines: "NOT / A / BUBBLE."
   - Each word cuts on (no tween), with a 1-frame white flash at 20% opacity.
4. **Kickers and sources.**
   - Kickers: Inter 500 caps, 28 px, tracking +0.18em.
   - Source citation: Inter 400, 22 px, 60% white, bottom-left of the safe area, shown for ≥1.5 s with any figure.
5. **Tags.** Outlined pills (2 px white stroke, 999 px radius, Inter 600 30 px) that pop in one by one, 0.12 s apart, with scale 0.8→1.0 `back.out(2)`.

## Brand: logo, Day badge and watermark (every episode)

The files live next to this skill: `brand/logo.png` (the mask with the "Goldman Adele" signature, transparent) and `brand/icon.png` (the mask alone, transparent). Copy both into the project's `assets/brand/`.

**Opening (beats 1–2 only, about the first 5 s).**
- **Full logo:** top-left at x 120, y 300, height 230 px. It enters at 0.1 s with opacity 0→1 and y 8→0. It fades out over 0.2 s as beat 2 starts.
- **Day badge:** directly under the logo at x 120, y 552.
  - A 2 px gold hairline box with 17/25 px padding, on `rgba(18,18,18,.72)`, radius 6.
  - Line 1: "DAY 1" in Inter 700 42 px, tracking +0.2em, gold-bright.
  - Line 2: "ART × FINANCE REPORT" in Inter 700 31 px, tracking +0.16em, at 85% white.
  - It enters at 0.3 s and holds through beat 2, then leaves with the cut to beat 3. It does not stay on for the whole reel.
- The day number is a variable (`day`). If the take does not say "Day X of treating the art world like the stock market", the badge carries it alone. Do not fake the line in captions.
- Logo plus badge fill y 300–670, so the hook text and the first number card start at y ≥ 720.

**Watermark (beat 3 to the beat before the end card).**
- `brand/icon.png`, 70 px tall, at 40% opacity, in its own sub-composition on a track above the scenes and under the captions.
- It moves corner **every 3 scenes**: top-right (x 833, y 300) → bottom-right (x 833, y 1100) → top-left (x 120, y 300) → repeat.
- Each move is a 0.15 s fade out just before the scene cut, a `set` of left/top on the cut, then a 0.25 s fade back in.
- Skip the bottom-left corner: the pill labels and image credits sit there.
- No watermark on the opening beats or the end card, where the full logo already shows.

**End card.**
- "Follow for your" (serif) / *"daily market read"* (italic serif, gold), then the full logo centred under it (height 260 px, about y 800), then "NOT FINANCIAL ADVICE" (Inter 700 30 px at 80% white) under the logo.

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

## Voiceover-only episodes (no face footage)

When the recording is audio only (Day 1, "Old Masters boom"):
- Every frame is a full-bleed image with a Ken Burns push, or a card. Build the beats so they **tile the whole timeline** with no gaps: each beat ends where the next starts.
- Aim for a change every 2–4 s. Use these card kinds:
  - **Price path:** two years with their prices, plus a gold line drawing between them.
  - **Estimate tag:** a dark box with a gold border, over the auction-house photo.
  - **Sold-vs-estimate bars**, with a red "MISSED" stamp.
  - **Stamps:** "REJECTED" then "RESTORED".
  - **Big multipliers:** "3×".
  - **Percentage ring:** "99%".
  - **Compounding curve:** for an annual return.
  - **Comparison chips:** stocks, bitcoin, savings.
  - **Subtract checklist:** fees, insurance, storage.
  - **Numbered buy rules.**
- Images: the pill names the work or the place. Any image that is not the actual work in the news gets "Representative image · " before its credit.
- Skip captions where a card already shows the same words: the hook, the Day title card, and a slam line like "Here's the irony".
- Pauses: shorten every silence over 0.45 s to about 0.27 s, with 12 ms fades at each splice. Then loudnorm to -14 LUFS. **Never cut into speech** (see "Shortening pauses without clipping words").

## Shortening pauses without clipping words

`silencedetect` at -35 dB treats soft word endings, trailing consonants and quiet words as silence. In the Guggenheim Abu Dhabi episode (Day 1), shortening those "pauses" cut the ends off "opening", "network" and "institutions", and removed "on display" almost entirely. Dej heard it as the audio cutting out early. So:

1. **Find pauses from the level, then guard them with word STARTS.** Whisper and Parakeet word *end* times run long and are not reliable, so a gap between word ends hides real pauses. Take quiet runs where every 10 ms frame is below **-45 dBFS** for at least 0.45 s, then check them against the word **start** times from **both** passes.
2. **Guard the edges.** Removal starts no earlier than 0.20 s into the quiet run **and** no earlier than 0.55 s after the start of the last word before it (a soft word can sit below -45 dB: on Day 1, "in their work" was spoken under -45 dB and was nearly lost). Removal stops 0.10 s before the next word starts. Only the middle of the gap goes.
3. **Level alone is not proof of silence.** If a word from either pass starts inside a quiet run, that run holds speech: shorten only the part after that word's guard, or keep the run whole.
4. **Timestamp check.** After the cut, remap every word to the new clock. If two or more words land on the same time, or a word ends up shorter than 0.05 s, speech was removed: restore that pause.
5. **Listen check covers it.** The re-transcription of the cleaned audio (step 5 of "Clean the take") must contain every word of the second pass, with no word cut short. Compare word lists, not just the text.
6. **Report the shortened pauses** with the cut list: output time, how long the pause was, how long it is now. That lets the person check any spot by ear.
7. **When the person flags a spot** (for example "it cuts out at 0:19"), map that time back to the original take. Keep a longer tail there (0.35 s after the quiet run starts) and ease that pause to about **0.6 s** (0.27 s plus 0.2–0.5 s). A flat extra 1 s per spot, or per scene cut, felt too slow on Day 1. Re-time only what comes after. Do not add pauses everywhere else.

## On-screen facts stay accurate

If the voiceover misstates a figure or a currency (Day 1 said "$35 million" for a £35M sale), the card shows the **correct** figure. The captions still follow the speech. Flag the slip in the reply so the person can correct it in the post caption. Do not re-record or silently change what was said.

## Number cards

- Cormorant Garamond old-style figures read wrongly at display size ("100" looks like "IOO").
- Use `font-variant-numeric: lining-nums` for any number of 3+ digits, or any number starting with 1. Old-style figures are fine for "62".
- Hold every card for at least 0.5 s plus 0.3 s per word on it.

## Checklist before render

- [ ] The take was cleaned with the two-pass method: no repeats, no false starts, and the cut list was reported.
- [ ] No shortened pause clips a word: every removed span is below -45 dBFS and overlaps no word, no two words share a timestamp, and the cleaned audio re-transcribes with every word intact.
- [ ] The hook is readable on frame 1, and the first visual change happens by 1.0 s.
- [ ] Logo and Day badge ("DAY X · ART × FINANCE REPORT") on beats 1–2; watermark moving corner every 3 scenes; logo on the end card above "Not financial advice".
- [ ] Day badge number is correct.
- [ ] Every $ figure is popped or stacked, and has a source on screen.
- [ ] Nothing important sits in the bottom 420 px or the right 140 px.
- [ ] The end card closes on the CTA and logo, and its background matches the first frame so the reel loops.
- [ ] `npx hyperframes lint` and `npx hyperframes check` pass.
- [ ] **Frame approval before render.**
  - Snapshot one frame per beat, taken near the end of the beat so every element is on screen.
  - Build labelled contact sheets (beat number, name and start time), plus close-ups of the opening and end card.
  - Send them with the cut list and any facts to flag, then **stop**.
  - Render the MP4 only after the person approves.
