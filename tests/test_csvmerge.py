import csv
import io
import logging

from csvtools.csvmerge import process


def test_blank_lines_do_not_truncate_a_file(tmp_path, capsys, caplog):
    first = tmp_path / "first.csv"
    second = tmp_path / "second.csv"
    first.write_text('id,value\n1,A\n\n\n2,"B,C"\n,\n3,D\n')
    second.write_text("value,id\nE,4\nF,5\n")

    with caplog.at_level(logging.INFO):
        process([str(first), str(second)], False, ",", "", None)

    assert list(csv.reader(io.StringIO(capsys.readouterr().out))) == [
        ["id", "value"],
        ["1", "A"],
        ["2", "B,C"],
        ["", ""],
        ["3", "D"],
        ["4", "E"],
        ["5", "F"],
    ]
    assert f"processing {first}: wrote 4 lines" in caplog.messages
    assert f"processing {second}: wrote 2 lines" in caplog.messages


def test_header_only_file_reports_no_data_rows(tmp_path, capsys, caplog):
    path = tmp_path / "header.csv"
    path.write_text("id,value\n")

    with caplog.at_level(logging.INFO):
        process([str(path)], False, ",", "", None)

    assert capsys.readouterr().out.splitlines() == ["id,value"]
    assert f"processing {path}: wrote 0 lines" in caplog.messages
