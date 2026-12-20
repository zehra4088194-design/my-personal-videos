from project import FRAMES, FPS
import math, numpy as np, wave

f = open("motion.ass", "w")
print(
    """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
ScaledBorderAndShadow: yes
WrapStyle: 2
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Base,DejaVu Sans,60,&H00FFFFFF,&H00000000,&H00101010,&H80000000,0,0,0,0,100,100,0,0,1,0,0,5,0,0,0,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text""",
    file=f,
)


def stamp(t):
    n = round(100 * t)
    return f"0:{n//6000:02d}:{n//100%60:02d}.{n%100:02d}"


def put(a, b, z, c, tag, s):
    print(
        f"Dialogue: {z},{stamp(a)},{stamp(b)},Base,,0,0,0,,{{\\1c&H{bytes.fromhex(c)[::-1].hex()}&{tag}}}{s}",
        file=f,
    )


gold = "FFCA70"
white = "FFF8E9"
ink = "08131E"
sounds = []


def fx(t, freq=720):
    sounds.append((t, freq))


def mix():
    sr = 44100
    buf = np.zeros(math.ceil(FRAMES / FPS + 0.6) * sr)
    for start, hz in sounds:
        t = np.arange(int(sr * 0.6)) / sr
        a = int(start * sr)
        y = 0.046 * np.sin(2 * np.pi * (hz * t + 20 * (1 - np.exp(-25 * t)))) * np.exp(
            -12 * t
        ) + 0.075 * np.sin(2 * np.pi * (58 * t + 2 * (1 - np.exp(-35 * t)))) * np.exp(
            -14 * t
        )
        buf[a : a + len(t)] += y * np.minimum(1, 400 * t)
    with wave.open("notes.wav", "wb") as w:
        w.setparams((1, 2, sr, 0, "NONE", ""))
        w.writeframes((buf * 32767).astype("<i2").tobytes())


def star(x, y, r):
    pts = []
    for i in range(16):
        a = i * math.pi / 8
        d = r * ([1, 0.27, 0.64, 0.27][i % 4])
        pts.append(f"{round(x+d*math.cos(a))} {round(y+d*math.sin(a))}")
    return "m " + pts[0] + " l " + " ".join(pts[1:])


