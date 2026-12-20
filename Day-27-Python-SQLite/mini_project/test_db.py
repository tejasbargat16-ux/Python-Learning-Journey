import json
import pytest
from db import Database, Student


@pytest.fixture
def db_path(tmp_path):
    return str(tmp_path / "test.db")


def seed(path):
    with Database(path) as db:
        db.add_student(1, "Amit", 72.5, "ECE")
        db.add_student(2, "Neha", 95.5, "CSE")
        db.add_student(3, "Ravi", 64.0, "ECE")
        db.add_student(4, "Tejas", 88.0, "ECE")


def test_add_and_get(db_path):
    seed(db_path)
    with Database(db_path) as db:
        assert db.get_by_roll(1) == Student(1, "Amit", 72.5, "ECE")


def test_get_missing_student(db_path):
    with Database(db_path) as db:
        assert db.get_by_roll(99) is None


def test_duplicate_roll_rejected(db_path):
    seed(db_path)
    with pytest.raises(ValueError, match="already exists"):
        with Database(db_path) as db:
            db.add_student(1, "Dup", 50, "ECE")


@pytest.mark.parametrize("bad_marks", [-1, 101, float("nan"), "abc", True])
def test_invalid_marks_rejected(db_path, bad_marks):
    with Database(db_path) as db:
        with pytest.raises(ValueError):
            db.add_student(1, "X", bad_marks, "ECE")


def test_empty_name_rejected(db_path):
    with Database(db_path) as db:
        with pytest.raises(ValueError):
            db.add_student(1, "   ", 50, "ECE")


def test_search_case_insensitive(db_path):
    seed(db_path)
    with Database(db_path) as db:
        assert [s.name for s in db.search_by_name("AM")] == ["Amit"]


def test_search_wildcards_are_literal(db_path):
    seed(db_path)
    with Database(db_path) as db:
        assert db.search_by_name("%") == []
        assert db.search_by_name("'; DROP TABLE students; --") == []
        assert len(db.list_students()) == 4   # table safe hai


def test_topper(db_path):
    seed(db_path)
    with Database(db_path) as db:
        assert db.topper().name == "Neha"


def test_topper_empty(db_path):
    with Database(db_path) as db:
        assert db.topper() is None


def test_topper_tie_breaks_by_roll(db_path):
    with Database(db_path) as db:
        db.add_student(2, "B", 90, "ECE")
        db.add_student(1, "A", 90, "ECE")
        assert db.topper().roll == 1


def test_dept_averages(db_path):
    seed(db_path)
    with Database(db_path) as db:
        assert db.dept_averages() == [("CSE", 1, 95.5), ("ECE", 3, 74.83)]


def test_department_names_case_insensitive(db_path):
    with Database(db_path) as db:
        db.add_student(1, "A", 50, "ece")
        db.add_student(2, "B", 70, "ECE")
        assert db.dept_averages() == [("ece", 2, 60.0)]


def test_update_marks(db_path):
    seed(db_path)
    with Database(db_path) as db:
        assert db.update_marks(1, 80) is True
        assert db.get_by_roll(1).marks == 80
        assert db.update_marks(99, 50) is False
        with pytest.raises(ValueError):
            db.update_marks(1, 101)


def test_delete_student(db_path):
    seed(db_path)
    with Database(db_path) as db:
        assert db.delete_student(1) is True
        assert db.get_by_roll(1) is None
        assert db.delete_student(1) is False


def test_rollback_on_error(db_path):
    with pytest.raises(RuntimeError):
        with Database(db_path) as db:
            db.add_student(9, "Temp", 50, "ECE")
            raise RuntimeError("boom")

    with Database(db_path) as db:
        assert db.get_by_roll(9) is None   # insert rollback ho gaya


def test_export_import_round_trip(db_path, tmp_path):
    seed(db_path)
    out_file = str(tmp_path / "out.json")
    other_db = str(tmp_path / "other.db")

    with Database(db_path) as db:
        original = db.list_students()
        assert db.export_json(out_file) == 4

    with Database(other_db) as db:
        assert db.import_json(out_file) == (4, 0)

    with Database(other_db) as db:
        assert db.list_students() == original


def test_import_old_format_skips_bad_records(db_path, tmp_path):
    old_file = tmp_path / "old.json"
    old_file.write_text(json.dumps([
        {"roll": 1, "name": "Amit", "marks": 72.5, "subjects": ["Maths"]},
        {"roll": 1, "name": "Dup", "marks": 50, "subjects": []},   # duplicate roll
        {"roll": 2, "name": "Bad", "marks": 150},                  # invalid marks
        "junk",                                                    # dict nahi hai
    ]), encoding="utf-8")

    with Database(db_path) as db:
        assert db.import_json(str(old_file)) == (1, 3)
        assert db.get_by_roll(1).dept == "General"


def test_import_missing_and_corrupt_file(db_path, tmp_path):
    with pytest.raises(FileNotFoundError):
        with Database(db_path) as db:
            db.import_json(str(tmp_path / "nope.json"))

    bad_file = tmp_path / "bad.json"
    bad_file.write_text("{ bad json", encoding="utf-8")
    with pytest.raises(json.JSONDecodeError):
        with Database(db_path) as db:
            db.import_json(str(bad_file))
            