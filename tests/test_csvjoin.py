import csv
import io

import pytest

from csvtools.csvjoin import process


@pytest.mark.parametrize("inner, lists, expected_ids", [
    (True, ["id\n2\n3\n"], ["2"]),
    (True, ["id\n1\n1\n2\n", "id\n2\n"], ["2"]),
    (True, ["id\n"], []),
    (False, ["id\n2\n3\n"], ["1", "2", "3"]),
])
def test_join_with_id_only_files(capsys, inner, lists, expected_ids):
    inputs = ["id,value\n1,A\n2,B\n"] + lists
    readers = [csv.reader(io.StringIO(data)) for data in inputs]
    process(readers, ["id"], ",", inner=inner, key_length=None,
            horizontal=False, left=False, key_match_up_to=None,
            key_match_noregex=False, filenames=[])

    output = csv.reader(io.StringIO(capsys.readouterr().out))
    assert next(output) == ["id", "value"] + ["id"] * len(lists)
    assert [row[0] for row in output] == expected_ids
