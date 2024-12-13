import os

from flyr.flyr import extract_flir_app1, parse_flir_app1
from flyr.records import RecordIndex
import flyr.text_info as ti

import pytest
import definitions as defs


@pytest.mark.parametrize("file", defs.passing)
def test_parsing_text_info(file: str):
    file = f"thermograms/{file}"
    assert isinstance(file, str)
    assert os.path.isfile(file)

    with open(file, "rb") as stream:
        flir_app1_stream = extract_flir_app1(stream)
        records = parse_flir_app1(flir_app1_stream)
        stream.seek(0)
        record = records.get(RecordIndex.TEXT_INFO.value, None)
        if record is None:
            return
        text_info = ti.parse_text_info(flir_app1_stream, record)
    assert file == ""
