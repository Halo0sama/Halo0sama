"""A pixel skylark turns a trail of square lights into an equalizer."""

from math import exp, sin

from draw import circle, grad, group, label, line, out, path, stars, svg

css = """
@media (max-width:540px) {
  .invitation{font-size:50px;letter-spacing:-1px}
  .caption{font-size:38px}
  .pixels{transform:translate(237px,0) scale(.75,1)}
}
@keyframes hop{0%,100%{transform:translate(0,0)}50%{transform:translate(0,-8px)}}
@keyframes fly{0%{transform:translateX(-168px)}100%{transform:translateX(183px)}}
@keyframes turn{0%,49.99%,100%{transform:scaleX(1)}50%,99.99%{transform:scaleX(-1)}}
.direction{transform-origin:34px 22px;animation:turn 24s steps(1,end) infinite}
@keyframes wake{0%,100%{opacity:.28}15%,37%{opacity:1}65%{opacity:.42}}
.flock{animation:fly 12s ease-in-out infinite alternate}
.sprite{animation:hop 2.2s steps(5) infinite}
.wave{animation:wake 12s ease-in-out infinite alternate}
"""


def pixel_bird():
    # Each letter maps to one pixel on an 18 by 13 sprite.
    rows = [
        "  bb              ",
        "  bwb             ",
        "  bwwb    bbbb    ",
        "  bwwwb  bwwwwb   ",
        "  bcwwwbbwwwkwb   ",
        "   bcwwwwwwwwwbyy ",
        "    bccwwwwwwwby  ",
        "   bbcwwwwwwwb    ",
        " bbcwwwwwwwwb     ",
        "bcccccccccbb      ",
        "bbbbbbbbbb        ",
    ]
    palette = {
        "b": "#193460",
        "w": "#fff",
        "c": "#70e4fe",
        "k": "#101632",
        "y": "#ffbd60",
    }
    pixels = "".join(
        path(f"M{i * 4} {j * 4}h4v4h-4Z", palette[p])
        for j, row in enumerate(rows)
        for i, p in enumerate(row)
        if p != " "
    )
    return group(
        "translate(740 16)",
        f'<g class="flock"><g class="sprite"><g class="direction">{pixels}</g></g></g>',
    )


def portfolio(day, animate=True):
    s = grad(
        "dusk",
        ["#caebff", "#dcf5ff", "#bfcaff"] if day else ["#0e1e43", "#123155", "#352962"],
        "0 0 1 .15",
    )
    s += path("M0 0H1120V138H0Z", "url(#dusk)") + group(
        "translate(452 0)", stars(1, 50, 650, 92)
    )
    ink = "#122f5d" if day else "#f2faff"
    sub = "#275d8a" if day else "#98cdfb"
    s += label(
        40, 60, "Explore the portfolio", 39, ink, 700, -0.8, 'class="invitation"'
    )
    s += label(42, 111, "30 件作品  /  4 个方向", 28, sub, 500, 0.4, 'class="caption"')
    s += '<g class="pixels">'
    c = ["#6097dc", "#1084a9", "#665ed3"] if day else ["#70ddff", "#69f4d3", "#c6a2ff"]
    for i in range(43):
        n = (
            round(1 + 2 * abs(sin(i * 0.48)) * (1 + exp(-(((i - 19) / 4) ** 2))))
            if i < 39
            else 1
        )
        p = ""
        for j in range(7):
            active = abs(j - 3) < n
            p += path(
                f"M{510 + i * 11} {54 + j * 11}h8v8h-8Z",
                c[i // 15],
                f'opacity="{1 if active else 0.15}"',
            )
        s += f'<g class="wave" style="animation-delay:{(i - 42) * 0.235:.2f}s">{p}</g>'
    s += pixel_bird() + "</g>"
    s += circle(1047, 69, 35, ink) + line(
        "M1034 82L1060 56M1034 56H1060V82", "#daefff" if day else "#152852", 4
    )
    return svg(
        "Explore the portfolio • 30 件作品，4 个方向",
        1120,
        138,
        s,
        20,
        css if animate else css.split("@keyframes", 1)[0],
    )


if __name__ == "__main__":
    for theme in ["light", "dark"]:
        (out / f"portfolio-{theme}.svg").write_text(portfolio(theme == "light"))
        (out / f"portfolio-still-{theme}.svg").write_text(
            portfolio(theme == "light", animate=False)
        )
