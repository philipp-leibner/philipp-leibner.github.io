"""Draws the square pictures in assets/img.

Usage: uv run --with matplotlib --with pillow tools/pictures.py FIGURE8.png
FIGURE8.png is the heat map from Goersch et al. (2025), CC BY 3.0 US,
https://doi.org/10.36001/phmconf.2025.v17i1.4336
"""
import math
import random
import sys
from pathlib import Path

import numpy as np
from matplotlib import colormaps
from PIL import Image

OUT = Path(__file__).parent.parent / "assets/img"
PITCH = 8
BLUE_FROM = 6  # mm


def svg(name, w, h, groups):
    paths = "".join(
        f'<path fill="{fill}" d="{"".join(squares)}"/>' for fill, squares in sorted(groups.items())
    )
    (OUT / name).write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{paths}</svg>\n'
    )


def square(x, y, s):
    return f"M{x - s / 2:.1f} {y - s / 2:.1f}h{s:.1f}v{s:.1f}h-{s:.1f}z"


def heatmap(source):
    # Panel of the figure: 5,000 to 10,000 m, colour scale 0 to 15 mm (viridis)
    pixels = np.asarray(Image.open(source).convert("RGB"), float)[79:436, 212:1505]
    scale = colormaps["viridis"](np.linspace(0, 1, 256))[:, :3] * 255
    dist = ((pixels[:, :, None, :] - scale) ** 2).sum(-1)
    value = dist.argmin(-1) / 255 * 15
    value[dist.min(-1) > 150] = np.nan  # dashed station lines are not data

    full = np.array([
        [np.nanmedian(cell) for cell in np.array_split(band, 130, axis=1)]
        for band in np.array_split(value, 32, axis=0)
    ])
    # For phones, the larger of two neighbours, so that no conspicuous place gets lost
    small = np.maximum(full[:, ::2], full[:, 1::2])
    for name, grid in (("track-quality.svg", full), ("track-quality-small.svg", small)):
        groups = {}
        rows, cols = grid.shape
        for r in range(rows):
            for c in range(cols):
                v = grid[r, c]
                blue = v >= BLUE_FROM
                level = min(1, 0.16 + 0.84 * v / 11)
                grey = round(255 * min(1, 0.2 + 0.62 * v / BLUE_FROM))
                fill = "#7ea2ff" if blue else "#" + f"{grey // 16 * 17:02x}" * 3
                size = 2 + 4.6 * math.sqrt(level)
                groups.setdefault(fill, []).append(square((c + 0.5) * PITCH, (r + 0.5) * PITCH, size))
        svg(name, cols * PITCH, rows * PITCH, groups)


def noise_to_track():
    rnd = random.Random(7)
    w, h, groups = 720, 480, {}

    def line(x, k):
        return 34 * math.sin(x / 47 + k) + 21 * math.sin(x / 21 + 2 * k) + 9 * math.sin(x / 9.3 + k)

    for k, mid in ((0.4, 165), (2.1, 315)):
        for x in range(8, w - 8, 3):
            order = min(1, max(0, (x / w - 0.12) / 0.6))
            order = order * order * (3 - 2 * order)
            for _ in range(3 if order < 0.95 else 1):
                y = mid + line(x, k) + rnd.gauss(0, 1) * 85 * (1 - order)
                if 6 < y < h - 6:
                    fill = "#7ea2ff" if k > 1 and order > 0.75 else ("#f3f5f7" if order > 0.6 else "#8d949d")
                    groups.setdefault(fill, []).append(square(x + rnd.uniform(-1, 1), y, 3.4))
    svg("noise-to-track.svg", w, h, groups)


def few_to_many():
    """One noisy measured signal fans out into three clean quantities."""
    rnd = random.Random(3)
    w, h, groups = 720, 400, {}

    def wave(x, k):
        return 15 * math.sin(x / 31 + k) + 9 * math.sin(x / 13 + 2.3 * k)

    for x in range(8, 300, 2):
        fade = min(1, max(0, (x - 230) / 70))
        y = h / 2 + (wave(x, 0.3) + rnd.gauss(0, 15)) * (1 - fade)
        groups.setdefault("#8d949d", []).append(square(x, y, 3.4))
    for k, mid, fill in ((0.8, 70, "#f3f5f7"), (2.6, 200, "#7ea2ff"), (4.4, 330, "#f3f5f7")):
        for x in range(300, w - 8, 3):
            t = min(1, (x - 300) / 130)
            t = t * t * (3 - 2 * t)
            y = h / 2 + (mid - h / 2) * t + wave(x, k) * 1.5 * t
            groups.setdefault(fill, []).append(square(x, y, 3.4))
    svg("few-to-many.svg", w, h, groups)



def shade(rgb, alpha):
    """Colour on the black page, in 16 steps so that squares share paths."""
    alpha = round(min(1, alpha) * 16) / 16
    return "#" + "".join(f"{round(v * alpha):02x}" for v in rgb)


INK, ACCENT = (243, 245, 247), (126, 162, 255)


def polygon_wheel():
    """An out-of-round wheel (deviation exaggerated) and its rim unrolled below."""
    w, h, order, groups = 480, 300, 7, {}
    cx, cy, radius = w / 2, 118, 92

    def put(x, y, s, rgb, alpha):
        groups.setdefault(shade(rgb, alpha), []).append(square(x, y, s))

    dots = 190
    for i in range(dots):
        q = i / dots * math.tau
        d = math.cos(order * q)
        rim = radius * (1 + 0.055 * d)
        put(cx + rim * math.cos(q), cy + rim * math.sin(q), 3.4, ACCENT if d > 0.45 else INK, 0.95)
        put(cx + (rim - 8) * math.cos(q), cy + (rim - 8) * math.sin(q), 2.2, INK, 0.45)
    for step in range(0, 66, 7):
        for k in range(4):
            q = k * math.pi / 2 + math.pi / 4
            put(cx + step * math.cos(q), cy + step * math.sin(q), 2.6, INK, 0.4)
    for x in range(12, w - 10, 3):
        d = math.cos(order * (x - 12) / (w - 24) * math.tau)
        put(x, 266 - 13 * d, 3, ACCENT if d > 0.45 else INK, 0.95)
    svg("wheel-polygonisation.svg", w, h, groups)


def ride_comfort():
    """Rows of vibration over time, with calm stretches and rough ones."""
    rnd = random.Random(5)
    w, h, rows, groups = 480, 300, 17, {}
    for r in range(rows):
        y = (r + 1.1) / (rows + 0.6) * h
        phase = [rnd.uniform(0, math.tau) for _ in range(3)]
        for x in range(6, w - 4, 4):
            u = x / w + r * 0.006
            rough = math.exp(-(((u - 0.36) / 0.085) ** 2)) + 0.75 * math.exp(-(((u - 0.8) / 0.06) ** 2))
            v = math.sin(x * 0.31 + phase[0]) + 0.7 * math.sin(x * 0.57 + phase[1])
            v = v * rough * 9 + 1.4 * math.sin(x * 0.045 + phase[2])
            hot = rough > 0.4
            alpha = (0.35 + 0.55 * r / rows) * (1.2 if hot else 1)
            groups.setdefault(shade(ACCENT if hot else INK, alpha), []).append(square(x, y - v, 3 if hot else 2.4))
    svg("ride-comfort.svg", w, h, groups)


heatmap(sys.argv[1])
polygon_wheel()
ride_comfort()
few_to_many()
noise_to_track()
