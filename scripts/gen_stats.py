"""Generate dist/stats.svg (streaks, 12-month heatmap) and dist/languages.svg.

Runs inside GitHub Actions. Needs GH_TOKEN (the default github.token works;
a personal token in secrets.GH_PAT also counts private contributions).
Needs: pip install fonttools
Usage: python scripts/gen_stats.py <github-username> [--fake]
"""
import datetime as dt
import json
import os
import random
import sys
import urllib.request

from p3r import CYAN, ICE, NAVY, RED, WHITE, svg, text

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

COLORS = ["#16225A", "#0B57E8", "#1590F5", "#2FD6FF", "#E6FCFF"]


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
    langs = sorted(((name, v) for (name, _), v in shares.items()), key=lambda l: -l[1])
    total = sum(v for _, v in langs) or 1
    shown = langs[:top]
    height = 28 + 38 * len(shown)
    style = (".b{transform-box:fill-box;transform-origin:left;animation:grow .9s cubic-bezier(.2,.8,.2,1) both}"
             "@keyframes grow{from{transform:scaleX(0)}}")
    rows = [f'<rect width="700" height="{height}" fill="{NAVY}"/>']
    for i, (name, share) in enumerate(shown):
        y = 18 + 38 * i
        pct = 100 * share / total
        end = 180 + 4.2 * pct
        rows.append(text(name, 20, y + 21, 26, WHITE, font="barlow", fit=140))
        rows.append(f'<polygon class="b" style="animation-delay:{i * 0.08:.2f}s" points="180,{y} {end + 8:.0f},{y} '
                    f'{end - 2:.0f},{y + 24} 170,{y + 24}" fill="{WHITE if i == 0 else CYAN}"/>')
        rows.append(text(f"{pct:.1f}%", end + 20, y + 21, 24, ICE, font="barlow"))
    label = "Languages in public repos: " + ", ".join(f"{n} {100 * v / total:.1f}%" for n, v in shown)
    return svg(700, height, label, "".join(rows), style)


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
    parts = [f'<rect width="1000" height="276" fill="{NAVY}"/>']

    stats = [(total, "contributions"), (active, "active days"), (longest, "longest streak"), (current, "current streak")]
    for i, (value, label) in enumerate(stats):
        x = 30 + 240 * i
        parts.append(text(value, x, 66, 54, RED if i == 0 else WHITE, skew=-10, fit=100))
        parts.append(text(label, x, 94, 24, ICE, font="barlow"))

    cell, step, x0, y0 = 14, 17, 56, 146
    month_seen = None
    for wi, week in enumerate(weeks):
        x = x0 + wi * step
        first = dt.date.fromisoformat(week[0][0])
        if first.month != month_seen and first.day <= 7:
            month_seen = first.month
            parts.append(text(first.strftime("%b"), x, y0 - 6, 17, ICE, font="barlow"))
        for date, c in week:
            wd = (dt.date.fromisoformat(date).weekday() + 1) % 7
            parts.append(f'<rect x="{x}" y="{y0 + wd * step}" width="{cell}" height="{cell}" '
                         f'fill="{COLORS[level(c, mx)]}"><title>{date}: {c}</title></rect>')
    for row, name in ((1, "Mon"), (3, "Wed"), (5, "Fri")):
        parts.append(text(name, 20, y0 + row * step + 12, 15, ICE, font="barlow"))

    updated = dt.datetime.now(dt.timezone.utc) + dt.timedelta(hours=7)
    label = (f"GitHub activity, last 12 months, updated {updated:%d %b %Y}: {total} contributions on {active} days, "
             f"current streak {current}, longest streak {longest}")
    return svg(1000, 276, label, "".join(parts))


if __name__ == "__main__":
    login = sys.argv[1]
    weeks = fake() if "--fake" in sys.argv else fetch(login)
    os.makedirs("dist", exist_ok=True)
    with open("dist/stats.svg", "w", encoding="utf-8") as f:
        f.write(render(weeks))
    if "--fake" not in sys.argv:
        with open("dist/languages.svg", "w", encoding="utf-8") as f:
            f.write(render_langs(fetch_langs(login)))
    print("wrote dist/*.svg")
