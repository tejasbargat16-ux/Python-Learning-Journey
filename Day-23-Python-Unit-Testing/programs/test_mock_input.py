from unittest.mock import patch


def ask_age():
    return int(input("Age: "))


def test_ask_age():
    with patch("builtins.input", return_value="20"):
        assert ask_age() == 20
