# Agent instructions — final scientific manuscript

## Scope
Prepare the English IOP Journal of Physics A author manuscript based on V13.1. Work on `manuscript/final-review` (or an equivalent local branch). The user wants to finish the article, not start another research campaign. Prefer small inspectable commits. Keep source data and original scientific reports unchanged. Never publish or make a private repository public, push without the user's approval, or change authorship without confirmation.

## Authoritative inputs
- `manuscript/iopjournal-template.tex`: V13.1 manuscript; `supplement/full_mathematical_proof.tex`: proof to audit, not an oracle.
- `supplement/data/v13_1_coefficients.csv` and `v13_1_residuals_latest.csv`: final numerical tables; all raw CSVs are evidence. Read decimal strings with mpmath, not float64 for cancellation-sensitive arithmetic.
- `review/PROOF_STATUS.md`, `review/FINAL_CORRECTIONS_REPORT.md`, `review/LITERATURE_COMPARISON.md`: colleague's claims and open items, not independent proof certification.
- `reference/previous_iop_manuscript.tex`: earlier exposition only; do not restore obsolete theorem or old numerical results.

## Mathematical acceptance gates
For fixed g>1/4 and parity, audit the candidate T2 implicit phase bound O(p^4(1+|log p|)) and T3 explicit expansion with C=2A^2, remainder O(p0^4(1+|log p0|)). Preserve B as an analytical integral representation evaluated by quadrature. Derive the p -> p0 step and Rabi 5A^2/2 and Lorentzian energy 6A^2 independently; verify the phase lift and node indexing against the cited leading result. Check fourth-order common matrix, homogeneous constants, C^1 estimates, finite part and near-critical dominated convergence. Distinguish cancellation of log-squared from uncomputed linear log terms. Do not equate independently normalized solutions; determinant zero is the eigenvalue condition. Correct any real gaps or downgrade the theorem if required; report exact location and reason. Verify C_+ sign typo noted in audit. Do not claim new proofs solely on formal recurrences. Do not prove full fourth-order constants or uniform critical limit unless requested. No Lean claims.

## Writing and figures
English, natural scientific prose, one paragraph per source line, all new notation defined at first appearance. Introduction: real problem, Rabi exact mapping as motivation, moderate optical-trap example with stated limits, prior work and precise research question. Avoid repetitive roadmaps, self-advertisement, technology logs and unnecessary defensive text. No unsupported novelty/priority claims. Keep open question about the closed Heun paper in internal audit; in manuscript cite it and delimit the comparison without inventing results. Abstract concise: result, method, numerical verification, scope. Problem setting, theorem, proof, numerics, discussion, conclusion. Keep full proof in supplement, concise but sufficient main-text proof. Restore an informative vector plot of the normalized Lorentzian well and inverse-square tail only away from zero (old reference plot is a starting point), with one caption and proper cross-references. Check existing plots for empty panels, internal captions, illegible text, duplicated labels, and uncertainty. Numerical claims limited to actual observed and resolved quantities, not certified global errors. Keep the 5.7% unresolved diagnostic explicitly marked. No unsupported full recomputation claim.

## Resource constraints
Do not run v10_run.py without an explicit request; do not run `--mode full`, bulk spectral sweeps or Lean. Use `python quick_check.py` (temporary copy); plot regeneration from existing data is lightweight. If needed, use narrowly scoped checks only. Keep computations deterministic and report runtimes only from observed runs. No background promises. Prefer existing PDF/CSV over expensive regeneration. If TeX unavailable locally, prepare Overleaf ZIP and report no local compile.

## Deliverables
- Updated `manuscript/` and `supplement/`, consistent references and proof statements.
- `review/FINAL_AUDIT.md` with PASS/PARTIAL/OPEN for each mathematical and numerical gate, actual commands/results, diff summary, and source URLs for literature verification.
- Compiled manuscript/proof PDFs if TeX is available; clean Overleaf ZIP in ignored `build/`.
- No fabricated bibliographic details, no invented precision, no public release. Preserve main branch baseline and don't silently overwrite live Overleaf.
