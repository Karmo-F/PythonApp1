from pathlib import Path

from student import last_number, run, run_with_input

HERE = Path(__file__).parent


def test_1():
    numbers = [1, 2, 3, 4]
    target_sum = 5
    count_pairs = run(HERE)["count_pairs"]
    assert count_pairs(numbers, target_sum) == 2


def test_2():
    numbers = []
    target_sum = 5
    count_pairs = run(HERE)["count_pairs"]
    assert count_pairs(numbers, target_sum) == 0


def test_3():
    numbers = [5]
    target_sum = 5
    count_pairs = run(HERE)["count_pairs"]
    assert count_pairs(numbers, target_sum) == 0


def test_4():
    numbers = [2, 2, 2]
    target_sum = 4
    count_pairs = run(HERE)["count_pairs"]
    assert count_pairs(numbers, target_sum) == 3


def test_5():
    numbers = [1, 1]
    target_sum = 3
    count_pairs = run(HERE)["count_pairs"]
    assert count_pairs(numbers, target_sum) == 0


def test_6():
    numbers = [0, 5, 5, 0]
    target_sum = 5
    count_pairs = run(HERE)["count_pairs"]
    assert count_pairs(numbers, target_sum) == 4


def test_7():
    numbers = [-1, 6, 3, 2]
    target_sum = 5
    count_pairs = run(HERE)["count_pairs"]
    assert count_pairs(numbers, target_sum) == 2


def test_8():
    numbers = [10, 20, 30]
    target_sum = 100
    count_pairs = run(HERE)["count_pairs"]
    assert count_pairs(numbers, target_sum) == 0
