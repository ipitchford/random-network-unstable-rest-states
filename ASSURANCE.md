# Assurance

Status: unrefereed research candidate. AI-assisted. Written mathematical proof; no part of it uses a computer. Not peer reviewed. Not formally verified.

## What rests on what

| Step (paper location) | Kind of argument |
|---|---|
| Counting formula, bound on the marked determinant, regularised determinants (Section 2) | written proof from standard results on Gaussian matrices; method adapted from Domínguez García de Viedma, doi:10.5281/zenodo.25481566 |
| Rest states (Section 3; Theorem A) | written proof |
| Cycles with phases that are not nearly dependent (Section 4; Theorem B) | written proof |
| Nearly dependent phases (Section 5; Theorem B) | written proof; uses that the response is real analytic |
| Cell types, reducible patterns included (Section 6; Theorem C) | written proof by induction along the graph of types |
| The attracting cycle of period three (Proposition 7.1) | written proof; its numbers were also computed by `threecycle.py` |
| Section 8, its table, and the picture on the web page | ordinary floating-point computation; **illustration only, not part of any proof** |

No program checks the proof. The two programs cannot test a statement about all solutions of a random network. Two of the sixty conditioned samples, rest states at 80 and at 200 cells, were linearly stable for the flow (not for the map); the theorems concern large N and give no size from which they hold.

## Review record

The reviews were AI-assisted and adversarial. They are internal checks, not peer review. No human specialist has read the paper.

1. **Proof, before the paper was written.** One reviewer read the complete proof and found the three theorems correct. It asked for a restriction of one general lemma, for the order of the conditioning to be spelled out, and for a weaker statement about
   non-Gaussian weights, where an exponential rate had been claimed that does not hold. It also supplied the attracting cycle of period three.
2. **Short cycles, separately.** Another worker attempted the case of short cycles without seeing the proof. It proved period at most two and reduced longer periods to one named lemma. It then read the sections of the proof that establish
   what this lemma was needed for, for one cell type, and found no gap. It did not read the section on cell types.
3. **Paper.** A further reviewer, which had no part in the work, read the complete paper. It found no gap that needs a new estimate, and no counterexample, and recommended minor revision. The required changes were: in the section on cell types, an explicit mark for components at zero, the order of conditioning in the
   induction, and a maximum over parts of a cycle; a separate cutoff for the norm in two estimates; several shortcuts in the outline; the scope of the opening sentences; the description of one earlier result; and two printed numbers. All of them were made.
4. **Revised paper.** A second reader with no part in the work then checked the revised paper, in particular the rewritten Section 6 and every passage changed since the first report. The proofs held, but this reader advised against release until some changes of wording had been made. The author made them. These changes concern, among other things, the words "with high probability" in the title, the hypotheses named in the abstract, the description of one earlier result, and one count in Section 6 that had to be restricted to the solutions it is used for. The author compared the text with the previous version; no further reader has read these last changes. Version 0.1.1-candidate changes nothing in the mathematics and was not reviewed again.

## Prior art

Searches on 29 December 2026 covered arXiv listings, OpenAlex, DataCite, GitHub and the web. They found no earlier proof of Theorem A for this network, and no earlier statement of Theorem B, or of Theorem C for rest states other than zero.
The instability of the rest states had been concluded before by methods of theoretical physics, and Section 1.4 of the paper gives the credit. Limits: zbMATH and MathSciNet were not searched; most hits were judged by title or abstract; Sompolinsky, Crisanti and Sommers (1988)
was not read by the author, and a reviewer checked its model equation; other sources were read in the relevant parts, and their proofs were not checked. A search of limited scope is not proof of absence. `RESEARCH_GATES.json` lists the queries that bear on the claims, with date and service, and says how far the main sources were read. The search record of version 0.1.0-candidate was incorrect; `PROVENANCE.md` says how.

## Runs

See `REPLAY_RECEIPT.md`. The research CI checks the digests and repeats the illustration on Linux at every push.
