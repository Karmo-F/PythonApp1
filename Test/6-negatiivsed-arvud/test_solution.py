from pathlib import Path

from student import last_number, run, run_with_input

HERE = Path(__file__).parent


def test_1():
    numbers = [-1, 2, -3]
    count_negative = run(HERE)["count_negative"]
    assert count_negative(numbers) == 2


def test_2():
    numbers = []
    count_negative = run(HERE)["count_negative"]
    assert count_negative(numbers) == 0


def test_3():
    numbers = [1, 2]
    count_negative = run(HERE)["count_negative"]
    assert count_negative(numbers) == 0


def test_4():
    numbers = [-5]
    count_negative = run(HERE)["count_negative"]
    assert count_negative(numbers) == 1


def test_5():
    numbers = [0, -1]
    count_negative = run(HERE)["count_negative"]
    assert count_negative(numbers) == 1
