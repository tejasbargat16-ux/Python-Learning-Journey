import pytest


def get_grade(marks):
    if marks >= 90:
        return "A"
    if marks >= 75:
        return "B"
    if marks >= 50:
        return "C"
    return "F"


@pytest.mark.parametrize("marks, expected", [
    (100, "A"),
    (90, "A"),
    (89, "B"),
    (75, "B"),
    (74, "C"),
    (50, "C"),
    (49, "F"),
    (0, "F"),
])
def test_get_grade(marks, expected):
    assert get_grade(marks) == expected
