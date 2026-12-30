# Random-Order Unit Interval Selection on Path Powers: The Power and Limits of Revocation

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25807421.svg)](https://doi.org/10.5281/zenodo.25807421)

## Authors

- Arash Ahadi (Corresponding author)
- Sharareh Alipour

Tehran Institute for Advanced Studies (TeIAS), Khatam University, Tehran, Iran.

## Abstract

We study online selection of a maximum-cardinality set of pairwise nonintersecting unit intervals whose overlap graph is the kth power of a path. The intervals arrive in a uniformly random order. Earlier acceptances may be revoked, but rejected or revoked intervals cannot be reinstated.

## Main Results

- A deterministic algorithm with an analytic guarantee greater than 0.9206 for simple chains.
- A strict separation between online selection with and without revocation.
- An upper bound of approximately 0.9848 for randomized algorithms with unlimited revocations on simple chains.
- An asymptotic impossibility bound of order 1/k^3 for general path powers.
- A deterministic irrevocable algorithm strictly improving upon classical Greedy.
- Prefix domination over Greedy through safe swaps on claw-free graphs.
- An improved advice complexity lower bound of 0.2878n - O(log n).

## Research Paper and Supplementary Materials

- [Full paper (PDF)](Online_Unit_Interval_Selection.pdf)
- [LaTeX source](Online_Unit_Interval_Selection.tex)
- [Exact rational verification code](Parity_Swap_v13_Certificate.py)

## Reproducibility

The accompanying Python certificate verifies the numerical bound used in the Parity-Swap analysis through exact rational arithmetic.

Run:

```bash
python Parity_Swap_v13_Certificate.py
```

No external Python libraries are required.

## Keywords

Online algorithms, random-order algorithms, unit interval scheduling, online independent set, path powers, revocation, cancellation, competitive analysis, randomized algorithms, advice complexity, claw-free graphs, random sequential adsorption.

## Publication Status

Research preprint, December 2026.

## Contact

aarash.ahadi.academic@gmail.com
