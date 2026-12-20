"""Validate both delivery formats and sample images across the final timeline."""

import json, sys, subprocess as sp
from pathlib import Path
from PIL import Image
from io import BytesIO

mode, src, out = sys.argv[1:]
wide = mode == "education"


def probe(path):
    streams = json.loads(
        sp.check_output(
            ["ffprobe", "-v", "error", "-show_streams", "-of", "json", path]
        )
    )["streams"]
    return {s["codec_type"]: s for s in streams}


def audio(path):
    return sp.check_output(
        [
            "ffmpeg",
            "-v",
            "error",
            "-i",
            path,
            "-map",
            "0:a:0",
            "-c",
            "copy",
            "-f",
            "hash",
            "-",
        ]
    )


a, b = probe(src), probe(out)
v = b["video"]
assert (v["width"], v["height"]) == ((1920, 1080) if wide else (1080, 1920))
assert v["codec_name"] == "h264" and v["avg_frame_rate"] == "30/1"
for k in ("video", "audio"):
    for key in ("duration", "start_time"):
        assert abs(float(a[k][key]) - float(b[k][key])) < 0.055, (
            k,
            key,
            a[k][key],
            b[k][key],
        )
assert audio(src) == audio(out)
print(mode, v["duration"], "seconds, audio verified", flush=True)
times = (
    [2.6, 6.1, 9, 17, 25, 39, 43, 61, 64, 83, 108, 127, 132, 149, 157, 192, 202, 205]
    if wide
    else [1, 4, 9, 17, 28, 35, 41, 46, 59.6, 62, 70, 94, 115, 124, 144, 151, 168, 171]
)
w, h, cols = (352, 198, 3) if wide else (180, 320, 6)
sheet = Image.new("RGB", (cols * w, len(times) // cols * h))
for j, t in enumerate(times):
    frame = sp.check_output(
        [
            "ffmpeg",
            "-v",
            "error",
            "-threads",
            "2",
            "-ss",
            str(t),
            "-i",
            out,
            "-frames:v",
            "1",
            "-vf",
            f"scale={w}:{h}",
            "-f",
            "image2pipe",
            "-vcodec",
            "png",
            "-",
        ]
    )
    sheet.paste(Image.open(BytesIO(frame)), (j % cols * w, j // cols * h))
sheet.save(Path(out).with_suffix(".jpg"), quality=92)
