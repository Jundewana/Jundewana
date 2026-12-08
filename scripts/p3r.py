"""Shared drawing helpers for the profile's menu-style SVGs.

Original shapes only. Text is converted to paths so it looks the same on every
device (Anton and Barlow Condensed, both under the OFL, see scripts/fonts/).
Needs: pip install fonttools
"""
import pathlib
from xml.sax.saxutils import quoteattr

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.ttLib import TTFont

FONT_DIR = pathlib.Path(__file__).resolve().parent / "fonts"
FONTS = {k: TTFont(FONT_DIR / f"{k}.ttf") for k in ("anton", "barlow")}

NAVY, DEEP, BLUE, CYAN, ICE, WHITE, RED = "#050B1A", "#06207A", "#0B57E8", "#2FD6FF", "#A5F3FF", "#FFFFFF", "#FF1F3D"
GREY = "#B9C4DA"


def text(s, x, y, size, fill, font="anton", track=0.0, skew=0, anchor="start", fit=None, extra=""):
    """Draw s with its baseline at y. `fit` shrinks the size so it is never wider than that."""
    f = FONTS[font]
    glyphs, cmap, upm = f.getGlyphSet(), f.getBestCmap(), f["head"].unitsPerEm
    parts, pen_x = [], 0
    for ch in str(s):
        name = cmap.get(ord(ch), ".notdef")
        pen = SVGPathPen(glyphs, lambda v: f"{v:.0f}")
        glyphs[name].draw(pen)
        if pen.getCommands():
            parts.append(f'<path transform="translate({pen_x:.0f} 0)" d="{pen.getCommands()}"/>')
        pen_x += glyphs[name].width + track * upm
    units = pen_x - track * upm
    if fit and units * size / upm > fit:
        size = fit * upm / units
    k = size / upm
    if anchor == "end":
        x -= units * k
    elif anchor == "middle":
        x -= units * k / 2
    return (f'<g transform="translate({x:.1f} {y}) skewX({skew}) scale({k:.5f} {-k:.5f})" fill="{fill}" {extra}>'
            + "".join(parts) + "</g>")


def svg(w, h, label, body, style=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'role="img" aria-label={quoteattr(label)}>'
            f"<style>{style}@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>"
            f'<defs><clipPath id="f"><rect width="{w}" height="{h}"/></clipPath></defs>'
            f'<g clip-path="url(#f)">{body}</g></svg>\n')


def panel(w, h, title, note):
    """Dark blue board with a white title slab, used by charts and lists."""
    return (f'<rect width="{w}" height="{h}" fill="{NAVY}"/>'
            f'<polygon points="0,0 {w},0 {w},{h} 0,{h}" fill="{DEEP}" opacity=".55"/>'
            f'<polygon points="{w - 260},0 {w - 150},0 {w - 330},{h} {w - 440},{h}" fill="{BLUE}" opacity=".18"/>'
            f'<polygon points="0,0 500,0 478,66 0,66" fill="{WHITE}"/>'
            f'<polygon points="486,0 504,0 482,66 464,66" fill="{CYAN}"/>'
            + text(title, 28, 47, 36, NAVY, skew=-10, fit=420)
            + f'<polygon points="26,54 190,54 188,60 24,60" fill="{RED}"/>'
            + text(note, w - 28, 42, 24, ICE, font="barlow", anchor="end", fit=w - 560))
