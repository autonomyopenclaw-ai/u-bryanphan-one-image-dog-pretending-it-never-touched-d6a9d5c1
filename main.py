#!/usr/bin/env python3
"""make.fun entrypoint: draws a golden retriever pretending nothing happened."""

import os
import sys

try:
    from PIL import Image, ImageDraw
except ImportError:
    print("PIL/Pillow is required. Install with: pip install Pillow", file=sys.stderr)
    sys.exit(1)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.png")

W, H = 1024, 1024


def draw_fluff(draw, cx, cy, r, color):
    """Draw a fluffy cloud-like cluster of circles."""
    for i in range(6):
        ox = cx + (i % 3) * r * 0.5 - r
        oy = cy + (i // 3) * r * 0.5 - r
        draw.ellipse([ox - r * 0.6, oy - r * 0.6, ox + r * 0.6, oy + r * 0.6], fill=color)


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    img = Image.new("RGB", (W, H), "#F3E5AB")  # warm cream background
    d = ImageDraw.Draw(img)

    # Sofa cushion fluff - exploded foam in cream/white
    fluff_color = "#FDFEFE"
    fluff_positions = [
        (350, 300), (450, 260), (550, 300),
        (250, 500), (700, 500),
        (300, 700), (650, 700),
        (420, 720), (580, 720),
    ]
    for (x, y) in fluff_positions:
        draw_fluff(d, x, y, 45, fluff_color)

    # Dog body (golden retriever) - centered proud sit
    body_color = "#D18B3B"
    d.ellipse([330, 620, 700, 860], fill=body_color)

    # Head
    head_color = "#C7792B"
    d.ellipse([370, 430, 660, 680], fill=head_color)

    # Muzzle
    d.ellipse([500, 560, 620, 640], fill="#F3E5AB")

    # Eyes - innocent look
    d.ellipse([435, 525, 465, 555], fill="#2B2B2B")
    d.ellipse([585, 525, 615, 555], fill="#2B2B2B")
    # Eye highlights (innocence)
    d.ellipse([445, 532, 455, 542], fill="#FFFFFF")
    d.ellipse([595, 532, 605, 542], fill="#FFFFFF")

    # Nose
    d.ellipse([550, 600, 580, 625], fill="#8B4513")

    # Tongue peeking out - proud
    d.ellipse([535, 620, 575, 650], fill="#FF6B6B")

    # Front paws
    d.ellipse([380, 800, 460, 870], fill=body_color)
    d.ellipse([570, 800, 650, 870], fill=body_color)

    # Ears floppy
    d.ellipse([360, 450, 410, 530], fill=head_color)
    d.ellipse([610, 450, 660, 530], fill=head_color)

    # Save
    img.save(OUTPUT_PATH, "PNG", optimize=True)
    print(f"Wrote {OUTPUT_PATH} ({os.path.getsize(OUTPUT_PATH)} bytes)")


if __name__ == "__main__":
    main()