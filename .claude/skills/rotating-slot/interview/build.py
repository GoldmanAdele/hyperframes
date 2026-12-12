"""Generate pod01 v2 '60 seconds with Ibrahim Mahama' (rotating-slot Format A, the interview blueprint pilot).

Order: guest hook, title card, host question (J-cut under the card), answer, logo end card.
Times written as source seconds go through T() to land on the cut a-roll; cut.py holds the cut list.
"""

import json
import os
import re

from cut import plan, out_t

P = os.path.dirname(os.path.abspath(__file__))
TX = "/tmp/claude-0/s/380935704581/scratchpad/pod1/c4/tx2.json"
W, H = 1080, 1920
VIDEO, AUDIO, AROLL, MARKS = plan()
END = 1.5  # logo end card hold
TOTAL = round(AROLL + END, 3)
GUEST = "Ibrahim Mahama"
HANDLE = "@ibrahimmahama3"
HOST_WORDS = [  # re-recorded question, word starts in the CapCut file (whisper heard "card" for "cut")
    (11.30, "In"), (11.32, "terms"), (11.50, "of"), (11.76, "a"), (11.88, "secondary"), (12.30, "sale"), (12.70, "of"),
    (12.86, "your"), (13.00, "work,"), (13.66, "does"), (13.78, "value"), (14.14, "ever"), (14.34, "come"), (14.64, "back"),
    (14.86, "to"), (15.04, "you?"), (15.24, "Do"), (15.28, "you"), (15.40, "ever"), (15.60, "get"), (15.74, "a"), (15.90, "cut"),
    (16.14, "or"), (16.32, "percentage?"),
]


def T(s, after=None):
    """Output time of guest source second s; after= picks the first use at or after that output time."""
    after = MARKS["answer"] if after is None else after
    for p in AUDIO:
        if p["src"] == "g" and p["o"] >= after - 0.01 and p["a"] - 0.15 <= s < p["b"]:
            return round(p["o"] + max(s - p["a"], 0), 3)
    raise ValueError(s)

FONTS = """
@font-face { font-family: "Instrument Serif"; font-weight: 400; font-style: normal;
  src: url("assets/fonts/instrument-serif-latin-400-normal.woff2") format("woff2"); }
@font-face { font-family: "Instrument Serif"; font-weight: 400; font-style: italic;
  src: url("assets/fonts/instrument-serif-latin-400-italic.woff2") format("woff2"); }
"""
TOKENS = """
#root { position: absolute; inset: 0; --ink: #121212; --paper: #F4EFE6; --gold: #C8A96A; --gold-bright: #E3C27A;
  font-family: "Inter", sans-serif; }
"""


def comp(cid, css, html, js, fonts=False):
    return f"""<template>
  <style>{FONTS if fonts else ""}{TOKENS}{css}</style>
  <div id="root" data-composition-id="{cid}" data-width="{W}" data-height="{H}">
{chr(10).join("    " + h for h in html)}
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
{chr(10).join("    " + j for j in js)}
    window.__timelines["{cid}"] = tl;
  </script>
</template>
"""


# ---------- emphasis moments: (id, roman line, italic line, start, end) ----------
HOOK_END = MARKS["card"]
EMPH = [
    # id, roman, italic, start, end, end of the words it stands for (later words in the hold get a label after it)
    ("e0", "The first work sold", "to the Saatchi Gallery", 0.05, T(974.48, 0) - 0.04, T(974.48, 0)),
    ("e0b", "I later had to", "buy that work back", T(974.48, 0), HOOK_END - 0.04, HOOK_END),
    ("e1", "I bought back", "my own work", T(954.20), T(956.60), T(955.68)),
    ("e4", "building in Ghana", "for future generations", T(1012.46), AROLL, AROLL),
]


def emphasis():
    css = """
.scrim { position: absolute; left: 0; right: 0; top: 700px; bottom: 0; opacity: 0;
  background: linear-gradient(to bottom, rgba(18,18,18,0) 0%, rgba(18,18,18,0.7) 30%, rgba(18,18,18,0.8) 100%); }
.em { position: absolute; left: 120px; right: 120px; top: 930px; text-align: center; color: #fff;
  text-shadow: 0 2px 18px rgba(0,0,0,0.55); }
.l1, .l2 { display: block; opacity: 0; }
.l1 { font: 400 92px/1.02 "Instrument Serif", serif; }
.l2 { font: italic 400 100px/1.02 "Instrument Serif", serif; color: var(--gold-bright); }
"""
    html, js = [], []
    for eid, a, b, s, e, _ in EMPH:
        html.append(f'<div id="{eid}-s" class="scrim"></div>')
        html.append(f'<div id="{eid}" class="em"><span id="{eid}-1" class="l1">{a}</span><span id="{eid}-2" class="l2">{b}</span></div>')
        js.append(f'tl.fromTo("#{eid}-s", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.2 }}, {s:.3f});')
        for k, d in ((1, 0), (2, 0.12)):
            js.append(
                f'tl.fromTo("#{eid}-{k}", {{ opacity: 0, filter: "blur(16px)" }}, {{ opacity: 1, filter: "blur(0px)", duration: 0.3, ease: "power2.out" }}, {s + d:.3f});'
            )
        js.append(f'tl.to(["#{eid}-1", "#{eid}-2", "#{eid}-s"], {{ opacity: 0, duration: 0.18, ease: "power2.in" }}, {e - 0.18:.3f});')
    return comp("emphasis", css, html, js, fonts=True)


