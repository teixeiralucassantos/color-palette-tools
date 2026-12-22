"""Harmonic palette generation from a base color, expressed by
rotating or shifting hue/lightness in HSL space."""

from __future__ import annotations

from .conversions import hsl_to_rgb, rgb_to_hsl

__all__ = [
    "analogous",
    "complementary",
    "monochromatic",
    "split_complementary",
    "triadic",
]


def complementary(rgb: tuple[int, int, int]) -> list[tuple[int, int, int]]:
    hue, s, l = rgb_to_hsl(rgb)
    return [rgb, hsl_to_rgb(((hue + 180) % 360, s, l))]


def triadic(rgb: tuple[int, int, int]) -> list[tuple[int, int, int]]:
    hue, s, l = rgb_to_hsl(rgb)
    return [rgb, hsl_to_rgb(((hue + 120) % 360, s, l)), hsl_to_rgb(((hue + 240) % 360, s, l))]


def split_complementary(rgb: tuple[int, int, int], spread: float = 30) -> list[tuple[int, int, int]]:
    hue, s, l = rgb_to_hsl(rgb)
    return [
        rgb,
        hsl_to_rgb(((hue + 180 - spread) % 360, s, l)),
        hsl_to_rgb(((hue + 180 + spread) % 360, s, l)),
    ]


def analogous(rgb: tuple[int, int, int], count: int = 3, spread: float = 30) -> list[tuple[int, int, int]]:
    """`count` colors (including the base) spaced `spread` degrees
    apart, centered on the base hue."""
    if count < 1:
        raise ValueError("count must be at least 1")

    hue, s, l = rgb_to_hsl(rgb)
    start_offset = -spread * (count - 1) / 2
    return [
        hsl_to_rgb(((hue + start_offset + i * spread) % 360, s, l))
        for i in range(count)
    ]


def monochromatic(rgb: tuple[int, int, int], count: int = 5) -> list[tuple[int, int, int]]:
    """`count` shades of the same hue/saturation, evenly spaced in
    lightness from dark to light (both endpoints kept strictly
    inside 0/100 so no shade degenerates to pure black or white)."""
    if count < 1:
        raise ValueError("count must be at least 1")

    hue, s, _ = rgb_to_hsl(rgb)
    if count == 1:
        return [rgb]

    low, high = 15, 85
    step = (high - low) / (count - 1)
    return [hsl_to_rgb((hue, s, low + i * step)) for i in range(count)]
