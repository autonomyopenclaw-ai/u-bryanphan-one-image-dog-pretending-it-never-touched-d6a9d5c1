#!/usr/bin/env python3
"""make.fun entrypoint: draws a golden retriever pretending nothing happened.

Generates one original 1024x1024 PNG of a golden retriever sitting proudly
amidst exploded sofa cushion fluff, acting completely innocent.
"""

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
    """Draw a fluffy cloud-like cluster of circles (cushion stuffing)."""
    for i in range(8):
        ox = cx + (i % 4) * r * 0.55 - r
        oy = cy + (i // 4) * r * 0.55 - r
        draw.ellipse([ox - r * 0.65, oy - r * 0.65, ox + r * 0.65, oy + r * 0.65], fill=color)


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    img = Image.new("RGB", (W, H), "#F3E5AB")  # warm cream background
    d = ImageDraw.Draw(img)

    # --- Sofa cushion fluff: exploded white foam around the dog ---
    fluff_color = "#FDFEFE"
    fluff_positions = [
        # upper arc behind dog
        (260, 260), (360, 220), (480, 200), (620, 220), (720, 260),
        # sides
        (180, 450), (840, 450),
        # lower pile around paws
        (290, 720), (420, 760), (560, 780), (690, 740),
        (240, 860), (760, 860),
    ]
    for (x, y) in fluff_positions:
        draw_fluff(d, x, y, 40, fluff_color)

    # --- Dog body: proud golden retriever sitting ---
    body_color = "#D18B3B"
    d.ellipse([320, 600, 700, 880], fill=body_color)

    # Head, held high and innocent
    head_color = "#C7792B"
    d.ellipse([360, 400, 660, 700], fill=head_color)

    # Muzzle
    d.ellipse([490, 560, 630, 660], fill="#F3E5AB")

    # Eyes: wide, innocent, looking straight ahead
    d.ellipse([430, 520, 470, 560], fill="#2B2B2B")
    d.ellipse([570, 520, 610, 560], fill="#2B2B2B")
    d.ellipse([442, 528, 456, 542], fill="#FFFFFF")   # sparkle (innocence)
    d.ellipse([582, 528, 596, 542], fill="#FFFFFF")

    # Nose
    d.ellipse([540, 595, 585, 630], fill="#8B4513")

    # Tongue peeking out — proud but harmless
    d.ellipse([525, 620, 570, 655], fill="#FF6B6B")

    # Front paws planted firmly
    d.ellipse([370, 800, 470, 900], fill=body_color)
    d.ellipse([560, 800, 660, 900], fill=body_color)

    # Floppy ears
    d.ellipse([350, 430, 410, 530], fill=head_color)
    d.ellipse([610, 430, 670, 530], fill=head_color)

    # Save
    img.save(OUTPUT_PATH, "PNG", optimize=True)
    print(f"Wrote {OUTPUT_PATH} ({os.path.getsize(OUTPUT_PATH)} bytes)")


if __name__ == "__main__":
    main()