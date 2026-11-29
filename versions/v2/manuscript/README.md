# The (8,4) case of Hägele’s refined BMV lower bound

Haobo Ma and Wenlin Zhang. CC BY 4.0.

## Build and check

- Build the note with `tectonic note.tex` (Tectonic 0.17.0), or with `pdflatex note.tex` twice. The bibliography is included in the LaTeX source.
- Check the finite certificate with `python3 verify.py`. It uses the Python standard library and the three integer matrices in `certificate.json`.

## Mathematical coverage

The finite check compares coefficients in 29 dihedral word classes, starting from 495 ordered words and 16 terms of the Hermitian fourth moment. It also checks the three Gram matrices for positive semidefiniteness over the rationals. The written proofs give the reduction to the trace bounds, a quantitative commutator estimate, the exact equality cases including singular inputs, and the swapped product bound.

In [the pinned Lean file](https://github.com/the-omega-institute/trureturing/blob/fb75ec50adffce826b96a30df612914c1fccb369/D5/S3/Quantum/Analysis/RefinedBMV84.lean), `RefinedBMV.product_bound84` proves the product bound and `RefinedBMV.exponential_bound84` proves the exponential bound for finite complex matrices under their respective positive-semidefinite and Hermitian hypotheses. The question is stated in [Hägele, §1, p. 2, arXiv:2611.00129v1](https://arxiv.org/abs/2611.00129v1).
