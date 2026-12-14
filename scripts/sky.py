"""Two skies, the same flight. The mountain profiles use midpoint displacement."""

import itertools
from math import exp, sin
from random import Random

from draw import (
    circle,
    glow,
    grad,
    group,
    label,
    line,
    out,
    oval,
    path,
    spark,
    stars,
    svg,
)

motion = """
@media (max-width:540px) {
  .m{font-size:24px;letter-spacing:0;transform:translateY(-12px)}
  .slogan{font-size:39px}
  .who{font-size:103px}
}
@keyframes glide{50%{transform:translateY(-7px)}}
@keyframes pulse{50%{opacity:.24}}
@keyframes sweep{to{stroke-dashoffset:-860}}
@keyframes beat{50%{transform:scaleY(.36)}}
.bird{animation:glide 7s ease-in-out infinite}
.twinkle{animation:pulse 4s ease-in-out infinite}
.trail{animation:sweep 14s linear infinite}
.bar{animation:beat 2.4s ease-in-out infinite}
"""


def bird(day):
    # Wing tips, primary folds, tail, then the light catching the breast.
    colors = (
        [
            "#3977be",
            "#63bced",
            "#1855af",
            "#174693",
            "#2077c7",
            "#79daff",
            "#dafaff",
            "#3075d0",
            "#8acbff",
            "#ecffff",
        ]
        if day
        else [
            "#557ae7",
            "#9deaff",
            "#365ac3",
            "#4279de",
            "#6bccff",
            "#cffbff",
            "#ffffff",
            "#529bea",
            "#b1f1ff",
            "#ffffff",
        ]
    )
    faces = [
        "M-29 19L-34-74L28-1Z",
        "M-34-74L46-10L28 6Z",
        "M-22 11L-119 83L-26 54L41 5Z",
        "M-13 24L-79 88L5 46L62 0Z",
        "M-17 28L-96-54L22 1Z",
        "M-6 18L-129-103L31-19Z",
        "M-129-103L-29-34L31-19Z",
        "M-6 18L31-19L14 19L-52 55Z",
        "M-52 55L29-3L67-35L97-31L116-18L78-13L32 29Z",
        "M-52 55L32 29L78-13L53 15L19 39Z",
    ]
    s = "".join(path(d, c) for d, c in zip(faces, colors))
    s += path("M67-35L96-37L116-18L88-26L53-15L29-3Z", "#fff")
    s += path("M96-37L131-23L116-18Z", "#ffbd77" if day else "#ffda96")
    s += path("M53-15L88-26L78-13L32 29Z", "#fff", 'opacity=".56"')
    s += path("M83-30L92-31L86-26Z", "#12335a")
    return group("translate(841 153) rotate(-7)", s)


def ridge(knots, seed, rough, color):
    rng = Random(seed)

    def subdivide(x, y, u, v, a):
        if u - x < 5:
            return f"L{u} {v}"
        mid = (x + u) // 2
        z = round((y + v) / 2 + rng.uniform(-a, a))
        return subdivide(x, y, mid, z, a * 0.58) + subdivide(mid, z, u, v, a * 0.58)

    d = "M0 350"
    for (x, y), (u, v) in itertools.pairwise(knots):
        d += f"L{x} {y}" + subdivide(x, y, u, v, rough)
    return path(d + "V350Z", color)


