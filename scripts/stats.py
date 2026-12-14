"""Public, non-fork repositories only. No private data or external badge servers."""

from collections import Counter
from json import dumps, loads
from os import environ
from urllib.request import Request, urlopen

from draw import circle, group, label, line, out, path, svg

OWNER = "Halo0sama"


def query(document, **variables):
    payload = dumps({"query": document, "variables": variables}).encode()
    req = Request(
        "https://api.github.com/graphql",
        payload,
        headers={
            "Authorization": "Bearer " + environ["GITHUB_TOKEN"],
            "Content-Type": "application/json",
            "User-Agent": "profile-artwork",
        },
    )
    with urlopen(req, timeout=45) as response:
        result = loads(response.read())
    if result.get("errors"):
        raise RuntimeError(result["errors"])
    return result["data"]["user"]


def collect():
    uid = query("query($name:String!){user(login:$name){id}}", name=OWNER)["id"]
    repos = []
    after = None
    while True:
        page = query(
            """query($name:String!,$author:ID!,$after:String){
          user(login:$name){
            repositories(first:40,after:$after,privacy:PUBLIC,isFork:false,ownerAffiliations:OWNER){
              pageInfo{hasNextPage endCursor}
              nodes{
                name stargazerCount primaryLanguage{name}
                defaultBranchRef{target{... on Commit{history(author:{id:$author}){totalCount}}}}
              }
            }
          }
        }""",
            name=OWNER,
            author=uid,
            after=after,
        )["repositories"]
        repos.extend(r for r in page["nodes"] if r["name"].lower() != OWNER.lower())
        if not page["pageInfo"]["hasNextPage"]:
            break
        after = page["pageInfo"]["endCursor"]
    stars = sum(r["stargazerCount"] for r in repos)
    commits = sum(
        r["defaultBranchRef"]["target"]["history"]["totalCount"]
        for r in repos
        if r["defaultBranchRef"]
    )
    counts = Counter((r["primaryLanguage"] or {}).get("name", "Other") for r in repos)
    print(f"{len(repos)} public sources, {stars} stars, {commits} commits, {counts}")
    return (stars, len(repos), commits, counts)


def panel(stars, repos, commits, counts, day):
    ink, muted, bg = (
        ("#162d4d", "#385878", "#eef5fd") if day else ("#edf7ff", "#acc2e0", "#101c31")
    )
    s = path("M0 0H1120V220H0Z", bg)
    icons = [
        "M0-18L5-6L18-5L8 4L11 17L0 10L-11 17L-8 4L-18-5L-5-6Z",
        "M-13 13V-12Q-13-17-8-17H13V11H-8Q-13 11-13 16H13M-5-10V1",
        "M-20 0H-10M10 0H20M10 0A10 10 0 1 1-10 0A10 10 0 1 1 10 0",
    ]
    data = [("Stars", stars), ("Repositories", repos), ("Commits", commits)]
    for i, (name, value) in enumerate(data):
        x = [66, 386, 808][i]
        s += group(
            f"translate({x} 60)",
            line(
                icons[i],
                ["#c1790a", "#197d72", "#436be2"][i]
                if day
                else ["#ffce7b", "#72e9cc", "#8bb6ff"][i],
                3,
                1,
                'stroke-linejoin="round"',
            ),
        )
        s += label(x + 38, 74, str(value), 42, ink, 700, -1, 'class="long"')
        s += label(
            x + 53 + len(str(value)) * 24, 72, name, 24, muted, 500, 0, 'class="long"'
        )
        s += label(x + 38, 81, str(value), 60, ink, 700, -1, 'class="short"')
        s += label(
            x + 53 + len(str(value)) * 35,
            78,
            ["星标", "仓库", "提交"][i],
            38,
            muted,
            500,
            0,
            'class="short"',
        )
    s += line("M318 38V83M733 38V83", muted, 2, 0.22)
    palette = ["#9c77ec", "#e2875a", "#488fdb", "#24b593", "#f16881", "#899bb3"]
    languages = sorted(
        ((k, v) for k, v in counts.items() if k != "Other"),
        key=lambda pair: (-pair[1], pair[0]),
    )[:5]
    other = repos - sum(v for k, v in languages)
    if other:
        languages.append(("Other", other))
    x = 42
    unit = 1040 / repos
    cursor = 0
    for i, (lang, n) in enumerate(languages):
        w = n * unit
        s += f'<rect x="{x:.1f}" y="117" width="{w - 4:.1f}" height="14" fill="{palette[i]}" rx="4"/>'
        x += w
        slot = 1040 / sum(len(l) + 7 for l, v in languages)
        xx = round(49 + cursor * slot)
        s += circle(xx, 174, 7, palette[i]) + label(
            xx + 15, 182, f"{lang} {n}", 25, ink, 500
        )
        cursor += len(lang) + 7
    return svg(
        f"{stars} stars • {repos} public sources • {commits} commits. Primary languages by repository.",
        1120,
        220,
        s,
        20,
        """
.short{display:none}
@media(max-width:560px){
 .long{display:none}
 .short{display:inline}
}
""",
    )


if __name__ == "__main__":
    data = collect()
    for theme in ["dark", "light"]:
        (out / f"stats-{theme}.svg").write_text(panel(*data, theme == "light"))
