"""Generate dist/stats.svg: streaks + a 12-month contribution heatmap.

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

COLORS = ["#161b22", "#0e4429", "#006d32", "#26a641", "#39d353"]


def fetch(login):
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": login}}).encode(),
        headers={
            "Authorization": f"bearer {os.environ['GH_TOKEN']}",
            "Content-Type": "application/json",
        },
    )
    with urllib.request.urlopen(req) as r:
        data = json.load(r)
    if "errors" in data:
        sys.exit(f"GitHub API error: {data['errors']}")
    cal = data["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    return [[(d["date"], d["contributionCount"]) for d in w["contributionDays"]] for w in cal["weeks"]]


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
    .u {{ font-size: 11px; fill: #6e7681; }}
    .big {{ font-size: 28px; font-weight: 700; fill: #e6edf3; }}
    .acc {{ fill: #3fb950; }}
    .lab {{ font-size: 12px; fill: #8b949e; }}
    .m, .d {{ font-size: 10px; fill: #6e7681; }}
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
    print("wrote dist/stats.svg")
