#!/usr/bin/env python3
"""
Build banner.svg — the screenprint header for the GitHub profile README.

Why paths and not <text>: GitHub serves README images through its camo proxy
with a restrictive CSP, so an SVG rendered inside <img> can load no external
stylesheet, no webfont, and (because font-src falls back to default-src 'none')
no data-URI @font-face either. System font names would render differently on
every visitor's machine. Converting the display type to outlines sidesteps all
of it: the finished file is pure geometry, so it looks identical everywhere and
stays crisp at any zoom.

Palette and composition mirror site/src/components/cover.tsx and
site/src/app/globals.css so the profile reads as the same printed object.

Usage:  python3 tools/make_banner.py > banner.svg
Deps:   pip install fonttools brotli   (brotli is what decompresses woff2)
"""

import os
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen

HERE = os.path.dirname(os.path.abspath(__file__))

PAPER = "#EFE7D6"
INK = "#16151A"
RED = "#E0402C"
BLUE = "#1B3FA8"
YELLOW = "#F2C230"

W, H = 1280, 420
MARGIN = 58


class Face:
    """One font, with the glyph lookup and metrics needed to set a line of type."""

    def __init__(self, path):
        self.font = TTFont(path, lazy=True)
        self.glyphset = self.font.getGlyphSet()
        self.cmap = self.font.getBestCmap()
        self.upem = self.font["head"].unitsPerEm
        self.hmtx = self.font["hmtx"]

    def glyph_name(self, ch):
        name = self.cmap.get(ord(ch))
        if name is None:
            raise SystemExit(f"glyph missing from subset: {ch!r} (U+{ord(ch):04X})")
        return name

    def outline(self, name):
        pen = SVGPathPen(self.glyphset)
        self.glyphset[name].draw(pen)
        return pen.getCommands()

    def advance(self, name):
        return self.hmtx[name][0]


def set_line(face, text, size, x, y, tracking=0.0, fill=INK, opacity=None):
    """
    Emit one line of type as outlines.

    Font coordinates are y-up with the origin on the baseline; SVG is y-down.
    scale(s, -s) flips each glyph, so `y` here is the baseline in SVG space.

    Kerning is deliberately not applied. Anton is drawn tight already, and GPOS
    lookups would be a lot of machinery for a handful of words — `tracking`
    (in em, matching CSS letter-spacing) is the adjustment that actually matters
    at display sizes.
    """
    s = size / face.upem
    parts = []
    pen_x = x
    for ch in text:
        if ch == " ":
            pen_x += face.advance(face.glyph_name(" ")) * s + tracking * size
            continue
        name = face.glyph_name(ch)
        d = face.outline(name)
        if d:
            parts.append(
                f'<path transform="translate({pen_x:.2f} {y:.2f}) scale({s:.6f} {-s:.6f})" d="{d}"/>'
            )
        pen_x += face.advance(name) * s + tracking * size

    op = f' opacity="{opacity}"' if opacity is not None else ""
    return f'<g fill="{fill}"{op}>' + "".join(parts) + "</g>", pen_x - x


def line_width(face, text, size, tracking=0.0):
    s = size / face.upem
    return sum(face.advance(face.glyph_name(c)) * s + tracking * size for c in text)


