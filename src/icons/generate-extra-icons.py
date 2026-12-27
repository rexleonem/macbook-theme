#!/usr/bin/env python3
"""Generate additional macOS-style squircle app icons and SF Symbols-like status icons.

All artwork is original, freely redistributable SVG inspired by macOS design
language (squircles, soft gradients, rounded stroke caps).
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent / "scalable"


def write(rel, content):
    p = ROOT / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content.strip() + "\n")


def squircle(inner, c1, c2, c3=None, radius=28):
    c3 = c3 or c2
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 128 128">
  <defs>
    <linearGradient id="bg" x1="0.2" y1="0" x2="0.8" y2="1">
      <stop offset="0" stop-color="{c1}"/>
      <stop offset="0.55" stop-color="{c2}"/>
      <stop offset="1" stop-color="{c3}"/>
    </linearGradient>
    <linearGradient id="gloss" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#ffffff" stop-opacity="0.28"/>
      <stop offset="0.45" stop-color="#ffffff" stop-opacity="0.03"/>
    </linearGradient>
  </defs>
  <rect x="6" y="6" width="116" height="116" rx="{radius}" fill="url(#bg)"/>
  <rect x="6" y="6" width="116" height="116" rx="{radius}" fill="url(#gloss)"/>
  <rect x="6.75" y="6.75" width="114.5" height="114.5" rx="{radius - 0.75}"
        fill="none" stroke="#ffffff" stroke-opacity="0.25" stroke-width="1.5"/>
  {inner}
</svg>"""


APPS = {}

# Finder-style Files (used by Nemo via system-file-manager)
APPS["apps/system-file-manager.svg"] = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 128 128">
  <defs>
    <linearGradient id="l" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#68c6ff"/><stop offset="1" stop-color="#1e8bff"/>
    </linearGradient>
    <clipPath id="sq"><rect x="6" y="6" width="116" height="116" rx="28"/></clipPath>
  </defs>
  <g clip-path="url(#sq)">
    <rect x="6" y="6" width="58" height="116" fill="url(#l)"/>
    <rect x="64" y="6" width="58" height="116" fill="#f5f8fc"/>
    <path d="M14 78c12 14 32 14 44 0" fill="none" stroke="#1e8bff" stroke-width="6" stroke-linecap="round"/>
    <path d="M70 78c12 14 32 14 44 0" fill="none" stroke="#1e8bff" stroke-width="6" stroke-linecap="round"/>
    <rect x="28" y="48" width="6" height="12" rx="3" fill="#144f9e"/>
    <rect x="94" y="48" width="6" height="12" rx="3" fill="#144f9e"/>
    <path d="M32 34l16 8-16 8z" fill="#e8f6ff"/>
    <path d="M96 34L80 42l16 8z" fill="#d8ecff"/>
  </g>
  <rect x="6.75" y="6.75" width="114.5" height="114.5" rx="27.25" fill="none"
        stroke="#ffffff" stroke-opacity="0.35" stroke-width="1.5"/>
</svg>"""

APPS["apps/org.kde.dolphin.svg"] = squircle("""
  <path d="M30 52h68v42a8 8 0 0 1-8 8H38a8 8 0 0 1-8-8z" fill="#ffffff"/>
  <path d="M30 52a8 8 0 0 1 8-8h16l8 10h28a8 8 0 0 1 8 8v4H30z" fill="#dbeeff"/>
  <path d="M40 78c14 10 34 10 48-2" fill="none" stroke="#1478f0" stroke-width="6" stroke-linecap="round"/>
""", "#6cc8ff", "#2b8dff", "#1267e8")

# Chrome — colorful ring on a frosted white squircle
APPS["apps/google-chrome.svg"] = squircle("""
  <circle cx="64" cy="64" r="34" fill="#ffffff"/>
  <path d="M64 30a34 34 0 0 1 29.4 17H64a17 17 0 0 0-14.7 8.5L36.6 42.4A34 34 0 0 1 64 30z" fill="#ea4335"/>
  <path d="M93.4 47A34 34 0 0 1 78.5 95L64 69a17 17 0 0 0 14.7-25.5z" fill="#fbbc05"/>
  <path d="M78.5 95A34 34 0 0 1 36.6 42.4L49.3 64.5A17 17 0 0 0 64 95z" fill="#34a853"/>
  <circle cx="64" cy="64" r="15" fill="#ffffff"/>
  <circle cx="64" cy="64" r="11" fill="#4285f4"/>
