"""Cut list for pod01 v2 (hook first, title card, re-recorded question, answer) and the ffmpeg a-roll build.

Picture and sound are built as two concatenated tracks of equal length, so a J-cut is just an audio
piece that starts before its picture piece. Source times are seconds in each source file.
"""

import json
import statistics
import subprocess

SC = "/tmp/claude-0/s/380935704581/scratchpad/pod1"
SRC = {"g": f"{SC}/src/interview.mp4", "h": f"{SC}/capcut/edit.mov"}  # guest interview / host's re-recorded question
FACE_H = (778, 511)  # host pickup, median face centre
FACES = [f for f in json.load(open(f"{SC}/c4/faces.json")) if f[1] < 1400]

CARD = 2.0  # title card over slowed guest footage
JCUT = 0.8  # the question starts under the end of the card
HQ = (11.22, 16.86)  # ends before "How" at 16.92 so "percentage?" finishes  # "In terms of a secondary sale of your work, does value ever come back to you? Do you ever get a cut or percentage?"

HOOK = [(971.25, 973.62), (974.48, 976.62)]  # "The first work that was sold to the Saatchi Gallery, I later had to buy that work back"
BODY = [
    (952.80, 956.35), (956.65, 961.88), (962.20, 964.20),  # bought back my own work ... whatever
    (969.66, 970.62),  # I'll give you an example. (envelope: "like" ends 969.64, "I'll" starts 969.72; whisper says 969.94)
    (971.25, 973.62), (974.48, 984.55),  # Saatchi, back in Ghana, Red Clay
    (989.30, 992.80),  # when I was making it back then, I was doing it all by myself
    (996.62, 997.31), (997.70, 1001.82),  # So I | even almost developed a condition out of it, because my back was hurting
    (1002.05, 1004.40),  # So I feel very close to that work.
    (1008.52, 1013.55), (1013.85, 1015.00),  # permanent collection ... future generations
]


_ENV = {}


def _env(src):
    """10 ms RMS envelope in dB of a source's audio."""
    if src not in _ENV:
        import numpy as np
        pcm = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", SRC[src], "-vn", "-f", "f32le", "-ac", "1", "-ar", "16000", "-"], capture_output=True).stdout
        a = np.frombuffer(pcm, np.float32)
        n = len(a) // 160
        _ENV[src] = 20 * np.log10(np.sqrt((a[: n * 160].reshape(n, 160) ** 2).mean(1)) + 1e-9)
    return _ENV[src]


WORDS = {"g": [w for seg in json.load(open(f"{SC}/c4/tx2.json")) for w in seg["w"]]}
QUIET, HOLD = -40.0, 12  # dB, frames (120 ms) of quiet that count as a gap between words


FIXED_IN = {969.66}  # in-points measured by hand from the envelope


def snap(src, a, b):
    """Move an in-point back into the quiet before the first word and an out-point forward
    until the last word has fully decayed, so no word or sentence end is clipped."""
    e = _env(src)
    if a in FIXED_IN:
        i = 0
    else:
        i = int(a * 100)
    prev = max([w[1] for w in WORDS.get(src, []) if w[1] <= a - 0.05] or [0])  # never reach back into the word before
    hin = 6  # 60 ms is enough of a gap before a word; whisper starts can be ~0.2 s late
    lo = max(i - 50, hin, int(prev * 100) + hin) if i else 0
    for k in range(i, lo, -1):  # look back up to 0.5 s
        if (e[k - hin : k] < QUIET + 2).all():
            a = round(k / 100 - 0.02, 3)
            break
    j = int(b * 100)
    for k in range(j, min(j + 80, len(e) - HOLD)):  # look ahead up to 0.8 s
        if (e[k : k + HOLD] < QUIET).all():
            b = round(k / 100 + 0.05, 3)
            break
    return a, b


def q(a, b):
    """Snap a piece to whole output frames so picture and sound stay in sync."""
    return a, round(a + round((b - a) * 30) / 30, 4)


def gcenter(a, b):
    xs = [f[1] for f in FACES if a <= f[0] <= b]
    ys = [f[2] for f in FACES if a <= f[0] <= b]
    return (statistics.median(xs), statistics.median(ys)) if xs else (870, 355)


def crop(cx, cy, z):
    w, h = round(608 / z / 2) * 2, round(1080 / z / 2) * 2
    x = int(min(max(cx - w / 2, 200), 1920 - w))
    y = int(min(max(cy - 0.36 * h, 0), 1080 - h))
    return w, h, x, y


