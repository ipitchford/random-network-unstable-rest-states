# With high probability, every rest state and every short discrete-time cycle of a large random network above threshold is unstable

Release name: `random-network-unstable-rest-states` · version 0.1.0-candidate · author: Anonymous (Evidence Press) ·
doi:[10.5281/zenodo.25744030](https://doi.org/10.5281/zenodo.25744030) (all versions: doi:[10.5281/zenodo.25744029](https://doi.org/10.5281/zenodo.25744029)) · unrefereed: **not peer reviewed**.

Can a big, randomly wired network of cells ever come to rest, or fall into a short repeating rhythm? If the connections are strong enough, almost never. This paper proves it for the standard model with
independent centred Gaussian weights,

    x' = -x + J φ(x)   (continuous time)        x_{t+1} = J φ(x_t)   (discrete time),

where J is an N × N matrix with independent N(0, g²/N) entries and φ is an odd bounded sigmoid with slope one at zero, such as tanh.

## What this release proves

All statements are for large N, outside an event of probability at most e^(−cN), and for all solutions of one network at once.

- **Theorem A (rest states).** For g > 1 every rest state, zero included, is unstable in at least εN directions, and the starting points from which the continuous-time network comes to rest have volume zero.
- **Theorem B (short cycles in discrete time).** For a real analytic φ and every fixed K, the same is true of every cycle of period at most K of the discrete-time network.
- **Theorem C (cell types).** Both statements extend to finitely many types of cells when the spectral radius of the type-to-type variance matrix exceeds one. Types may be unconnected.

The proofs are written mathematics. **No part of them uses a computer.** The two programs in `package/` illustrate the statements at moderate N.

## What it does not claim

- Chaos, or a positive Lyapunov exponent.
- Anything about cycles whose length grows with N, or about periodic solutions of the continuous-time network.
- Anything about real brains, trained networks, or networks with input; convergence to rest below the threshold.
- That the instability of the rest states is a new prediction: Stubenrauch, Keup, Kurth, Helias and van Meegen (2025) and others had concluded it by methods of theoretical physics.
- Values of the constants c and ε, or a size N from which the statements hold.

The method of counting is adapted from Pablo Domínguez García de Viedma, *A phase transition for uninvadable equilibria in Gaussian Lotka–Volterra systems*, doi:[10.5281/zenodo.25481566](https://doi.org/10.5281/zenodo.25481566).
Section 1.4 of the paper says which ideas come from there and gives the full account of earlier work.

## Assurance

The work is AI-assisted: the proof, the paper and the programs were developed with AI systems. It was checked by AI-assisted adversarial review. No
human specialist has checked it. **Not peer reviewed; not formally verified.** Details: [ASSURANCE.md](ASSURANCE.md).

## Repeating the numerical illustration

With Python 3.11 or later:

```
python3 -m venv ../env
../env/bin/pip install numpy==2.4.6 scipy==1.17.1 sympy==1.14.0
../env/bin/python -I -B package/run.py ../network-run
```

This runs both programs in the new folder `../network-run`, takes less than a minute, compares the two tables and `threecycle.txt` with the recorded ones and must end with `threecycle.txt agrees` and exit status 0.
To check the files, run `shasum -a 256 -c SHA256SUMS` in the top folder.

## Contents

| Path | What it is |
|---|---|
| `paper/main.pdf` | The paper (38 pages) |
| `paper/main.tex`, `paper/macros.tex`, `paper/sections/`, `paper/refs.bib`, `paper/main.bbl` | LaTeX source and bibliography |
| `package/` | The two programs of the numerical illustration, their recorded output, and `run.py`, which runs them again and compares the results |
| `ASSURANCE.md` | What rests on what, the review record, and what is not checked |
| `CLAIMS.json` | The claims, their scope and what is not claimed, in machine-readable form |
| `PROVENANCE.md` | How the files were made, and the changes at publication |
| `RESEARCH_GATES.json` | Comparison with earlier work, sources read, and limitations (machine-readable) |
| `ENVIRONMENT.md`, `REPLAY_RECEIPT.md` | Environment, and runs before release |
| `AI_INDEX.md` | Guide for machine readers |
| `LICENSE`, `licences/FONTS.txt` | Licences |
| `CITATION.cff`, `.zenodo.json` | Citation and archive metadata |
| `.github/workflows/verify.yml` | Research CI: checksums and the numerical illustration on Linux |
| `SHA256SUMS`, `package/SHA256SUMS` | SHA-256 checksums of every other file; the list of the package |

## Licence

Everything here, the programs included, is dedicated to the public domain under CC0-1.0 (`LICENSE`). The fonts embedded in the PDF keep their own
licences (`licences/FONTS.txt`). Cited works keep their own rights.

## Citation

Anonymous (2026). *With high probability, every rest state and every short discrete-time cycle of a large random network above threshold is unstable.* Evidence Press, version 0.1.0-candidate (unrefereed). Zenodo. doi:[10.5281/zenodo.25744030](https://doi.org/10.5281/zenodo.25744030).
Repository: https://github.com/ipitchford/random-network-unstable-rest-states. Page: https://evidencepress.org/releases/random-network-unstable-rest-states/.
