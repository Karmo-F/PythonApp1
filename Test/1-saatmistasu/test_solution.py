from pathlib import Path

from student import last_number, run, run_with_input

HERE = Path(__file__).parent


def test_1():
    printed = run_with_input(HERE, ["30"])
    assert last_number(printed) == 35


def test_2():
    printed = run_with_input(HERE, ["50"])
    assert last_number(printed) == 50


def test_3():
    printed = run_with_input(HERE, ["49"])
    assert last_number(printed) == 54


def test_4():
    printed = run_with_input(HERE, ["120"])
    assert last_number(printed) == 120


def test_5():
    printed = run_with_input(HERE, ["0"])
    assert last_number(printed) == 5
