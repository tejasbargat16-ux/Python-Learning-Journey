import pytest
from students_repo import Student, StudentRepository


@pytest.fixture
def repo():
    r = StudentRepository(":memory:")
    yield r
    r.close()


def test_add_assigns_id(repo):
    student = repo.add(Student(1, "Amit", 72.5))
    assert student.id == 1


def test_get_existing(repo):
    repo.add(Student(1, "Amit", 72.5))
    assert repo.get(1) == Student(1, "Amit", 72.5, id=1)


def test_get_missing(repo):
    assert repo.get(99) is None


def test_duplicate_roll_rejected(repo):
    repo.add(Student(1, "Amit", 72.5))
    with pytest.raises(ValueError, match="UNIQUE"):
        repo.add(Student(1, "Duplicate", 50))


def test_invalid_marks_rejected(repo):
    with pytest.raises(ValueError, match="CHECK"):
        repo.add(Student(1, "Bad", 150))


def test_list_all_sorted_by_roll(repo):
    for roll, name in [(3, "C"), (1, "A"), (2, "B")]:
        repo.add(Student(roll, name, 50))
    assert [s.roll for s in repo.list_all()] == [1, 2, 3]


def test_update_marks(repo):
    repo.add(Student(1, "Amit", 72.5))
    assert repo.update_marks(1, 80.0) is True
    assert repo.get(1).marks == 80.0


def test_update_missing_returns_false(repo):
    assert repo.update_marks(99, 50) is False


def test_update_invalid_marks_rejected(repo):
    repo.add(Student(1, "Amit", 72.5))
    with pytest.raises(ValueError):
        repo.update_marks(1, 101)
    assert repo.get(1).marks == 72.5   # purani value safe


def test_delete(repo):
    repo.add(Student(1, "Amit", 72.5))
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get(1) is None