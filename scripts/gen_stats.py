"""Generate dist/stats.svg (streaks, 12-month heatmap) and dist/languages.svg.

Runs inside GitHub Actions. Needs GH_TOKEN (the default github.token works;
a personal token in secrets.GH_PAT also counts private contributions).
Usage: python scripts/gen_stats.py <github-username> [--fake]
"""
import datetime as dt
import json
import os
import random
import sys
import urllib.request

QUERY = """
query($login: String!) {
  user(login: $login) {
    contributionsCollection {
      contributionCalendar {
        totalContributions
        weeks { contributionDays { date contributionCount } }
      }
    }
  }
}
"""

LANG_QUERY = """
query($login: String!) {
  user(login: $login) {
    repositories(first: 100, ownerAffiliations: OWNER, isFork: false, privacy: PUBLIC) {
      nodes { languages(first: 20) { edges { size node { name color } } } }
    }
  }
}
"""

# markup and notebooks are mostly generated output, not hand-written code
SKIP_LANGS = {"Jupyter Notebook", "HTML", "CSS"}

COLORS = ["#161b22", "#0e4429", "#006d32", "#26a641", "#39d353"]


def graphql(query, login):
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": query, "variables": {"login": login}}).encode(),
        headers={
            "Authorization": f"bearer {os.environ['GH_TOKEN']}",
            "Content-Type": "application/json",
        },
    )
    with urllib.request.urlopen(req) as r:
        data = json.load(r)
    if "errors" in data:
        sys.exit(f"GitHub API error: {data['errors']}")
    return data["data"]["user"]


def fetch(login):
    cal = graphql(QUERY, login)["contributionsCollection"]["contributionCalendar"]
    return [[(d["date"], d["contributionCount"]) for d in w["contributionDays"]] for w in cal["weeks"]]


def fetch_langs(login):
    repos = graphql(LANG_QUERY, login)["repositories"]["nodes"]
    return [
        {(e["node"]["name"], e["node"]["color"] or "#8b949e"): e["size"] for e in r["languages"]["edges"]}
        for r in repos
    ]


