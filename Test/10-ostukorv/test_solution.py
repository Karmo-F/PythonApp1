from pathlib import Path

from student import last_number, run, run_with_input

HERE = Path(__file__).parent


def test_1():
    prices = {"piim": 2, "leib": 3, "juust": 8}
    cart = ["piim", "leib", "piim"]
    cart_total = run(HERE)["cart_total"]
    assert cart_total(prices, cart) == 7


def test_2():
    prices = {"piim": 2}
    cart = []
    cart_total = run(HERE)["cart_total"]
    assert cart_total(prices, cart) == 0


def test_3():
    prices = {"piim": 2}
    cart = ["kala"]
    cart_total = run(HERE)["cart_total"]
    assert cart_total(prices, cart) == 0


def test_4():
    prices = {"piim": 2, "leib": 3}
    cart = ["leib", "kala", "piim"]
    cart_total = run(HERE)["cart_total"]
    assert cart_total(prices, cart) == 5


def test_5():
    prices = {"teler": 300}
    cart = ["teler"]
    cart_total = run(HERE)["cart_total"]
    assert cart_total(prices, cart) == 290


def test_6():
    prices = {"kingad": 100}
    cart = ["kingad"]
    cart_total = run(HERE)["cart_total"]
    assert cart_total(prices, cart) == 100


def test_7():
    prices = {"kingad": 100, "sokid": 1}
    cart = ["kingad", "sokid"]
    cart_total = run(HERE)["cart_total"]
    assert cart_total(prices, cart) == 91


def test_8():
    prices = {}
    cart = ["piim", "leib"]
    cart_total = run(HERE)["cart_total"]
    assert cart_total(prices, cart) == 0
