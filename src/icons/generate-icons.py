#!/usr/bin/env python3
"""Generate macOS-inspired SVG icons for the MacBook icon theme."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent / "scalable"


def write(rel, content):
    p = ROOT / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content.strip() + "\n")


# Base macOS-like blue folder with a soft gradient and tab
def folder(inner="", gradient=("#68b6ff", "#1f7ff5"), open_variant=False):
    c1, c2 = gradient
    back = f"""
    <defs>
      <linearGradient id="g" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stop-color="{c1}"/>
        <stop offset="1" stop-color="{c2}"/>
      </linearGradient>
      <linearGradient id="g2" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stop-color="#9ad3ff"/>
        <stop offset="1" stop-color="#4ea8ff"/>
      </linearGradient>
    </defs>"""
    if open_variant:
        body = f"""
        <path d="M4 16 Q4 11 9 11 H20 L24 16 H56 Q62 16 62 22 L60 25 H8 Q4 25 4 21 Z" fill="{c2}"/>
        <path d="M6 24 H60 L55 56 Q54 60 49 60 H11 Q7 60 6 56 Z" fill="url(#g)"/>
        <path d="M6 24 H60 L58 30 H6 Z" fill="url(#g2)" opacity="0.75"/>"""
    else:
        body = f"""
        <path d="M4 17 Q4 11 10 11 H23 L27 16 H56 Q62 16 62 22 V54 Q62 60 56 60 H10 Q4 60 4 54 Z" fill="url(#g)"/>
        <path d="M4 22 Q4 16 10 16 H62 V22 H4 Z" fill="url(#g2)" opacity="0.70"/>"""
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
  {back}
  {body}
  {inner}
  <path d="M4 17 Q4 11 10 11 H23 L27 16 H56 Q62 16 62 22 V54 Q62 60 56 60 H10 Q4 60 4 54 Z"
        fill="none" stroke="#ffffff" stroke-opacity="0.28" stroke-width="1.5"/>
</svg>"""


def glyph(mark):
    return f'<g fill="#ffffff" fill-opacity="0.92" transform="translate(16,24) scale(0.5)">{mark}</g>'