def plan():
    """Returns video pieces, audio pieces, total length and named marks (output seconds)."""
    V, A, t, n = [], [], 0.0, 0

    def av(src, a, b, spk):
        nonlocal t, n
        a, b = q(*snap(src, a, b))
        z = 1.08 if n % 2 else 1.0
        n += 1
        cx, cy = gcenter(a, b) if src == "g" else FACE_H
        V.append(dict(src=src, a=a, b=b, o=round(t, 4), crop=crop(cx, cy, z), spk=spk))
        A.append(dict(src=src, a=a, b=b, o=round(t, 4), spk=spk))
        t += b - a

    for a, b in HOOK:
        av("g", a, b, "guest")
    marks = {"card": round(t, 4)}
    # card: guest footage at half speed, muted; silence until the question's J-cut
    V.append(dict(src="g", a=1004.45, b=1004.45 + CARD / 2, o=round(t, 4), crop=crop(*gcenter(1004, 1006), 1.0), speed=0.5, spk="card"))
    A.append(dict(src=None, a=0, b=CARD - JCUT, o=round(t, 4), spk="card"))
    t += CARD
    marks["q_audio"] = round(t - JCUT, 4)
    a, b = q(*snap("h", *HQ))
    A.append(dict(src="h", a=a, b=b, o=round(t - JCUT, 4), spk="host"))
    vb = b
    va = round(vb - round((b - a - JCUT) * 30) / 30, 4)
    V.append(dict(src="h", a=va, b=vb, o=round(t, 4), crop=crop(*FACE_H, 1.15), spk="host"))  # tighter so the face sits above the labels
    n = 1
    t += vb - va
    marks["answer"] = round(t, 4)
    for a, b in BODY:
        av("g", a, b, "guest")
    return V, A, round(t, 4), marks


def out_t(src, s):
    """Map a source time (in source file `src`) to output seconds via the audio pieces."""
    for p in plan()[1]:
        if p["src"] == src and p["a"] - 0.15 <= s < p["b"]:
            return round(p["o"] + max(s - p["a"], 0), 3)
    return None


if __name__ == "__main__":
    V, A, dur, marks = plan()
    args, vf, vl = ["ffmpeg", "-y", "-loglevel", "error"], [], ""
    for k, p in enumerate(V):
        args += ["-ss", str(p["a"]), "-t", str(round(p["b"] - p["a"] + 0.2, 3)), "-i", SRC[p["src"]]]
        w, h, x, y = p["crop"]
        sp = p.get("speed", 1.0)
        frames = round((p["b"] - p["a"]) / sp * 30)
        vf.append(
            f"[{k}:v]setpts=(PTS-STARTPTS)/{sp},crop={w}:{h}:{x}:{y},scale=1080:1920:flags=lanczos,unsharp=5:5:0.5,setsar=1,"
            f"fps=30,trim=end_frame={frames},setpts=PTS-STARTPTS[v{k}]"
        )
        vl += f"[v{k}]"
        print("V", {k2: p[k2] for k2 in ("src", "a", "b", "o", "spk")})
    vf.append(f"{vl}concat=n={len(V)}:v=1:a=0[v]")
    subprocess.run(args + ["-filter_complex", ";".join(vf), "-map", "[v]", "-c:v", "libx264", "-crf", "15", "-preset", "medium", "-pix_fmt", "yuv420p", "assets/aroll.mp4"], check=True)

    args, af, al = ["ffmpeg", "-y", "-loglevel", "error"], [], ""
    k = 0
    for i, p in enumerate(A):
        d = round(p["b"] - p["a"], 4)
        if p["src"] is None:
            af.append(f"anullsrc=r=48000:cl=mono,atrim=end={d}[a{i}]")
        else:
            args += ["-ss", str(p["a"]), "-t", str(round(d + 0.2, 3)), "-i", SRC[p["src"]]]
            gain = "" if p["src"] == "g" else ",afftdn=nr=14:nf=-32,loudnorm=I=-16:TP=-2"  # bring the phone pickup near the call's level before the master pass
            af.append(f"[{k}:a]atrim=end={d},asetpts=PTS-STARTPTS,aresample=48000,pan=mono|c0=c0{gain},afade=t=in:d={0.08 if p["src"] == "h" else 0.015},afade=t=out:st={d - 0.02:.3f}:d=0.02[a{i}]")
            k += 1
        al += f"[a{i}]"
        print("A", {k2: p[k2] for k2 in ("src", "a", "b", "o", "spk")})
    af.append(f"{al}concat=n={len(A)}:v=0:a=1,highpass=f=70,loudnorm=I=-14:TP=-1.5:LRA=11[a]")
    subprocess.run(args + ["-filter_complex", ";".join(af), "-map", "[a]", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "assets/vo.m4a"], check=True)
    print("dur", dur, marks)
