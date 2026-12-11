from pathlib import Path

from student import last_number, run, run_with_input

HERE = Path(__file__).parent


def test_1():
    family = {"Mari": ["Jaan"], "Jaan": []}
    name = "Mari"
    descendants = run(HERE)["descendants"]
    assert descendants(family, name) == 1


def test_2():
    family = {"Ants": []}
    name = "Ants"
    descendants = run(HERE)["descendants"]
    assert descendants(family, name) == 0


def test_3():
    family = {"Liis": ["Kati", "Mati", "Tiit"], "Kati": [], "Mati": [], "Tiit": []}
    name = "Liis"
    descendants = run(HERE)["descendants"]
    assert descendants(family, name) == 3


def test_4():
    family = {"Helgi": ["Ene"], "Ene": ["Kai", "Rein"], "Kai": [], "Rein": []}
    name = "Helgi"
    descendants = run(HERE)["descendants"]
    assert descendants(family, name) == 3


def test_5():
    family = {"Helgi": ["Ene"], "Ene": ["Kai", "Rein"], "Kai": [], "Rein": []}
    name = "Ene"
    descendants = run(HERE)["descendants"]
    assert descendants(family, name) == 2


def test_6():
    family = {"Juhan": ["Peeter"], "Peeter": ["Toomas"], "Toomas": ["Mart"], "Mart": []}
    name = "Juhan"
    descendants = run(HERE)["descendants"]
    assert descendants(family, name) == 3


def test_7():
    family = {"Juhan": ["Peeter"], "Peeter": ["Toomas"], "Toomas": ["Mart"], "Mart": []}
    name = "Toomas"
    descendants = run(HERE)["descendants"]
    assert descendants(family, name) == 1


def test_8():
    family = {"Aino": ["Ott", "Pille", "Rasmus"], "Ott": ["Uku"], "Uku": [], "Pille": [], "Rasmus": ["Siim", "Tõnu"], "Siim": [], "Tõnu": []}
    name = "Aino"
    descendants = run(HERE)["descendants"]
    assert descendants(family, name) == 6
