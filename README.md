# Between consecutive full stars in the Kleitman-West problem

**Robin Gounder** (Vaionex Corporation) and **Samuel Schmidt** (Vaionex Corporation and Cornell University)  
Research preprint · 30 December 2026 · [v1.1.0](https://github.com/Kohze/kleitman-west-between-stars/releases/tag/v1.1.0) · [Correspondence](mailto:robin@vaionex.com)

[PDF](https://github.com/Kohze/kleitman-west-between-stars/releases/download/v1.1.0/Between-Consecutive-Full-Stars.pdf) · [LaTeX](https://github.com/Kohze/kleitman-west-between-stars/blob/v1.1.0/Between-Consecutive-Full-Stars.tex) · [BibTeX](https://github.com/Kohze/kleitman-west-between-stars/blob/v1.1.0/Between-Consecutive-Full-Stars.bib) · [Download all files](https://github.com/Kohze/kleitman-west-between-stars/releases/download/v1.1.0/Between-Consecutive-Full-Stars-source.zip)

We derive the limiting deficit in induced average degree at exponential sizes on the Johnson graph. Near the middle the answer involves a minimum of the Takagi profile over mixed faces. We give an asymptotic threshold for face optimality, describe both limiting forms at the threshold and distinguish the containment guarantees for additions and deletions.

The main results use the earlier binomial-bound, boundary and stability preprints. General bias retains a product-space optimization. The finite winner in the critical window remains open.

## Changes in v1.1.0

Gives both disjoint-face constructions at the first use of the small-edit argument, including faces with only zeros prescribed. [Previous edition](https://github.com/Kohze/kleitman-west-between-stars/releases/tag/v1.0.0).

## Formal checks

The checks cover the discrete tent function, numerical sign comparisons, finite selection and identities used for containment. The limiting arguments and the full combinatorial theorems are written proofs.

[BetweenStars.lean](https://github.com/Kohze/kleitman-west-between-stars/blob/v1.1.0/lean/BetweenStars.lean) (11) · [FaceSelection.lean](https://github.com/Kohze/kleitman-west-between-stars/blob/v1.1.0/lean/FaceSelection.lean) (9)

The [Lean log](https://github.com/Kohze/kleitman-west-between-stars/blob/v1.1.0/evidence/lean.txt) records 20 axiom reports, module source hashes and the kernel replay. The formalized declarations cover selected steps.

## Reproduce the checks

First check the unmodified source archive from its top-level directory with `python -B verify.py`. This verifies the manifest and the recorded reports. Use a fresh copy for the remaining commands because some regenerate files. Use Python 3.11 with assertions enabled and the versions in [requirements.txt](https://github.com/Kohze/kleitman-west-between-stars/blob/v1.1.0/requirements.txt).

```text
python -B checks/between_stars.py
python -B checks/between_audit.py
python -B checks/deletion_window.py
python -B checks/changeover.py
```

The dyadic and integer comparisons reproduce the rational threshold enclosure. The entropy experiments use floating point. The direct recursion compares all 1,213 smaller-rank entries through dimension ten. The deletion tests concern arithmetic and give no finite cutoff for the asymptotic results.

To repeat the kernel replay, use Lean 4.34.1 with a [built Mathlib checkout](https://github.com/leanprover-community/mathlib4/tree/d13f23b723b8a846827a245b89c10fc7d3f11612) including dependencies in .lake/packages. The optional argument `--prefix` accepts the Lean installation directory containing bin.

```text
python -B checks/replay.py --mathlib PATH_TO_BUILT_MATHLIB
```

## Additional checks in v1.1.0

Run from the [audit directory](https://github.com/Kohze/kleitman-west-between-stars/tree/v1.1.0/audit) of a fresh source copy using Python 3.11 with assertions enabled. The output files are supplied. Some commands regenerate them.

```text
python -B face_test.py
```

## Build the paper

The figure PDF is supplied in evidence. To regenerate it use `python -B checks/middle_profile.py`. Run the following command three times with a TeX installation including newtx and microtype.

```text
pdflatex -interaction=nonstopmode -halt-on-error Between-Consecutive-Full-Stars.tex
```

## Generative AI disclosure

OpenAI Codex contributed substantially to the mathematical development, checking, literature search, writing, formalization and numerical tests. This preprint awaits independent mathematical and author review.
