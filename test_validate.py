from validate import validate
import csv

def write(path, rows):
    with open(path, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["run_id","stage","status","duration_seconds","version"])
        w.writerows(rows)

GOOD = [["RUN-0001","processing","pending","41","Version 1"]]
BAD = [["RUN-0001","processing","pending","-5","Version 1"]]

def test_normal_pass(tmp_path):
    p = tmp_path / "good.csv"
    write(p, GOOD)
    assert validate(str(p)) == []

def test_empty_fails(tmp_path):
    p = tmp_path / "empty.csv"
    p.write_text("")
    assert validate(str(p)) != []

def test_missing_file_fails():
    assert validate("no-such-file.csv") != []

def test_constraint_violation_fails(tmp_path):
    p = tmp_path / "bad.csv"
    write(p, BAD)
    assert validate(str(p)) != []

def test_duplicate_fails(tmp_path):
    p = tmp_path / "dup.csv"
    write(p, GOOD + GOOD)
    assert validate(str(p)) != []
