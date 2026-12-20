"""Render original illustrations as transparent 30fps strips for FFmpeg."""

from math import sin, cos, pi
from PIL import Image, ImageDraw

W, H = 860, 270
G = "#ffca65"
L = "#fff2cb"
B = "#182e46"
D = "#081724"
T = "#55e5ce"
R = "#ff8766"
S = "#b27b36"


def smooth(v):
    v = max(0, min(1, v))
    return v * v * (3 - 2 * v)


def pts(xy):
    return [(round(2 * x), round(2 * y)) for x, y in xy]


def line(p, c=G, w=6):
    d.line(pts(p), c, round(2 * w), joint="curve")


def poly(p, c):
    d.polygon(pts(p), c)


def box(x, y, w, h, c, r=5, edge=None):
    d.rounded_rectangle(
        pts([(x - w / 2, y - h / 2), (x + w / 2, y + h / 2)]), 2 * r, c, edge, 4
    )


def dot(x, y, r, c, edge=None, w=3):
    d.ellipse(pts([(x - r, y - r), (x + r, y + r)]), c, edge, w * 2)


def ring(x, y, r, start, end, c, w=5):
    d.arc(pts([(x - r, y - r), (x + r, y + r)]), start, end, c, 2 * w)


def sparkle(x, y, r, c=L):
    poly(
        [
            (
                x + r * cos(i * pi / 4) * (1 if i % 2 == 0 else 0.26),
                y + r * sin(i * pi / 4) * (1 if i % 2 == 0 else 0.26),
            )
            for i in range(8)
        ],
        c,
    )


def person(x, y, k=1, c=T):
    if k < 0.05:
        return
    box(x, y + 19 * k, 66 * k, 35 * k, D, 14 * k)
    box(x, y + 18 * k, 58 * k, 28 * k, c, 13 * k)
    dot(x, y - 13 * k, 22 * k, D)
    dot(x, y - 13 * k, 17 * k, c)


def coin(x, y, r=19):
    dot(x, y + 3, r, S)
    dot(x, y, r, G, L, 2)
    dot(x, y, r * 0.72, None, S, 2)
    line([(x, y - r * 0.38), (x, y + r * 0.38)], L, 3)


def bank(x, y, k):
    if k < 0.03:
        return
    box(x, y - 39 * k, 107 * k, 76 * k, D, 2, G)
    for j in [-1, 0, 1]:
        box(x + 33 * j * k, y - 37 * k, 14 * k, 59 * k, L, 2)
    box(x, y, 131 * k, 11 * k, G, 2)
    box(x, y - 72 * k, 124 * k, 8 * k, G, 2)
    poly([(x - 68 * k, y - 81 * k), (x, y - 121 * k), (x + 68 * k, y - 81 * k)], G)
    dot(x, y - 95 * k, 8 * k, D)


def dial(x, y, t, k=1):
    dot(x, y, 87 * k, B, G, 5)
    for j in range(12):
        a = j * pi / 6
        line([(x + r * k * cos(a), y + r * k * sin(a)) for r in [65, 75]], L, 3)
    for r, a, c in [(57, 4 * t - 1.57, T), (41, 0.6 * t - 0.75, G)]:
        line([(x, y), (x + r * k * cos(a), y + r * k * sin(a))], c, 6)
    dot(x, y, 7, L)


def scale(x, y, t):
    a = 0.24 * sin(5 * t) * max(0.12, 1 - t / 2)
    box(x, y + 74, 90, 10, G)
    line([(x, y - 65), (x, y + 71)], G, 9)
    line([(x + i * 110, y - 34 + i * 110 * a) for i in [-1, 1]], G, 7)
    for i in [-1, 1]:
        u = x + 100 * i
        v = y - 34 + i * 100 * a
        line([(u - 43, v + 64), (u, v), (u + 43, v + 64)], L, 4)
        d.pieslice(pts([(u - 46, v + 39), (u + 46, v + 89)]), 0, 180, T)
    dot(x, y - 34, 12, G)
    dot(x, y - 34, 6, D)