# ---------- label captions: 1-3 words, ink on white, at chest height ----------
FIX = {"Sachi": "Saatchi"}
FIXT = {958.28: "there are", 958.76: "who are"}  # first-pass wording, which matches the audio


def labels():
    raw = []
    gw = [w for seg in json.load(open(TX)) for w in seg["w"]]
    hw = [(a, (HOST_WORDS[i + 1][0] if i + 1 < len(HOST_WORDS) else a + 0.45), w) for i, (a, w) in enumerate(HOST_WORDS)]
    for p in AUDIO:
        for w0, w1, w in gw if p["src"] == "g" else hw if p["src"] == "h" else []:
            if p["a"] - 0.15 <= w0 < p["b"]:
                o = round(p["o"] + max(w0 - p["a"], 0), 3)
                oe = round(p["o"] + min(w1, p["b"]) - p["a"], 3)
                raw.append((o, oe, w0, w.strip()))
    words = []
    for o, oe, w0, w in raw:
        card_end = MARKS["card"] + 2.0
        if HOOK_END <= o < card_end:  # nothing over the title card: J-cut words wait for the host's picture
            o, oe = card_end + 0.02, card_end + 0.6
        w = FIXT.get(w0, FIX.get(w.strip(",."), w))
        if True:
            hit = [x for x in EMPH if x[3] - 0.1 <= o < x[4]]
            if hit:
                if o < hit[0][5]:
                    continue
                o, oe = hit[0][4] + 0.02, max(oe, hit[0][4] + 0.6)
            words.append([o, oe, w])
    words.sort(key=lambda x: x[0])
    groups, cur = [], []
    for i, w in enumerate(words):
        cur.append(w)
        gap = words[i + 1][0] - w[1] if i + 1 < len(words) else 9
        span = w[1] - cur[0][0]
        end_s = re.search(r"[.?!]$", w[2])
        comma = w[2].endswith(",") and span >= 0.5
        same = i + 1 < len(words) and words[i + 1][0] == w[0]  # words held back to the same start stay together
        if not same and (end_s or comma or len(cur) >= 4 or (span >= 0.75 and len(cur) == 3) or gap > 0.3):
            groups.append(cur)
            cur = []
    if cur:
        groups.append(cur)
    css = """
.lb { position: absolute; left: 0; right: 0; top: 1120px; text-align: center; opacity: 0; }
.lb span { display: inline-block; background: #fff; color: var(--ink); font: 400 44px/1 "Inter", sans-serif;
  padding: 14px 22px; border-radius: 4px; white-space: nowrap; }
"""
    html, js = [], []
    for gi, g in enumerate(groups):
        s = g[0][0] - 0.04
        e = g[-1][1] + 0.35  # hold into the pause
        if gi + 1 < len(groups):
            e = min(e, groups[gi + 1][0][0] - 0.04)
        e = min(e, AROLL)
        text = " ".join(w[2] for w in g).rstrip(",.")
        html.append(f'<div id="lb{gi}" class="lb"><span>{text}</span></div>')
        js.append(f'tl.set("#lb{gi}", {{ opacity: 1 }}, {s:.3f});')
        js.append(f'tl.set("#lb{gi}", {{ opacity: 0 }}, {e:.3f});')
    return comp("labels", css, html, js), groups


# ---------- split-screen B-roll on spoken names (speaker top, picture bottom, hard cuts) ----------
# (image, start, end, credit) ; credits per the licence doc, also listed in the post caption
CART = "Footage: @fondationcartier"
# (kind, file, start, end, credit, full) ; split = speaker top, media bottom; full = media over the whole frame
SPLITS = [
    ("img", "img/saatchi_portico.jpg", T(972.88), T(974.48) + 1.0, "Saatchi Gallery, London · Photo: Matt Brown, CC BY 2.0, via Wikimedia Commons", False),
    ("vid", "broll/rc_drone_plane.mp4", T(982.26), T(983.40), f"Red Clay Studio, Tamale · {CART}", False),
    ("vid", "broll/rc_drone_train.mp4", T(983.40), T(984.5) + 0.45, f"Red Clay Studio, Tamale · {CART}", False),
    ("vid", "broll/kids_train.mp4", T(1012.46), AROLL, f"Red Clay Studio, Tamale · {CART}", True),
]


