#!/usr/bin/env python3
"""Render the SVGs used by the profile README, in the Vytra UI / Vyko style.

Run from the repository root:

    pip install fonttools
    python3 scripts/render_svgs.py

Design notes
- Visual language: Vytra UI (Metro tiles, frosted glass, soft depth) and the
  Vyko mark (a V made of five square tiles).
- GitHub shows README images through <img>, so web fonts never load. Every
  piece of text is converted to vector outlines (Inter, and Poppins Light for
  the "yko" wordmark), so the images look the same on every device. Each SVG
  keeps a <title> and aria-label with the full text for screen readers.
- Short entrance animations play once when an image loads; they and the slow
  background glow stop when the viewer asks for reduced motion.
- The same script builds the GitHub Pages site: scripts/site.html becomes
  docs/index.html with the Vyko logo inlined.
- Panels hold only short, large text. Everything a reader needs to read lives
  in the Markdown, so the page stays usable on a phone.
"""

from __future__ import annotations

from functools import lru_cache
from pathlib import Path
from xml.sax.saxutils import escape

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

OUT = Path(__file__).resolve().parent.parent / "assets"

FONT_FILES = {
    "light": ["/usr/share/fonts/opentype/inter/Inter-Light.otf", "Inter-Light.otf"],
    "regular": ["/usr/share/fonts/opentype/inter/Inter-Regular.otf", "Inter-Regular.otf"],
    "medium": ["/usr/share/fonts/opentype/inter/Inter-Medium.otf", "Inter-Medium.otf"],
    "brand": ["/usr/share/fonts/truetype/google-fonts/Poppins-Light.ttf", "Poppins-Light.ttf"],
}

# Vytra UI tokens (Dark theme)
BG = "#10141c"
SOLID = "#1a1f29"
GLASS = "#ffffff"  # used with GLASS_OP
GLASS_OP = 0.07
BORDER_OP = 0.14
TEXT = "#f1f5f9"
MUTED = "#a3aec2"
ACCENT = "#8bbcea"
ON_ACCENT = "#10141c"
R_SM, R_MD, R_LG = 2, 4, 8


# --------------------------------------------------------------------------- fonts

@lru_cache(maxsize=None)
def font(style: str) -> TTFont:
    for candidate in FONT_FILES[style]:
        path = Path(candidate)
        if not path.is_absolute():
            path = Path(__file__).resolve().parent / "fonts" / candidate
        if path.exists():
            return TTFont(str(path))
    raise FileNotFoundError(f"Font for style {style!r} not found: {FONT_FILES[style]}")


def measure(s: str, size: float, style: str = "regular") -> float:
    f = font(style)
    cmap, hmtx, upm = f.getBestCmap(), f["hmtx"], f["head"].unitsPerEm
    return sum(hmtx[cmap.get(ord(ch), cmap[ord("?")])][0] for ch in s) * size / upm


def text(s: str, x: float, y: float, size: float, fill: str = TEXT, style: str = "regular",
         anchor: str = "start", opacity: float = 1.0) -> str:
    """Text as vector outlines. y is the baseline."""
    if not s:
        return ""
    f = font(style)
    cmap, glyphs, hmtx, upm = f.getBestCmap(), f.getGlyphSet(), f["hmtx"], f["head"].unitsPerEm
    scale = size / upm
    width = measure(s, size, style)
    if anchor == "middle":
        x -= width / 2
    elif anchor == "end":
        x -= width
    pen = SVGPathPen(glyphs, ntos=lambda v: f"{v:.1f}".rstrip("0").rstrip("."))
    cursor = 0.0
    for ch in s:
        name = cmap.get(ord(ch), cmap[ord("?")])
        tp = TransformPen(pen, (scale, 0, 0, -scale, x + cursor * scale, y))
        glyphs[name].draw(tp)
        cursor += hmtx[name][0]
    op = f' fill-opacity="{opacity:g}"' if opacity < 1 else ""
    return f'<path fill="{fill}"{op} d="{pen.getCommands()}"/>'


