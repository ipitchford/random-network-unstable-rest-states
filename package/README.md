# Numerical illustration

These programs accompany the paper "With high probability, every rest state and every short discrete-time cycle of a large random network above threshold is unstable". They illustrate Section 8 and Proposition 7.1. They are not part of any proof. The theorems concern all solutions of a random network, and no sample can test that.

## Contents

| File | Purpose |
|---|---|
| `run.py` | runs both programs in a new directory and compares the two tables and `threecycle.txt` with the recorded ones |
| `checks.py` | planted rest states and cycles (Table 1), and ordinary runs of the map |
| `threecycle.py` | the attracting cycle of period three of Proposition 7.1, with and without a perturbation |
| `prescribed.csv`, `ordinary.csv` | recorded results of `checks.py`, one row per sample |
| `checks.txt`, `threecycle.txt` | recorded printed output |
| `requirements.txt` | versions used |
| `SHA256SUMS` | checksums of the other files |

## Running

With Python 3.11 and the packages in `requirements.txt`:

    python -I -B run.py NEW_DIRECTORY

The directory must not exist. The run takes less than a minute on a laptop, uses one thread and needs less than 1 GB of memory. In the two tables, labels and integers must agree with the recorded files exactly, and the spectral quantities (`edge`, `observed`, `modulus`, `abscissa`, `radius`) to 1e-6. In `threecycle.txt` all numbers must agree to 1e-6. The error columns, `rms` and `closure` are not compared, and neither is `checks.txt`, which summarises the tables. The recorded files were made with Python 3.11.14, NumPy 2.4.6, SciPy 1.17.1 and SymPy 1.14.0. Other versions, or another linear algebra library, may round differently.

To verify the files: `shasum -a 256 -c SHA256SUMS`.

## Columns of `prescribed.csv`

`n` network size; `rep` sample number, from 0; `case` one of `fixed` (rest state), `flip` (cycle x, -x), `three` (period three), `near` (period three, near repeats), `bipartite` (rest state, two types); `k` period; `edge` the diagnostic called "predicted" in Table 1; `observed` largest real part for rest states, or spectral radius of the return derivative to the power 1/k; `index` number of expanding modes; `modulus` spectral radius of the return derivative to the power 1/k; `outside` number of its eigenvalues of modulus above one; `residual` error in the orbit equations; `fd_error` relative error against a finite difference; `condition` condition number of the conditioning step.

A rest state with `index` 0 is linearly stable for the flow. It is linearly stable for the map only if `outside` is 0 as well. There are two samples with `index` 0, and both have `outside` above 0.

## Columns of `ordinary.csv`

`n`, `rep` as above; `gain` the gain g; `abscissa`, `radius` largest real part and largest modulus of the eigenvalues at zero; `rms` root mean square of the last state after 600 steps; `closure` the smallest value, over lags 1 to 6, of the largest difference between one of the last seven states and the state that many steps earlier; `close` 1 if this is below 1e-8. Passing this test does not prove that an orbit converges.

The random seed is 20261229 in `checks.py` and 1 in `threecycle.py`.
