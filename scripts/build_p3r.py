"""Build the static artwork in assets/p3r/. Run after changing any text here:

    python scripts/build_p3r.py

Design rules (Hallmark): the menu-style look lives only in the banner, the menu,
the section words and the charts. Everything readable stays Markdown.
No loop runs longer than 5 seconds, because a README cannot offer a pause button.
"""
import pathlib

from p3r import BLUE, CYAN, DEEP, GREY, ICE, NAVY, RED, WHITE, svg, text

OUT = pathlib.Path(__file__).resolve().parent.parent / "assets" / "p3r"
SEA = "#0A45C4"
MENU = ["thesis", "work", "papers", "tools"]


def banner():
    W, H = 1000, 380
    style = (".ring{animation:ring 2.2s ease-out 2 both;transform-origin:770px 190px}"
             "@keyframes ring{from{transform:scale(.8);opacity:.9}to{transform:scale(1.4);opacity:0}}"
             ".ring{opacity:0}")
    body = (
        f'<linearGradient id="sea" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#19A8F0"/>'
        f'<stop offset="1" stop-color="{SEA}"/></linearGradient>'
        f'<rect width="{W}" height="{H}" fill="url(#sea)"/>'
        '<g fill="#CFF8FF" opacity=".10"><polygon points="640,0 720,0 560,380 520,380"/>'
        '<polygon points="900,0 940,0 820,380 730,380"/></g>'
        # moon with the retrieval graph: query (red) walks to related chunks
        f'<circle cx="770" cy="190" r="136" fill="{ICE}"/>'
        f'<circle class="ring" cx="770" cy="190" r="142" fill="none" stroke="{WHITE}" stroke-width="2"/>'
        f'<path d="M700 242 L742 162 L828 186 L858 116 M700 242 L794 272 L828 186 M742 162 L680 142" '
        f'stroke="{DEEP}" stroke-width="4" fill="none"/>'
        f'<g fill="{DEEP}"><circle cx="742" cy="162" r="11"/><circle cx="828" cy="186" r="10"/>'
        '<circle cx="794" cy="272" r="8"/><circle cx="858" cy="116" r="9"/><circle cx="680" cy="142" r="7"/></g>'
        f'<circle cx="700" cy="242" r="14" fill="{RED}"/>'
        f'<polygon points="0,0 580,0 480,380 0,380" fill="{WHITE}"/>'
        f'<polygon points="590,0 622,0 522,380 490,380" fill="{CYAN}"/>'
        + text("MUHAMAD ARJUN", 40, 112, 78, NAVY, skew=-10, fit=460)
        + text("DEWANA", 28, 258, 150, BLUE, skew=-10, fit=450)
        + f'<polygon points="36,278 420,278 416,290 33,290" fill="{RED}"/>'
        + text("Retrieval and AI agents for Indonesian text", 30, 340, 34, NAVY, font="barlow", fit=455)
    )
    return svg(W, H, "Muhamad Arjun Dewana. Retrieval and AI agents for Indonesian text", body, style)


def menu_item(i, key):
    """One quarter of the pause menu. Four of them sit side by side and link to their section."""
    W, H = 250, 120
    tilt = [-8, -5, -9, -6][i]
    fill = [NAVY, ICE, CYAN, ICE][i]
    body = f'<rect width="{W}" height="{H}" fill="{SEA}"/>'
    if i == 0:  # the selected entry marks where to start
        body += (f'<polygon points="6,104 246,12 212,106" fill="{RED}"/>'
                 f'<polygon points="24,94 226,26 198,96" fill="{WHITE}"/>')
    body += (f'<g transform="rotate({tilt} 125 70)">'
             + text(key.upper(), 125, 88, 62, fill, anchor="middle", skew=-12, track=-0.02, fit=212) + "</g>")
    return svg(W, H, f"Go to {key}", body)


def heading(word):
    W, H = 1000, 76
    # a slab only as wide as the word needs, so it reads on light and dark pages
    wide = 60 + 31 * len(word)
    body = (f'<polygon points="18,6 {wide + 18},6 {wide},66 0,66" fill="{WHITE}" stroke="{BLUE}" stroke-width="2"/>'
            f'<polygon points="{wide + 26},6 {wide + 44},6 {wide + 26},66 {wide + 8},66" fill="{BLUE}"/>'
            + text(word, 30, 54, 46, NAVY, skew=-10)
            + f'<polygon points="{wide + 40},60 1000,60 998,66 {wide + 38},66" fill="{BLUE}"/>')
    return svg(W, H, word.title(), body)


def thesis():
    W, H = 900, 260
    style = (".b{transform-box:fill-box;transform-origin:left;animation:grow 1.1s cubic-bezier(.2,.8,.2,1) both}"
             "@keyframes grow{from{transform:scaleX(0)}}")
    b = [f'<rect width="{W}" height="{H}" fill="{NAVY}"/>']
    for i, (domain, graph, naive) in enumerate([("Fisheries", 0.94, 0.43), ("Shipping", 0.99, 0.20)]):
        y = 18 + 100 * i
        b.append(text(domain, 22, y + 52, 32, WHITE, font="barlow"))
        for value, dy, h, fill, ink in [(graph, 8, 34, CYAN, WHITE), (naive, 48, 26, "#5B6B9E", GREY)]:
            end = 170 + 600 * value
            b.append(f'<polygon class="b" points="178,{y + dy} {end + 8:.0f},{y + dy} {end - 4:.0f},{y + dy + h} 166,{y + dy + h}" fill="{fill}"/>')
            b.append(text(f"{value:.2f}", end + 18, y + dy + h - 4, h - 2, ink, skew=-10))
    b.append(f'<rect x="168" y="234" width="18" height="18" fill="{CYAN}"/>' + text("GraphRAG", 194, 251, 24, WHITE, font="barlow"))
    b.append(f'<rect x="340" y="234" width="18" height="18" fill="#5B6B9E"/>' + text("Naive RAG", 366, 251, 24, WHITE, font="barlow"))
    return svg(W, H, "Context recall. Fisheries: GraphRAG 0.94, naive RAG 0.43. Shipping: GraphRAG 0.99, naive RAG 0.20",
               "".join(b), style)


def build():
    files = {"banner": banner(), "thesis": thesis()}
    for i, key in enumerate(MENU):
        files[f"menu-{key}"] = menu_item(i, key)
        files[f"h-{key}"] = heading(key.upper())
    OUT.mkdir(parents=True, exist_ok=True)
    for name, content in files.items():
        (OUT / f"{name}.svg").write_text(content, encoding="utf-8", newline="\n")
        print(f"{name}.svg {len(content.encode()) // 1024} KB")


if __name__ == "__main__":
    build()
