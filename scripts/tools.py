"""Six tiny language marks drawn on a shared 64-unit grid."""

from draw import circle, grad, group, label, line, out, path, svg


def toolbox(day):
    ink = "#1d3554" if day else "#e5f0ff"
    muted = "#385777" if day else "#aac0dc"
    blue = "#2464a9" if day else "#81c9ff"
    orange = "#f77935" if day else "#ff9159"
    kotlin = grad("k", ["#fe805e", "#cb40db", "#7164ff"], "1 0 0 1") + path(
        "M4 5H61L33 32L61 59H4Z", "url(#k)"
    )
    java = line(
        "M10 32Q12 54 28 54H33Q48 54 49 32ZM49 35C63 30 59 46 46 45M8 60H52", blue, 4
    )
    java += line("M25 26C11 13 38 14 31 1M35 26C27 21 44 17 42 10", orange, 4)
    swift = path(
        "M3 41Q18 56 35 44Q21 35 7 12L32 32L15 9L43 30Q48 22 38 3Q58 16 54 40Q62 47 60 59Q53 49 45 53Q20 67 3 41Z",
        orange,
    )
    ts = path("M4 4H60V60H4Z", "#3178c6") + line(
        "M12 31H31M22 31V54M52 34C49 27 34 29 37 37C38 41 52 41 51 49C50 56 36 54 35 50",
        "#fff",
        4.8,
    )
    snake = path(
        "M31 4Q18 4 18 10V18H33V21H11Q2 21 2 33Q2 45 11 45H15V40Q15 30 26 30H39Q46 30 46 22V11Q46 4 31 4Z",
        "currentColor",
    ) + circle(24, 11, 2.7, "white")
    python = group("", snake, 'color="#387cba"') + group(
        "rotate(180 32 32)", snake, 'color="#f7c343"'
    )
    c = (
        path("M32 1L60 17V48L32 63L4 48V17Z", "#5183bd")
        + path("M4 48L60 17V48L32 63Z", "#26558f")
        + line("M46 24A16 16 0 1 0 46 40", "#fff", 8)
    )
    s = ""
    for i, (name, mark) in enumerate(
        zip(
            ["Kotlin", "Java", "Swift", "TypeScript", "Python", "C"],
            [kotlin, java, swift, ts, python, c],
        )
    ):
        x = 95 + 186 * i
        s += group(
            f"translate({x} 39)", group("translate(-32 -32)", mark, 'class="mark"')
        )
        s += label(
            x, 108, name, 27, ink, 600, -0.4, 'text-anchor="middle" class="lang"'
        )
    s += line("M25 135H1095", muted, 1.4, 0.35, 'class="detail"')
    for x, name in zip(
        [136, 391, 568, 748, 976],
        ["Jetpack Compose", "Shizuku", "Core Audio", "Astro", "GitHub Actions"],
    ):
        s += label(
            x, 181, name, 25, muted, 500, 0, 'text-anchor="middle" class="detail"'
        )
    return svg(
        "Kotlin, Java, Swift, TypeScript, Python, C • Jetpack Compose, Shizuku, Core Audio, Astro, GitHub Actions",
        1120,
        195,
        s,
        0,
        """
@media(max-width:560px){
  .detail{display:none}
  .mark{transform:translate(-54px,-30px) scale(1.7)}
  .lang{font-size:36px;transform:translateY(63px);letter-spacing:-1px}
}
""",
    )


if __name__ == "__main__":
    for theme in ["light", "dark"]:
        (out / f"tools-{theme}.svg").write_text(toolbox(theme == "light"))
