from pathlib import Path

from student import last_number, run, run_with_input

HERE = Path(__file__).parent


def test_1():
    printed = run_with_input(HERE, ["3","-5","3","-1"])
    assert last_number(printed) == 2


def test_2():
    printed = run_with_input(HERE, ["0"])
    assert last_number(printed) == 0


def test_3():
    printed = run_with_input(HERE, ["1","0"])
    assert last_number(printed) == 0


def test_4():
    printed = run_with_input(HERE, ["1","-10"])
    assert last_number(printed) == 1


def test_5():
    printed = run_with_input(HERE, ["3","1","2","3"])
    assert last_number(printed) == 0


def test_6():
    printed = run_with_input(HERE, ["4","-1","-2","-3","4"])
    assert last_number(printed) == 3
