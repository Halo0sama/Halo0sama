"""Four miniature cover illustrations, in the palette of the original apps."""

from random import Random

from draw import circle, glow, grad, group, label, line, out, oval, path, spark, svg


def parcel():
    s = oval(0, 84, 102, 14, "url(#shadow)")
    s += line(
        "M-139 20C-124-33-101-18-119-1S-92 35-82-35S-25-102 8-92",
        "#ffbb78",
        2,
        0.9,
        'stroke-dasharray="6 6"',
    )
    s += path("M-91-39L-2-84L91-39V52L0 98L-91 52Z", "#ffce84")
    s += path("M-91-39L0 5V98L-91 52Z", "#f7944e")
    s += path("M0 5L91-39V52L0 98Z", "#cb5b31")
    s += path("M-61-54L-39-65L53-21V9L44 8L32 20V-10Z", "#ffe6b0")
    s += path("M32-10L53-21V9L44 8L32 20Z", "#eea861")
    s += line("M-91-39L0 5L91-39M0 5V98", "#fff6cb", 2, 0.72)
    s += line("M-45-16L44-61", "#a9542c", 1.5, 0.58)
    s += path("M-45-16L44-61L49-58L-40-13Z", "#ffefae", 'opacity=".52"')
    # Custom swallow stamp and a small routing label.
    s += group(
        "matrix(.89 .43 0 .89 -79 -17)",
        path("M4 50L25 29L17 11L41 25Q53 6 65 21L72 23L64 28Q60 52 29 52Z", "#fff5d5")
        + circle(55, 21, 2.4, "#bc6330"),
    )
    s += group(
        "matrix(1 -.49 0 1 38 52)",
        path("M-8-15H41V11H-8Z", "#ffe6bc")
        + "".join(
            path(f"M{i}-10v15h{w}v-15Z", "#8a4931")
            for i, w in [(0, 2), (4, 4), (10, 1), (14, 2), (20, 4), (27, 1), (30, 3)]
        ),
    )
    s += line("M-108 69L-74 86M-130 68L-111 77", "#ffb15d", 3, 0.63)
    return s


def voice():
    s = ""
    for r in [116, 99, 82]:
        s += circle(
            0,
            0,
            r,
            "none",
            f'stroke="#5bdacb" stroke-opacity="{(138 - r) / 90:.2f}" stroke-width="1.6"',
        )
    for i in range(60):
        s += group(
            f"rotate({i * 6})",
            line("M0-109V-102" if i % 5 == 0 else "M0-109V-106", "#87ffdf", 1.7, 0.79),
        )
    s += circle(0, 0, 72, "url(#orb)", 'stroke="#9dffea" stroke-width="2"')
    s += circle(0, 0, 62, "none", 'stroke="#fff" stroke-opacity=".32"')
    for i in range(-5, 6):
        h = [35, 20, 12, 23, 11, 5][abs(i)]
        s += line(f"M{i * 9} {-h}v{2 * h}", "#edfffc", 5, 1, 'stroke-linecap="round"')
    s += (
        circle(83, -54, 5, "#bcffef")
        + circle(-96, -65, 4, "#36c9bc")
        + circle(-58, 80, 3, "#affff3")
    )
    return s


def record():
    s = circle(0, 0, 110, "#160d32", 'stroke="#a892ef" stroke-width="1.6"')
    for a in range(0, 360, 180):
        s += group(
            f"rotate({a + 24})",
            path("M0 0L-49-96A108 108 0 0 1 39-101Z", "#8c69cd", 'opacity=".34"')
            + path("M0 0L-22-106A108 108 0 0 1 7-108Z", "#b08ede", 'opacity=".25"'),
        )
    for r in range(44, 109, 4):
        s += circle(
            0,
            0,
            r,
            "none",
            f'stroke="#c2a9ff" stroke-width="1.1" opacity="{0.45 if r % 16 else 0.16}"',
        )
    s += circle(0, 0, 39, "url(#label)") + circle(
        0, 0, 32, "none", 'stroke="#ffe3dd" stroke-opacity=".8"'
    )
    s += circle(0, 0, 6, "#21113d")
    s += path("M-12-15Q-2-24 13-15Q3-11-12-15", "#fff2fb")
    s += circle(97, -75, 21, "#514966", 'stroke="#f1d6ff" stroke-width="3"') + circle(
        97, -75, 9, "#eedfff"
    )
    s += line("M97-75L88 11L57 45", "#281833", 13, 0.74) + line(
        "M97-75L85 9L54 43", "#e5d6ff", 8
    )
    s += group(
        "translate(54 43) rotate(42)",
        path("M-11-12H11V19H-11Z", "#fff2f8")
        + path("M-8 19H8L5 25H-5Z", "#fa88b2")
        + line("M-6 6H6", "#645580", 3),
    )
    return s


