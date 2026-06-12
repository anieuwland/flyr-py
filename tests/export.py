import io
import pathlib

import numpy as np
import PIL.Image

import definitions as defs
import flyr.export as export


_THERMOGRAM = defs.passing_unpacked[0]


def test_save_tiff_path_types(tmp_path: pathlib.Path) -> None:
    export.save_tiff(_THERMOGRAM, str(tmp_path / "str.tiff"), "kelvin")
    assert PIL.Image.open(tmp_path / "str.tiff").mode == "F"

    export.save_tiff(_THERMOGRAM, tmp_path / "pathlib.tiff", "kelvin")
    assert PIL.Image.open(tmp_path / "pathlib.tiff").mode == "F"

    buf = io.BytesIO()
    export.save_tiff(_THERMOGRAM, buf, "kelvin")
    buf.seek(0)
    assert PIL.Image.open(buf).mode == "F"

    # All three produce identical pixel data
    from_str = np.array(PIL.Image.open(tmp_path / "str.tiff"))
    from_path = np.array(PIL.Image.open(tmp_path / "pathlib.tiff"))
    buf.seek(0)
    from_bio = np.array(PIL.Image.open(buf))
    np.testing.assert_array_equal(from_str, from_path)
    np.testing.assert_array_equal(from_str, from_bio)


def test_save_tiff_preserves_values(tmp_path: pathlib.Path) -> None:
    path = tmp_path / "values.tiff"
    export.save_tiff(_THERMOGRAM, path, "kelvin")
    saved = np.array(PIL.Image.open(path))
    expected = _THERMOGRAM.kelvin.astype(np.float32)
    np.testing.assert_array_equal(saved, expected)


def test_save_png16_path_types(tmp_path: pathlib.Path) -> None:
    export.save_png(_THERMOGRAM, str(tmp_path / "str.png"))
    assert PIL.Image.open(tmp_path / "str.png").mode == "I;16"

    export.save_png(_THERMOGRAM, tmp_path / "pathlib.png")
    assert PIL.Image.open(tmp_path / "pathlib.png").mode == "I;16"

    buf = io.BytesIO()
    export.save_png(_THERMOGRAM, buf)
    buf.seek(0)
    assert PIL.Image.open(buf).mode == "I;16"

    # All three produce identical pixel data
    from_str = np.array(PIL.Image.open(tmp_path / "str.png"))
    from_path = np.array(PIL.Image.open(tmp_path / "pathlib.png"))
    buf.seek(0)
    from_bio = np.array(PIL.Image.open(buf))
    np.testing.assert_array_equal(from_str, from_path)
    np.testing.assert_array_equal(from_str, from_bio)


def test_save_png16_preserves_values(tmp_path: pathlib.Path) -> None:
    path = tmp_path / "values.png"
    export.save_png(_THERMOGRAM, path)
    saved = np.array(PIL.Image.open(path))
    expected = (_THERMOGRAM.kelvin * 100).clip(0, 65535).astype(np.uint16)
    np.testing.assert_array_equal(saved, expected)
