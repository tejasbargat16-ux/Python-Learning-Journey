import json
import pytest
from records import (
    Student,
    load_students,
    save_students,
    find_by_roll,
    top_student,
)


@pytest.fixture
def students():
    return [
        Student(1, "Amit", 72.5, ["Maths"]),
        Student(2, "Tejas", 88.0, ["Python", "Maths"]),
        Student(3, "Neha", 95.5, ["Physics"]),
    ]


def test_find_by_roll_found(students):
    assert find_by_roll(students, 2).name == "Tejas"


def test_find_by_roll_not_found(students):
    assert find_by_roll(students, 99) is None


def test_top_student_empty_list():
    assert top_student([]) is None


def test_top_student_correct(students):
    assert top_student(students).name == "Neha"


def test_save_and_load_round_trip(students, tmp_path):
    file = tmp_path / "students.json"
    save_students(students, str(file))
    assert load_students(str(file)) == students


def test_load_missing_file(tmp_path):
    file = tmp_path / "does_not_exist.json"
    assert load_students(str(file)) == []


def test_load_corrupted_json(tmp_path):
    file = tmp_path / "bad.json"
    file.write_text("{ this is not valid json")
    assert load_students(str(file)) == []


def test_saved_file_is_valid_json(students, tmp_path):
    file = tmp_path / "students.json"
    save_students(students, str(file))
    data = json.loads(file.read_text())
    assert len(data) == 3
    assert data[1]["name"] == "Tejas"
    assert data[1]["subjects"] == ["Python", "Maths"]


def test_empty_list_round_trip(tmp_path):
    file = tmp_path / "empty.json"
    save_students([], str(file))
    assert load_students(str(file)) == []
