# color-palette-tools

Color conversion (RGB/HSL/HEX) and harmonic palette generation, built
from scratch: complementary, triadic, split-complementary, analogous
and monochromatic palettes derived by rotating or shifting hue and
lightness in HSL space.

## Decisions worth knowing

- **A perfectly gray color (`r == g == b`) gets hue `0` and
  saturation `0` by convention, computed without dividing by zero.**
  Gray has no well-defined hue - the standard RGB↔HSL formula's hue
  calculation divides by the max-min delta, which is exactly zero
  for gray, so that branch is short-circuited explicitly rather than
  risking a `ZeroDivisionError` or NaN.
- **`hsl_to_rgb` wraps the hue into `[0, 360)` before converting**, so
  `hue=360` and `hue=-10` behave the same as their canonical
  equivalents (`0` and `350`) rather than raising or silently
  producing a wrong color for an out-of-range input - useful because
  every palette function adds/subtracts degrees from a base hue and
  relies on that wraparound.
- **3-digit hex shorthand (`"#abc"`) doubles each digit** (`"abc"` →
  `"aabbcc"`) per the CSS convention, and parsing is case-insensitive
  with or without a leading `#`.
- **`monochromatic`'s shade range is kept strictly inside
  lightness 0/100** (15 to 85 by default) rather than spanning the
  full range - lightness 0 or 100 collapses *any* hue to pure
  black/white, erasing the very hue the palette is meant to showcase,
  so the endpoints are deliberately pulled back from the extremes.

## Usage

```python
from color_palette_tools import hex_to_rgb, complementary, rgb_to_hex

brand = hex_to_rgb("#2E86AB")
accent = complementary(brand)[1]
rgb_to_hex(accent)   # "#ab532e"
```

## Tests

`pytest` (38 tests) plus an end-to-end demo: a brand-color workflow
starting from a hex code and deriving a complementary accent, a
triadic set, 7 monochromatic shades, and 5 analogous options, plus
hex shorthand and case-insensitivity checks.

- `test_gray_has_zero_saturation_and_a_placeholder_hue_of_zero` is
  the direct regression coverage for the gray-color division-by-zero
  avoidance.
- `test_hue_wraps_around_360` covers the hue-wraparound decision.
- `test_no_shade_degenerates_to_pure_black_or_white` is the direct
  regression coverage for the monochromatic lightness-range decision.
- `test_rgb_to_hsl_to_rgb_recovers_the_original_within_rounding`
  checks the RGB↔HSL round trip (within ±1 per channel, the
  unavoidable rounding error of 8-bit integer channels) across nine
  colors including pure primaries, grays, and arbitrary values.

## Known limitations

- Only 6-digit and 3-digit hex (no 8-digit `#rrggbbaa` alpha
  shorthand) and no named CSS colors (`"red"`, `"cornflowerblue"`).
- No HSV/HSB, CMYK, or Lab color space support - only RGB, HSL, and
  hex.
- Palette hues are compared/generated in floating-point degrees but
  rounded through 8-bit RGB channels at every conversion step, so a
  generated palette's hues can be off by roughly ±1 degree from the
  mathematically exact target.
