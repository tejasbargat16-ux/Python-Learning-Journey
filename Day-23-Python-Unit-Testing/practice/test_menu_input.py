import pytest
from unittest.mock import patch


def ask_number():
    return int(input("Enter a number: "))


def ask_number_retry():
    while True:
        try:
            return int(input("Enter a number: "))
        except ValueError:
            print("Invalid, try again.")


def test_valid_input():
    with patch("builtins.input", return_value="42"):
        assert ask_number() == 42


def test_invalid_input():
    with patch("builtins.input", return_value="abc"):
        with pytest.raises(ValueError):
            ask_number()


def test_retry_until_valid():
    with patch("builtins.input", side_effect=["abc", "xyz", "7"]):
        assert ask_number_retry() == 7
