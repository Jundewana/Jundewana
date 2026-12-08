"""Build the static artwork in assets/p3r/. Run after changing any text here:

    python scripts/build_p3r.py
"""
import pathlib

from p3r import BLUE, CYAN, DEEP, GREY, ICE, NAVY, RED, WHITE, panel, svg, text

OUT = pathlib.Path(__file__).resolve().parent.parent / "assets" / "p3r"


def banner():
    W, H = 1000, 460
    style = (".row{animation:in .55s cubic-bezier(.2,.8,.2,1) both}@keyframes in{from{transform:translateX(60px);opacity:0}}"
             ".ray{animation:sway 9s ease-in-out infinite alternate}@keyframes sway{to{transform:translateX(34px)}}"
             ".beat{animation:beat 1.2s steps(1) infinite;transform-box:fill-box;transform-origin:left center}"
             "@keyframes beat{50%{transform:scale(1.04,1.12)}}"
             ".ring{animation:ring 4s ease-out infinite;transform-origin:520px 190px}"
             "@keyframes ring{from{transform:scale(.7);opacity:.8}to{transform:scale(1.35);opacity:0}}")
    b = [f'<linearGradient id="sea" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="#041466"/>'
         f'<stop offset=".55" stop-color="{BLUE}"/><stop offset="1" stop-color="#19B8F5"/></linearGradient>',
         f'<rect width="{W}" height="{H}" fill="url(#sea)"/>',
         '<g class="ray" fill="#CFF8FF">'
         '<polygon points="430,0 500,0 300,460 270,460" opacity=".10"/>'
         '<polygon points="560,0 590,0 470,460 380,460" opacity=".08"/>'
         '<polygon points="700,0 800,0 640,460 610,460" opacity=".10"/>'
         '<polygon points="880,0 905,0 800,460 730,460" opacity=".12"/></g>',
         text("PROFILE", 322, 505, 235, "#02104F", skew=-12, extra='opacity=".38"')]
    # moon holding a small retrieval graph
    b.append(f'<g transform="translate(48 0)"><circle cx="520" cy="190" r="112" fill="{ICE}" opacity=".92"/>'
             f'<circle class="ring" cx="520" cy="190" r="118" fill="none" stroke="{WHITE}" stroke-width="2"/>'
             '<g fill="#7FE6FB" opacity=".7"><circle cx="478" cy="150" r="22"/><circle cx="562" cy="240" r="30"/>'
             '<circle cx="560" cy="140" r="10"/></g>'
             f'<path d="M470 230 L505 165 L575 185 L598 128 M470 230 L545 255 L575 185 M505 165 L452 148" '
             f'stroke="{DEEP}" stroke-width="3" fill="none"/>'
             f'<g fill="{DEEP}"><circle cx="505" cy="165" r="9"/><circle cx="575" cy="185" r="8"/>'
             '<circle cx="545" cy="255" r="6"/><circle cx="598" cy="128" r="7"/><circle cx="452" cy="148" r="5"/></g>'
             f'<circle cx="470" cy="230" r="11" fill="{RED}"/></g>')
    # white slash and name
    b.append(f'<polygon points="0,0 450,0 332,460 0,460" fill="{WHITE}"/>'
             f'<polygon points="458,0 486,0 368,460 340,460" fill="{CYAN}"/>'
             f'<polygon points="496,0 502,0 384,460 378,460" fill="{WHITE}"/>'
             f'<polygon points="36,56 208,56 199,90 27,90" fill="{NAVY}"/>')
    b.append(text("MUHAMAD", 52, 84, 31, WHITE, track=0.08, skew=-10))
    b.append(text("ARJUN", 34, 202, 124, NAVY, track=-0.01, skew=-10))
    b.append(text("DEWANA", 22, 316, 108, BLUE, track=-0.01, skew=-10))
    b.append(f'<polygon points="30,334 300,334 296,344 27,344" fill="{RED}"/>')
    b.append(text("NLP  ·  RAG  ·  AI AGENTS", 26, 384, 33, NAVY, font="barlow", track=0.02))
    b.append(text("AI ENGINEER @ TRADCO ENERGI", 20, 418, 24, "#33406B", font="barlow", track=0.03))
    # stacked menu, first entry selected
    menu = [("THESIS", 720, 120, -9, 86, NAVY), ("WORK", 778, 190, -14, 84, ICE), ("PAPERS", 746, 262, -7, 82, CYAN),
            ("TOOLS", 800, 326, -12, 72, "#77FEFC"), ("CONTACT", 744, 386, -5, 66, ICE)]
    for i, (label, x, y, rot, size, fill) in enumerate(menu):
        shards = ""
        if i == 0:
            shards = (f'<polygon class="beat" points="{x - 96},{y + 12} {x + 262},{y - 100} {x + 206},{y + 22}" fill="{RED}"/>'
                      f'<polygon points="{x - 62},{y + 4} {x + 232},{y - 84} {x + 190},{y + 14}" fill="{WHITE}"/>')
        b.append(f'<g class="row" style="animation-delay:{0.1 + i * 0.08:.2f}s"><g transform="rotate({rot} {x} {y})">'
                 + shards + text(label, x, y, size, fill, track=-0.035, skew=-12) + "</g></g>")
    b.append(text("Retrieval that walks the graph", 975, 430, 27, WHITE, font="barlow", anchor="end"))
    b.append(f'<rect x="668" y="440" width="320" height="2" fill="{WHITE}"/>')
    return svg(W, H, "Muhamad Arjun Dewana. NLP, RAG and AI agents. AI engineer at Tradco Energi", "".join(b), style)


