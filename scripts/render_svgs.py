#!/usr/bin/env python3
"""Render the terminal-style SVGs used by the profile README.

Run from the repository root:

    python3 scripts/render_svgs.py

Design notes
- GitHub shows README images through <img>, so web fonts never load. Every
  monospace run gets an explicit textLength (0.6em per character), which keeps
  columns aligned whether the viewer falls back to Consolas, Menlo, DejaVu Sans
  Mono or Roboto Mono.
- Columns are separate <text> elements with their own x, never padded spaces.
- Panels hold only short, large text. Everything a reader needs to read lives in
  the Markdown, so the page stays usable on a phone.
"""

from __future__ import annotations

from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).resolve().parent.parent / "assets"

FONT = (
    "JetBrains Mono, Fira Code, ui-monospace, SFMono-Regular, Menlo, Consolas, "
    "DejaVu Sans Mono, Liberation Mono, monospace"
)
CHAR = 0.6  # advance width of a monospace glyph, in em

BG = "#0B0F19"
BAR = "#131C31"
BORDER = "#24314F"
FG = "#E2E8F0"
BRIGHT = "#F8FAFC"
MUTED = "#94A3B8"
DIM = "#64748B"
GREEN = "#4ADE80"
BLUE = "#60A5FA"
PURPLE = "#C084FC"
CYAN = "#22D3EE"
YELLOW = "#FACC15"
RED = "#F87171"


def run_width(text: str, size: float) -> float:
    return len(text) * size * CHAR


def text(x, y, parts, size, weight="normal", anchor="start", fill=FG):
    """One monospace run. `parts` is a str or a list of (text, color)."""
    if isinstance(parts, str):
        parts = [(parts, fill)]
    plain = "".join(p for p, _ in parts)
    if not plain:
        return ""
    width = run_width(plain, size)
    spans = "".join(f'<tspan fill="{c}">{escape(p)}</tspan>' for p, c in parts)
    return (
        f'<text x="{x:g}" y="{y:g}" font-family="{FONT}" font-size="{size:g}" '
        f'font-weight="{weight}" text-anchor="{anchor}" xml:space="preserve" '
        f'textLength="{width:.1f}" lengthAdjust="spacingAndGlyphs">{spans}</text>'
    )


def svg(width, height, label, body):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" role="img" aria-label="{escape(label)}">\n'
        f"<title>{escape(label)}</title>\n{body}\n</svg>\n"
    )


def window(width, height, title, inner):
    """Terminal window chrome around `inner`."""
    cx = width / 2
    return f"""<defs><clipPath id="w"><rect width="{width}" height="{height}" rx="12"/></clipPath></defs>
<g clip-path="url(#w)">
<rect width="{width}" height="{height}" fill="{BG}"/>
<rect x="0" y="0" width="{width}" height="36" fill="{BAR}"/>
<path d="M0 36H{width}" stroke="{BORDER}" stroke-width="2"/>
{text(cx, 24, [(title, MUTED)], 14, anchor="middle")}
<g stroke="{MUTED}" stroke-width="1.6" stroke-linecap="round" fill="none">
<path d="M{width - 82} 18h10"/><rect x="{width - 58}" y="13" width="10" height="10" rx="1.5"/>
<path d="M{width - 34} 13l10 10M{width - 24} 13l-10 10" stroke="{RED}"/>
</g>
{inner}
</g>
<rect x="1" y="1" width="{width - 2}" height="{height - 2}" rx="11" fill="none" stroke="{BORDER}" stroke-width="2"/>"""


def prompt(x, y, command, size=20):
    parts = [("vicente", GREEN), ("@", MUTED), ("workspace", BLUE), (" ~ ", PURPLE), ("$ ", MUTED)]
    if command:
        parts.append((command, FG))
    return text(x, y, parts, size), x + run_width("".join(p for p, _ in parts), size)