def broll():
    """Stills, gold edge and credit tags. Videos are timed clips on the main timeline (see broll_videos)."""
    css = """
.sp { position: absolute; left: 0; right: 0; top: 960px; bottom: 0; overflow: hidden; opacity: 0; }
.sp img { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }
.edge { position: absolute; left: 0; right: 0; top: 960px; height: 3px; background: var(--gold); opacity: 0; }
.cr { position: absolute; left: 120px; top: 976px; max-width: 840px; font: 500 20px/1.3 "Inter", sans-serif; opacity: 0;
  color: rgba(255,255,255,0.92); background: rgba(18,18,18,0.7); padding: 6px 10px; border-radius: 3px; }
.cr.full { top: 1206px; }
"""
    html, js = [], []
    for k, (kind, f, s0, s1, cr, full) in enumerate(SPLITS):
        if kind == "img":
            html.append(f'<div id="sp{k}" class="sp"><img id="sp{k}-i" src="assets/{f}" alt="" /></div>')
            js.append(f'tl.set("#sp{k}", {{ opacity: 1 }}, {s0:.3f});')
            js.append(f'tl.fromTo("#sp{k}-i", {{ scale: 1.0 }}, {{ scale: 1.06, duration: {s1 - s0:.3f}, ease: "none" }}, {s0:.3f});')
            js.append(f'tl.set("#sp{k}", {{ opacity: 0 }}, {s1:.3f});')
        if not full:
            html.append(f'<div id="ed{k}" class="edge"></div>')
            js.append(f'tl.set("#ed{k}", {{ opacity: 1 }}, {s0:.3f});')
            js.append(f'tl.set("#ed{k}", {{ opacity: 0 }}, {s1:.3f});')
        html.append(f'<div id="cr{k}" class="cr{" full" if full else ""}" data-layout-ignore>{cr}</div>')
        js.append(f'tl.set("#cr{k}", {{ opacity: 1 }}, {s0:.3f});')
        js.append(f'tl.set("#cr{k}", {{ opacity: 0 }}, {s1:.3f});')
    return comp("broll", css, html, js)


def broll_videos():
    out = []
    for k, (kind, f, s0, s1, cr, full) in enumerate(SPLITS):
        if kind != "vid":
            continue
        box = "top: 0; height: 1920px;" if full else "top: 960px; height: 960px;"
        out.append(
            f'      <video id="bv{k}" class="clip" src="assets/{f}" muted playsinline data-start="{s0:.3f}" data-duration="{s1 - s0:.3f}" '
            f'data-track-index="{7 + k}" style="position: absolute; left: 0; width: 1080px; {box} object-fit: cover; z-index: 2"></video>'
        )
    return out


# ---------- title card, end card ----------
def brand():
    css = """
.card { position: absolute; inset: 0; opacity: 0; background: rgba(18,18,18,0.62); }
.clogo { position: absolute; left: 50%; top: 400px; height: 230px; transform: translateX(-50%); }
.eye { position: absolute; left: 0; right: 0; top: 700px; text-align: center; font: 700 30px/1 "Inter", sans-serif;
  letter-spacing: 0.24em; color: var(--gold-bright); }
.name { position: absolute; left: 0; right: 0; top: 752px; text-align: center; font: 400 128px/1 "Instrument Serif", serif;
  color: #fff; }
.handle { position: absolute; left: 0; right: 0; top: 920px; text-align: center; }
.handle span { display: inline-block; font: 600 34px/1 "Inter", sans-serif; color: var(--ink); background: var(--gold-bright);
  padding: 12px 20px; border-radius: 4px; }
.end { position: absolute; inset: 0; background: var(--ink); opacity: 0; }
.endlogo { position: absolute; left: 50%; top: 780px; height: 300px; transform: translateX(-50%); }
"""
    c0, c1 = MARKS["card"], MARKS["card"] + 2.0
    html = [
        '<div id="card" class="card">',
        '  <img id="c-logo" class="clogo" src="assets/brand/logo.png" alt="Goldman Adele" />',
        '  <div id="c-eye" class="eye">60 SECONDS WITH</div>',
        f'  <div id="c-name" class="name">{GUEST}</div>',
        f'  <div id="c-h" class="handle"><span>{HANDLE}</span></div>',
        "</div>",
        '<div id="end" class="end"><img class="endlogo" src="assets/brand/logo.png" alt="Goldman Adele" /></div>',
    ]
    js = [f'tl.fromTo("#card", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.15 }}, {c0:.3f});']
    for k, (el, d) in enumerate((("#c-logo", 0.0), ("#c-eye", 0.12), ("#c-name", 0.2), ("#c-h", 0.32))):
        js.append(
            f'tl.fromTo("{el}", {{ opacity: 0, y: 14, filter: "blur(12px)" }}, {{ opacity: 1, y: 0, filter: "blur(0px)", duration: 0.3, ease: "power3.out" }}, {c0 + d:.3f});'
        )
    js.append(f'tl.to("#card", {{ opacity: 0, duration: 0.2, ease: "power2.in" }}, {c1 - 0.2:.3f});')
    js.append(f'tl.fromTo("#end", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.25 }}, {AROLL:.3f});')
    return comp("brand", css, html, js, fonts=True)


