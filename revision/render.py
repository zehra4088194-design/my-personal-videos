import art, sys, subprocess as sp
from pathlib import Path

mode, src, out = sys.argv[1:]
if mode not in ("education", "stories") or Path(out).exists():
    raise SystemExit("Choose education or stories and a new MP4 path.")
wide = mode == "education"
w, h, x, y, size = (1920, 1080, 55, 380, 80) if wide else (1080, 1920, 110, 12, 91)


def stamp(s):
    n = round(s * 100)
    return f"0:{n//6000:02}:{n//100%60:02}.{n%100:02}"


base = Path(__file__).parent
lines = [l.split(" ", 1) for l in (base / (mode + ".txt")).read_text().splitlines()]
ass = Path(out).with_suffix(".ass")
with ass.open("w") as f:
    print(
        f"""[Script Info]
ScriptType: v4.00+
PlayResX: {w}
PlayResY: {h}
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Default,Noto Naskh Arabic,{size},&H00EEFAFF,&H00FFFFFF,&H300F0903,&H40000000,-1,0,0,0,100,100,0,0,3,10,0,2,50,50,{55 if wide else 255},1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text""",
        file=f,
    )
    for (a, s), (b, _) in zip(lines, lines[1:]):
        if s != "-":
            print(
                f"Dialogue: 0,{stamp(float(a))},{stamp(float(b))},Default,,0,0,0,,{{\\fad(55,60)}}{s}",
                file=f,
            )
events = [
    (float(a), float(b), n, p)
    for a, b, n, p in (
        l.split() for l in (base / (mode + ".icons")).read_text().splitlines()
    )
]
right = "+".join(f"between(t,{a},{b})" for a, b, n, p in events if p == "R") or "0"
flt = f"[0:v]fps=30,scale={w}:{h}:flags=bicubic,ass={ass}[v];[1:v]scale={490 if wide else 810}:-2[g];[v][g]overlay='if({right},1375,{x if wide else 135})':{y}:eof_action=pass[o]"
cmd = [
    "ffmpeg",
    "-loglevel",
    "error",
    "-y",
    "-threads",
    "3",
    "-i",
    src,
    "-f",
    "rawvideo",
    "-pix_fmt",
    "rgba",
    "-s",
    "860x270",
    "-r",
    "30",
    "-i",
    "-",
    "-filter_complex_threads",
    "2",
    "-filter_complex",
    flt,
    "-map",
    "[o]",
    "-map",
    "0:a",
    "-c:a",
    "copy",
    "-c:v",
    "libx264",
    "-preset",
    "veryfast",
    "-threads",
    "4",
    "-crf",
    "17",
    "-pix_fmt",
    "yuv420p",
    "-movflags",
    "+faststart",
    "-progress",
    out + ".log",
    out,
]
with sp.Popen(cmd, stdin=sp.PIPE) as proc:
    blank = bytes(860 * 270 * 4)
    for i in range(int(events[-1][1] * 30)):
        t = i / 30
        ev = next(((a, b, n) for a, b, n, p in events if a <= t < b), None)
        proc.stdin.write(
            art.frame(ev[2], t - ev[0], ev[1] - t).tobytes() if ev else blank
        )
if proc.returncode:
    raise SystemExit(proc.returncode)
