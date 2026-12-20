"""Check this cut and create a contact sheet from actual decoded frames."""

from project import FRAMES, REVIEW_TIMES, AUDIO_TIMES
import json, subprocess, sys
from pathlib import Path
import cv2 as cv
import numpy as np
from icons import cues, frame


def validate():
    end = 0
    for a, b, name, location in cues:
        assert end <= a < b <= FRAMES / 30 and location in ("top", "bottom"), name
        end = b
        samples = [frame(name, t, b - a - t) for t in (0.4, 1.1)]
        assert (
            samples[0].getbbox() and samples[0].tobytes() != samples[1].tobytes()
        ), name
    print(len(cues), "timed illustrations checked")


def probe(path):
    streams = json.loads(
        subprocess.check_output(
            ["ffprobe", "-v", "error", "-show_streams", "-of", "json", path]
        )
    )["streams"]
    return {s["codec_type"]: s for s in streams}


def audio(path):
    return np.frombuffer(
        subprocess.check_output(
            [
                "ffmpeg",
                "-v",
                "error",
                "-i",
                path,
                "-vn",
                "-ac",
                "1",
                "-ar",
                "16000",
                "-f",
                "s16le",
                "-",
            ]
        ),
        dtype="<i2",
    )


def check(source, output):
    streams = probe(output)
    v = streams["video"]
    assert (v["width"], v["height"], v["r_frame_rate"], int(v["nb_frames"])) == (
        1080,
        1920,
        "30/1",
        FRAMES,
    )
    assert abs(float(v["duration"]) - float(streams["audio"]["duration"])) < 0.04
    cap = cv.VideoCapture(output)
    images = []
    for t in REVIEW_TIMES:
        cap.set(cv.CAP_PROP_POS_MSEC, t * 1000)
        ok, img = cap.read()
        assert ok
        images.append(cv.resize(img, (300, 534), interpolation=cv.INTER_AREA))
    cap.release()
    assert cv.imwrite(
        str(Path(output).with_suffix(".jpg")),
        np.vstack([np.hstack(images[i : i + 3]) for i in range(0, 9, 3)]),
    )
    x, y = audio(source), audio(output)
    for second in AUDIO_TIMES:
        i = 16000 * second
        score = np.corrcoef(x[i : i + 64000], y[i : i + 64000])[0, 1]
        print(second, round(score, 4))
        assert score > 0.90


if __name__ == "__main__":
    validate()
    if len(sys.argv) > 1:
        check(*sys.argv[1:])
