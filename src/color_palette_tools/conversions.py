"""Conversions between RGB (0-255 per channel), HSL
(hue 0-360, saturation/lightness 0-100), and 6-digit hex strings."""

from __future__ import annotations

import re

__all__ = ["ColorError", "hex_to_rgb", "hsl_to_rgb", "rgb_to_hex", "rgb_to_hsl"]


class ColorError(ValueError):
    pass


_HEX_RE = re.compile(r"^#?([0-9a-fA-F]{3}|[0-9a-fA-F]{6})$")


def hex_to_rgb(hex_string: str) -> tuple[int, int, int]:
    match = _HEX_RE.match(hex_string.strip())
    if not match:
        raise ColorError(f"not a valid hex color: {hex_string!r}")

    digits = match.group(1)
    if len(digits) == 3:
        # Shorthand "#abc" means each digit is doubled: "aabbcc".
        digits = "".join(d * 2 for d in digits)

    return (int(digits[0:2], 16), int(digits[2:4], 16), int(digits[4:6], 16))


def rgb_to_hex(rgb: tuple[int, int, int]) -> str:
    r, g, b = rgb
    for channel in (r, g, b):
        if not 0 <= channel <= 255:
            raise ColorError(f"RGB channel out of range 0-255: {channel}")
    return f"#{r:02x}{g:02x}{b:02x}"


def rgb_to_hsl(rgb: tuple[int, int, int]) -> tuple[float, float, float]:
    r, g, b = (c / 255 for c in rgb)
    max_c, min_c = max(r, g, b), min(r, g, b)
    lightness = (max_c + min_c) / 2
    delta = max_c - min_c

    if delta == 0:
        # A perfectly gray color has no defined hue - 0 is the
        # conventional placeholder, and saturation is genuinely 0.
        return (0.0, 0.0, round(lightness * 100, 2))

    saturation = delta / (1 - abs(2 * lightness - 1))

    if max_c == r:
        hue = 60 * (((g - b) / delta) % 6)
    elif max_c == g:
        hue = 60 * (((b - r) / delta) + 2)
    else:
        hue = 60 * (((r - g) / delta) + 4)

    return (round(hue, 2), round(saturation * 100, 2), round(lightness * 100, 2))


def hsl_to_rgb(hsl: tuple[float, float, float]) -> tuple[int, int, int]:
    hue, saturation, lightness = hsl
    hue = hue % 360
    s = saturation / 100
    l = lightness / 100

    if s == 0:
        value = round(l * 255)
        return (value, value, value)

    c = (1 - abs(2 * l - 1)) * s
    x = c * (1 - abs((hue / 60) % 2 - 1))
    m = l - c / 2

    if hue < 60:
        r1, g1, b1 = c, x, 0.0
    elif hue < 120:
        r1, g1, b1 = x, c, 0.0
    elif hue < 180:
        r1, g1, b1 = 0.0, c, x
    elif hue < 240:
        r1, g1, b1 = 0.0, x, c
    elif hue < 300:
        r1, g1, b1 = x, 0.0, c
    else:
        r1, g1, b1 = c, 0.0, x

    return tuple(round((channel + m) * 255) for channel in (r1, g1, b1))
