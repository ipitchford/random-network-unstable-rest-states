# Environment

- The proof needs no computer. The programs are an illustration.
- Python 3.11 or later with NumPy, SciPy and SymPy. Runs were made with NumPy 2.4.6, SciPy 1.17.1 and SymPy 1.14.0.
- The stored output was made with Python 3.11.14. CPython 3.14.7 on macOS (arm64) gave the same numbers in every digit.
- Time: less than a minute. No network access is needed after the packages are installed. This is not a locked container.

## Platform differences

`package/run.py` compares the two tables (labels and counts exactly, spectral quantities to 1e-6) and `threecycle.txt` (words exactly, numbers to 1e-6). The final states of the runs at gain 1.5 are irregular, so rounding on another processor changes them, and they are not compared. `checks.txt`, which summarises the tables, is recorded but not compared. `threecycle.py` stops if one of its exact identities fails.