def render_langs(repos, top=6):
    # every repo weighs the same, so one repo with bundled libraries cannot take over
    shares = {}
    for repo in repos:
        code = {k: v for k, v in repo.items() if k[0] not in SKIP_LANGS}
        size = sum(code.values())
        for key, v in code.items():
            shares[key] = shares.get(key, 0) + v / size
    langs = sorted(((n, c, v) for (n, c), v in shares.items()), key=lambda l: -l[2])
    total = sum(v for _, _, v in langs) or 1
    shown = langs[:top]
    height = 76 + 28 * len(shown)
    rows = []
    for i, (name, color, size) in enumerate(shown):
        y = 70 + i * 28
        pct = 100 * size / total
        rows.append(
            f'<text x="32" y="{y + 10}" class="n">{name}</text>'
            f'<rect x="190" y="{y}" width="600" height="12" rx="6" fill="#161b22"/>'
            f'<rect class="bar" x="190" y="{y}" width="{max(6, 6 * pct):.1f}" height="12" rx="6" fill="{color}" '
            f'style="animation-delay:{i * 0.1:.1f}s"/>'
            f'<text x="868" y="{y + 10}" class="p" text-anchor="end">{pct:.1f}%</text>'
        )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 {height}" width="900" height="{height}">
  <style>
    text {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; }}
    .t {{ font-size: 15px; font-weight: 700; fill: #e6edf3; }}
    .u {{ font-size: 11px; fill: #8b949e; }}
    .n {{ font-size: 13px; fill: #e6edf3; }}
    .p {{ font-size: 12px; fill: #8b949e; }}
    .bar {{ transform-box: fill-box; transform-origin: left; animation: grow .8s ease-out both; }}
    @keyframes grow {{ from {{ transform: scaleX(0) }} }}
    @media (prefers-reduced-motion: reduce) {{ .bar {{ animation: none }} }}
  </style>
  <rect x=".5" y=".5" width="899" height="{height - 1}" rx="12" fill="#0d1117" stroke="#30363d"/>
  <text x="32" y="38" class="t">languages · public repos</text>
  <text x="868" y="38" class="u" text-anchor="end">average share per repo</text>
  {''.join(rows)}
</svg>
"""


def fake():
    start = dt.date.today() - dt.timedelta(days=364)
    start -= dt.timedelta(days=(start.weekday() + 1) % 7)  # back to Sunday
    weeks, day = [], start
    while day <= dt.date.today():
        week = []
        for _ in range(7):
            if day > dt.date.today():
                break
            n = random.choice([0, 0, 0, 1, 2, 4, 7]) if day.month in (7, 8, 11, 12) else random.choice([0] * 8 + [1, 3])
            week.append((day.isoformat(), n))
            day += dt.timedelta(days=1)
        weeks.append(week)
    return weeks


def streaks(days):
    counts = [c for _, c in days]
    longest = run = 0
    for c in counts:
        run = run + 1 if c else 0
        longest = max(longest, run)
    current = 0
    i = len(counts) - 1
    if i >= 0 and counts[i] == 0:  # today not done yet, keep yesterday's streak alive
        i -= 1
    while i >= 0 and counts[i]:
        current += 1
        i -= 1
    return current, longest


def level(c, mx):
    if c == 0:
        return 0
    return min(4, 1 + int(3 * c / max(mx, 1)))


def render(weeks):
    days = [d for w in weeks for d in w]
    total = sum(c for _, c in days)
    active = sum(1 for _, c in days if c)
    current, longest = streaks(days)
    mx = max((c for _, c in days), default=0)

    cell, gap, x0, y0 = 12, 3, 60, 118
    parts = []
    month_seen = None
    for wi, week in enumerate(weeks):
        x = x0 + wi * (cell + gap)
        first = dt.date.fromisoformat(week[0][0])
        if first.month != month_seen and first.day <= 7:
            month_seen = first.month
            parts.append(f'<text x="{x}" y="{y0 - 8}" class="m">{first.strftime("%b")}</text>')
        for date, c in week:
            wd = (dt.date.fromisoformat(date).weekday() + 1) % 7
            y = y0 + wd * (cell + gap)
            parts.append(
                f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="2.5" fill="{COLORS[level(c, mx)]}" '
                f'style="animation-delay:{wi * 0.018:.3f}s"><title>{date}: {c}</title></rect>'
            )

    def stat(x, value, label, accent=False):
        cls = "big acc" if accent else "big"
        return f'<text x="{x}" y="72" class="{cls}">{value}</text><text x="{x}" y="92" class="lab">{label}</text>'

    width = max(900, x0 + len(weeks) * (cell + gap) + 30)
    updated = dt.datetime.now(dt.timezone.utc) + dt.timedelta(hours=7)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} 240" width="{width}" height="240">
  <style>
    text {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; }}
    .t {{ font-size: 15px; font-weight: 700; fill: #e6edf3; }}
    .u {{ font-size: 11px; fill: #8b949e; }}
    .big {{ font-size: 28px; font-weight: 700; fill: #e6edf3; }}
    .acc {{ fill: #3fb950; }}
    .lab {{ font-size: 12px; fill: #8b949e; }}
    .m, .d {{ font-size: 10px; fill: #8b949e; }}
    rect[style] {{ animation: pop .4s ease-out both; }}
    @keyframes pop {{ from {{ opacity: 0 }} to {{ opacity: 1 }} }}
  </style>
  <rect x=".5" y=".5" width="{width - 1}" height="239" rx="12" fill="#0d1117" stroke="#30363d"/>
  <text x="32" y="36" class="t">github activity · last 12 months</text>
  <text x="{width - 32}" y="36" class="u" text-anchor="end">updated {updated:%d %b %Y} WIB</text>
  {stat(32, f"{current} day{'s' if current != 1 else ''}", "current streak", accent=True)}
  {stat(232, f"{longest} days", "longest streak")}
  {stat(432, total, "contributions")}
  {stat(632, active, "active days")}
  <text x="28" y="{y0 + 1 * 15 + 10}" class="d">Mon</text>
  <text x="28" y="{y0 + 3 * 15 + 10}" class="d">Wed</text>
  <text x="28" y="{y0 + 5 * 15 + 10}" class="d">Fri</text>
  {''.join(parts)}
</svg>
"""


if __name__ == "__main__":
    login = sys.argv[1]
    weeks = fake() if "--fake" in sys.argv else fetch(login)
    os.makedirs("dist", exist_ok=True)
    with open("dist/stats.svg", "w") as f:
        f.write(render(weeks))
    if "--fake" not in sys.argv:
        with open("dist/languages.svg", "w") as f:
            f.write(render_langs(fetch_langs(login)))
    print("wrote dist/*.svg")
