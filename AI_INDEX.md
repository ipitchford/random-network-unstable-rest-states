# Guide to the package

This package contains the paper *With high probability, every rest state and every short discrete-time cycle of a large random network above threshold is unstable* ([`paper/main.pdf`](paper/main.pdf), 38 pages; source [`paper/main.tex`](paper/main.tex))
and the two programs of its numerical illustration ([`package/`](package)).

Subject: `F(x) = J φ(x)`, `J` an `N x N` matrix with independent `N(0, g^2/N)` entries, `φ` odd, bounded, nondecreasing, `C^1`, bounded derivative, slope one at zero. Flow `x' = -x + F(x)`; map `x_{t+1} = F(x_t)`. Everything below holds for large `N` outside an event of probability at most `e^{-cN}`, for all solutions at once.

- Theorem A: if `g > 1` and `φ'` is Hölder at zero, every rest state has at least `εN` eigenvalues of `DF(x)` with real part above `1+ε`; the initial points whose flow converges to a rest state have measure zero.
- Theorem B: if `g > 1`, `φ` is real analytic with a locally Hölder derivative of polynomial growth, and `K` is fixed, then for `k <= K` every `x` with `F^k(x) = x` has at least `εN` eigenvalues of `DF^k(x)` of modulus above `1+ε`; the initial points whose orbit under the map converges to a cycle of period at most `K` have measure zero.
- Theorem C: with finitely many cell types and `S_ab = g_ab^2 p_b` of spectral radius above one, both conclusions hold under the hypotheses of Theorem B, for reducible patterns as well.

Not claimed: chaos; cycles of length growing with `N`; periodic solutions of the flow; behaviour at or below the threshold; real brains, trained networks, networks with input; values of the constants; a new prediction of instability (Stubenrauch and co-authors had it, by methods of theoretical physics).

Method credit: the counting on a mark is adapted from P. Domínguez García de Viedma, doi:10.5281/zenodo.25481566.

Assurance: AI-assisted; written proof, no computer used in it; AI-assisted adversarial review; no human specialist. Not peer reviewed; not formally verified. Details: [ASSURANCE.md](ASSURANCE.md).

Version 0.1.1-candidate (corrects the search record of 0.1.0-candidate; theorems, proofs and programs unchanged), doi:[10.5281/zenodo.25757019](https://doi.org/10.5281/zenodo.25757019) (all versions: doi:[10.5281/zenodo.25744029](https://doi.org/10.5281/zenodo.25744029)); repository
https://github.com/ipitchford/random-network-unstable-rest-states; author: Anonymous (Evidence Press).

Start with [README.md](README.md), then [ASSURANCE.md](ASSURANCE.md) and [CLAIMS.json](CLAIMS.json).

## Where each step is

| Paper | Content |
|---|---|
| [Section 1](paper/sections/01-introduction.tex) | question, theorems, limits, credit, outline |
| [Section 2](paper/sections/02-tools.tex) | tools |
| [Section 3](paper/sections/03-rest-states.tex) | rest states |
| [Section 4](paper/sections/04-cycles.tex) | cycles: weights used at every step |
| [Section 5](paper/sections/05-thin.tex) | cycles: nearly dependent phases |
| [Section 6](paper/sections/06-types.tex) | cell types |
| [Section 7](paper/sections/07-remarks.tex) | attracting three-cycle; role of the hypotheses |
| [Section 8](paper/sections/08-illustration.tex) | numerical illustration, not part of the proof |

## Files

| File | Role |
|---|---|
| [`package/run.py`](package/run.py) | runs the two programs again and compares the results |
| [`package/README.md`](package/README.md) | files, columns and seeds of the illustration |
| [`paper/refs.bib`](paper/refs.bib) | bibliography |
| [`PROVENANCE.md`](PROVENANCE.md), [`RESEARCH_GATES.json`](RESEARCH_GATES.json) | provenance; comparison with earlier work |
| [`ENVIRONMENT.md`](ENVIRONMENT.md), [`REPLAY_RECEIPT.md`](REPLAY_RECEIPT.md) | environment and runs |
| [`LICENSE`](LICENSE), [`licences/FONTS.txt`](licences/FONTS.txt) | CC0-1.0 for everything; font licences |
| [`CITATION.cff`](CITATION.cff), [`.zenodo.json`](.zenodo.json) | citation and archive metadata |
| [`.github/workflows/verify.yml`](.github/workflows/verify.yml) | research CI on Linux |
| [`SHA256SUMS`](SHA256SUMS) | checksums |

## Run

`python3 -I -B package/run.py NEW_DIRECTORY` (NumPy, SciPy, SymPy) ends with `threecycle.txt agrees`. It repeats the illustration and checks no step of the proof.