def main():
    anton = Face(os.path.join(HERE, "fonts", "Anton-Regular.woff2"))
    mono = Face(os.path.join(HERE, "fonts", "JetBrainsMono-Regular.woff2"))

    out = []
    add = out.append

    add(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" '
        f'width="{W}" height="{H}" role="img" '
        f'aria-label="Saransh Rana — Head of Security at Composio, founder of Burrow">'
    )
    add("<title>Saransh Rana — Let&#8217;s Break Things Apart</title>")

    # ---- ink plates, back to front -------------------------------------
    add(f'<rect width="{W}" height="{H}" fill="{RED}"/>')

    # Sun knocked back into the red rather than sitting on top of it.
    add(f'<circle cx="1046" cy="128" r="74" fill="{INK}" opacity="0.30"/>')

    # Two overlapping ranges. Same silhouette language as the site cover,
    # stretched to a letterbox because a banner is 3:1, not square.
    add(
        f'<path d="M0 262 L150 156 L268 244 L392 168 L520 272 L648 184 '
        f'L790 282 L940 198 L1090 276 L1280 186 L1280 {H} L0 {H} Z" '
        f'fill="{BLUE}" opacity="0.85"/>'
    )
    add(
        f'<path d="M0 322 L128 244 L262 316 L400 248 L540 330 L690 256 '
        f'L840 338 L1000 264 L1150 332 L1280 270 L1280 {H} L0 {H} Z" '
        f'fill="{INK}" opacity="0.55"/>'
    )

    # Ink wash toward the foot, mirroring .duotone-hero::after. Without it the
    # display type would fight the mountain silhouettes for contrast.
    add(
        '<defs><linearGradient id="wash" x1="0" y1="0" x2="0" y2="1">'
        '<stop offset="0" stop-color="#16151A" stop-opacity="0.06"/>'
        '<stop offset="0.34" stop-color="#16151A" stop-opacity="0"/>'
        '<stop offset="0.74" stop-color="#16151A" stop-opacity="0.60"/>'
        '<stop offset="1" stop-color="#16151A" stop-opacity="0.86"/>'
        "</linearGradient></defs>"
    )
    add(f'<rect width="{W}" height="{H}" fill="url(#wash)"/>')

    # ---- display type ---------------------------------------------------
    # tracking -0.005em matches the hero in hero.tsx; 0.95 leading because
    # Anton's caps collide below about 0.92 at display sizes.
    size = 132
    tr = -0.005
    l1, l2 = "LET’S BREAK", "THINGS APART"
    y1, y2 = 250, 250 + round(size * 0.95)

    # Blue offset behind the type is the misregistration cue — a second ink
    # plate laid down a hair out of alignment, same as .duotone .plate.
    for dx, dy, colour in ((5, 5, BLUE), (0, 0, PAPER)):
        g1, _ = set_line(anton, l1, size, MARGIN + dx, y1 + dy, tr, colour)
        g2, _ = set_line(anton, l2, size, MARGIN + dx, y2 + dy, tr, colour)
        add(g1)
        add(g2)

    # ---- mono furniture -------------------------------------------------
    kicker = "SR-004 · SARANSH RANA · BENGALURU"
    g, _ = set_line(mono, kicker, 17, MARGIN + 2, 92, 0.14, PAPER, 0.85)
    add(g)

    # Right-aligned into the gap the display type leaves, so it reads as a
    # credit line rather than a second headline.
    foot = "HEAD OF SECURITY, COMPOSIO · FOUNDER, BURROW"
    fw = line_width(mono, foot, 15, 0.12)
    g, _ = set_line(mono, foot, 15, W - MARGIN - fw, y2 - 4, 0.12, PAPER, 0.8)
    add(g)

    # ---- corner ribbon --------------------------------------------------
    # 34 degrees, as on the site. The band is meant to run off both ends —
    # that is what makes it read as wrapped around the corner — so the anchor
    # is placed such that the *visible* span, not the band, is what the label
    # is centred on. Two words only: about 18 characters fit before the type
    # crosses an edge.
    label = "EXPLICIT FINDINGS"
    lw = line_width(mono, label, 14, 0.14)
    add('<g transform="translate(1198 61) rotate(34)">')
    add(f'<rect x="-150" y="-15" width="300" height="30" fill="{YELLOW}"/>')
    add(f'<rect x="-150" y="-15" width="300" height="2.5" fill="{INK}"/>')
    add(f'<rect x="-150" y="12.5" width="300" height="2.5" fill="{INK}"/>')
    g, _ = set_line(mono, label, 14, -lw / 2, 5, 0.14, INK)
    add(g)
    add("</g>")

    # ---- halftone -------------------------------------------------------
    # What makes the whole thing read as printed rather than rendered. Laid
    # over everything, multiplied into the inks beneath.
    add(
        '<defs><pattern id="ht" width="5" height="5" patternUnits="userSpaceOnUse">'
        f'<circle cx="2.5" cy="2.5" r="1.05" fill="{INK}"/></pattern></defs>'
    )
    add(
        f'<rect width="{W}" height="{H}" fill="url(#ht)" opacity="0.16" '
        f'style="mix-blend-mode:multiply"/>'
    )

    # Paper edge, so the banner sits as a printed panel rather than bleeding out.
    add(
        f'<rect x="2.5" y="2.5" width="{W-5}" height="{H-5}" fill="none" '
        f'stroke="{INK}" stroke-width="5"/>'
    )
    add("</svg>")

    print("".join(out))


if __name__ == "__main__":
    main()
