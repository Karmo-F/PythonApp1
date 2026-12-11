from pathlib import Path

from student import last_number, run, run_with_input

HERE = Path(__file__).parent


def test_1():
    prices = [10, 3, 1]
    discounted = run(HERE)["discounted"]
    assert discounted(prices) == [7, 0, 0]


def test_2():
    prices = []
    discounted = run(HERE)["discounted"]
    assert discounted(prices) == []


def test_3():
    prices = [5]
    discounted = run(HERE)["discounted"]
    assert discounted(prices) == [2]


def test_4():
    prices = [100, 50]
    discounted = run(HERE)["discounted"]
    assert discounted(prices) == [97, 47]


def test_5():
    prices = [0, 4]
    discounted = run(HERE)["discounted"]
    assert discounted(prices) == [0, 1]