def banner(day, animate=True):
    sky = (
        ["#62a9eb", "#aadfff", "#ffebca", "#edb1af"]
        if day
        else ["#060d26", "#133267", "#457fca", "#fbad9b"]
    )
    fade = (
        ["#d7eeff", "#d7eeff", "#c6e7ff"] if day else ["#080e26", "#0b1432", "#10234c"]
    )
    ink, secondary, accent = (
        ("#0a2856", "#244e78", "#1467a0") if day else ("#f3fbff", "#c1dcff", "#7cdeff")
    )
    terrain = (
        ["#b8b9dc", "#8ba4ce", "#537ab3", "#234980"]
        if day
        else ["#59699e", "#313f76", "#172b55", "#09152f"]
    )
    s = grad("sky", sky) + glow("dawn", "#fff3bd" if day else "#ffa380", 0.94)
    s += grad(
        "fade",
        [
            (0, fade[0], 1),
            (0.27, fade[1], 0.98),
            (0.59, fade[2], 0.45),
            (0.82, fade[2], 0),
        ],
        "0 0 1 0",
    )
    s += glow("halo", "#fff" if day else "#72e6ff", 0.74)
    s += grad(
        "planet",
        [
            (0, "#fff", 0.94 if day else 0.42),
            (0.55, "#fffcff" if day else "#90dcff", 0.25),
            (1, "#b0efff", 0.04),
        ],
        ".25 0 .65 1",
    )
    s += path("M0 0H1120V345H0Z", "url(#sky)") + oval(837, 295, 405, 172, "url(#dawn)")
    s += circle(837, 151, 195, "url(#halo)", 'opacity=".47"')
    s += circle(837, 151, 104, "url(#planet)", 'stroke="#f1faff" stroke-opacity=".54"')
    for i in range(7):
        s += line(f"M{739 + i * 4} {185 + i * 7}h{192 - i * 8}", "#fff", 1, 0.13)
    rng = Random(130)
    # Wind-swept cirrus above the horizon.
    for i in range(52):
        x, y = rng.randrange(420, 1150), rng.randrange(207, 279)
        s += path(
            f"M{x} {y}l{rng.randrange(18, 116)} -2l{rng.randrange(-42, 14)} 3Z",
            "#fff4df",
            f'opacity="{rng.choice([0.11, 0.18, 0.32])}"',
        )
    s += path("M0 0H1120V345H0Z", "url(#fade)")
    s += stars(141, 114, 1120, 244)
    for i, (x, y, r) in enumerate(
        [
            (77, 43, 6),
            (548, 143, 7),
            (996, 90, 10),
            (468, 61, 5),
            (623, 215, 9),
            (912, 59, 5),
            (681, 82, 4),
            (976, 182, 5),
            (366, 267, 4),
        ]
    ):
        s += group(
            "",
            circle(x, y, r * 2.1, "url(#halo)") + spark(x, y, r),
            'class="twinkle" style="animation-delay:-%ss"' % (i * 0.7),
        )
    # Two ellipses tilted in opposite directions and a climbing signal.
    for rot, rx, ry in [(-16, 276, 70), (18, 224, 96), (-16, 314, 90)]:
        s += oval(
            837,
            151,
            rx,
            ry,
            "none",
            f'transform="rotate({rot} 837 151)" stroke="#fff" stroke-width="1.3" stroke-opacity="{0.29 if rx != 276 else 0.72}"',
        )
    s += circle(1056, 53, 5, "#fff3c2") + circle(1056, 53, 18, "url(#halo)")
    for d in ["M654 40l-85 45", "M1089 103l-72 44", "M517 216l-52 27"]:
        s += line(d, "#fff", 1, 0.55)
    for i in range(4):
        d = f"M338 {268 + i * 0.45}C480 {269 + i * 7} 541 {295 - i * 10} 764 {218 + i * 4}"
        s += line(d, "#fff" if day else "#a6edff", 1.4, 0.66 - i * 0.125)
        if not i:
            s += line(d, "#fff", 3, 1, 'class="trail" stroke-dasharray="26 404"')
    # A waveform turns into the flight trail.
    for i in range(70):
        x = 60 + 4 * i
        height = 1.3 + (0.23 + abs(sin(i * 2.3)) * 0.77) * (
            20 * exp(-(((i - 13) / 5) ** 2))
            + 11 * exp(-(((i - 28) / 4) ** 2))
            + 22 * exp(-(((i - 42) / 5) ** 2))
            + 7 * exp(-(((i - 54) / 4) ** 2))
        )
        s += group(
            f"translate({x} 268)",
            line(
                f"M0 {-height:.1f}V{height:.1f}",
                accent,
                2.3,
                0.94,
                f'stroke-linecap="round" class="bar" style="animation-delay:-{(i * 0.18) % 2.4:.2f}s"',
            ),
        )
    s += ridge(
        [
            (0, 324),
            (402, 311),
            (551, 259),
            (631, 282),
            (697, 249),
            (775, 277),
            (912, 243),
            (962, 258),
            (1120, 208),
        ],
        7,
        14,
        terrain[0],
    )
    s += ridge(
        [
            (0, 287),
            (163, 325),
            (442, 316),
            (603, 294),
            (691, 310),
            (857, 265),
            (929, 289),
            (1021, 230),
            (1120, 257),
        ],
        5,
        16,
        terrain[1],
    )
    s += ridge(
        [
            (0, 306),
            (179, 341),
            (328, 306),
            (482, 339),
            (668, 299),
            (746, 314),
            (865, 290),
            (920, 299),
            (1044, 263),
            (1120, 203),
        ],
        45,
        10,
        terrain[2],
    )
    s += ridge(
        [
            (0, 315),
            (98, 329),
            (172, 351),
            (437, 337),
            (600, 355),
            (753, 317),
            (817, 325),
            (939, 306),
            (1046, 274),
            (1120, 258),
        ],
        4,
        8,
        terrain[3],
    )
    # Tiny antenna array with red obstruction lights.
    for x, y, h in [(1024, 286, 39), (1040, 285, 65), (1051, 278, 25)]:
        s += path(f"M{x - 3} {y}l3 -{h}l3 {h}Z", terrain[3]) + line(
            f"M{x - 5} {y - h + 14}h10m-8 5h6", terrain[3], 2
        )
        s += circle(x, y - h, 2, "#ff7658", 'class="twinkle"')
    s += f'<g class="bird">{bird(day)}</g>'
    s += label(
        55,
        94,
        "ANDROID   /   macOS   /   AUDIO   /   AI",
        18,
        accent,
        600,
        2.1,
        'class="m"',
    )
    s += label(50, 178, "Halo0sama", 92, ink, 700, -1.7, 'class="who"')
    s += label(
        56, 226, "Engineering never lies.", 30, secondary, 450, 0.32, 'class="slogan"'
    )
    return svg(
        "Halo0sama • Engineering never lies.",
        1120,
        345,
        s,
        24,
        motion if animate else motion.split("@keyframes", 1)[0],
    )


if __name__ == "__main__":
    for theme in ["light", "dark"]:
        (out / f"flight-{theme}.svg").write_text(banner(theme == "light"))
        (out / f"flight-still-{theme}.svg").write_text(
            banner(theme == "light", animate=False)
        )
