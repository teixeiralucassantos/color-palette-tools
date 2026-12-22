import pytest

from color_palette_tools import ColorError, hex_to_rgb, hsl_to_rgb, rgb_to_hex, rgb_to_hsl


class TestHexToRgb:
    def test_six_digit_hex(self):
        assert hex_to_rgb("#ff0000") == (255, 0, 0)

    def test_hex_without_leading_hash(self):
        assert hex_to_rgb("ff0000") == (255, 0, 0)

    def test_three_digit_shorthand_doubles_each_digit(self):
        assert hex_to_rgb("#f00") == (255, 0, 0)
        assert hex_to_rgb("abc") == (170, 187, 204)

    def test_case_insensitive(self):
        assert hex_to_rgb("#1A2b3C") == (26, 43, 60)

    def test_invalid_hex_raises(self):
        with pytest.raises(ColorError):
            hex_to_rgb("zzzzzz")

    def test_wrong_length_raises(self):
        with pytest.raises(ColorError):
            hex_to_rgb("#ffff")


class TestRgbToHex:
    def test_basic_conversion(self):
        assert rgb_to_hex((255, 0, 0)) == "#ff0000"

    def test_zero_padding(self):
        assert rgb_to_hex((0, 1, 15)) == "#00010f"

    def test_out_of_range_channel_raises(self):
        with pytest.raises(ColorError):
            rgb_to_hex((256, 0, 0))
        with pytest.raises(ColorError):
            rgb_to_hex((-1, 0, 0))


class TestRgbToHsl:
    def test_pure_red(self):
        assert rgb_to_hsl((255, 0, 0)) == (0.0, 100.0, 50.0)

    def test_pure_green(self):
        assert rgb_to_hsl((0, 255, 0)) == (120.0, 100.0, 50.0)

    def test_pure_blue(self):
        assert rgb_to_hsl((0, 0, 255)) == (240.0, 100.0, 50.0)

    def test_gray_has_zero_saturation_and_a_placeholder_hue_of_zero(self):
        """A perfectly gray color has no well-defined hue - this must
        not raise or produce NaN/division-by-zero; 0 is the
        conventional placeholder and saturation really is 0."""
        hue, saturation, lightness = rgb_to_hsl((128, 128, 128))
        assert saturation == 0.0
        assert hue == 0.0

    def test_white_and_black(self):
        assert rgb_to_hsl((255, 255, 255))[2] == 100.0
        assert rgb_to_hsl((0, 0, 0))[2] == 0.0


class TestHslToRgb:
    def test_pure_red(self):
        assert hsl_to_rgb((0, 100, 50)) == (255, 0, 0)

    def test_pure_green(self):
        assert hsl_to_rgb((120, 100, 50)) == (0, 255, 0)

    def test_hue_wraps_around_360(self):
        assert hsl_to_rgb((360, 100, 50)) == hsl_to_rgb((0, 100, 50))
        assert hsl_to_rgb((-10, 100, 50)) == hsl_to_rgb((350, 100, 50))

    def test_zero_saturation_gives_a_gray_shade(self):
        r, g, b = hsl_to_rgb((123, 0, 50))
        assert r == g == b


class TestRoundTrip:
    @pytest.mark.parametrize(
        "rgb",
        [
            (255, 0, 0),
            (0, 255, 0),
            (0, 0, 255),
            (12, 34, 56),
            (0, 0, 0),
            (255, 255, 255),
            (128, 128, 128),
            (10, 200, 150),
            (200, 10, 150),
        ],
    )
    def test_rgb_to_hsl_to_rgb_recovers_the_original_within_rounding(self, rgb):
        hsl = rgb_to_hsl(rgb)
        recovered = hsl_to_rgb(hsl)
        assert all(abs(a - b) <= 1 for a, b in zip(rgb, recovered))

    def test_hex_round_trip(self):
        assert hex_to_rgb(rgb_to_hex((18, 52, 86))) == (18, 52, 86)