def flag(x, y, t):
    line([(x - 97, y - 82), (x - 97, y + 88)], L, 7)
    dot(x - 97, y - 84, 8, G)
    for i in range(201):
        v = y - 72 + 10 * sin(i * 0.033 - t * 4) * i / 200
        line([(x - 93 + i, v), (x - 93 + i, v + 126)], L if i < 50 else "#007953", 2)
    v = y - 8 + 6 * sin(4 - t * 4)
    dot(x + 27, v, 41, "white")
    dot(x + 40, v - 10, 37, "#007953")
    poly(
        [
            (
                x + 55 + sin(j * pi / 5) * [16, 7][j % 2],
                v - 18 - cos(j * pi / 5) * [16, 7][j % 2],
            )
            for j in range(10)
        ],
        "white",
    )


def scene(name, t):
    x, y = 430, 135
    if name == "laptop":
        box(x, y - 5, 256, 154, B, 14, T)
        box(x, y + 79, 304, 14, L, 6)
        for j in range(3):
            u = x + (j - 1) * 206
            v = y - 9 if j == 1 else y - 34 + 10 * sin(t * 4)
            k = smooth(t * 2 - j * 0.35)
            if j != 1:
                line([(x, y), (x + (u - x) * k, y + (v - y) * k)], G, 7)
            if k > 0:
                box(u, v, 70 * k, 90 * k, L, 7)
                for i in range(3):
                    line(
                        [
                            (u - 23 * k, v + (i - 1) * 19 * k),
                            (u + 18 * k, v + (i - 1) * 19 * k),
                        ],
                        B,
                        6,
                    )
        dot(x + 39, y + 28, 25, T)
        line([(x + 24, y + 28), (x + 36, y + 39), (x + 53, y + 16)], D, 7)
    elif name == "plan":
        for j in range(3):
            u = x - 145 + j * 145
            p = smooth((t - j * 0.17) * 3)
            box(u, y, 105, 130, B, 13, G)
            box(u, y - 42, 63, 15, G, 4)
            for q in range(3):
                if q / 3 < p:
                    line(
                        [
                            (u - 32, y - 15 + q * 28),
                            (u - 22, y - 5 + q * 28),
                            (u + 36, y - 27 + q * 28),
                        ],
                        T,
                        5,
                    )
    elif name == "learning":
        for i in [-1, 1]:
            u = x + i * 72
            for j, c in enumerate([G, L, G, L]):
                box(u, y + 46 - j * 28, 118, 18, c, 3)
        for j in range(5):
            p = smooth((t - j * 0.12) * 3)
            if p:
                sparkle(x + (j - 2) * 52, y - 72 - 23 * p, 14 + 8 * p, T)
    elif name == "study":
        box(x, y + 40, 170, 105, D, 19, G)
        box(x, y - 40, 170, 80, B, 14, G)
        for j in range(4):
            line(
                [
                    (x - 58, y - 55 + 25 * j),
                    (x - 58 + 100 * smooth(t * 2 - j * 0.13), y - 55 + 25 * j),
                ],
                L,
                4,
            )
        for j in range(4):
            u = x - 120 + j * 80
            p = smooth(t * 3 - j * 0.19)
            dot(u, y - 110, 17 * p, T)
            if p:
                line([(u, y - 90), (u, y - 55 + 25 * p)], T, 5)
    elif name == "class":
        box(x, y - 22, 250, 155, D, 8, G)
        box(x, y - 62, 205, 55, B, 5, G)
        line([(x - 72, y - 62), (x - 10, y - 62), (x + 54, y - 62)], L, 5)
        for j in range(3):
            person(x - 70 + j * 70, y + 98, 0.65 * smooth(t * 2 - j * 0.2), T)
    elif name == "path":
        q = [
            (x - 140 + 280 * j / 59, y + 56 * sin(j / 59 * 2 * pi - t * 2))
            for j in range(60)
        ]
        line(q, T, 8)
        p = smooth(t * 2)
        dot(x - 140 + 280 * p, y + 56 * sin(2 * pi * p - t * 2), 17, G)
    elif name == "bulb":
        ring(x, y - 22, 77, 0, 360, G, 7)
        dot(x, y - 22, 48, G)
        box(x, y + 66, 67, 19, L, 5)
        box(x, y + 84, 53, 16, T, 5)
        for j in range(8):
            a = j * pi / 4
            line(
                [
                    (x + 93 * cos(a), y - 22 + 93 * sin(a)),
                    (x + 125 * cos(a), y - 22 + 103 * sin(a)),
                ],
                T,
                5,
            )
    elif name == "growth":
        for j in range(4):
            box(
                x - 111 + j * 74,
                y + 40 - 20 * j,
                47,
                50 + 38 * j * smooth(t * 2 - j * 0.14),
                T if j % 2 else G,
                4,
            )
        line(
            [(x - 140, y + 28), (x - 52, y - 28), (x + 8, y - 8), (x + 116, y - 92)],
            L,
            7,
        )
    elif name == "book":
        for i in [-1, 1]:
            for n, c in [(10, S), (4, G), (0, L)]:
                poly(
                    [
                        (x, 82 + n),
                        (x + 50 * i, 58 + n),
                        (x + 148 * i, 58 + n),
                        (x + 148 * i, 184 + n),
                        (x + 50 * i, 184 + n),
                        (x, 205 + n),
                    ],
                    c,
                )
            for j in range(4):
                q = smooth((t - 0.24 - 0.13 * j) * 4)
                line(
                    [(x + 42 * i, 98 + 18 * j), (x + (42 + 80 * q) * i, 98 + 18 * j)],
                    B,
                    4,
                )
        a = pi * smooth((t - 0.06) * 1.35)
        if a < pi:
            poly(
                [
                    (x, 82),
                    (x + 145 * cos(a), 58 - 45 * sin(a)),
                    (x + 145 * cos(a), 184 - 45 * sin(a)),
                    (x, 205),
                ],
                "#f8d48a",
            )
        line([(x, 83), (x, 204)], S, 3)
        sparkle(x + 7, 43, 10 + 6 * sin(t * 5))
    elif name == "family":
        person(x, 63, 1.08, G)
        line([(x, 102), (x, 124)], G, 4)
        for j in range(5):
            u = 158 + j * 136
            p = smooth((t - 0.13 * j) * 3.3)
            if p:
                line(
                    [(x, 124), (x + (u - x) * p, 124), (x + (u - x) * p, 124 + 26 * p)],
                    G,
                    4,
                )
                person(u, 187, 1.05 * smooth((p - 0.45) * 2), T if j % 2 == 0 else L)
    elif name == "crowd":
        for j in range(7):
            person(
                x + (j - 3) * 87,
                145 - 30 * (j % 2),
                1.3 * smooth((t - 0.075 * j) * 4),
                G if j == 3 else T if j % 2 else L,
            )
        for j in range(3):
            sparkle(x + 90 * (j - 1), 49 + 9 * sin(t * 4 + j), 10)
    elif name == "network":
        p = smooth(t * 1.1)
        for j in range(5):
            a = 2 * pi * j / 5 - 1.57 + 0.25 * t
            u = x + (290 - 115 * p) * cos(a)
            v = y + 76 * sin(a)
            line([(x, y), (x + p * (u - x), y + p * (v - y))], G, 4)
            person(u, v, 1, T)
        dot(x, y, 31, D, G)
        sparkle(x, y, 22 * p)
    elif name == "banks":
        for j in range(5):
            u = 142 + 144 * j
            k = smooth((t - 0.23 * j) * 3)
            bank(u, 194, k)
            if k == 1:
                dot(u, 55 + 7 * sin(4 * t + j), 7, T)
    elif name in ("share", "pool"):
        bank(x, 166, 0.98)
        for j in [-2, -1, 1, 2]:
            u = x + j * 151
            for h in range(3):
                p = smooth((t - 0.33 * h - abs(j) * 0.13) * 1.15)
                if name == "pool":
                    p = 1 - p
                coin(x + (u - x) * p, 181 - 16 * h * p - 91 * sin(pi * p), 21)
    elif name == "clock":
        dial(x, y, t)
    elif name == "justice":
        scale(x, y, t)
    elif name == "values":
        for j in range(3):
            u = 172 + j * 258
            k = smooth((t - 0.49 * j) * 4)
            if not k:
                continue
            v = 135 + 42 * (1 - k)
            dot(u, v, 94, D, G)
            if j == 0:
                for i in [-1, 1]:
                    person(u + 42 * i, v, 0.82, T)
                person(u, v + 15, 1.1, L)
            elif j == 1:
                poly(
                    [
                        (u - 52, v - 40),
                        (u, v - 61),
                        (u + 52, v - 40),
                        (u + 46, v + 21),
                        (u, v + 62),
                        (u - 46, v + 21),
                    ],
                    T,
                )
                line([(u - 27, v), (u - 7, v + 19), (u + 28, v - 22)], D, 10)
            else:
                dial(u, v, t, 0.77)
    elif name == "freedom":
        for i in [-1, 1]:
            u = x + i * (44 + 60 * smooth(t * 2))
            for j in range(3):
                box(u + i * 65 * j, y, 95, 58, B, 28, G)
                box(u + i * 65 * j, y, 76, 40, D, 19, G)
                if j:
                    line(
                        [(u + i * (65 * j - 44), y), (u + i * (65 * j - 22), y)], G, 11
                    )
        for j in range(8):
            a = j * pi / 4
            r = 32 + 28 * smooth(t * 2) + 6 * sin(t * 4)
            line([(x + q * cos(a), y + q * sin(a)) for q in [r, r + 17]], T, 5)
    elif name == "economy":
        for j in range(4):
            p = smooth((t - [0, 0.97, 1.69, 2.62][j]) * 4)
            u = 151 + j * 186
            if not p:
                continue
            v = y + 33 * (1 - p)
            dot(u, v, 83, B, G)
            if j == 0:
                for i in range(3):
                    box(u + i * 30 - 33, v + 30 - i * 10, 18, 27 + i * 20, T, 2)
                line([(u - 48, v - 8), (u + 43, v - 54), (u + 32, v - 31)], R, 7)
            elif j == 1:
                for i in range(4):
                    coin(u, v + 26 - 16 * i, 28)
            elif j == 2:
                box(u, v - 30, 45, 35, D, 6, L)
                box(u, v + 6, 105, 70, B, 9, L)
                line([(u - 33, v - 32), (u + 33, v + 42)], R, 9)
            else:
                line([(u, v - 53), (u, v + 44)], G, 6)
                line([(u - 54, v - 46), (u + 54, v + 5)], R, 7)
                for i in [-1, 1]:
                    dot(u + 43 * i, v + 13 + 21 * i, 15, L)
    elif name == "cycle":
        for j, c in enumerate([G, T]):
            a = t * 140 + j * 180
            ring(x, y, 76, a - 145, a, c, 10)
            r = a * pi / 180
            poly(
                [
                    (x + q * cos(k), y + q * sin(k))
                    for q, k in [(57, r), (97, r), (76, r + 0.32)]
                ],
                c,
            )
        person(x, y, 1.2, L)
    elif name == "flag":
        flag(x, y, t)
    elif name == "question":
        box(x, y - 8, 235, 154, B, 42, G)
        poly([(x - 58, y + 65), (x - 64, y + 93), (x - 17, y + 64)], G)
        ring(x, y - 31, 32, 185, 445, G, 12)
        line([(x, y + 1), (x, y + 14)], G, 11)
        dot(x, y + 37, 8, T)
        for i in [-1, 1]:
            sparkle(x + i * 156, y + 15 * sin(5 * t + i), 14)
    else:
        raise ValueError(name)


