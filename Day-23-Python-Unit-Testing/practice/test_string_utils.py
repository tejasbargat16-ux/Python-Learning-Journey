import unittest
from string_utils import is_palindrome, count_vowels


class TestPalindrome(unittest.TestCase):
    def test_simple(self):
        self.assertTrue(is_palindrome("madam"))

    def test_uppercase(self):
        self.assertTrue(is_palindrome("Madam"))

    def test_sentence(self):
        self.assertTrue(is_palindrome("A man, a plan, a canal: Panama"))

    def test_not_palindrome(self):
        self.assertFalse(is_palindrome("hello"))

    def test_empty_string(self):
        self.assertTrue(is_palindrome(""))


class TestCountVowels(unittest.TestCase):
    def test_basic(self):
        self.assertEqual(count_vowels("Python"), 1)

    def test_uppercase(self):
        self.assertEqual(count_vowels("AEIOU"), 5)

    def test_no_vowels(self):
        self.assertEqual(count_vowels("rhythm"), 0)

    def test_empty_string(self):
        self.assertEqual(count_vowels(""), 0)


if __name__ == "__main__":
    unittest.main()
