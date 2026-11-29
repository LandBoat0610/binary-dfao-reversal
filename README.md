# A Graph-Coloring Proof of Davies' Conjecture on Binary DFAO Reversal

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24641237.svg)](https://doi.org/10.5281/zenodo.24641237)

**Xinyi Zhou**  
School of Intelligent Software and Engineering, Nanjing University

Research manuscript, 29 November 2026.

## Main result

For a binary-input deterministic finite automaton with output (DFAO), with n states and k output labels, where n >= k >= 3, the manuscript proves the upper bound

$$\mathrm{sc}(f^R)\le k^n-k!+g(k)<k^n,$$

where $g(k)$ is Landau's function (the maximum order of a permutation on k elements). The argument uses graph coloring and cyclic permutation orbits. It addresses the nonattainability conjecture in Sylvie Davies' [State Complexity of Reversals of Deterministic Finite Automata with Output](https://arxiv.org/abs/1705.07150).

## Files

- [dfao_reversal.pdf](dfao_reversal.pdf): English research manuscript.
- [dfao_reversal.tex](dfao_reversal.tex): LaTeX source.
- [verify_dfao.py](verify_dfao.py): exhaustive verification for three small parameter pairs.
- [dfao_verification.txt](dfao_verification.txt): recorded verification output.

## Reproduction

The mathematical proof does not depend on computation. The optional small-instance experiment requires Python 3.9 or later and no third-party Python packages:

```bash
python3 verify_dfao.py
```

To compile the manuscript with a LaTeX distribution containing the packages used in the source:

```bash
pdflatex dfao_reversal.tex
pdflatex dfao_reversal.tex
```

## Research status

This is a research manuscript for independent mathematical review, not a peer-reviewed publication. The computational experiment is a cross-check, not a proof for unbounded parameters. Historical priority has not been conclusively established. This manuscript was developed with AI assistance. Corrections and independent checks are welcome.

## Citation

If you use or reference this work, please cite:

Zhou, Xinyi. (2026). *A Graph-Coloring Proof of Davies' Conjecture on Binary DFAO Reversal* (Version v1.0.0). Zenodo. https://doi.org/10.5281/zenodo.24641237
