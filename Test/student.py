"""Käivitab sinu solution.py.

run: antud sisendmuutujad on olemas, ja annab tagasi kõik muutujad (ja funktsioonid),
mis sinu kood tegi.
run_with_input: sinu kood loeb sisendi input()-iga, nagu kasutaja trükiks need read,
ja annab tagasi kõik, mis sinu kood printis."""
import io
import re
import sys
from contextlib import redirect_stdout
from pathlib import Path


class Names(dict):
    def __missing__(self, name):
        raise NameError(f"name '{name}' is not defined")


def _code(directory):
    path = Path(directory) / "solution.py"
    return compile(path.read_text(encoding="utf-8"), path.name, "exec")


def run(directory, **inputs):
    names = {"__name__": "solution", **inputs}
    exec(_code(directory), names)
    return Names(names)


def run_with_input(directory, lines):
    code = _code(directory)
    printed = io.StringIO()
    stdin = sys.stdin
    sys.stdin = io.StringIO("".join(line + "\n" for line in lines))
    try:
        with redirect_stdout(printed):
            exec(code, {"__name__": "__main__"})
    except EOFError:
        raise EOFError("sinu kood küsis rohkem sisendit, kui ülesanne annab") from None
    finally:
        sys.stdin = stdin
    return printed.getvalue()


def last_number(text):
    """Viimane arv, mille sinu kood printis (None, kui ühtegi polnud)."""
    numbers = re.findall(r"-?\d+(?:[.,]\d+)?", text)
    if not numbers:
        return None
    value = float(numbers[-1].replace(",", "."))
    return int(value) if value.is_integer() else value
