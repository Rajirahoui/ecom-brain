#!/usr/bin/env python3
"""Render the Estrora wordmark from its canonical Marcellus font file."""

from __future__ import annotations

from math import ceil
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


ROOT = Path(__file__).resolve().parent
FONT_PATH = ROOT / "Marcellus-Regular.ttf"
TEXT = "ESTRORA"
INK = (36, 31, 25, 255)  # #241F19
WIDTH = 2_000
SIDE_MARGIN_RATIO = 0.08
LETTER_SPACING_EM = 0.24
VERTICAL_PADDING_EM = 0.30
SUPERSAMPLING = 4


def render_tight_word(font_size: int) -> Image.Image:
    """Render the word and crop to its real alpha bounds, not its font metrics."""
    scaled_size = font_size * SUPERSAMPLING
    font = ImageFont.truetype(FONT_PATH, scaled_size)
    spacing = LETTER_SPACING_EM * scaled_size
    advances = [font.getlength(character) for character in TEXT]
    estimated_width = ceil(sum(advances) + spacing * (len(TEXT) - 1) + 2 * scaled_size)

    strip = Image.new("L", (estimated_width, 2 * scaled_size), 0)
    draw = ImageDraw.Draw(strip)
    pen_x = float(scaled_size)

    for index, character in enumerate(TEXT):
        draw.text((pen_x, 0), character, font=font, fill=255)
        pen_x += advances[index]
        if index < len(TEXT) - 1:
            pen_x += spacing

    bounds = strip.getbbox()
    if bounds is None:
        raise RuntimeError("The wordmark rendered empty.")
    return strip.crop(bounds)


def choose_font_size() -> int:
    """Choose the largest whole-pixel size that respects the 8% ink margins."""
    target_width = WIDTH * (1 - 2 * SIDE_MARGIN_RATIO) * SUPERSAMPLING
    low, high = 1, WIDTH
    selected = 1

    while low <= high:
        candidate = (low + high) // 2
        rendered_width = render_tight_word(candidate).width
        if rendered_width <= target_width:
            selected = candidate
            low = candidate + 1
        else:
            high = candidate - 1

    return selected


def render_wordmark() -> Image.Image:
    """Render once at 4x, then downsample for clean antialiasing."""
    font_size = choose_font_size()
    scaled_size = font_size * SUPERSAMPLING
    ink = render_tight_word(font_size)
    vertical_padding = round(VERTICAL_PADDING_EM * scaled_size)

    scaled_width = WIDTH * SUPERSAMPLING
    scaled_height = ink.height + 2 * vertical_padding
    origin_x = (scaled_width - ink.width) // 2

    canvas = Image.new("L", (scaled_width, scaled_height), 0)
    canvas.paste(ink, (origin_x, vertical_padding))
    final_height = round(scaled_height / SUPERSAMPLING)
    alpha = canvas.resize((WIDTH, final_height), Image.Resampling.LANCZOS)
    wordmark = Image.new("RGBA", alpha.size, INK)
    wordmark.putalpha(alpha)
    return wordmark


def save_outputs(wordmark: Image.Image) -> None:
    transparent_path = ROOT / "estrora-logo-transparent.png"
    white_path = ROOT / "estrora-logo-blanc.png"

    wordmark.save(transparent_path, format="PNG", optimize=False, compress_level=9)

    white = Image.new("RGB", wordmark.size, (255, 255, 255))
    white.paste(wordmark.convert("RGB"), mask=wordmark.getchannel("A"))
    white.save(white_path, format="PNG", optimize=False, compress_level=9)


def main() -> None:
    if not FONT_PATH.is_file():
        raise FileNotFoundError(f"Missing canonical font: {FONT_PATH}")
    save_outputs(render_wordmark())


if __name__ == "__main__":
    main()
