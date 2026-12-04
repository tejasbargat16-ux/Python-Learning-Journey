import pytest


class Cart:
    def __init__(self):
        self.items = {}  # name -> (price, qty)

    def add(self, name, price, qty=1):
        if name in self.items:
            old_price, old_qty = self.items[name]
            self.items[name] = (price, old_qty + qty)
        else:
            self.items[name] = (price, qty)

    def remove(self, name):
        if name not in self.items:
            raise KeyError(f"{name} not in cart")
        del self.items[name]

    def total(self):
        return sum(price * qty for price, qty in self.items.values())


@pytest.fixture
def cart():
    c = Cart()
    c.add("Pen", 10, 2)
    c.add("Book", 100)
    return c


def test_total(cart):
    assert cart.total() == 120


def test_add_existing_increases_qty(cart):
    cart.add("Pen", 10, 3)
    assert cart.items["Pen"] == (10, 5)
    assert cart.total() == 150


def test_remove(cart):
    cart.remove("Pen")
    assert cart.total() == 100


def test_remove_missing_item(cart):
    with pytest.raises(KeyError):
        cart.remove("Laptop")


def test_empty_cart_total():
    assert Cart().total() == 0
