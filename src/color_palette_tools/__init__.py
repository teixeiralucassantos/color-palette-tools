"""Color conversion (RGB/HSL/HEX) and harmonic palette generation."""

from .conversions import ColorError, hex_to_rgb, hsl_to_rgb, rgb_to_hex, rgb_to_hsl
from .palette import analogous, complementary, monochromatic, split_complementary, triadic

__version__ = "0.1.0"

__all__ = [
    "ColorError",
    "analogous",
    "complementary",
    "hex_to_rgb",
    "hsl_to_rgb",
    "monochromatic",
    "rgb_to_hex",
    "rgb_to_hsl",
    "split_complementary",
    "triadic",
]
