# A counterexample to the purity conjecture of Mao, Wang, Gu and Li for uniform certification

**Authors:** Haobo Ma, Wenlin Zhang

We refute Conjecture 2 of Mao, Wang, Gu and Li (arXiv:2508.09259v2, Supplementary Materials, p. 2, Two Conjectures) for finite-copy uniform certification at linked fidelity thresholds by constructing a six-qubit singlet and a rank-two state with identical laws in every common basis. Two bases determine the singlet among pure states. The rank-two state has fidelity 5132119/9546430. For each fixed rejection cutoff strictly between this value and one, appending zero qubits gives a test under purity with a constant copy bound for all sufficiently large registers.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25466902](https://doi.org/10.5281/zenodo.25466902)
- Concept DOI: [https://doi.org/10.5281/zenodo.25466901](https://doi.org/10.5281/zenodo.25466901)
- License: CC-BY-4.0
- Version: 1
- Mathesis record: [mao-wang-gu-li-2026-uniform-purity-certification](https://mathesis-omega-research.apps.chrono-ai.fun/papers/mao-wang-gu-li-2026-uniform-purity-certification?version=1)

## How to cite

Haobo Ma, Wenlin Zhang (2026). A counterexample to the purity conjecture of Mao, Wang, Gu and Li for uniform certification. Mathesis, version 1. https://doi.org/10.5281/zenodo.25466902

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/e2d3aa22294d05913c1b81e1f92b70a2fc277dbd/D5/S3/Quantum/Measurement/UniformCertification/Refutation.lean) | No public receipt |
| Proposition (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/e2d3aa22294d05913c1b81e1f92b70a2fc277dbd/D5/S3/Quantum/Measurement/UniformCertification/Refutation.lean) | No public receipt |
| Corollary (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/e2d3aa22294d05913c1b81e1f92b70a2fc277dbd/D5/S3/Quantum/Measurement/UniformCertification/Refutation.lean) | No public receipt |
| Corollary (s4) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/e2d3aa22294d05913c1b81e1f92b70a2fc277dbd/D5/S3/Quantum/Measurement/UniformCertification/Refutation.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
