"""Functions for exporting thermogram data to files."""

from __future__ import annotations

import os
from typing import TYPE_CHECKING, BinaryIO, Union

import numpy as np
from PIL import Image

from flyr.dtypes import Generic2DArray, Temperature

if TYPE_CHECKING:
    from flyr.thermogram import FlyrThermogram


def save_tiff(
    thermogram: FlyrThermogram,
    dst: Union[str, os.PathLike, BinaryIO],
    unit: Temperature,
) -> None:
    """Save a thermogram as a single-channel float32 TIFF.

    Parameters
    ----------
    thermogram: FlyrThermogram
        The thermogram to export.
    dst: str, os.PathLike, or BinaryIO
        Destination file path or writable binary file handle.
    unit: Temperature
        Temperature unit to export.
    """
    data = _unit_to_thermal(thermogram, unit)
    Image.fromarray(data).save(dst, format="tiff")


def save_png(
    thermogram: FlyrThermogram,
    dst: Union[str, os.PathLike, BinaryIO],
) -> None:
    """Save a thermogram as a 16-bit grayscale PNG in centikelvin (K × 100).

    Centikelvin values above 65535 (655.35 K / 382 °C) are clipped.

    Parameters
    ----------
    thermogram: FlyrThermogram
        The thermogram to export.
    dst: str, os.PathLike, or BinaryIO
        Destination file path or writable binary file handle.
    """
    arr = (thermogram.kelvin * 100).clip(0, 65535).astype(np.uint16)
    Image.fromarray(arr).save(dst, format="png")


def _unit_to_thermal(
    t: FlyrThermogram, unit: Temperature
) -> Generic2DArray[np.float32]:
    if unit == "kelvin":
        data = t.kelvin
    elif unit == "celsius":
        data = t.celsius
    elif unit == "fahrenheit":
        data = t.fahrenheit
    elif unit == "rankine":
        data = t.rankine
    elif unit == "reaumur":
        data = t.reaumur
    elif unit == "delisle":
        data = t.delisle
    elif unit == "newton":
        data = t.newton
    elif unit == "roemer":
        data = t.roemer
    else:
        raise ValueError(f"Unexpected temperature unit {unit}")
    return data.astype(np.float32)
