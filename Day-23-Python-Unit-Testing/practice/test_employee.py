import pytest
from dataclasses import dataclass, field


@dataclass
class Employee:
    name: str
    monthly_salary: float
    annual_salary: float = field(init=False)

    def __post_init__(self):
        if self.monthly_salary <= 0:
            raise ValueError("Salary must be greater than 0")
        self.annual_salary = self.monthly_salary * 12


def test_annual_salary():
    emp = Employee("Tejas", 25000)
    assert emp.annual_salary == 300000


def test_negative_salary():
    with pytest.raises(ValueError, match="greater than 0"):
        Employee("Rahul", -500)


def test_zero_salary():
    with pytest.raises(ValueError):
        Employee("Amit", 0)
