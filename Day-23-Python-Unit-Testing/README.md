# Day 23: Python Unit Testing (unittest and pytest)

## Overview
Unit tests automatically verify that small pieces of code work correctly. This day covers Python's built-in `unittest` and the popular `pytest` framework.

## Learning Objectives
- Write tests using `unittest.TestCase`
- Use `setUp` and `tearDown`
- Write concise tests with `pytest`, `parametrize` and fixtures
- Mock user input with `unittest.mock.patch`

## Concepts Covered
- Arrange-Act-Assert pattern
- Assert methods and `assertRaises`
- Test discovery and naming rules
- Parametrized tests
- Fixtures and `tmp_path`
- Mocking

## Folder Structure
- `programs/` — concept demos and tests
- `practice/` — 5 exercises
- `mini_project/` — Tested Student Record Manager

## Programs
| File | Description |
|---|---|
| calculator.py | Code under test |
| test_calculator_unittest.py | unittest basics |
| test_stack_setup.py | setUp / tearDown |
| test_calculator_pytest.py | pytest and parametrize |
| test_bank_fixtures.py | pytest fixtures |
| test_mock_input.py | Mocking input() |

## Practice Exercises
1. String utilities tests
2. Grade boundaries with parametrize
3. Employee dataclass tests
4. Cart with fixtures
5. Mocked input tests

## Mini Project
**Tested Student Record Manager**: logic separated into `records.py` and verified by 8+ pytest tests using `tmp_path`.

## How to Run
```bash
pip install pytest
cd Day-23-Python-Unit-Testing/programs
python test_calculator_unittest.py
pytest -v
```

## Skills Gained
Writing reliable tests, debugging faster, separating logic from I/O, using fixtures and mocks.

## Author
Tejas — ECE student | Python Learning Journey