def fit(s: str, max_w: float, size: float, style: str = "regular", min_size: float = 11) -> float:
    while size > min_size and measure(s, size, style) > max_w:
        size -= 0.5
    return size


# --------------------------------------------------------------------------- primitives

# Short entrance animations (they play once when the image loads) and one slow
# glow. All of it stops when the viewer asks the system for reduced motion.
STYLE = """<style>
.up,.pop,.grow,.fade{animation-duration:.7s;animation-timing-function:cubic-bezier(.2,.8,.2,1);animation-fill-mode:both}
.up{animation-name:up}
.pop{animation-name:pop;transform-box:fill-box;transform-origin:center}
.grow{animation-name:grow;transform-box:fill-box;transform-origin:left center}
.fade{animation-name:fade}
.breathe{animation:breathe 7s ease-in-out infinite}
.shine{animation:shine 4.2s ease-in-out 2s infinite}
@keyframes up{from{opacity:0;transform:translateY(12px)}}
@keyframes pop{from{opacity:0;transform:scale(.55)}}
@keyframes grow{from{transform:scaleX(0)}}
@keyframes fade{from{opacity:0}}
@keyframes breathe{50%{opacity:.55}}
@keyframes shine{0%,70%,100%{fill-opacity:.32}82%{fill-opacity:.75}}
@media (prefers-reduced-motion:reduce){.up,.pop,.grow,.fade,.breathe,.shine{animation:none}}
</style>"""


def anim(content: str, delay: float = 0.0, kind: str = "up") -> str:
    return f'<g class="{kind}" style="animation-delay:{delay:.2f}s">{content}</g>'


def svg(width, height, label, body, animated=True):
    style = STYLE if animated else ""
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" role="img" aria-label="{escape(label)}">\n'
        f"<title>{escape(label)}</title>\n{style}{body}\n</svg>\n"
    )


def ground(w, h, glow=True, rx=R_LG):
    g = ""
    if glow:
        g = (
            '<defs><radialGradient id="g" cx="0.12" cy="0.15" r="0.7">'
            f'<stop offset="0" stop-color="{ACCENT}" stop-opacity="0.20"/>'
            f'<stop offset="1" stop-color="{ACCENT}" stop-opacity="0"/></radialGradient></defs>'
        )
    out = f'{g}<rect width="{w}" height="{h}" rx="{rx}" fill="{BG}"/>'
    if glow:
        out += f'<rect class="breathe" width="{w}" height="{h}" rx="{rx}" fill="url(#g)"/>'
    return out + f'<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="{rx}" fill="none" stroke="{GLASS}" stroke-opacity="{BORDER_OP}"/>'


def tile(x, y, w, h, kind="glass", rx=R_MD):
    if kind == "accent":
        return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{ACCENT}"/>'
    if kind == "muted":
        return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{MUTED}"/>'
    if kind == "outline":
        return (f'<rect x="{x + 0.5}" y="{y + 0.5}" width="{w - 1}" height="{h - 1}" rx="{rx}" '
                f'fill="{ACCENT}" fill-opacity="0.10" stroke="{ACCENT}" stroke-opacity="0.6"/>')
    return (f'<rect x="{x + 0.5}" y="{y + 0.5}" width="{w - 1}" height="{h - 1}" rx="{rx}" '
            f'fill="{GLASS}" fill-opacity="{GLASS_OP}" stroke="{GLASS}" stroke-opacity="{BORDER_OP}"/>')