def heading(word, sub):
    W, H = 1000, 112
    body = (f'<rect width="{W}" height="{H}" fill="{BLUE}"/>'
            f'<polygon points="0,0 560,0 520,112 0,112" fill="{WHITE}"/>'
            f'<polygon points="568,0 592,0 552,112 528,112" fill="{CYAN}"/>'
            + text(word, 12, 134, 140, GREY, track=-0.02, skew=-12, fit=500)
            + text(word, 40, 78, 58, NAVY, track=-0.01, skew=-12)
            + f'<polygon points="36,88 250,88 247,96 33,96" fill="{RED}"/>'
            + text(sub, 972, 68, 34, WHITE, font="barlow", anchor="end", fit=350)
            + f'<rect x="640" y="80" width="340" height="2" fill="{ICE}"/>')
    return svg(W, H, f"{word.title()}: {sub}", body)


def card(num, lines, desc, selected=False, action="OPEN >"):
    """A list row. `lines` is the title, one or two lines."""
    extra = 40 * (len(lines) - 1)
    W, H = 1000, 96 + extra
    face, ink, sub, tab = (WHITE, NAVY, DEEP, NAVY) if selected else (DEEP, WHITE, ICE, CYAN)
    b = [f'<rect width="{W}" height="{H}" fill="{NAVY}"/>']
    if selected:
        b.append(f'<polygon points="22,6 1000,2 972,{H - 6} 40,{H - 2}" fill="{RED}"/>')
    b.append(f'<polygon points="26,10 978,10 954,{H - 12} 2,{H - 12}" fill="{face}"/>')
    b.append(f'<polygon points="26,10 150,10 {126},{H - 12} 2,{H - 12}" fill="{tab}"/>')
    b.append(text(num, 76, (H + 40) // 2, 46, WHITE if selected else NAVY, skew=-12, anchor="middle"))
    room = 660 if action else 750
    for i, line in enumerate(lines):
        b.append(text(line, 176, 50 + 40 * i, 34, ink, skew=-10, fit=room))
    b.append(text(desc, 176, 76 + extra, 23, sub, font="barlow", track=0.01, fit=room))
    if action:
        b.append(text(action, 930, (H + 24) // 2, 28, ink, anchor="end", skew=-12))
    return svg(W, H, f"{' '.join(lines)}. {desc}", "".join(b))


def button(label, selected=False):
    W, H = 200, 56
    face, ink = (WHITE, NAVY) if selected else (DEEP, WHITE)
    body = (f'<polygon points="22,4 198,2 178,52 2,54" fill="{RED if selected else CYAN}"/>'
            f'<polygon points="22,8 188,8 172,48 6,48" fill="{face}"/>'
            + text(label, 97, 39, 28, ink, anchor="middle", skew=-12, fit=140))
    return svg(W, H, label.title(), body)


TOOLS = [
    ("I", "LLM / NLP", "Python · GraphRAG · FAISS · RAGAS · Ollama · LiteLLM"),
    ("II", "VISION AND MEDIA", "OpenCV · YOLOv8 · FFmpeg · Remotion"),
    ("III", "APPS AND INFRA", "FastAPI · React · Node.js · Linux · SLURM"),
]


def tools():
    W, H = 1000, 90 + 70 * len(TOOLS)
    b = [panel(W, H, "SKILL SET", "Grouped by area")]
    for i, (num, group, items) in enumerate(TOOLS):
        y = 84 + 70 * i
        b.append(f'<polygon points="40,{y} 330,{y} 312,{y + 54} 22,{y + 54}" fill="{WHITE if i == 0 else CYAN}"/>'
                 f'<polygon points="338,{y} 978,{y} 960,{y + 54} 320,{y + 54}" fill="{NAVY}"/>')
        b.append(text(num, 66, y + 37, 26, RED if i == 0 else DEEP, anchor="middle", skew=-12))
        b.append(text(group, 96, y + 38, 28, NAVY, skew=-12, fit=200))
        b.append(text(items, 358, y + 36, 27, WHITE, font="barlow", fit=590))
    return svg(W, H, "Tools. " + ". ".join(f"{g}: {i.replace(' · ', ', ')}" for _, g, i in TOOLS), "".join(b))


def thesis():
    W, H = 1000, 340
    style = (".b{transform-box:fill-box;transform-origin:left;animation:grow 1.1s cubic-bezier(.2,.8,.2,1) both}"
             "@keyframes grow{from{transform:scaleX(0)}}")
    b = [panel(W, H, "CONTEXT RECALL", "200 scenario questions from Supreme Court rulings")]
    for i, (domain, graph, naive) in enumerate([("FISHERIES", 0.94, 0.43), ("SHIPPING", 0.99, 0.20)]):
        y = 92 + 104 * i
        b.append(text(domain, 30, y + 48, 34, WHITE, skew=-12))
        for value, dy, h, fill, ink in [(graph, 0, 40, CYAN, WHITE), (naive, 46, 30, "#5B6B9E", GREY)]:
            end = 230 + 660 * value
            b.append(f'<polygon class="b" points="238,{y + dy} {end + 8:.0f},{y + dy} {end - 4:.0f},{y + dy + h} 226,{y + dy + h}" fill="{fill}"/>')
            b.append(text(f"{value:.2f}", end + 20, y + dy + h - 5, h - 2, ink, skew=-12))
    b.append(f'<rect x="30" y="306" width="18" height="14" fill="{CYAN}"/>' + text("GraphRAG (MiniRAG)", 56, 320, 21, WHITE, font="barlow"))
    b.append(f'<rect x="260" y="306" width="18" height="14" fill="#5B6B9E"/>' + text("Naive RAG (FAISS)", 286, 320, 21, WHITE, font="barlow"))
    b.append(text("Evaluated with RAGAS · run on BRIN HPC", 972, 320, 21, ICE, font="barlow", anchor="end"))
    return svg(W, H, "Context recall on 200 scenario questions. Fisheries: GraphRAG 0.94, naive RAG 0.43. "
                     "Shipping: GraphRAG 0.99, naive RAG 0.20", "".join(b), style)


HEADINGS = {
    "thesis": ("THESIS", "GraphRAG for maritime law"),
    "work": ("WORK", "Things I have built"),
    "papers": ("PAPERS", "Published research"),
    "tools": ("TOOLS", "What I reach for"),
    "contact": ("CONTACT", "Say hello"),
}
PROJECTS = {
    "racik": ("RACIK-REELS", "The LLM only writes the plan; code renders and checks the reel"),
    "plate": ("LICENSE PLATE DETECTION", "YOLOv8 plate detector trained with Roboflow data"),
    "netradapt": ("CHATBOT NETRADAPT", "Chatbot and quiz tool for visually impaired students"),
    "hotel": ("HOTEL MANAGEMENT SYSTEM", "Bookings, check-ins and billing in PHP"),
    "discord": ("DISCORD AI BOT", "My first LLM project, from 2023"),
}
PAPERS = {
    "graphrag": (["ADAPTING GRAPHRAG FOR SCENARIO-BASED QUESTION ANSWERING", "IN INDONESIAN MARITIME LAW"], "IC3INA 2026"),
    "sorting": (["PERANCANGAN MEDIA PEMBELAJARAN ALGORITMA SORTING DAN QUEUE", "MENGGUNAKAN PIXEL GAME MAKER MV"], "Jurnal Tekno Kompak, 2024"),
    "persona": (["PERSPEKTIF ISLAM DALAM GAME PERSONA 4 GOLDEN"], "Edudeena, 2024"),
}
BUTTONS = ["portfolio", "email", "linkedin", "x", "instagram"]
ROMAN = ["I", "II", "III", "IV", "V"]


def build():
    files = {"banner": banner(), "thesis": thesis(), "tools": tools()}
    for key, (word, sub) in HEADINGS.items():
        files[f"h-{key}"] = heading(word, sub)
    for i, (key, (title, desc)) in enumerate(PROJECTS.items()):
        files[f"project-{key}"] = card(ROMAN[i], [title], desc, selected=i == 0)
    for i, (key, (lines, venue)) in enumerate(PAPERS.items()):
        files[f"paper-{key}"] = card(ROMAN[i], lines, venue, selected=i == 0, action="")
    for i, key in enumerate(BUTTONS):
        files[f"btn-{key}"] = button(key.upper(), selected=i == 0)
    OUT.mkdir(parents=True, exist_ok=True)
    for name, content in files.items():
        (OUT / f"{name}.svg").write_text(content, encoding="utf-8", newline="\n")
        print(f"{name}.svg {len(content.encode()) // 1024} KB")


if __name__ == "__main__":
    build()
