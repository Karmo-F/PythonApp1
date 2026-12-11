from pathlib import Path

from student import last_number, run, run_with_input

HERE = Path(__file__).parent


def test_1():
    printed = run_with_input(HERE, ["3","3000","5000","2000"])
    assert last_number(printed) == 10000


def test_2():
    printed = run_with_input(HERE, ["0"])
    assert last_number(printed) == 0


def test_3():
    printed = run_with_input(HERE, ["1","7"])
    assert last_number(printed) == 7


def test_4():
    printed = run_with_input(HERE, ["4","100","200","300","400"])
    assert last_number(printed) == 1000


def test_5():
    printed = run_with_input(HERE, ["3","0","0","12000"])
    assert last_number(printed) == 12000
