import numpy as np
import pytest

from flyr.palettes import map_colors, palettes
from flyr.palettes.turbo import turbo


def test_output_shape_and_dtype():
    result = map_colors(np.random.rand(120, 160), "turbo")
    assert result.shape == (120, 160, 3)
    assert result.dtype == np.uint8


@pytest.mark.parametrize("palette_name", list(palettes.keys()))
def test_all_output_pixels_are_valid_palette_colors(palette_name):
    colors = set(palettes[palette_name])
    result = map_colors(np.random.rand(60, 80), palette_name)
    output_colors = set(map(tuple, result.reshape(-1, 3)))
    assert output_colors.issubset(colors)


def test_boundary_values():
    thermal = np.array([[0.0, 1.0]])
    result = map_colors(thermal, "turbo")
    assert tuple(result[0, 0]) == turbo[0]
    assert tuple(result[0, 1]) == turbo[-1]


def test_color_assignment():
    num_colors = len(turbo)
    test_values = [0.0, 0.25, 0.5, 0.75, 1.0]
    thermal = np.array([test_values])
    result = map_colors(thermal, "turbo")
    for col, v in enumerate(test_values):
        expected_idx = int(np.clip(v * num_colors, 0, num_colors - 1))
        assert tuple(result[0, col]) == turbo[expected_idx]


def test_histogram_equalization_output_is_valid_palette_colors():
    colors = set(palettes["turbo"])
    thermal = np.random.rand(60, 80)
    result = map_colors(thermal, "turbo", histogram_equalized=True)
    assert result.shape == thermal.shape + (3,)
    output_colors = set(map(tuple, result.reshape(-1, 3)))
    assert output_colors.issubset(colors)


def test_custom_palette():
    custom = [(i * 4, 255 - i * 4, 128) for i in range(64)]
    num_colors = len(custom)
    thermal = np.array([[0.0, 0.5, 1.0]])
    result = map_colors(thermal, custom)
    assert tuple(result[0, 0]) == custom[0]
    assert tuple(result[0, 1]) == custom[int(0.5 * num_colors)]
    assert tuple(result[0, 2]) == custom[-1]
