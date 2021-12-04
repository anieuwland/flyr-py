import os
import glob

import flyr
import pytest
import numpy as np

import definitions as defs


@pytest.mark.parametrize("filename", defs.passing)
def test_updating_metadata_in_place(filename: str):
    f = os.path.join("thermograms", filename)
    assert os.path.isfile(f)

    t = flyr.unpack(f)
    old_md = t.metadata
    old_temp = t.celsius

    new_emissivity = old_md.get("emissivity", 1.0) / 2
    new_object_distance = old_md.get("object_distance", 1.0) * 2

    updates = dict(emissivity=new_emissivity, object_distance=new_object_distance)
    new_t = t.adjust_metadata(in_place=True, **updates)
    new_md = t.metadata
    new_temp = t.celsius

    assert new_t is t
    assert new_md["emissivity"] == new_emissivity
    assert new_md["object_distance"] == new_object_distance
    assert np.all([new_md[k] == old_md[k] for k in old_md if k not in updates.keys()])
    assert (new_temp != old_temp).all()


@pytest.mark.parametrize("filename", defs.passing)
def test_updating_metadata_not_in_place(filename: str):
    f = os.path.join("thermograms", filename)
    assert os.path.isfile(f)

    t = flyr.unpack(f)
    old_md = t.metadata
    old_temp = t.celsius

    new_emissivity = old_md.get("emissivity", 1.0) / 2
    new_object_distance = old_md.get("object_distance", 1.0) * 2

    updates = dict(emissivity=new_emissivity, object_distance=new_object_distance)

    new_t1 = t.adjust_metadata(**updates)  # Test if default value works correctly
    new_t2 = t.adjust_metadata(in_place=False, **updates)

    new_md1 = new_t1.metadata
    new_md2 = new_t2.metadata
    new_temp1 = new_t1.celsius
    new_temp2 = new_t2.celsius

    assert new_t1 is not t
    assert new_t2 is not t
    assert new_t1 is not new_t2

    assert new_md1["emissivity"] == new_md2["emissivity"]
    assert new_md1["object_distance"] == new_md2["object_distance"]

    assert new_md1["emissivity"] == new_emissivity
    assert new_md2["emissivity"] == new_emissivity
    assert new_md1["object_distance"] == new_object_distance
    assert new_md2["object_distance"] == new_object_distance
    assert np.all(
        [
            new_md1[k] == old_md[k] and new_md2[k] == old_md[k]
            for k in old_md
            if k not in updates.keys()
        ]
    )
    assert (new_temp1 != old_temp).all()
    assert (new_temp2 != old_temp).all()


def test_new_thermogram_creation_metadata():
    updates = {}
    thermal = np.random.rand(240, 320)
    t1 = flyr.FlyrThermogram(thermal=thermal, metadata={}, optical=None)
    t2 = t1.adjust_metadata(in_place=False, **updates)

    assert t1.optical is None
    assert t2.optical is None

    optical = np.random.rand(240, 320, 3)
    t1 = flyr.FlyrThermogram(thermal=thermal, metadata={}, optical=optical)
    t2 = t1.adjust_metadata(in_place=False, **updates)

    assert isinstance(t1.optical, np.ndarray)
    assert isinstance(t2.optical, np.ndarray)
    assert t1.optical.shape == (240, 320, 3)
    assert t2.optical.shape == (240, 320, 3)
    assert t1.optical is not t2.optical
    assert t1.kelvin is not t2.kelvin
    assert t1.celsius is not t2.celsius
    assert t1.metadata is not t2.metadata


def test_reference_safety():
    file = defs.passing[0]
    thermogram = flyr.unpack(os.path.join("thermograms", file))

    assert thermogram.celsius is not thermogram.celsius
    assert thermogram.kelvin is not thermogram.kelvin
    assert thermogram.metadata is not thermogram.metadata
    assert thermogram.optical is not thermogram.optical
