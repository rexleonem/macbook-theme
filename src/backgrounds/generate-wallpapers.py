#!/usr/bin/env python3
"""Generate macOS-inspired flowing-gradient wallpapers (light & dark).

Pure Pillow implementation: layered blurred ribbons over a smooth radial/linear
gradient base, finished with fine film grain to avoid banding.
"""
import math
import random
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageChops

W, H = 3072, 1728
SW, SH = 768, 432  # paint at 1/4 scale, then upscale smoothly


def lerp(a, b, t):
    return a + (b - a) * t


def mix(c1, c2, t):
    return tuple(int(lerp(a, b, t)) for a, b in zip(c1, c2))


def base_gradient(stops, glows):
    """Vertical gradient with additive soft radial glows at SW x SH."""
    img = Image.new("RGB", (SW, SH))
    px = img.load()
    # precompute glow centers in small-space
    glow_data = [
        (gx * SW, gy * SH, rx * SW, ry * SH, color, strength)
        for gx, gy, rx, ry, color, strength in glows
    ]
    for y in range(SH):
        ty = y / (SH - 1)
        # find surrounding gradient stops
        for i in range(len(stops) - 1):
            p0, c0 = stops[i]
            p1, c1 = stops[i + 1]
            if p0 <= ty <= p1 or (i == len(stops) - 2 and ty > p1):
                t = max(0.0, min(1.0, (ty - p0) / (p1 - p0)))
                row = mix(c0, c1, t)
                break
        for x in range(SW):
            r, g, b = row
            for gx, gy, rx, ry, gc, strength in glow_data:
                d = ((x - gx) / rx) ** 2 + ((y - gy) / ry) ** 2
                if d < 1.0:
                    w = (1.0 - d) ** 2 * strength
                    r = r * (1 - w) + gc[0] * w
                    g = g * (1 - w) + gc[1] * w
                    b = b * (1 - w) + gc[2] * w
            px[x, y] = (int(r), int(g), int(b))
    return img


def ribbon_layer(size, bands, blur=26):
    """Draw sweeping filled wave bands with soft edges."""
    w, h = size
    layer = Image.new("RGBA", size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer, "RGBA")
    for color, amp, phase, freq, y0, thickness, tilt in bands:
        top, bottom = [], []
        for step in range(0, w + 8, 8):
            x = step
            u = x / w
            wave = (
                math.sin(u * math.pi * freq + phase) * amp
                + math.sin(u * math.pi * (freq * 0.53) + phase * 1.7) * amp * 0.42
            )
            yc = y0 * h + wave + (u - 0.5) * tilt * h
            top.append((x, yc - thickness * h / 2))
            bottom.append((x, yc + thickness * h / 2))
        d.polygon(top + list(reversed(bottom)), fill=color)
    return layer.filter(ImageFilter.GaussianBlur(blur))


def finish(img, out_path, grain=5):
    up = img.resize((W, H), Image.Resampling.LANCZOS)
    noise = Image.effect_noise((W, H), 26).convert("RGB")
    # center noise around 128 and blend subtly
    noise = ImageChops.add(ImageChops.subtract(noise, Image.new("RGB", (W, H), (128, 128, 128))),
                           Image.new("RGB", (W, H), (128, 128, 128)))
    up = Image.blend(up, ImageChops.add(up, ImageChops.subtract(noise, Image.new("RGB", (W, H), (128, 128, 128)))), grain / 100)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    up.save(out_path, "PNG", optimize=True)
    print("wrote", out_path, up.size)


def make_light(out_path):
    base = base_gradient(
        stops=[
            (0.00, (108, 168, 240)),
            (0.35, (160, 190, 248)),
            (0.66, (238, 190, 214)),
            (1.00, (255, 190, 150)),
        ],
        glows=[
            (0.20, 0.18, 0.55, 0.60, (110, 215, 255), 0.45),
            (0.78, 0.28, 0.45, 0.50, (255, 170, 220), 0.40),
            (0.52, 0.92, 0.65, 0.45, (255, 220, 160), 0.55),
            (0.06, 0.78, 0.40, 0.45, (135, 130, 235), 0.35),
        ],
    )
    bands = [
        ((255, 255, 255, 78), 42, 0.4, 1.35, 0.52, 0.42, 0.25),
        ((130, 150, 255, 95), 52, 2.1, 1.15, 0.68, 0.38, -0.18),
        ((255, 155, 195, 105), 38, 4.0, 1.55, 0.80, 0.34, 0.22),
        ((255, 220, 160, 125), 30, 1.2, 1.25, 0.92, 0.30, -0.10),
        ((92, 120, 225, 80), 46, 3.4, 0.95, 0.38, 0.26, 0.15),
        ((255, 255, 255, 55), 26, 5.1, 1.75, 0.24, 0.20, -0.12),
    ]
    layer = ribbon_layer((SW, SH), bands, blur=22)
    out = Image.alpha_composite(base.convert("RGBA"), layer).convert("RGB")
    finish(out, out_path, grain=4)


def make_dark(out_path):
    base = base_gradient(
        stops=[
            (0.00, (8, 12, 34)),
            (0.40, (18, 18, 54)),
            (0.75, (36, 20, 62)),
            (1.00, (56, 24, 56)),
        ],
        glows=[
            (0.18, 0.22, 0.55, 0.55, (38, 90, 210), 0.45),
            (0.80, 0.35, 0.48, 0.50, (150, 55, 190), 0.42),
            (0.50, 0.90, 0.62, 0.42, (235, 95, 110), 0.38),
            (0.92, 0.82, 0.35, 0.40, (255, 150, 90), 0.30),
        ],
    )
    bands = [
        ((65, 110, 235, 95), 48, 0.6, 1.30, 0.48, 0.40, 0.22),
        ((135, 65, 215, 105), 44, 2.5, 1.10, 0.65, 0.36, -0.20),
        ((225, 75, 160, 95), 34, 4.2, 1.50, 0.80, 0.32, 0.18),
        ((255, 145, 95, 80), 28, 1.5, 1.20, 0.94, 0.28, -0.12),
        ((60, 140, 240, 65), 42, 3.7, 0.90, 0.30, 0.24, 0.14),
        ((190, 120, 255, 55), 30, 5.0, 1.65, 0.18, 0.18, -0.10),
    ]
    layer = ribbon_layer((SW, SH), bands, blur=24)
    out = Image.alpha_composite(base.convert("RGBA"), layer).convert("RGB")
    finish(out, out_path, grain=5)


if __name__ == "__main__":
    out = Path(__file__).resolve().parent.parent.parent / "wallpapers"
    make_light(out / "macbook-light.png")
    make_dark(out / "macbook-dark.png")
