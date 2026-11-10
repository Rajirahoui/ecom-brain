#!/usr/bin/env python3
"""Render the Estrora favicon variants from the canonical Marcellus font."""

from __future__ import annotations

from collections.abc import Iterable
from dataclasses import dataclass
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


ROOT = Path(__file__).resolve().parent
FONT_PATH = ROOT / "Marcellus-Regular.ttf"
OUTPUT_DIR = ROOT / "favicon"
GLYPH = "E"
SIZES = (512, 48, 32, 16)
INK_HEIGHT_RATIO = 0.58
SUPERSAMPLING = 4

WHITE = (255, 255, 255)
DARK_GOOGLE = (32, 33, 36)  # #202124
TEXT = (36, 31, 25)  # #241F19


@dataclass(frozen=True)
class Variant:
    slug: str
    label: str
    background: tuple[int, int, int]
    foreground: tuple[int, int, int]


VARIANTS = (
    Variant("A-brun", "A", (36, 31, 25), (250, 246, 239)),
    Variant("B-creme", "B", (233, 227, 216), (36, 31, 25)),
    Variant("C-laiton", "C", (138, 98, 32), (250, 246, 239)),
)


def render_tight_glyph(font_size: int) -> Image.Image:
    """Render and crop the glyph to its real alpha bounds."""
    font = ImageFont.truetype(FONT_PATH, font_size)
    left, top, right, bottom = font.getbbox(GLYPH)
    padding = max(8, font_size // 8)
    canvas = Image.new(
        "L",
        (right - left + 2 * padding, bottom - top + 2 * padding),
        0,
    )
    draw = ImageDraw.Draw(canvas)
    draw.text(
        (padding - left, padding - top),
        GLYPH,
        font=font,
        fill=255,
    )
    bounds = canvas.getbbox()
    if bounds is None:
        raise RuntimeError("The favicon glyph rendered empty.")
    return canvas.crop(bounds)


def choose_scaled_font_size(scaled_canvas_size: int) -> int:
    """Find the largest font size whose real ink height fits the 58% target."""
    target_height = round(scaled_canvas_size * INK_HEIGHT_RATIO)
    low, high = 1, scaled_canvas_size * 2
    selected = 1

    while low <= high:
        candidate = (low + high) // 2
        ink_height = render_tight_glyph(candidate).height
        if ink_height <= target_height:
            selected = candidate
            low = candidate + 1
        else:
            high = candidate - 1

    return selected


def render_icon(size: int, variant: Variant) -> Image.Image:
    """Render at 4x, reduce the alpha with Lanczos, then apply exact colors."""
    scaled_size = size * SUPERSAMPLING
    font_size = choose_scaled_font_size(scaled_size)
    glyph_alpha = render_tight_glyph(font_size)
    alpha = Image.new("L", (scaled_size, scaled_size), 0)
    origin = (
        (scaled_size - glyph_alpha.width) // 2,
        (scaled_size - glyph_alpha.height) // 2,
    )
    alpha.paste(glyph_alpha, origin)

    final_alpha = alpha.resize((size, size), Image.Resampling.LANCZOS)
    icon = Image.new("RGB", (size, size), variant.background)
    foreground = Image.new("RGB", icon.size, variant.foreground)
    icon.paste(foreground, mask=final_alpha)
    return icon


def icon_path(variant: Variant, size: int) -> Path:
    return OUTPUT_DIR / f"estrora-favicon-{variant.slug}-{size}.png"


def save_icons() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    for variant in VARIANTS:
        for size in SIZES:
            render_icon(size, variant).save(
                icon_path(variant, size),
                format="PNG",
                optimize=False,
                compress_level=9,
            )


def antialiased_circle_mask(size: int) -> Image.Image:
    """Build a clean native-size circular crop mask."""
    scaled_size = size * SUPERSAMPLING
    mask = Image.new("L", (scaled_size, scaled_size), 0)
    draw = ImageDraw.Draw(mask)
    draw.ellipse((0, 0, scaled_size - 1, scaled_size - 1), fill=255)
    return mask.resize((size, size), Image.Resampling.LANCZOS)


def circle_preview(icon: Image.Image, surround: tuple[int, int, int]) -> Image.Image:
    """Crop an icon into Google's circular presentation on a target surround."""
    if icon.width != icon.height:
        raise ValueError("A favicon preview must be square.")
    preview = Image.new("RGB", icon.size, surround)
    preview.paste(icon, mask=antialiased_circle_mask(icon.width))
    return preview


def center_x(container_left: int, container_width: int, item_width: int) -> int:
    return container_left + (container_width - item_width) // 2


def build_control_board() -> Image.Image:
    """Show all variants square and circle-cropped on light/dark surrounds."""
    margin = 64
    column_width = 512
    column_gap = 64
    row_gap = 24
    main_top = 48
    main_bottom = main_top + 512
    small_gap = 48
    sample_48 = 48 * 4
    sample_32 = 32 * 4
    pair_width = sample_48 + small_gap + sample_32
    light_top = main_bottom + 40
    dark_top = light_top + sample_48 + row_gap
    label_top = dark_top + sample_48 + 28
    label_height = 54
    width = 2 * margin + 3 * column_width + 2 * column_gap
    height = label_top + label_height + 36

    board = Image.new("RGB", (width, height), WHITE)
    draw = ImageDraw.Draw(board)
    label_font = ImageFont.truetype(FONT_PATH, 42)

    for index, variant in enumerate(VARIANTS):
        column_left = margin + index * (column_width + column_gap)
        icon_512 = Image.open(icon_path(variant, 512)).convert("RGB")
        board.paste(icon_512, (column_left, main_top))

        pair_left = center_x(column_left, column_width, pair_width)
        for row_top, surround in ((light_top, WHITE), (dark_top, DARK_GOOGLE)):
            icon_48 = Image.open(icon_path(variant, 48)).convert("RGB")
            icon_32 = Image.open(icon_path(variant, 32)).convert("RGB")
            preview_48 = circle_preview(icon_48, surround).resize(
                (sample_48, sample_48), Image.Resampling.NEAREST
            )
            preview_32 = circle_preview(icon_32, surround).resize(
                (sample_32, sample_32), Image.Resampling.NEAREST
            )
            board.paste(preview_48, (pair_left, row_top))
            board.paste(
                preview_32,
                (pair_left + sample_48 + small_gap, row_top + (sample_48 - sample_32) // 2),
            )

        label_bounds = draw.textbbox((0, 0), variant.label, font=label_font)
        label_width = label_bounds[2] - label_bounds[0]
        draw.text(
            (center_x(column_left, column_width, label_width), label_top),
            variant.label,
            font=label_font,
            fill=TEXT,
        )

    return board


def differing_pixels(
    image: Image.Image, background: tuple[int, int, int]
) -> Iterable[tuple[int, int]]:
    pixels = image.load()
    for y in range(image.height):
        for x in range(image.width):
            if pixels[x, y] != background:
                yield x, y


def validate_outputs() -> None:
    """Fail loudly if an output violates the brief's mechanical QC."""
    expected = {icon_path(variant, size) for variant in VARIANTS for size in SIZES}
    actual = set(OUTPUT_DIR.glob("estrora-favicon-*.png"))
    if actual != expected:
        missing = sorted(str(path) for path in expected - actual)
        extra = sorted(str(path) for path in actual - expected)
        raise RuntimeError(f"Unexpected favicon set; missing={missing}, extra={extra}")

    for variant in VARIANTS:
        for size in SIZES:
            path = icon_path(variant, size)
            with Image.open(path) as image:
                if image.size != (size, size):
                    raise RuntimeError(f"Wrong dimensions: {path} = {image.size}")
                if image.mode != "RGB":
                    raise RuntimeError(f"Non-opaque PNG: {path} is {image.mode}")

                center = (size - 1) / 2
                radius_squared = center**2
                outside_circle = [
                    (x, y)
                    for x, y in differing_pixels(image, variant.background)
                    if (x - center) ** 2 + (y - center) ** 2 > radius_squared
                ]
                if outside_circle:
                    raise RuntimeError(
                        f"Glyph escapes the inscribed circle in {path}: {outside_circle[:5]}"
                    )

    board_path = OUTPUT_DIR / "planche-favicons.png"
    with Image.open(board_path) as board:
        if board.mode != "RGB":
            raise RuntimeError(f"Control board must be RGB, got {board.mode}")


def main() -> None:
    if not FONT_PATH.is_file():
        raise FileNotFoundError(f"Missing canonical font: {FONT_PATH}")
    family, style = ImageFont.truetype(FONT_PATH, 16).getname()
    if (family, style) != ("Marcellus", "Regular"):
        raise RuntimeError(f"Unexpected font identity: {family} / {style}")

    save_icons()
    build_control_board().save(
        OUTPUT_DIR / "planche-favicons.png",
        format="PNG",
        optimize=False,
        compress_level=9,
    )
    validate_outputs()


if __name__ == "__main__":
    main()
