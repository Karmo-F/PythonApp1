from pathlib import Path

from student import last_number, run, run_with_input

HERE = Path(__file__).parent


def test_1():
    ages = {"Mari": 17, "Jaan": 0, "Liis": 99}
    name = "Mari"
    age_next_year = run(HERE)["age_next_year"]
    assert age_next_year(ages, name) == "Mari saab 18"


def test_2():
    ages = {"Mari": 17, "Jaan": 0, "Liis": 99}
    name = "Jaan"
    age_next_year = run(HERE)["age_next_year"]
    assert age_next_year(ages, name) == "Jaan saab 1"


def test_3():
    ages = {"Mari": 17, "Jaan": 0, "Liis": 99}
    name = "Liis"
    age_next_year = run(HERE)["age_next_year"]
    assert age_next_year(ages, name) == "Liis saab 100"


def test_4():
    ages = {"Karl": 9}
    name = "Karl"
    age_next_year = run(HERE)["age_next_year"]
    assert age_next_year(ages, name) == "Karl saab 10"


def test_5():
    ages = {"Anu": 42, "Mari": 5}
    name = "Anu"
    age_next_year = run(HERE)["age_next_year"]
    assert age_next_year(ages, name) == "Anu saab 43"