ICONS = {
    "places/folder.svg": folder(),
    "places/folder-open.svg": folder(open_variant=True),
    "places/folder-remote.svg": folder(glyph('<path d="M20 8h24v6H20zM10 18h44v28H10z" opacity=".85"/>')),
    "places/folder-documents.svg": folder(glyph('<path d="M14 4h22l10 10v38H14z"/><path d="M36 4v10h10" fill="#4ea8ff"/>')),
    "places/folder-download.svg": folder(glyph('<path d="M25 8h6v20l7-7 4 4-14 14L14 25l4-4 7 7z"/>')),
    "places/folder-music.svg": folder(glyph('<path d="M24 42V14l20-4v28a6 6 0 1 1-4-6V17l-12 2v23a6 6 0 1 1-4-6z"/>')),
    "places/folder-pictures.svg": folder(glyph('<path d="M8 14h40v28H8z"/><circle cx="20" cy="23" r="4" fill="#4ea8ff"/><path d="M12 38l10-10 8 8 6-6 10 10z" fill="#4ea8ff"/>')),
    "places/folder-videos.svg": folder(glyph('<rect x="10" y="14" width="36" height="28" rx="4"/><path d="M24 21l12 7-12 7z" fill="#4ea8ff"/>')),
    "places/folder-templates.svg": folder(glyph('<path d="M10 10h40v36H10z" fill="none" stroke="#fff" stroke-width="4"/><path d="M18 20h28M18 30h20M18 40h24" stroke="#fff" stroke-width="4"/>')),
    "places/folder-publicshare.svg": folder(glyph('<circle cx="26" cy="18" r="7"/><path d="M12 44c0-8 6-13 14-13s14 5 14 13z"/>')),
    "places/user-home.svg": folder(glyph('<path d="M6 30L26 10l20 20h-6v22H12V30z"/><path d="M22 38h8v14h-8z" fill="#4ea8ff"/>')),
    "places/user-trash.svg": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
  <defs><linearGradient id="t" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="#e8e8ed"/><stop offset="0.5" stop-color="#ffffff"/><stop offset="1" stop-color="#d6d6dc"/>
  </linearGradient></defs>
  <path d="M14 16h36l-3 42a4 4 0 0 1-4 4H21a4 4 0 0 1-4-4z" fill="url(#t)" stroke="#a8a8b0" stroke-width="1.5"/>
  <path d="M10 12h44v5H10z" fill="#d8d8de" stroke="#a8a8b0" stroke-width="1"/>
  <path d="M25 8h14v4H25z" fill="#c8c8d0"/>
  <path d="M24 24v32M32 24v32M40 24v32" stroke="#b8b8c0" stroke-width="2"/>
</svg>""",
    "places/drive-harddisk.svg": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
  <defs><linearGradient id="d" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#fafafc"/><stop offset="1" stop-color="#d4d4dc"/>
  </linearGradient></defs>
  <rect x="4" y="18" width="56" height="30" rx="6" fill="url(#d)" stroke="#a8a8b2" stroke-width="1.5"/>
  <circle cx="48" cy="33" r="3" fill="#34c759"/>
  <path d="M12 33h26" stroke="#b0b0ba" stroke-width="2" stroke-linecap="round"/>
</svg>""",
    "apps/org.gnome.Nautilus.svg": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 128 128">
  <defs>
    <linearGradient id="b" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#5cc0ff"/><stop offset="1" stop-color="#1478f0"/>
    </linearGradient>
  </defs>
  <rect x="6" y="6" width="116" height="116" rx="26" fill="url(#b)"/>
  <path d="M30 42h68v56a8 8 0 0 1-8 8H38a8 8 0 0 1-8-8z" fill="#ffffff"/>
  <path d="M30 42a8 8 0 0 1 8-8h17l8 9h27a8 8 0 0 1 8 8v5H30z" fill="#e6f3ff"/>
  <path d="M42 78c11 12 33 12 44 0" fill="none" stroke="#1478f0" stroke-width="6" stroke-linecap="round"/>
  <circle cx="50" cy="66" r="4" fill="#1478f0"/><circle cx="78" cy="66" r="4" fill="#1478f0"/>
</svg>""",
    "apps/org.gnome.Terminal.svg": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 128 128">
  <defs><linearGradient id="k" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#4a4a52"/><stop offset="1" stop-color="#1c1c22"/>
  </linearGradient></defs>
  <rect x="6" y="6" width="116" height="116" rx="26" fill="url(#k)" stroke="#ffffff" stroke-opacity="0.15" stroke-width="2"/>
  <rect x="18" y="20" width="92" height="88" rx="10" fill="#141418"/>
  <path d="M36 46l16 14-16 14" fill="none" stroke="#ffffff" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M60 76h26" fill="none" stroke="#30d158" stroke-width="7" stroke-linecap="round"/>
</svg>""",
    "apps/org.gnome.TextEditor.svg": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 128 128">
  <defs><linearGradient id="p" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#e9edf3"/>
  </linearGradient></defs>
  <rect x="6" y="6" width="116" height="116" rx="26" fill="url(#p)" stroke="#c6ccd6" stroke-width="2"/>
  <path d="M30 26h46l22 22v54a6 6 0 0 1-6 6H30a6 6 0 0 1-6-6V32a6 6 0 0 1 6-6z" fill="#ffffff" stroke="#c6ccd6" stroke-width="2"/>
  <path d="M76 26v22h22" fill="none" stroke="#c6ccd6" stroke-width="2"/>
  <path d="M38 60h52M38 74h52M38 88h36" stroke="#007aff" stroke-width="5" stroke-linecap="round"/>
</svg>""",
}

if __name__ == "__main__":
    for rel, content in ICONS.items():
        write(rel, content)
    # aliases
    (ROOT / "apps/utilities-terminal.svg").write_text((ROOT / "apps/org.gnome.Terminal.svg").read_text())
    (ROOT / "apps/org.gnome.gedit.svg").write_text((ROOT / "apps/org.gnome.TextEditor.svg").read_text())
    (ROOT / "places/folder-public.svg").write_text((ROOT / "places/folder-publicshare.svg").read_text())
    print("generated", len(ICONS) + 3, "icons")
