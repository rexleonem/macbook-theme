#!/usr/bin/env python3
"""Generate crisp traffic-light PNGs for the Metacity window decoration theme."""
from pathlib import Path
from PIL import Image, ImageDraw

OUT = Path(__file__).resolve().parent / "assets"
OUT.mkdir(parents=True, exist_ok=True)
S = 4  # supersampling factor
SIZE = 24

COLORS = {
    "close": ((255, 95, 87), (224, 68, 62)),
    "minimize": ((254, 188, 46), (222, 161, 35)),
    "maximize": ((40, 200, 64), (26, 171, 41)),
}


def circle(d, cx, cy, r, fill, outline=None, width=1):
    box = [cx - r, cy - r, cx + r, cy + r]
    d.ellipse(box, fill=fill, outline=outline, width=width)


def make(name, state, color_pair):
    fill, border = color_pair
    img = Image.new("RGBA", (SIZE * S, SIZE * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(img, "RGBA")
    cx = cy = SIZE * S / 2
    r = 7.0 * S
    if state.startswith("unfocused"):
        fill = (150, 150, 155, 190)
        border = (120, 120, 125, 200)
    if state.endswith("prelight"):
        fill = tuple(min(255, c + 12) for c in fill[:3]) + (255,)
    if state.endswith("pressed"):
        fill = tuple(max(0, c - 25) for c in fill[:3]) + (255,)
    circle(d, cx, cy, r, fill, border, width=1 * S)

    # Glyph appears on hover / pressed, matching macOS
    if state.endswith(("prelight", "pressed")):
        glyph = (60, 45, 45, 175)
        w = int(1.4 * S)
        if name == "close":
            d.line([(cx - 2.6 * S, cy - 2.6 * S), (cx + 2.6 * S, cy + 2.6 * S)], fill=glyph, width=w)
            d.line([(cx + 2.6 * S, cy - 2.6 * S), (cx - 2.6 * S, cy + 2.6 * S)], fill=glyph, width=w)
        elif name == "minimize":
            d.line([(cx - 3 * S, cy), (cx + 3 * S, cy)], fill=glyph, width=w)
        elif name == "maximize":
            d.line([(cx - 2.6 * S, cy), (cx + 2.6 * S, cy)], fill=glyph, width=w)
            d.line([(cx, cy - 2.6 * S), (cx, cy + 2.6 * S)], fill=glyph, width=w)

    img = img.resize((SIZE, SIZE), Image.Resampling.LANCZOS)
    fname = f"{name}_{state}.png"
    img.save(OUT / fname)
    return fname


if __name__ == "__main__":
    for name, pair in COLORS.items():
        for state in ("focused_normal", "focused_prelight", "focused_pressed",
                      "unfocused", "unfocused_prelight", "unfocused_pressed"):
            print(make(name, state, pair))
