import csv
import io
import logging

import pytest

from csvtools.csvdiff import main


@pytest.mark.parametrize("key", ["index", "id"])
def test_extra_rows_are_kept_and_counted(tmp_path, caplog, key):
    first = tmp_path / "first.csv"
    second = tmp_path / "second.csv"
    first.write_text("id,value\n1,A\n")
    second.write_text('id,value\n1,B\n2,"C,D"\n3,E\n')
    output = io.StringIO()

    with caplog.at_level(logging.INFO):
        main(first, second, output, key, ",")

    assert list(csv.reader(io.StringIO(output.getvalue()), delimiter="\t")) == [
        ["id", "value"],
        ["1", "[A vs B]"],
        ["2", "C,D"],
        ["3", "E"],
    ]
    assert "1 of 1 overlapping rows. 1 cell differences. 2 unmatched." in caplog.text

def test_named_key_counts_distinct_matches_in_different_order(tmp_path, caplog):
    first = tmp_path / "first.csv"
    second = tmp_path / "second.csv"
    first.write_text("id,value\n1,A\n2,B\n")
    second.write_text("id,value\n2,B\n1,A\n")
    output = io.StringIO()

    with caplog.at_level(logging.INFO):
        main(first, second, output, "id", ",")

    assert output.getvalue().splitlines() == ["id\tvalue", "2\tB", "1\tA"]
    assert "2 of 2 overlapping rows. 0 cell differences. 0 unmatched." in caplog.text