def mark(x, y, unit, delay=None):
    """The Vyko V: five square tiles, middle row in glass."""
    u = unit
    hx, vy = u, u * 1.22  # tiles touch at the corners, rows sit a little apart
    solid = [(0, 0), (4, 0), (2, 2)]
    glass = [(1, 1), (3, 1)]
    tiles = {}
    for c, r in solid:
        tiles[c] = f'<rect x="{x + c * hx:.1f}" y="{y + r * vy:.1f}" width="{u:.1f}" height="{u:.1f}" rx="{u * 0.08:.1f}" fill="{ACCENT}"/>'
    for c, r in glass:
        cls = ' class="shine"' if delay is not None else ""
        tiles[c] = (f'<rect{cls} x="{x + c * hx + 0.5:.1f}" y="{y + r * vy + 0.5:.1f}" width="{u - 1:.1f}" height="{u - 1:.1f}" rx="{u * 0.08:.1f}" '
                    f'fill="{MUTED}" fill-opacity="0.32" stroke="{TEXT}" stroke-opacity="0.5"/>')
    # the V draws itself from left to right
    if delay is None:
        parts = [tiles[c] for c in range(5)]
    else:
        parts = [anim(tiles[c], delay + i * 0.09, "pop") for i, c in enumerate(range(5))]
    return "".join(parts), 4 * hx + u, 2 * vy + u


def logo(x, y, height, fill=TEXT, delay=None):
    """Vyko logo: tile V + 'yko' in Poppins Light. (x, y) = top-left of the mark."""
    unit = height / (2 * 1.22 + 1)
    m, mw, mh = mark(x, y, unit, delay)
    size, gap = unit * 5.8, unit * 0.6
    word = text("yko", x + mw + gap, y + mh, size, fill=fill, style="brand")
    if delay is not None:
        word = anim(word, delay + 0.45, "up")
    return m + word, mw + gap + measure("yko", size, "brand")


# --------------------------------------------------------------------------- header

HEADER_TILES = [
    # (col, row, span, kind, label, value)
    (0, 0, 2, "accent", "Role", "Support & Software Dev"),
    (2, 0, 1, "glass", "OS", "Arch Linux"),
    (3, 0, 1, "glass", "Locale", "pt-BR · en"),
    (0, 1, 2, "glass", "Work", "De Paris Sistemas"),
    (2, 1, 2, "glass", "Study", "Computer Science @ IFC"),
    (0, 2, 4, "glass", "Languages", "Kotlin · C · C++ · Python · Rust · SQL"),
    (0, 3, 3, "glass", "Databases", "Firebird · SQLite · PostgreSQL"),
    (3, 3, 1, "muted", "UI", "Vytra"),
]


def header():
    w, h = 1200, 440
    parts = [ground(w, h)]
    lg, _ = logo(64, 72, 76, delay=0.1)
    parts.append(lg)
    parts.append(anim(text("Vicente Pilonetto", 64, 266, 54, style="light"), 0.7))
    parts.append(anim(text("Technical support & software developer", 66, 306, 20, fill=MUTED), 0.85))
    parts.append(anim(text("Computer Science student · Brazil", 66, 336, 20, fill=MUTED), 0.95))
    parts.append(anim(tile(66, 368, 40, 6, "accent", rx=R_SM), 1.1, "grow"))

    gx, gy, cw, rh, gap = 640, 40, 118, 80, 12
    for i, (col, row, span, kind, label, value) in enumerate(HEADER_TILES):
        x, y = gx + col * (cw + gap), gy + row * (rh + gap)
        tw = span * cw + (span - 1) * gap
        ink = ON_ACCENT if kind in ("accent", "muted") else TEXT
        sub = ON_ACCENT if kind in ("accent", "muted") else MUTED
        size = fit(value, tw - 32, 20)
        cell = (tile(x, y, tw, rh, kind)
                + text(label.upper(), x + 16, y + 28, 11, fill=sub, style="medium", opacity=0.85 if kind != "glass" else 1)
                + text(value, x + 16, y + 60, size, fill=ink))
        parts.append(anim(cell, 0.35 + i * 0.08, "up"))
    label = ("Vyko. Vicente Pilonetto, technical support and software developer, Computer Science student, Brazil. "
             + "; ".join(f"{t[4]}: {t[5]}" for t in HEADER_TILES))
    return svg(w, h, label, "\n".join(parts))