def cursor(x, y, size):
    h = size * 1.1
    return (
        f'<rect x="{x + 2:.1f}" y="{y - size * 0.85:.1f}" width="{size * 0.55:.1f}" height="{h:.1f}" fill="{FG}">'
        '<animate attributeName="opacity" values="1;1;0;0" keyTimes="0;0.5;0.5;1" dur="1.1s" repeatCount="indefinite"/>'
        "</rect>"
    )


# --------------------------------------------------------------------------- header

TUX = [
    ("        .--.       ", BRIGHT),
    ("       |o_o |      ", BRIGHT),
    ("       |:_/ |      ", YELLOW),
    ("      //   \\ \\     ", BRIGHT),
    ("     (|     | )    ", BRIGHT),
    ("    /'\\_   _/`\\    ", BRIGHT),
    ("    \\___)=(___/    ", YELLOW),
]

NEOFETCH = [
    ("OS", "Arch Linux x86_64"),
    ("Host", "github.com/Vicente-PIlonetto"),
    ("Role", "technical support / software dev"),
    ("Work", "De Paris Sistemas (GDOOR)"),
    ("Study", "Computer Science @ IFC (enrolled)"),
    ("Langs", "Kotlin · C · C++ · Python · Rust · SQL"),
    ("DB", "Firebird · SQLite · PostgreSQL"),
    ("Locale", "pt-BR (native) · en (fluent)"),
]


def header():
    w, h = 1200, 520
    parts = []
    line, _ = prompt(36, 78, "neofetch")
    parts.append(line)

    art_size = 24
    for i, (row, color) in enumerate(TUX):
        parts.append(text(56, 162 + i * 34, row, art_size, weight="bold", fill=color))

    x, size = 450, 20
    parts.append(text(x, 120, [("vicente", CYAN), ("@", MUTED), ("workspace", CYAN)], 24, weight="bold"))
    parts.append(text(x, 146, "─" * 36, size, fill=DIM))
    key_w = 8  # widest key ("Locale") plus ": "
    for i, (key, value) in enumerate(NEOFETCH):
        y = 180 + i * 30
        parts.append(text(x, y, [(key, BLUE), (":", MUTED)], size))
        parts.append(text(x + run_width(" " * key_w, size), y, value, size))

    palette = [
        ["#1E293B", RED, GREEN, YELLOW, BLUE, PURPLE, CYAN, "#CBD5E1"],
        ["#475569", "#FCA5A5", "#86EFAC", "#FDE68A", "#93C5FD", "#D8B4FE", "#67E8F9", BRIGHT],
    ]
    for r, row in enumerate(palette):
        for c, color in enumerate(row):
            parts.append(f'<rect x="{x + c * 36}" y="{430 + r * 18}" width="36" height="18" fill="{color}"/>')

    line, end = prompt(36, 494, "")
    parts.append(line)
    parts.append(cursor(end, 494, 20))
    body = window(w, h, "vicente@workspace: ~", "\n".join(parts))
    return svg(w, h, "neofetch: Vicente Pilonetto, technical support and software developer", body)


# --------------------------------------------------------------------------- section bars

def section(number, name, path, color):
    w, h = 1200, 56
    tab = 92 + run_width(name, 22) + 40
    body = f"""<rect width="{w}" height="{h}" rx="10" fill="{BAR}"/>
<path d="M10 0H84L108 28L84 56H10Q0 56 0 46V10Q0 0 10 0Z" fill="{color}"/>
<path d="M84 0H{tab:.0f}L{tab + 24:.0f} 28L{tab:.0f} 56H84L108 28Z" fill="{BORDER}"/>
{text(44, 36, [(number, BG)], 22, weight="bold", anchor="middle")}
{text(120, 36, name, 22, weight="bold")}
<circle cx="{w - 30 - run_width(path, 16) - 22:.0f}" cy="28" r="5" fill="{color}"/>
{text(w - 30, 34, [(path, DIM)], 16, anchor="end")}"""
    return svg(w, h, f"{number} / {name}", body)