""", "#ffffff", "#eef2f7", "#dfe6ef")

# Firefox — stylized flame swoosh
APPS["apps/firefox.svg"] = squircle("""
  <path d="M88 34c-10-8-28-7-38 4-7 8-8 18-4 27-8-2-12-9-12-16-6 9-7 22-1 32 7 12 22 17 36 14 15-3 25-16 24-32 4 5 5 11 3 17 8-9 10-25 4-35-3-5-7-9-12-11z" fill="#ff9d2e"/>
  <path d="M77 44c-8-6-20-4-25 5-4 7-1 15 5 19 3-5 9-7 15-5 6 2 9 8 8 14 7-4 11-12 9-20-1-6-5-10-12-13z" fill="#ff5c2b"/>
  <path d="M52 77c4 12 16 19 29 16-6 8-18 11-28 6-12-6-17-20-11-32 2-4 5-7 9-9-3 7-3 14 1 19z" fill="#ffd24d"/>
""", "#ff9a3c", "#ff6a2b", "#e8432e")

# System Settings — silver aluminum squircle with macOS gear
gear = """
  <g fill="#f5f5f7">
    <circle cx="64" cy="64" r="34" fill="none" stroke="#f5f5f7" stroke-width="12" stroke-dasharray="13 8"/>
    <circle cx="64" cy="64" r="19" fill="#8e8e95"/>
    <circle cx="64" cy="64" r="12" fill="#e5e5ea"/>
  </g>
"""
APPS["apps/org.gnome.Settings.svg"] = squircle(gear, "#a8a8b0", "#7c7c86", "#5c5c66")
APPS["apps/preferences-system.svg"] = APPS["apps/org.gnome.Settings.svg"]
APPS["apps/gnome-control-center.svg"] = APPS["apps/org.gnome.Settings.svg"]

# Help — blue book with question mark
APPS["apps/org.gnome.Yelp.svg"] = squircle("""
  <path d="M32 30h50a10 10 0 0 1 10 10v58H42a10 10 0 0 0-10 10z" fill="#ffffff"/>
  <path d="M32 30a10 10 0 0 0-10 10v58a10 10 0 0 1 10-10z" fill="#d8e8ff"/>
  <text x="62" y="80" font-family="sans-serif" font-size="48" font-weight="700"
        text-anchor="middle" fill="#1f7ff5">?</text>
""", "#62c0ff", "#2685f5", "#0b62d6")

# App Center — macOS App Store-style "A"
APPS["apps/snap-store.svg"] = squircle("""
  <path d="M64 28L38 92h13l5-12h16l5 12h13zM64 46l6 16H58z" fill="#ffffff"/>
  <rect x="44" y="74" width="40" height="5" rx="2.5" fill="#ffffff" opacity="0.7"/>
""", "#36b7ff", "#0b84ff", "#0a5ee0")
APPS["apps/snap-store_snap-store.svg"] = APPS["apps/snap-store.svg"]

# Opencode — dark squircle with geometric code mark
APPS["apps/ai.opencode.svg"] = squircle("""
  <path d="M48 46L30 64l18 18" fill="none" stroke="#f5f5f7" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M80 46l18 18-18 18" fill="none" stroke="#f5f5f7" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M70 40L58 88" fill="none" stroke="#0a84ff" stroke-width="7" stroke-linecap="round"/>
""", "#3c3c44", "#222228", "#141418")

# Claude — warm terracotta squircle with starburst
APPS["apps/claude-desktop.svg"] = squircle("""
  <g stroke="#fff5eb" stroke-width="7" stroke-linecap="round">
    <path d="M64 30v68M30 64h68M40 40l48 48M88 40L40 88"/>
  </g>
  <circle cx="64" cy="64" r="10" fill="#fff5eb"/>
""", "#f0a27a", "#d97757", "#b95b3c")

# Calendar
APPS["apps/org.gnome.Calendar.svg"] = squircle("""
  <rect x="24" y="24" width="80" height="80" rx="14" fill="#ffffff"/>
  <path d="M24 38a14 14 0 0 1 14-14h52a14 14 0 0 1 14 14v12H24z" fill="#ff3b30"/>
  <text x="64" y="88" font-family="sans-serif" font-size="42" font-weight="600"
        text-anchor="middle" fill="#1d1d1f">27</text>
""", "#f5f5f7", "#e5e5ea", "#d8d8de")

# Photos — colorful flower pinwheel
petals = ""
colors = ["#ff5f57", "#ff9f0a", "#ffd60a", "#30d158", "#32ade6", "#0a84ff", "#bf5af2", "#ff375f"]
for i, col in enumerate(colors):
    petals += f'<ellipse cx="64" cy="42" rx="11" ry="22" fill="{col}" opacity="0.88" transform="rotate({i*45} 64 64)"/>'
APPS["apps/org.gnome.Photos.svg"] = squircle(petals, "#ffffff", "#f2f2f7", "#e5e5ea")

# Music
APPS["apps/org.gnome.Music.svg"] = squircle("""
  <path d="M56 88V40l34-8v48" fill="none" stroke="#ffffff" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="46" cy="88" r="11" fill="#ffffff"/>
  <circle cx="80" cy="80" r="11" fill="#ffffff"/>
