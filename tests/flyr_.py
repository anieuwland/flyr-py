import os
import glob

import flyr
import PIL
import pytest
import numpy as np

import definitions as defs


@pytest.mark.parametrize("filename", defs.passing)
def test_file_extraction(filename: str):
    f = os.path.join("thermograms", filename)
    assert os.path.isfile(f)

    # Read check
    thermogram = flyr.unpack(f)
    assert isinstance(thermogram, flyr.FlyrThermogram), f"{f} not a FlyrThermogram"

    # Thermal data loading check
    k = thermogram.kelvin
    c = thermogram.celsius
    f = thermogram.fahrenheit
    assert k is not c
    assert k is not f
    assert c is not f
    assert isinstance(k, np.ndarray)
    assert len(k.shape) == 2
    assert isinstance(c, np.ndarray)
    assert len(c.shape) == 2
    assert isinstance(f, np.ndarray)
    assert len(f.shape) == 2
    assert (k != c).all()
    assert (k != f).all()
    assert (c != f).all()

    # Optical data check
    o = thermogram.optical
    o_pil = thermogram.optical_pil
    assert isinstance(o, np.ndarray) or o is None
    assert isinstance(o_pil, PIL.Image.Image) or o_pil is None
    if isinstance(o, np.ndarray):
        assert o.shape[2] == 3
        assert len(o.shape) == 3


@pytest.mark.parametrize("filename", defs.failing_tiff)
def test_file_extraction_failure_tiff(filename: str):
    f = os.path.join("thermograms", filename)
    assert os.path.isfile(f)
    try:
        thermogram = flyr.unpack(f)
    except:
        return
    assert False, f"Extracting {f} should fail"


@pytest.mark.parametrize("filename", defs.failing_inconsistent_chunks)
def test_file_extraction_failure_chunks(filename: str):
    f = os.path.join("thermograms", filename)
    assert os.path.isfile(f)
    try:
        thermogram = flyr.unpack(f)
    except:
        return
    assert False, f"Extracting {f} should fail"