# --------------------------------------------------------------------------- section bars

def section(number, name, hint):
    w, h = 1200, 72
    parts = [
        anim(tile(0, 12, 48, 48, "accent") + text(number, 24, 44, 18, fill=ON_ACCENT, style="medium", anchor="middle"), 0, "pop"),
        anim(text(name, 68, 47, 28, style="light"), 0.12),
    ]
    end = 68 + measure(name, 28, "light") + 24
    hint_w = measure(hint, 14)
    parts.append(anim(f'<rect x="{end:.0f}" y="35.5" width="{w - end - hint_w - 24:.0f}" height="1" fill="{GLASS}" fill-opacity="{BORDER_OP}"/>', 0.25, "grow"))
    parts.append(anim(text(hint, w, 41, 14, fill=MUTED, anchor="end"), 0.6, "fade"))
    return svg(w, h, f"{number} / {name}", "\n".join(parts))


SECTIONS = {
    "section-about.svg": ("01", "About me", "who I am"),
    "section-experience.svg": ("02", "Experience", "where I work"),
    "section-work.svg": ("03", "Projects", "public repositories"),
    "section-stack.svg": ("04", "Stack", "what I build with"),
    "section-focus.svg": ("05", "Focus", "what I'm into"),
    "section-connect.svg": ("06", "Connect", "get in touch"),
}


# --------------------------------------------------------------------------- project cards

PROJECTS = {
    "project-vytra.svg": ("Vytra UI", ["TypeScript", "React", "CSS", "Python", "Qt"], "in development"),
    "project-listonatha.svg": ("Listonatha", ["Kotlin", "Jetpack Compose", "GraphQL"], "released"),
    "project-guiapp.svg": ("GUIapp", ["Python", "FastAPI", "C", "React"], "in development"),
    "project-harpia.svg": ("Harpia Linux", ["Bash", "Linux From Scratch", "systemd"], "in development"),
    "project-hlidskjalf.svg": ("Hliðskjálf", ["Rust", "QUIC", "Windows", "Wayland"], "early release"),
    "project-sessao.svg": ("Sessão", ["Kotlin", "Jetpack Compose", "REST"], "released"),
    "project-vychat.svg": ("VyChat", ["Node.js", "Socket.IO", "WebRTC", "React"], "prototype"),
}

STATUS_KIND = {"released": "accent", "early release": "outline", "in development": "outline", "prototype": "glass"}


def project(name, stack, status, index):
    w, h = 1200, 152
    parts = [ground(w, h, glow=False)]
    # index tile
    parts.append(anim(tile(28, 28, 96, 96, "glass") + text(f"{index:02d}", 76, 92, 36, fill=ACCENT, style="light", anchor="middle"), 0, "pop"))
    parts.append(anim(text(name, 152, 76, 38, style="light"), 0.12))
    # stack chips
    x = 152
    for i, item in enumerate(stack):
        cw = measure(item, 15) + 28
        parts.append(anim(tile(x, 96, cw, 32, "glass", rx=R_SM) + text(item, x + 14, 117, 15, fill=MUTED), 0.25 + i * 0.07))
        x += cw + 8
    # status
    kind = STATUS_KIND[status]
    label = status.capitalize()
    sw = measure(label, 16, "medium") + 40
    ink = ON_ACCENT if kind == "accent" else (ACCENT if kind == "outline" else MUTED)
    parts.append(anim(tile(w - 28 - sw, 28, sw, 40, kind) + text(label, w - 28 - sw / 2, 54, 16, fill=ink, style="medium", anchor="middle"), 0.5, "pop"))
    return svg(w, h, f"{name}: {' · '.join(stack)} ({status})", "\n".join(parts))


# --------------------------------------------------------------------------- stack