SECTIONS = {
    "section-about.svg": ("01", "about_me", "~/profile/about", BLUE),
    "section-experience.svg": ("02", "experience", "~/profile/work", GREEN),
    "section-work.svg": ("03", "projects", "~/projects", PURPLE),
    "section-stack.svg": ("04", "installed_packages", "/var/lib/pacman", YELLOW),
    "section-focus.svg": ("05", "running_services", "systemctl --user", CYAN),
    "section-connect.svg": ("06", "connect", "~/.contact", RED),
}


# --------------------------------------------------------------------------- project cards

PROJECTS = {
    "project-listonatha.svg": ("listonatha", "Listonatha", "Kotlin · Jetpack Compose · GraphQL", "#A97BFF", "released", GREEN),
    "project-guiapp.svg": ("guiapp", "GUIapp", "Python · FastAPI · C · React", "#3572A5", "in development", YELLOW),
    "project-harpia.svg": ("harpia-linux", "Harpia Linux", "Bash · Linux From Scratch · systemd", "#89E051", "in development", YELLOW),
    "project-hlidskjalf.svg": ("hlidskjalf", "Hliðskjálf", "Rust · QUIC · Windows · Wayland", "#DEA584", "early release", BLUE),
    "project-sessao.svg": ("sessao", "Sessão", "Kotlin · Jetpack Compose · REST", "#A97BFF", "released", GREEN),
    "project-vychat.svg": ("vychat", "VyChat", "Node.js · Socket.IO · WebRTC · React", "#F1E05A", "prototype", BLUE),
}


def project(slug, name, stack, dot, status, status_color, index):
    w, h = 1200, 168
    pill_w = run_width(status, 20) + 44
    inner = "\n".join(
        [
            text(36, 86, [(f"{index:02d} ", DIM), ("~/projects/", DIM), (slug, FG)], 20),
            text(36, 136, name, 40, weight="bold", fill=BRIGHT),
            f'<circle cx="{w - 36 - pill_w - 36 - run_width(stack, 20) - 18:.0f}" cy="130" r="8" fill="{dot}"/>',
            text(w - 36 - pill_w - 36, 137, [(stack, MUTED)], 20, anchor="end"),
            f'<rect x="{w - 36 - pill_w:.0f}" y="110" width="{pill_w:.0f}" height="38" rx="19" '
            f'fill="{status_color}" fill-opacity="0.14" stroke="{status_color}" stroke-opacity="0.55"/>',
            text(w - 36 - pill_w / 2, 136, [(status, status_color)], 20, weight="bold", anchor="middle"),
        ]
    )
    body = window(w, h, f"vicente@workspace: ~/projects/{slug}", inner)
    return svg(w, h, f"{name}: {stack} ({status})", body)


# --------------------------------------------------------------------------- pacman

STACK = [
    ("languages", BLUE, ["kotlin", "c / c++", "python", "rust", "sql", "javascript", "bash"]),
    ("frameworks", PURPLE, ["jetpack-compose", "room / workmanager", "apollo-graphql", "fastapi", "react / vite", "qt6 / pyside6", "godot-4"]),
    ("system", GREEN, ["arch-linux", "windows", "firebird / ibexpert", "sqlite / postgresql", "docker / podman", "proxmox-ve", "git / cmake / gcc"]),
]


def stack():
    w = 1200
    size = 20
    rows = max(len(items) for _, _, items in STACK)
    h = 132 + rows * 34 + 64
    parts = []
    line, _ = prompt(36, 78, "pacman -Qe --groups vicente")
    parts.append(line)
    col_x = [36, 420, 804]
    total = 0
    for (group, color, items), x in zip(STACK, col_x):
        parts.append(text(x, 124, [("::", color), (f" {group}", FG)], size, weight="bold"))
        for i, item in enumerate(items):
            parts.append(text(x + 26, 162 + i * 34, [(item, color)], size))
        total += len(items)
    parts.append(text(36, h - 30, [("total installed: ", DIM), (str(total), FG), ("  ·  always learning", DIM)], 18))
    body = window(w, h, "vicente@workspace: ~ — pacman", "\n".join(parts))
    label = "pacman -Qe: " + "; ".join(f"{g}: {', '.join(i)}" for g, _, i in STACK)
    return svg(w, h, label, body)