def frame(name, t, left):
    global d
    im = Image.new("RGBA", (W * 2, H * 2))
    d = ImageDraw.Draw(im)
    width = {
        "laptop": 600,
        "plan": 500,
        "family": 708,
        "banks": 780,
        "crowd": 705,
        "network": 720,
        "values": 750,
        "share": 760,
        "pool": 760,
        "economy": 776,
        "freedom": 686,
        "book": 410,
        "learning": 680,
        "study": 680,
        "class": 710,
        "path": 680,
        "bulb": 440,
        "growth": 700,
        "learning": 680,
        "study": 680,
        "class": 710,
        "path": 680,
        "bulb": 440,
        "growth": 700,
        "justice": 416,
        "question": 408,
    }.get(name, 314)
    box(430, 138, width, 238, (4, 15, 28, 213), 54, (235, 193, 111, 150))
    scene(name, t)
    k = min(smooth(t / 0.22), smooth(left / 0.19))
    w, h = round(W * (0.84 + 0.16 * k)), round(H * (0.84 + 0.16 * k))
    crop = im.resize((w, h), Image.Resampling.BILINEAR)
    if k < 1:
        crop.putalpha(crop.getchannel("A").point(lambda a: a * k))
    out = Image.new("RGBA", (W, H))
    out.paste(crop, ((W - w) // 2, (H - h) // 2))
    return out