def watermark():
    corners = [(833, 300), (120, 300), (833, 1178)]  # TR, TL, BR; never bottom-left
    start = MARKS["answer"]
    vids = [p for p in VIDEO if p["o"] >= start - 0.01]
    js = ['tl.fromTo("#wm-i", { opacity: 0 }, { opacity: 0.4, duration: 0.3 }, 0.1);']
    for g, k in enumerate(range(0, len(vids), 3)):
        x, y = corners[g % 3]
        at = round(vids[k]["o"] - start, 3)
        if g:
            js.append(f'tl.to("#wm-i", {{ opacity: 0, duration: 0.15 }}, {at - 0.15:.3f});')
            js.append(f'tl.to("#wm-i", {{ opacity: 0.4, duration: 0.25 }}, {at + 0.05:.3f});')
        js.append(f'tl.set("#wm-i", {{ left: {x}, top: {y} }}, {at:.3f});')
    css = "#wm-i { position: absolute; left: 833px; top: 300px; height: 70px; opacity: 0; }"
    return comp("watermark", css, ['<img id="wm-i" src="assets/brand/icon.png" alt="" data-layout-ignore />'], js), start


def host(cid, start, dur, track, z):
    return (
        f'      <div id="{cid}" data-composition-id="{cid}" data-composition-src="compositions/{cid}.html" data-start="{start}" '
        f'data-duration="{dur}" data-track-index="{track}" data-width="{W}" data-height="{H}" style="z-index: {z}"></div>'
    )


def main():
    os.makedirs(f"{P}/compositions", exist_ok=True)
    lab, groups = labels()
    wm, wm_start = watermark()
    files = {"broll": broll(), "emphasis": emphasis(), "labels": lab, "brand": brand(), "watermark": wm}
    for k, v in files.items():
        open(f"{P}/compositions/{k}.html", "w").write(v)
    hosts = [
        host("labels", 0, AROLL, 2, 3).replace('data-track-index="2"', 'data-track-index="2" data-track-kind="captions"'),
        host("broll", 0, AROLL, 6, 5),  # above the emphasis scrim so credits stay legible
        host("emphasis", 0, AROLL, 3, 4),
        host("watermark", wm_start, round(AROLL - wm_start, 3), 4, 5),
        host("brand", 0, TOTAL, 5, 6),
    ]
    # during a split, lift the speaker so the whole face sits in the top half (face centre ~y 700 -> ~y 480)
    lift = []
    halves = [x for x in SPLITS if not x[5]]
    for k, (_, _, s0, s1, _, _) in enumerate(halves):
        if not any(abs(s0 - halves[j][3]) < 0.01 for j in range(k)):
            lift.append(f'      tl.set("#aroll", {{ y: -240 }}, {s0:.3f});')
        if not any(abs(s1 - halves[j][2]) < 0.01 for j in range(len(halves))):
            lift.append(f'      tl.set("#aroll", {{ y: 0 }}, {s1:.3f});')
    index = f"""<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width={W}, height={H}" />
    <title>60 seconds with Ibrahim Mahama</title>
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: {W}px; height: {H}px; overflow: hidden; background: #121212; }}
      #root {{ width: 100%; height: 100%; position: relative; background: #121212; }}
      #aroll {{ position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="{W}" data-height="{H}">
      <video id="aroll" class="clip" src="assets/aroll.mp4" muted playsinline data-start="0" data-duration="{AROLL}" data-track-index="0"></video>
      <audio id="vo" class="clip" src="assets/vo.m4a" data-start="0" data-duration="{AROLL}" data-track-index="1" data-volume="1"></audio>
{chr(10).join(broll_videos())}
{chr(10).join(hosts)}
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
{chr(10).join(lift)}
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
"""
    open(f"{P}/index.html", "w").write(index)
    print("total", TOTAL, "aroll", AROLL, "labels", len(groups))
    for e in EMPH:
        print(e[0], round(e[3], 2), round(e[4], 2), e[1], "/", e[2])
    for g in groups:
        print(f"{g[0][0]:6.2f}", " ".join(w[2] for w in g))


main()
