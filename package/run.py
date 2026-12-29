"""Run both programs in a new directory and compare the results with the recorded ones.

Usage: python -I -B run.py NEW_DIRECTORY

Numerical illustration only. Nothing here is used in a proof.
"""
import csv
import math
import pathlib
import subprocess
import sys

here = pathlib.Path(__file__).resolve().parent

def table(path):
    with open(path, encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))

def compare(name, target):
    """Labels and integers must agree. The listed numbers must agree to 1e-6."""
    exact = ("n", "rep", "case", "k", "gain", "index", "outside", "close")
    close = ("edge", "observed", "modulus", "abscissa", "radius")
    old, new = table(here/name), table(target/name)
    if len(old) != len(new):
        raise SystemExit(name + ": different number of rows")
    for number, (a, b) in enumerate(zip(old, new), 1):
        for key in a:
            if key in exact and a[key] != b[key]:
                raise SystemExit(f"{name}, row {number}: {key} differs")
            if key in close and not math.isclose(float(a[key]), float(b[key]), abs_tol=1e-6):
                raise SystemExit(f"{name}, row {number}: {key} differs")
    print(name, len(new), "rows agree")

def compare_text(name, target):
    """The words must agree. Numbers must agree to 1e-6."""
    old = (here/name).read_text(encoding="utf-8").split()
    new = (target/name).read_text(encoding="utf-8").split()
    if len(old) != len(new):
        raise SystemExit(name + ": different length")
    for a, b in zip(old, new):
        if a == b:
            continue
        try:
            x, y = float(a.strip("[],;")), float(b.strip("[],;"))
        except ValueError:
            raise SystemExit(f"{name}: {a} and {b} differ") from None
        if not math.isclose(x, y, abs_tol=1e-6):
            raise SystemExit(f"{name}: {a} and {b} differ")
    print(name, "agrees")

def main():
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    target = pathlib.Path(sys.argv[1]).resolve()
    target.mkdir(parents=True)          # fails if the directory exists
    for program in ("threecycle", "checks"):
        with open(target/(program+".txt"), "x", encoding="utf-8") as stream:
            subprocess.run([sys.executable, "-I", "-B", str(here/(program+".py"))],
                           cwd=target, stdout=stream, check=True)
        print(program, "finished", flush=True)
    for name in ("prescribed.csv", "ordinary.csv"):
        compare(name, target)
    compare_text("threecycle.txt", target)

if __name__ == "__main__":
    main()