STACK = [
    ("Languages", ["Kotlin", "C / C++", "Python", "Rust", "SQL", "JavaScript", "TypeScript", "Bash"]),
    ("Frameworks", ["Jetpack Compose", "Room / WorkManager", "Apollo GraphQL", "FastAPI", "React / Vite", "Qt6 / PySide6", "Godot 4"]),
    ("System", ["Arch Linux", "Windows", "Firebird / IBExpert", "SQLite / PostgreSQL", "Docker / Podman", "Proxmox VE", "Git / CMake / GCC"]),
]


def stack():
    w = 1200
    gap, chip_h, chip_gap = 36, 44, 10
    col_w = (w - 72 - 2 * gap) / 3
    rows = max(len(items) for _, items in STACK)
    h = 40 + 44 + rows * (chip_h + chip_gap) + 30
    parts = [ground(w, h)]
    for i, (group, items) in enumerate(STACK):
        x = 36 + i * (col_w + gap)
        parts.append(anim(tile(x, 40, 12, 12, "accent", rx=R_SM) + text(group, x + 24, 52, 18, style="medium"), i * 0.12))
        for j, item in enumerate(items):
            y = 84 + j * (chip_h + chip_gap)
            kind = "accent" if j == 0 else "glass"
            chip = tile(x, y, col_w, chip_h, kind) + text(item, x + 18, y + 28, 17, fill=ON_ACCENT if kind == "accent" else TEXT)
            parts.append(anim(chip, 0.15 + i * 0.12 + j * 0.06))
    label = "Stack. " + "; ".join(f"{g}: {', '.join(i)}" for g, i in STACK)
    return svg(w, h, label, "\n".join(parts))


# --------------------------------------------------------------------------- focus

UNITS = [
    ("Support tools", "Diagnostics and automation for support work"),
    ("Android apps", "Kotlin apps that work offline first"),
    ("Databases", "Firebird, SQL queries, data repair"),
    ("Linux internals", "LFS, boot, filesystems, packaging"),
    ("Networked tools", "QUIC, WebSockets, self-hosting"),
    ("Low level", "C, Rust and how the OS really works"),
]


def focus():
    w, cols, gap = 1200, 3, 16
    tw = (w - 72 - gap * (cols - 1)) / cols
    th = 128
    rows = (len(UNITS) + cols - 1) // cols
    h = 36 * 2 + rows * th + (rows - 1) * gap
    parts = [ground(w, h)]
    for i, (title, desc) in enumerate(UNITS):
        c, r = i % cols, i // cols
        x, y = 36 + c * (tw + gap), 36 + r * (th + gap)
        kind = "accent" if i == 0 else "glass"
        ink = ON_ACCENT if kind == "accent" else TEXT
        sub = ON_ACCENT if kind == "accent" else MUTED
        dot = f'<rect x="{x + 20:.1f}" y="{y + 22}" width="10" height="10" rx="{R_SM}" fill="{ON_ACCENT}"/>'
        cell = (tile(x, y, tw, th, kind)
                + (dot if kind == "accent" else tile(x + 20, y + 22, 10, 10, "accent", rx=R_SM))
                + text(title, x + 20, y + 72, 22, fill=ink, style="light")
                + text(desc, x + 20, y + 102, fit(desc, tw - 40, 15), fill=sub, opacity=0.85 if kind == "accent" else 1))
        parts.append(anim(cell, 0.1 + i * 0.1))
    label = "Current interests: " + "; ".join(f"{u}: {d}" for u, d in UNITS)
    return svg(w, h, label, "\n".join(parts))


# --------------------------------------------------------------------------- footer

CONTACT = [
    ("LinkedIn", "linkedin.com/in/vicente-dagostin-pilonetto-95a16a336"),
    ("GitHub", "github.com/Vicente-PIlonetto"),
    ("Languages", "Portuguese (native) · English (fluent)"),
    ("Open to", "Technical support and software engineering roles"),
]


