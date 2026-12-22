from color_palette_tools import (
    analogous,
    complementary,
    monochromatic,
    rgb_to_hsl,
    split_complementary,
    triadic,
)


class TestComplementary:
    def test_returns_base_and_opposite_hue(self):
        palette = complementary((255, 0, 0))
        assert palette[0] == (255, 0, 0)
        hue = rgb_to_hsl(palette[1])[0]
        assert hue == 180.0


class TestTriadic:
    def test_returns_three_colors_120_degrees_apart(self):
        palette = triadic((255, 0, 0))
        assert len(palette) == 3
        hues = [rgb_to_hsl(c)[0] for c in palette]
        assert hues == [0.0, 120.0, 240.0]


class TestSplitComplementary:
    def test_returns_base_and_two_colors_flanking_the_complement(self):
        """Hues are compared with a small tolerance: converting the
        target hue to RGB and back through 8-bit integer channels
        necessarily loses some sub-degree precision."""
        palette = split_complementary((255, 0, 0), spread=30)
        hues = [rgb_to_hsl(c)[0] for c in palette]
        assert hues[0] == 0.0
        assert abs(hues[1] - 150.0) < 1  # 180 - 30
        assert abs(hues[2] - 210.0) < 1  # 180 + 30


class TestAnalogous:
    def test_returns_requested_count(self):
        assert len(analogous((255, 0, 0), count=5)) == 5

    def test_colors_are_centered_on_the_base_hue(self):
        palette = analogous((255, 0, 0), count=3, spread=30)
        hues = [rgb_to_hsl(c)[0] for c in palette]
        expected = [330.0, 0.0, 30.0]
        assert all(abs(h - e) < 1 for h, e in zip(hues, expected))

    def test_count_of_one_returns_only_the_base_color(self):
        assert analogous((255, 0, 0), count=1) == [(255, 0, 0)]


class TestMonochromatic:
    def test_returns_requested_count(self):
        assert len(monochromatic((255, 0, 0), count=5)) == 5

    def test_shades_go_from_dark_to_light(self):
        palette = monochromatic((255, 0, 0), count=5)
        lightnesses = [rgb_to_hsl(c)[2] for c in palette]
        assert lightnesses == sorted(lightnesses)

    def test_no_shade_degenerates_to_pure_black_or_white(self):
        """Lightness 0 or 100 would erase the hue entirely (every
        color converges to black/white there) - the endpoints are
        kept strictly inside that range so every generated shade
        still visibly carries the original hue."""
        palette = monochromatic((255, 0, 0), count=5)
        for color in palette:
            assert color != (0, 0, 0)
            assert color != (255, 255, 255)

    def test_single_shade_returns_the_original_color_unchanged(self):
        assert monochromatic((123, 45, 67), count=1) == [(123, 45, 67)]
