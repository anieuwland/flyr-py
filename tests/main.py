from typing import List

import flyr

import os
import glob

import pytest
import numpy as np


passing = [
    "flir_e4_1.jpg",
    "flir_e4_3.jpg",
    "flir_e6_1.jpg",
    "flir_e6_3.jpg",
    "flir_e8_wifi_1.jpg",
    "flir_e8_wifi_2.jpg",
    "flir_e8_wifi_3.jpg",
    "flir_e8xt_1.jpg",
    "flir_e8xt_2.jpg",
    "flir_e8xt_3.jpg",
    "flir_e50bx_1.jpg",
    "flir_e50bx_2.jpg",
    "flir_e50bx_3.jpg",
    "flir_e75_1.jpg",
    "flir_e75_2.jpg",
    "flir_e75_3.jpg",
    "flir_one_1.jpg",
    "flir_one_g2_1.jpg",
    "flir_one_g2_2.jpg",
    "flir_one_g2_3.jpg",
    "flir_one_pro_1.jpg",
    "flir_t630sc_1.jpg",
    "flir_t630sc_2.jpg",
    "flir_t630sc_3.jpg",
    "flir_c5_1.jpg",
    "flir_e4_2.jpg",
    "flir_e5_1.jpg",
    "flir_e5_2.jpg",
    "flir_e6_2.jpg",
    "flir_i5_1.jpg",
    "flir_i5_2.jpg",
    "flir_i5_3.jpg",
]

failing_tiff = [
    "flir_e30_1.jpg",
    "flir_e30bx_1.jpg",
    "flir_e40_1.jpg",
    "flir_e40_2.jpg",
    "flir_e40_3.jpg",
    "flir_e50_1.jpg",
    "flir_e50_2.jpg",
    "flir_e50_3.jpg",
    "flir_e60bx_1.jpg",
    "flir_e60bx_2.jpg",
    "flir_e60bx_3.jpg",
    "flir_sc660_1.jpg",
    "flir_thermocam_b400_1.jpg",
    "flir_thermocam_b400_2.jpg",
    "flir_thermocam_b400_3.jpg",
]


failing_inconsistent_chunks: List[str] = []


@pytest.mark.parametrize("filename", passing)
def test_file_extraction(filename: str):
    f = os.path.join("thermograms", filename)
    assert os.path.isfile(f)

    # Read check
    thermogram = flyr.unpack(f)
    assert isinstance(thermogram, flyr.FlyrThermogram), f"{f} not a FlyrThermogram"

    # Thermal data loading check
    k = thermogram.kelvin
    c = thermogram.celsius
    assert isinstance(k, np.ndarray)
    assert len(k.shape) == 2
    assert isinstance(c, np.ndarray)
    assert len(c.shape) == 2

    # Optical data check
    o = thermogram.optical
    assert isinstance(o, np.ndarray) or o is None
    if isinstance(o, np.ndarray):
        assert o.shape[2] == 3
        assert len(o.shape) == 3


@pytest.mark.parametrize("filename", failing_tiff)
def test_file_extraction_failure_tiff(filename: str):
    f = os.path.join("thermograms", filename)
    assert os.path.isfile(f)
    try:
        thermogram = flyr.unpack(f)
    except:
        return
    assert False, f"Extracting {f} should fail"


@pytest.mark.parametrize("filename", failing_inconsistent_chunks)
def test_file_extraction_failure_chunks(filename: str):
    f = os.path.join("thermograms", filename)
    assert os.path.isfile(f)
    try:
        thermogram = flyr.unpack(f)
    except:
        return
    assert False, f"Extracting {f} should fail"


@pytest.mark.parametrize("filename", passing)
def test_updating_metadata(filename: str):
    f = os.path.join("thermograms", filename)
    assert os.path.isfile(f)

    t = flyr.unpack(f)
    old_md = t.metadata
    old_temp = t.celsius

    new_emissivity = old_md.get("emissivity", 1.0) / 2
    new_object_distance = old_md.get("object_distance", 1.0) * 2

    t.adjust_metadata(emissivity=new_emissivity, object_distance=new_object_distance)
    new_md = t.metadata
    new_temp = t.celsius

    assert new_md["emissivity"] == new_emissivity
    assert new_md["object_distance"] == new_object_distance
    assert np.all(
        [
            new_md[k] == old_md[k]
            for k in old_md
            if k not in ["emissivity", "object_distance"]
        ]
    )
    assert np.all(new_temp != old_temp)