def city():
    rng = Random(71)
    s = circle(22, -4, 101, "url(#sun)")
    for y in range(-30, 85, 12):
        s += line(f"M-79 {y}h201", "#ff9d91", 2, 0.6)
    # Topside skyline and suspended superstructure.
    for i in range(40):
        x = rng.randrange(-88, 93)
        y = -rng.randrange(11, 63)
        w = rng.choice([5, 8, 13])
        c = rng.choice(["#554362", "#65516e", "#946579"])
        s += path(f"M{x} 9V{y}h{w}V9Z", c)
        s += line(f"M{x} {y}h{w}", "#ffc594", 2)
    for x, y in [(-52, -69), (-11, -92), (34, -53), (62, -78)]:
        s += path(f"M{x - 7} 0V{y + 21}h4V{y}h6v21h5V0Z", "#382f52")
        s += line(f"M{x} {y}v-17m-6 15h12", "#362445", 2)
        s += circle(x, y - 17, 2, "#ff7659")
    for x in [-80, -51, -10, 5, 50, 71]:
        s += path(f"M{x} 22v99h13V22Z", "#33274c") + line(f"M{x} 47v79", "#cb8294", 3)
    for x in [-68, -31, 23, 54]:
        s += line(
            f"M{max(-76, x - 32)} 35q28 {rng.randint(80, 135)} 61 0", "#392448", 2
        )
    s += path("M-99-6H99V21H93V32H80V42H-78V34H-93V16H-99Z", "#302648")
    for i in range(-22, 23):
        s += line(f"M{i * 4} 3v{rng.randint(9, 26)}", "#88617e", 2, 0.65)
        if i % 4 == 0:
            s += path(f"M{i * 4} 4h6v4h-6Z", "#ffac7b")
    s += line("M-99-4H99M-83 30H83", "#e49a89", 2)
    for i in range(17):
        x = rng.choice([rng.randrange(-149, -44), rng.randrange(61, 110)])
        y = rng.randrange(50, 112)
        s += path(f"M{x} {y}h20v-4h30v4h25v4h-75Z", "#ffcdba", 'opacity=".66"')
    return s


works = [
    (
        "express",
        "ExpressAssistant",
        "云雀 · 快递助手",
        "ANDROID  /  KOTLIN",
        "#ffac65",
        "#281a21",
        "#5f2e26",
        "#fff1df",
        "#ffd399",
        parcel,
    ),
    (
        "voice",
        "Yunque Voice",
        "云雀 · 私人助理",
        "ANDROID  /  AI",
        "#62efcf",
        "#082126",
        "#075551",
        "#e0fff8",
        "#9af0dc",
        voice,
    ),
    (
        "listen",
        "PureListen",
        "净听 · 无损独占播放",
        "macOS  /  SWIFT",
        "#d5a7ff",
        "#19172e",
        "#402e6c",
        "#f3ecff",
        "#d9c0ff",
        record,
    ),
    (
        "pebbles",
        "Five Pebbles",
        "8,001 格高的巨构",
        "MINECRAFT  /  C",
        "#ff9b99",
        "#211a30",
        "#764564",
        "#ffedf0",
        "#ffb4a0",
        city,
    ),
]


def card(item, day):
    key, title, cn, platform, accent, left, right, paper, edge, art = item
    ink = left if day else "#fff"
    muted = right if day else paper
    tint = right if day else accent
    s = grad(
        "bg",
        [
            paper if day else left,
            (0.45, paper if day else left, 1),
            edge if day else right,
        ],
        "0 0 1 .25",
    )
    s += grad("label", ["#ffbfbb", "#bf7bee"], "0 0 1 .8") + grad(
        "orb", ["#5bf0c4", "#087f82", "#0a535c"], "0 0 .4 1"
    )
    s += (
        grad("sun", ["#fff0c8", "#ffa07d", "#dd6581"])
        + glow("light", accent, 0.58)
        + glow("shadow", left, 0.55)
    )
    s += path("M0 0H540V252H0Z", "url(#bg)")
    s += group(
        "translate(420 126)", circle(0, 0, 158, "url(#light)") + art(), 'class="art"'
    )
    for x, y, r in [(324, 41, 8), (519, 74, 6), (288, 195, 6), (507, 217, 8)]:
        s += spark(x, y, r, "#fff")
    s += label(29, 55, platform, 17, tint, 600, 1.4, 'class="m tag"')
    s += label(
        27, 119, title, 31 if key == "express" else 36, ink, 700, -0.9, 'class="name"'
    )
    s += label(29, 160, cn, 23, muted, 500, 0.1, 'class="desc"')
    s += group(
        "translate(30 197)",
        line("M0 14L16-2M2-2H16V12", tint, 3)
        + label(31, 15, "SOURCE", 17, tint, 600, 1.9, 'class="m"'),
        'class="src"',
    )
    compact = {
        "express": ("快递助手", "多平台查件"),
        "voice": ("云雀助理", "对话与记忆"),
        "listen": ("净听", "无损播放"),
        "pebbles": ("五块卵石", "8,001 格高"),
    }
    main, sub = compact[key]
    s += group(
        "translate(28 0)",
        label(0, 111, main, 51, ink, 650)
        + label(0, 170, sub, 37, muted, 500)
        + line("M0 220L24 196M0 196H24V220", tint, 5),
        'class="small"',
    )
    return svg(
        title + " • " + cn,
        540,
        252,
        s,
        20,
        """
.small {display:none}
@media (max-width:269px) {
  .name,.desc,.tag,.src{display:none}
  .small{display:inline}
}
""",
    )


if __name__ == "__main__":
    for theme in ["dark", "light"]:
        for item in works:
            (out / f"card-{item[0]}-{theme}.svg").write_text(
                card(item, theme == "light")
            )