def footer():
    w, h = 1200, 300
    parts = [ground(w, h)]
    lg, _ = logo(56, 56, 48, delay=0)
    parts.append(lg)
    parts.append(anim(text("Let's build something.", 56, 172, 34, style="light"), 0.6))
    parts.append(anim(text("Made with Vytra UI", 58, 206, 15, fill=MUTED), 0.75))
    for i, (key, value) in enumerate(CONTACT):
        y = 48 + i * 52
        x = 560
        row = (tile(x, y, 584, 44, "glass")
               + text(key.upper(), x + 16, y + 27, 11, fill=MUTED, style="medium")
               + text(value, x + 120, y + 28, fit(value, 584 - 136, 16), fill=TEXT))
        parts.append(anim(row, 0.3 + i * 0.1))
    return svg(w, h, "Contact: LinkedIn and GitHub links are listed below the image", "\n".join(parts))


# --------------------------------------------------------------------------- logo files

def logo_files():
    files = {}
    # the "y" descends below the mark, and the "k" rises above it
    lg, lw = logo(0, 24, 96)
    files["vyko-logo.svg"] = svg(int(lw) + 2, 176, "Vyko", lg, animated=False)
    lg, lw = logo(0, 24, 96, fill=BG)
    files["vyko-logo-light.svg"] = svg(int(lw) + 2, 176, "Vyko", lg, animated=False)
    m, mw, mh = mark(0, 0, 28)
    files["vyko-mark.svg"] = svg(int(mw) + 1, int(mh) + 1, "Vyko", m, animated=False)
    # animated logo for the site and anywhere else
    lg, lw = logo(0, 24, 96, delay=0.1)
    files["vyko-logo-animated.svg"] = svg(int(lw) + 2, 176, "Vyko", lg)
    return files


# --------------------------------------------------------------------------- site

SITE_TEMPLATE = Path(__file__).resolve().parent / "site.html"
SITE_OUT = OUT.parent / "docs" / "index.html"


def inline_logo() -> str:
    """The Vyko logo for the site: colors come from the page's Vytra tokens."""
    unit = 96 / (2 * 1.22 + 1)
    hx, vy, u = unit, unit * 1.22, unit
    order = [(0, 0, "t"), (1, 1, "g"), (2, 2, "t"), (3, 1, "g"), (4, 0, "t")]
    rects = "".join(
        f'<rect class="{k}" x="{c * hx + (0.5 if k == "g" else 0):.1f}" y="{24 + r * vy + (0.5 if k == "g" else 0):.1f}" '
        f'width="{u - (1 if k == "g" else 0):.1f}" height="{u - (1 if k == "g" else 0):.1f}" rx="{u * 0.08:.1f}"/>'
        for c, r, k in order
    )
    mw, mh = 4 * hx + u, 2 * vy + u
    size, gap = unit * 5.8, unit * 0.6
    word = text("yko", mw + gap, 24 + mh, size, style="brand").replace('<path fill="#f1f5f9"', '<path class="w"')
    width = mw + gap + measure("yko", size, "brand")
    return (f'<svg class="logo" viewBox="0 0 {width:.0f} 176" role="img" aria-label="Vyko">'
            f'<g>{rects}</g>{word}</svg>').replace("<g>", "<g>", 1)


def site():
    html = SITE_TEMPLATE.read_text(encoding="utf-8")
    SITE_OUT.parent.mkdir(parents=True, exist_ok=True)
    SITE_OUT.write_text(html.replace("<!--LOGO-->", inline_logo()), encoding="utf-8")
    print("wrote docs/index.html")


def main():
    files = {"header.svg": header(), "stack.svg": stack(), "focus.svg": focus(), "footer.svg": footer()}
    files.update(logo_files())
    for name, args in SECTIONS.items():
        files[name] = section(*args)
    for i, (name, args) in enumerate(PROJECTS.items(), start=1):
        files[name] = project(*args, index=i)
    for name, content in files.items():
        (OUT / name).write_text(content, encoding="utf-8")
        print(f"wrote assets/{name} ({len(content) // 1024} KB)")
    site()


if __name__ == "__main__":
    main()