""", "#ff6b8b", "#fa2d55", "#d91c45")

# Videos / Totem
APPS["apps/org.gnome.Totem.svg"] = squircle("""
  <rect x="24" y="34" width="80" height="60" rx="12" fill="#ffffff" opacity="0.96"/>
  <path d="M54 48l28 16-28 16z" fill="#ff6a2b"/>
""", "#ffb340", "#ff8c2b", "#f26522")

# -------------------------------------------------------------------------
# SF Symbols-like status icons (monochrome #bebebe is tinted by GNOME Shell)
# -------------------------------------------------------------------------
S = '#bebebe'
STATUS = {}

def svg(body, vb="0 0 24 24"):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" fill="none"><g fill="{S}" stroke="{S}" stroke-linecap="round" stroke-linejoin="round">{body}</g></svg>'

STATUS["status/network-wireless-symbolic.svg"] = svg("""
  <path d="M2.5 8.5a15 15 0 0 1 19 0" fill="none" stroke-width="2.4"/>
  <path d="M6 12a10 10 0 0 1 12 0" fill="none" stroke-width="2.4"/>
  <path d="M9.5 15.5a5 5 0 0 1 5 0" fill="none" stroke-width="2.4"/>
  <circle cx="12" cy="19" r="1.6" stroke="none"/>
""")
STATUS["status/network-wired-symbolic.svg"] = svg("""
  <rect x="3" y="5" width="18" height="14" rx="3" fill="none" stroke-width="2"/>
  <path d="M7 12h3M13 12h4" fill="none" stroke-width="2.4"/>
  <circle cx="9" cy="12" r="1.2" stroke="none"/><circle cx="15" cy="12" r="1.2" stroke="none"/>
""")
STATUS["status/network-vpn-symbolic.svg"] = svg("""
  <rect x="5" y="10" width="14" height="10" rx="2.5" fill="none" stroke-width="2"/>
  <path d="M8.5 10V7a3.5 3.5 0 0 1 7 0v3" fill="none" stroke-width="2"/>
""")
STATUS["status/bluetooth-symbolic.svg"] = svg("""
  <path d="M8 7l8 10-4 3V4l4 3-8 10" fill="none" stroke-width="2"/>
""")

def battery(level, charging=False):
    fill_w = 15 * level
    bolt = '<path d="M13.5 8l-3 5h2.5l-1.5 4 4-5.5h-2.5z" stroke="none"/>' if charging else ''
    return svg(f"""
      <rect x="2" y="7" width="18" height="11" rx="3" fill="none" stroke-width="1.8"/>
      <rect x="21" y="10.5" width="2" height="4" rx="1" stroke="none"/>
      <rect x="4" y="9" width="{fill_w:.1f}" height="7" rx="1.5" stroke="none"/>
      {bolt}
    """)

STATUS["status/battery-full-symbolic.svg"] = battery(1.0)
STATUS["status/battery-medium-symbolic.svg"] = battery(0.55)
STATUS["status/battery-low-symbolic.svg"] = battery(0.2)
STATUS["status/battery-charging-symbolic.svg"] = battery(0.7, True)
STATUS["status/battery-full-charging-symbolic.svg"] = battery(1.0, True)

def volume(bars, muted=False):
    body = """
      <path d="M4 9h4l5-4v14l-5-4H4z" fill="none" stroke-width="1.8"/>
    """
    if muted:
        body += '<path d="M16 9l5 6M21 9l-5 6" fill="none" stroke-width="2.2"/>'
    else:
        if bars >= 1:
            body += '<path d="M16 9a4 4 0 0 1 0 6" fill="none" stroke-width="2"/>'
        if bars >= 2:
            body += '<path d="M18.5 6.5a7.5 7.5 0 0 1 0 11" fill="none" stroke-width="2"/>'
        if bars >= 3:
            body += '<path d="M21 4a11 11 0 0 1 0 16" fill="none" stroke-width="2"/>'
    return svg(body)

STATUS["status/audio-volume-high-symbolic.svg"] = volume(3)
STATUS["status/audio-volume-medium-symbolic.svg"] = volume(2)
STATUS["status/audio-volume-low-symbolic.svg"] = volume(1)
STATUS["status/audio-volume-muted-symbolic.svg"] = volume(0, True)

STATUS["status/system-power-symbolic.svg"] = svg("""
  <path d="M12 3v9" fill="none" stroke-width="2.4"/>
  <path d="M7 6.5a8 8 0 1 0 10 0" fill="none" stroke-width="2.4"/>
""")

if __name__ == "__main__":
    for rel, content in APPS.items():
        write(rel, content)
    for rel, content in STATUS.items():
        write(rel, content)
    print(f"generated {len(APPS)} app + {len(STATUS)} status icons")
