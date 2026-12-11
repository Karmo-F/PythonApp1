"""Kontrollib sinu ülesandeid.
  python test.py       iga ülesande kohta üks rida
  python test.py 6     kõik ülesande 6 kohta: iga testi sisend ja oodatud tulemus
  python test.py --json out.json   kõik tulemused JSON-ina (seda loeb eksamiserver)
"""
import ast
import io
import json
import re
import sys
import threading
from pathlib import Path

import pytest

# Windowsi konsool ei oska muidu märke ✓ ja ✗ näidata.
sys.stdout.reconfigure(encoding="utf-8")

HERE = Path(__file__).parent
COMMAND = "python test.py"
LIMIT_SECONDS = 5
COLOR = sys.stdout.isatty()


def paint(code, s):
    return f"\x1b[{code}m{s}\x1b[0m" if COLOR else s


def green(s):
    return paint(32, s)


def red(s):
    return paint(31, s)


def bold(s):
    return paint(1, s)


def show(text):
    try:
        value = ast.literal_eval(text)
    except (ValueError, SyntaxError):
        return text
    return json.dumps(value, ensure_ascii=False) if isinstance(value, str) else repr(value)


def exercises():
    found = []
    for d in sorted(HERE.iterdir()):
        if (d / "exercise.json").exists():
            found.append({"dir": d.name, **json.loads((d / "exercise.json").read_text(encoding="utf-8"))})
    return sorted(found, key=lambda ex: ex["number"])


def result_of(report):
    """{"passed": True} | {"expected", "actual"} | {"error"}"""
    if report.passed:
        return {"passed": True}
    lines = [line for line in report.longrepr.reprcrash.message.splitlines() if line.strip()]
    where = re.match(r'^\s*File "(.+)", line (\d+)', lines[0])
    if where:  # süntaksiviga õpilase failis
        return {"error": f"{lines[-1]} ({where.group(1)}, rida {where.group(2)})"}
    match = re.match(r"^(?:AssertionError: )?assert (.+) == (.+)$", lines[0])
    if match:
        return {"expected": show(match.group(2)), "actual": show(match.group(1))}
    return {"error": lines[0]}


class Collector:
    def __init__(self):
        self.results = {}

    def pytest_runtest_logreport(self, report):
        if report.when == "call" or report.failed:
            self.results.setdefault(report.nodeid.split("/")[0], []).append(result_of(report))


class NoKeyboard(io.TextIOBase):
    """Klaviatuur funktsiooni ülesannetes: seal tulevad väärtused parameetritest."""

    def readable(self):
        return True

    def readline(self, size=-1):
        raise EOFError("selles ülesandes ei loeta klaviatuurilt, väärtused tulevad parameetritest: eemalda input()")

    read = readline


class Guard:
    """Iga test saab tühja klaviatuuri ja LIMIT_SECONDS sekundit aega. Kui ülesande üks test jääb
    kauemaks, jäetakse selle ülesande ülejäänud testid vahele."""

    def __init__(self):
        self.timed_out = set()

    @pytest.hookimpl(tryfirst=True)
    def pytest_pyfunc_call(self, pyfuncitem):
        exercise = pyfuncitem.nodeid.split("/")[0]
        if exercise in self.timed_out:
            raise TimeoutError(f"jäi vahele, sest eelmine test töötas üle {LIMIT_SECONDS} sekundi")
        outcome = {}

        def call():
            try:
                pyfuncitem.obj()
            except BaseException as e:
                outcome["error"] = e

        stdin, stdout = sys.stdin, sys.stdout
        sys.stdin = NoKeyboard()
        worker = threading.Thread(target=call, daemon=True)
        worker.start()
        worker.join(LIMIT_SECONDS)
        sys.stdin, sys.stdout = stdin, stdout
        if worker.is_alive():
            self.timed_out.add(exercise)
            raise TimeoutError(f"kood töötas üle {LIMIT_SECONDS} sekundi: kas mõni tsükkel jääb lõputult käima?")
        if "error" in outcome:
            raise outcome["error"]
        return True


def run_tests(dirs):
    collector = Collector()
    pytest.main([str(HERE / d) for d in dirs] + ["-p", "no:terminal", "-p", "no:cacheprovider", "--rootdir", str(HERE)],
                plugins=[collector, Guard()])
    return [collector.results.get(d, []) for d in dirs]


# ---------- output (the same in every language) ----------
def passed_count(results):
    return sum(1 for r in results if r.get("passed"))


def summary(found, all_results):
    width = max(len(ex["dir"]) for ex in found)
    done = 0
    first_failed = None
    for ex, results in zip(found, all_results):
        ok = passed_count(results) == len(ex["tests"])
        if ok:
            done += 1
        elif first_failed is None:
            first_failed = ex["number"]
        print(f"{green('✓') if ok else red('✗')} {ex['dir'].ljust(width)}  {passed_count(results)}/{len(ex['tests'])}")
    print(f"\n{done}/{len(found)} ülesannet tehtud")
    if first_failed:
        print(f"Vaata, mida ülesanne ootab: {COMMAND} {first_failed}")
    return done == len(found)


def details(ex, results):
    print(bold(f"Ülesanne {ex['number']}: {ex['title']}") + f"  ({ex['dir']})\n")
    for i, t in enumerate(ex["tests"]):
        r = results[i] if i < len(results) else {"error": "test jäi käivitamata"}
        print(f"{green('✓') if r.get('passed') else red('✗')} test {i + 1}")
        rows = []
        for j, g in enumerate(t["given"]):
            rows.append(("" if j else "antud", g))
        if t["call"]:
            rows.append(("kutse", t["call"]))
        for j, e in enumerate(t["expected"]):
            rows.append(("" if j else "oodatud", f"{e['name']} = {e['value']}" if e["name"] else e["value"]))
        if "error" in r:
            rows.append(("viga", red(r["error"])))
        elif not r.get("passed"):
            e = next((x for x in t["expected"] if x["value"] == r["expected"]), None)
            rows.append(("said", red(f"{e['name']} = {r['actual']}" if e and e["name"] else r["actual"])))
        for label, text in rows:
            print(f"    {label.ljust(9)} {text}")
    ok = passed_count(results) == len(ex["tests"])
    print(f"\n{passed_count(results)}/{len(ex['tests'])} testi läbitud" + (green("  ✓ valmis") if ok else ""))
    return ok


def main():
    found = exercises()
    if len(sys.argv) > 2 and sys.argv[1] == "--json":
        all_results = run_tests([ex["dir"] for ex in found])
        report = [{"dir": ex["dir"], "number": ex["number"], "title": ex["title"], "total": len(ex["tests"]),
                   "passed": passed_count(results), "results": results} for ex, results in zip(found, all_results)]
        Path(sys.argv[2]).write_text(json.dumps(report))
        sys.exit(0)
    if len(sys.argv) > 1:
        arg = sys.argv[1]
        ex = next((x for x in found if arg.isdigit() and x["number"] == int(arg)), None)
        if ex is None:
            print(f"Ülesannet {arg} ei ole. Ülesanded on 1-{len(found)}.")
            sys.exit(2)
        ok = details(ex, run_tests([ex["dir"]])[0])
    else:
        ok = summary(found, run_tests([ex["dir"] for ex in found]))
    sys.exit(0 if ok else 1)


main()