# --------------------------------------------------------------------------- systemctl

UNITS = [
    ("support-tools", "diagnostics and automation for support work"),
    ("android-apps", "Kotlin apps that work offline first"),
    ("databases", "Firebird, SQL queries, data repair"),
    ("linux-internals", "LFS, boot, filesystems, packaging"),
    ("networked-tools", "QUIC, WebSockets, self-hosting"),
    ("low-level", "C, Rust and how the OS really works"),
]


def focus():
    w = 1200
    size = 19
    h = 150 + len(UNITS) * 36 + 50
    parts = []
    line, _ = prompt(36, 78, "systemctl --user list-units --state=running")
    parts.append(line)
    cols = [60, 350, 440, 540]
    head = [("UNIT", cols[0]), ("LOAD", cols[1]), ("SUB", cols[2]), ("DESCRIPTION", cols[3])]
    for label, x in head:
        parts.append(text(x, 122, [(label, DIM)], size))
    for i, (unit, desc) in enumerate(UNITS):
        y = 162 + i * 36
        parts.append(
            f'<circle cx="40" cy="{y - 6}" r="6" fill="{GREEN}"><animate attributeName="opacity" '
            f'values="1;0.35;1" dur="2.4s" begin="{i * 0.4:.1f}s" repeatCount="indefinite"/></circle>'
        )
        parts.append(text(cols[0], y, f"{unit}.service", size))
        parts.append(text(cols[1], y, [("loaded", MUTED)], size))
        parts.append(text(cols[2], y, [("running", GREEN)], size))
        parts.append(text(cols[3], y, [(desc, MUTED)], size))
    parts.append(text(36, h - 28, [(f"{len(UNITS)} loaded units listed.", DIM)], 18))
    body = window(w, h, "vicente@workspace: ~ — systemctl", "\n".join(parts))
    label = "Running services: " + "; ".join(f"{u}: {d}" for u, d in UNITS)
    return svg(w, h, label, body)


# --------------------------------------------------------------------------- footer

CONTACT = [
    ("linkedin", "linkedin.com/in/vicente-dagostin-pilonetto-95a16a336"),
    ("github", "github.com/Vicente-PIlonetto"),
    ("languages", "Portuguese (native) · English (fluent)"),
    ("open to", "technical support and software engineering roles"),
]


def footer():
    w, h = 1200, 300
    size = 20
    parts = []
    line, _ = prompt(36, 82, "cat ~/.contact")
    parts.append(line)
    for i, (key, value) in enumerate(CONTACT):
        y = 124 + i * 32
        parts.append(text(36, y, [(key, BLUE)], size))
        parts.append(text(36 + run_width(" " * 11, size), y, value, size))
    line, end = prompt(36, 270, "exit")
    parts.append(line)
    body = window(w, h, "vicente@workspace: ~", "\n".join(parts))
    return svg(w, h, "Contact: LinkedIn and GitHub links are listed below the image", body)


def main():
    files = {"header.svg": header(), "stack.svg": stack(), "focus.svg": focus(), "footer.svg": footer()}
    for name, args in SECTIONS.items():
        files[name] = section(*args)
    for i, (name, args) in enumerate(PROJECTS.items(), start=1):
        files[name] = project(*args, index=i)
    for name, content in files.items():
        (OUT / name).write_text(content, encoding="utf-8")
        print(f"wrote assets/{name}")


if __name__ == "__main__":
    main()
