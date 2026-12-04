import unittest


class Stack:
    def __init__(self):
        self.items = []

    def push(self, x):
        self.items.append(x)

    def pop(self):
        if not self.items:
            raise IndexError("pop from empty stack")
        return self.items.pop()

    def is_empty(self):
        return not self.items


class TestStack(unittest.TestCase):
    def setUp(self):
        self.stack = Stack()  # har test se pehle fresh stack

    def tearDown(self):
        self.stack = None  # har test ke baad cleanup

    def test_push(self):
        self.stack.push(1)
        self.assertFalse(self.stack.is_empty())

    def test_pop_returns_last(self):
        self.stack.push(1)
        self.stack.push(2)
        self.assertEqual(self.stack.pop(), 2)

    def test_pop_empty(self):
        with self.assertRaises(IndexError):
            self.stack.pop()


if __name__ == "__main__":
    unittest.main(verbosity=2)
