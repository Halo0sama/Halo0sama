"""Small, dependency-free vector primitives. Coordinates are in artwork units."""

from html import escape
from pathlib import Path
from random import Random

out = Path(__file__).resolve().parents[1] / "assets"
out.mkdir(exist_ok=True)


def svg(title, w, h, body, r=22, css=""):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img">
<title>{escape(title)}</title>
<style>
text{{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Arial,"PingFang SC","Microsoft YaHei",sans-serif}}
.m{{font-family:ui-monospace,"SFMono-Regular",Consolas,"Liberation Mono",monospace}}
{css}
@media(prefers-reduced-motion:reduce){{*{{animation:none!important}}}}
</style>
<clipPath id="frame"><rect width="{w}" height="{h}" rx="{r}"/></clipPath>
<g clip-path="url(#frame)">
{body}
</g></svg>
'''


def grad(name, colors, axis="0 0 0 1"):
    if axis == "r":
        tag, attrs = "radialGradient", ""
    else:
        tag = "linearGradient"
        attrs = " ".join(
            f'{k}="{v}"' for k, v in zip(("x1", "y1", "x2", "y2"), axis.split())
        )
    stops = ""
    for i, c in enumerate(colors):
        offset, col, alpha = (
            c if isinstance(c, tuple) else (round(i / (len(colors) - 1), 3), c, 1)
        )
        stops += f'<stop offset="{offset}" stop-color="{col}" stop-opacity="{alpha}"/>'
    return f'<{tag} id="{name}" {attrs}>{stops}</{tag}>\n'


def glow(name, color, alpha=1):
    return grad(name, [(0, color, alpha), (1, color, 0)], "r")


def path(d, fill="none", extra=""):
    return f'<path d="{d}" fill="{fill}" {extra}/>\n'


def line(d, color, width=1, opacity=1, extra=""):
    return path(
        d,
        "none",
        f'stroke="{color}" stroke-width="{width}" opacity="{opacity}" {extra}',
    )


def circle(x, y, r, fill, extra=""):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" {extra}/>'


def oval(x, y, rx, ry, fill, extra=""):
    return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{fill}" {extra}/>'


def label(x, y, s, size, fill, weight=500, ls=0, extra=""):
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" letter-spacing="{ls}" fill="{fill}" {extra}>{escape(s)}</text>\n'


def group(transform, items, extra=""):
    return f'<g transform="{transform}" {extra}>\n{items}</g>\n'


def spark(x, y, r, c="#fff"):
    return group(
        f"translate({x} {y}) scale({r})",
        path("M0-1Q.045-.06.76 0Q.045.06 0 1Q-.045.06-.76 0Q-.045-.06 0-1", c),
    )


def stars(seed, n, w, h, c="#fff"):
    rng = Random(seed)
    return "".join(
        circle(
            rng.randrange(w),
            rng.randrange(h),
            rng.choice([0.6, 0.8, 1, 1.4]),
            c,
            f'opacity="{rng.randrange(2, 9) / 10}"',
        )
        for _ in range(n)
    )
