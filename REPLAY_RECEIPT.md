# Replay receipt

All runs were made by the producer. They concern the numerical illustration only and are not an independent reproduction.

| Run | System | Result |
|---|---|---|
| The run whose output is stored in `package/` | Python 3.11.14, NumPy 2.4.6, SciPy 1.17.1 | stored output |
| Both programs, before publication | macOS, arm64, CPython 3.14.7, NumPy 2.4.6, SciPy 1.17.1, SymPy 1.14.0 | the same numbers in every digit |
| `package/run.py` on the files unpacked from the ZIP of version 0.1.0-candidate | macOS, arm64, CPython 3.14.7 | the recorded results agreed |
| Digests and `package/run.py` by the research CI | Linux, x86-64, CPython 3.14 | on every push |

For version 0.1.1-candidate no run was repeated on macOS. Every file in `package/` is identical to version 0.1.0-candidate, as a comparison of the SHA-256 digests shows. The research CI repeats its run on the files of the new version.
