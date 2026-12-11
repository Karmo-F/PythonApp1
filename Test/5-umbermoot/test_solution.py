from pathlib import Path

from student import last_number, run, run_with_input

HERE = Path(__file__).parent


def test_1():
    shape = "ruut"
    a = 3
    b = 0
    perimeter = run(HERE)["perimeter"]
    assert perimeter(shape, a, b) == 12


def test_2():
    shape = "ristkülik"
    a = 2
    b = 5
    perimeter = run(HERE)["perimeter"]
    assert perimeter(shape, a, b) == 14


def test_3():
    shape = "ristkülik"
    a = 1
    b = 1
    perimeter = run(HERE)["perimeter"]
    assert perimeter(shape, a, b) == 4


def test_4():
    shape = "kolmnurk"
    a = 3
    b = 4
    perimeter = run(HERE)["perimeter"]
    assert perimeter(shape, a, b) == 0


def test_5():
    shape = "ruut"
    a = 0
    b = 0
    perimeter = run(HERE)["perimeter"]
    assert perimeter(shape, a, b) == 0
