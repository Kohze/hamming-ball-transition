# The Hamming ball transition for products of symmetric sets

**Robin Gounder** (Vaionex Corporation) and **Samuel Schmidt** (Vaionex Corporation and Cornell University)  
Research preprint · 30 December 2026 · [v1.0.0](https://github.com/Kohze/hamming-ball-transition/releases/tag/v1.0.0) · [Correspondence](mailto:robin@vaionex.com)

[Read the PDF](https://github.com/Kohze/hamming-ball-transition/releases/download/v1.0.0/The-Hamming-Ball-Transition-for-Products-of-Symmetric-Sets.pdf) · [LaTeX](https://github.com/Kohze/hamming-ball-transition/blob/v1.0.0/The-Hamming-Ball-Transition-for-Products-of-Symmetric-Sets.tex) · [BibTeX](https://github.com/Kohze/hamming-ball-transition/blob/v1.0.0/The-Hamming-Ball-Transition-for-Products-of-Symmetric-Sets.bib) · [Download all files](https://github.com/Kohze/hamming-ball-transition/releases/download/v1.0.0/The-Hamming-Ball-Transition-for-Products-of-Symmetric-Sets-source.zip)

For Cartesian products of symmetric sets, we determine the asymptotic threshold at which a Hamming ball loses spectral optimality. The distance from the middle layer has order n to the power 2/3. We also compute the Airy correction to the dividing radius.

The competitors include arbitrary unions of layers in each block. The counterexamples on the central side apply without the product restriction. The optimality assertion on the outer side uses the specified class of competitors.

## Formal checks

The modules check a finite path identity, algebraic estimates and exact binomial and minor comparisons in a finite example. Interpolation, the limit arguments and the full comparison remain written proofs.

[Finite.lean](https://github.com/Kohze/hamming-ball-transition/blob/v1.0.0/lean/Finite.lean) (3) · [Virial.lean](https://github.com/Kohze/hamming-ball-transition/blob/v1.0.0/lean/Virial.lean) (7)

The 10 [axiom reports](https://github.com/Kohze/hamming-ball-transition/blob/v1.0.0/evidence/lean.txt) concern selected declarations. The [kernel log](https://github.com/Kohze/hamming-ball-transition/blob/v1.0.0/evidence/kernel.txt) records the replay of all 2 modules by Lean with Mathlib as an imported dependency. The principal theorems rely on the written proofs.

## Reproduce the checks

Extract the [source archive](https://github.com/Kohze/hamming-ball-transition/releases/download/v1.0.0/The-Hamming-Ball-Transition-for-Products-of-Symmetric-Sets-source.zip) and run the [manifest check](https://github.com/Kohze/hamming-ball-transition/blob/v1.0.0/verify.py) in its top-level directory before rebuilding. This checks the distributed bytes and recorded reports.

```sh
python -B verify.py
```

Use a working copy for the remaining commands. They regenerate [evidence files](https://github.com/Kohze/hamming-ball-transition/tree/v1.0.0/evidence) or the PDF. Timestamps, line endings and floating-point results may vary. Use Python 3.11 with assertions enabled and the versions listed in [requirements.txt](https://github.com/Kohze/hamming-ball-transition/blob/v1.0.0/requirements.txt).

```sh
python -m pip install -r requirements.txt
python -B checks/interpolation.py
python -B checks/fine.py
python -B checks/blocks.py
python -B checks/stress.py
```

For the [Lean replay](https://github.com/Kohze/hamming-ball-transition/blob/v1.0.0/checks/lean.py) use Git, Lean 4.34.1 through elan and a built [Mathlib checkout](https://github.com/leanprover-community/mathlib4/tree/d13f23b723b8a846827a245b89c10fc7d3f11612) with dependencies under `.lake/packages`. Replace the last argument below with the checkout directory. The script checks the revision, treats warnings as errors, checks the axiom lists and runs leanchecker.

```sh
python -B checks/lean.py --mathlib PATH_TO_BUILT_MATHLIB
```

## Build the paper

Use pdfLaTeX with the packages listed in the [preamble](https://github.com/Kohze/hamming-ball-transition/blob/v1.0.0/The-Hamming-Ball-Transition-for-Products-of-Symmetric-Sets.tex). Keep the evidence directory alongside the source and run the command three times for cross-references.

```sh
pdflatex -interaction=nonstopmode -halt-on-error The-Hamming-Ball-Transition-for-Products-of-Symmetric-Sets.tex
```

## Generative AI disclosure

OpenAI Codex contributed substantially to the mathematical development, proof checking, literature search, exposition, Lean files and numerical tests. This preprint awaits independent mathematical and author review.