def block(a, b, label, urdu, y=1400, w=704):
    fx(a, 440 if y > 500 else 660)

    def draw(d, z, c, tag, s):
        put(a + d, b, z, c, rf"\pos(540,{y})\fad(90,165)" + tag, s)

    rect = f"m 0 16 l 16 0 {w-16} 0 {w} 16 {w} 186 {w-16} 202 16 202 0 186"
    expand = r"\p1\fscx4\t(0,370,0.45,\fscx100)"
    draw(0, 1, ink, r"\alpha&H18&\blur1\shad6" + expand, rect)
    draw(0.02, 2, gold, r"\alpha&H68&\bord1.6\3c&H70CAFF&\1a&HFF&" + expand, rect)
    for sign in [-1, 1]:
        x = 540 + sign * (w // 2 - 58)
        put(
            a + 0.14,
            b,
            3,
            gold,
            rf"\move(540,{y},{x},{y},0,390)\fad(95,170)\p1\frz-125\t(0,510,\frz0)",
            star(0, 0, 21),
        )
        put(
            a + 0.12,
            b,
            3,
            gold,
            rf"\pos({540+sign*192},{y-53})\p1\fscx1\t(0,380,\fscx100)\fad(100,170)",
            "m 0 0 l 84 0 84 2 0 2",
        )
    put(
        a + 0.11,
        b,
        4,
        gold,
        rf"\move(540,{y-30},540,{y-53},0,240)\fs32\b1\fsp2\t(0,490,\fsp5)\fad(110,180)",
        label,
    )
    put(
        a + 0.19,
        b,
        4,
        white,
        rf"\move(540,{y+58},540,{y+22},0,260)\fnNoto Naskh Arabic\b1\fs134\fad(145,130)",
        urdu,
    )


block(0.15, 2.74, "TWO STORIES", "دو کہانیاں")
block(2.95, 6.44, "STORY  01", "پانچ بیٹے", 190)
block(15.55, 18.73, "STORY  02", "ایک قوم", 190)


def title(a, b, text, y=174, size=107):
    fx(a, 550)
    put(
        a,
        b,
        2,
        white,
        rf"\move(540,{y+24},540,{y},0,300)\fnLiberation Serif\fs{size}\i1\blur0.6\shad3\fsp1\t(0,{int(1000*(b-a))},\fsp6)\fad(220,240)",
        text,
    )
    for k in [-1, 1]:
        put(
            a + 0.1,
            b,
            1,
            gold,
            rf"\pos({540+k*149},{y+74})\p1\fscx1\t(0,420,0.5,\fscx100)\fad(150,180)",
            "m 0 0 l 248 0 248 3 0 3",
        )
    put(
        a + 0.12,
        b,
        3,
        gold,
        rf"\pos(540,{y+74})\p1\frz-150\t(0,740,\frz0)\fad(130,200)",
        star(0, 0, 21),
    )


def constellation(a, b, n=5, y=1400):
    fx(a, 330)
    for j in range(n):
        x = int(540 + (j - (n - 1) / 2) * 140)
        t = a + 0.105 * j
        if j:
            put(
                t - 0.06,
                b - 0.22,
                1,
                gold,
                rf"\pos({x-70},{y})\p1\fscx1\t(0,240,\fscx100)\fad(80,180)",
                "m 0 0 l 110 0 110 3 0 3",
            )
        for z, blur in [(2, 22), (3, 0)]:
            put(
                t,
                b,
                z,
                gold,
                rf"\pos({x},{y})\blur{blur}\p1\frz90\fscx5\fscy5\t(0,270,\frz0\fscx130\fscy130)\t(270,450,\fscx100\fscy100)\fad(70,260)",
                star(0, 0, 39),
            )


title(7, 10.8, "Unity")
title(23.72, 27.05, "1812", 176, 132)
block(39.93, 43.1, "UNITY", "اتحاد")
title(45.22, 47.94, "Five cities")
block(57.63, 60.61, "SHARED PROFIT", "مشترکہ منافع")
title(61.14, 65.13, "One family")
title(68.96, 72.48, "30 – 40 years")


def values(times, b, y=1410):
    for i, (a, eng, urdu) in enumerate(
        zip(times, ["UNITY", "FAITH", "DISCIPLINE"], ["اتحاد", "ایمان", "نظم و ضبط"])
    ):
        x = 282 + 258 * i
        fx(a, [440, 554, 659][i])
        put(
            a,
            b,
            2,
            ink,
            rf"\pos({x},{y})\fad(80,200)\p1\alpha&H15&\fscy3\t(0,300,\fscy100)\shad4",
            "m 0 0 l 236 0 236 184 0 184",
        )
        put(
            a + 0.06,
            b,
            3,
            gold,
            rf"\pos({x},{y-92})\fad(60,130)\p1\fscx2\t(0,340,\fscx100)",
            "m 0 0 l 236 0 236 5 0 5",
        )
        put(
            a + 0.12,
            b,
            4,
            white,
            rf"\move({x},{y+4},{x},{y-21},0,220)\fad(100,165)\fnNoto Naskh Arabic\b1\fs88",
            urdu,
        )
        put(a + 0.18, b, 4, gold, rf"\pos({x},{y+50})\fs28\b1\fsp2\fad(140,180)", eng)


values([92.1, 93, 93.8], 97.3)
title(99.9, 104.35, "One nation")
block(112.66, 116, "THE QUESTION", "ہم نے کیا کیا؟")
title(120.27, 122.64, "Faith")


def words(seq, b):
    for j, (a, text) in enumerate(seq):
        fx(a, 392 + 55 * j)
        y = 1380
        x = 540 + (2 * j - len(seq) + 1) * 133
        put(
            a,
            b,
            3,
            ink,
            rf"\pos({x},{y})\fad(90,130)\p1\fscx2\t(0,300,\fscx100)",
            "m 0 0 l 250 0 250 90 0 90",
        )
        put(
            a + 0.06,
            b,
            4,
            gold,
            rf"\move({x},{y+17},{x},{y},0,210)\fs38\b1\fad(120,160)",
            text,
        )


words([(122.76, "HONESTY"), (123.45, "JUSTICE"), (124.05, "MERIT")], 125.75)
title(129.52, 132.6, "The cost")
block(135.4, 139.7, "FREEDOM", "آزادی", 1400, 610)
for j, (t, text) in enumerate(
    [(143, "مہنگائی"), (143.97, "قرض"), (144.69, "بے روزگاری"), (145.62, "ناانصافی")]
):
    x = 540 + (j % 2 * 2 - 1) * 181
    y = 1320 + j // 2 * 129
    fx(t, 440 - 55 * j)
    put(
        t,
        148.67,
        2,
        ink,
        rf"\move({x},{y+28},{x},{y},0,210)\fad(125,180)\p1",
        "m 0 0 l 348 0 348 118 0 118",
    )
    put(
        t + 0.07,
        148.67,
        3,
        white,
        rf"\pos({x},{y-4})\fnNoto Naskh Arabic\fs110\b1\fad(125,200)",
        text,
    )
    put(
        t,
        148.67,
        4,
        "F09268",
        rf"\pos({x},{y+57})\fad(90,170)\p1\fscx1\t(0,390,\fscx100)",
        "m 0 0 l 348 0 348 4 0 4",
    )
title(149.94, 152.79, "Same mindset", 170, 92)
block(154.35, 158.13, "ONE FAMILY", "ایک نصیحت")
block(158.63, 162.55, "ONE NATION", "ایک قوم")
values([166.4, 166.92, 167.4], 169.88)
title(169.94, 172.75, "Pakistan")
title(173.16, 176.58, "100 years")
block(176.75, 179.92, "OUR CHOICE", "ہم نے کیا کیا؟")
mix()
