# The (8,4) case of Hägele’s refined BMV lower bound

**Authors:** Haobo Ma, Wenlin Zhang

We prove Hägele’s comparisons (E₈,₄) and (L₈,₄) (arXiv:2611.00129v1, Section 1, p. 2) in every finite dimension by bounding the word mean below by a Hermitian fourth moment using three rational Gram matrices. For positive semidefinite A and B, the mean trace of the 495 words with eight A’s and four B’s is at least the trace of (A²B)⁴, with equality exactly when A and B commute. The same argument gives a quantitative gap; a trace comparison gives the swapped bounds (E₄,₈) and (L₄,₈).

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.24657210](https://doi.org/10.5281/zenodo.24657210)
- Concept DOI: [https://doi.org/10.5281/zenodo.24657209](https://doi.org/10.5281/zenodo.24657209)
- License: CC-BY-4.0
- Version: 2
- Mathesis record: [hagele-2026-refined-bmv-84-all-dimensions](https://mathesis-omega-research.apps.chrono-ai.fun/papers/hagele-2026-refined-bmv-84-all-dimensions?version=2)

## How to cite

Haobo Ma, Wenlin Zhang (2026). The (8,4) case of Hägele’s refined BMV lower bound. Mathesis, version 2. https://doi.org/10.5281/zenodo.24657210

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/fb75ec50adffce826b96a30df612914c1fccb369/D5/S3/Quantum/Analysis/RefinedBMV84.lean) | No public receipt |
| Corollary (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/fb75ec50adffce826b96a30df612914c1fccb369/D5/S3/Quantum/Analysis/RefinedBMV84.lean) | No public receipt |
| Corollary (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/fb75ec50adffce826b96a30df612914c1fccb369/D5/S3/Quantum/Analysis/RefinedBMV84.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
