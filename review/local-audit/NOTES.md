# Incoming audit, 2026-12-03

Both incoming ZIP files were opened. The clean Overleaf archive has the same 8 source/figure files byte for byte as the full archive's `manuscript/` subdirectory (excluding the PDF). Full archive: 57 entries, includes portable scripts, data, full proof, original PDFs and review reports. Imported source/proof/figures/data unchanged. This is a working repository rather than another purported final scientific revision.

## Confirmed locally
- `recurrence_degree4.py`: PASS, 15 monomials and conjugation.
- `degree4_matching_symbolic.py`: PASS, formal cancellation and substitution coefficient 2A^2.
- `v13_spectral_verify.py --mode audit-tail`: 16 rows regenerated in a disposable copy.
- `v13_diagnostics.py`: 126 raw records, 123 unique, 22 non-threshold, 101 threshold; 101 resolved for R0, Qp, Q0; 100 for T0. One T0 diagnostic remains unresolved at g=0.5, sigma=0, n=6 (5.705%).
- Wrapper `quick_check.py` repeated the four checks in a disposable directory and asserted counts. Logs saved here. Environment Python 3.13.5, SymPy 1.14.0, mpmath 1.3.0, matplotlib 3.10.8; colleague's original dependencies were Python 3.12.8, SymPy 1.13.1, mpmath 1.3.0, matplotlib 3.9.3. The invalid pip requirement `python==3.12.8` was removed; Python version remains documented.

## Concrete editorial/scientific checks to do
- `supplement/full_mathematical_proof.tex:539`: inconsistent equality for C_+. Correct first power to 2^{-is}: C_+ = Gamma(-is) 2^{-is}/2 = conjugate(C_-). The subsequent phase expression and main manuscript already use the negative exponent. Check every occurrence before recompilation.
- `manuscript/iopjournal-template.tex`: no potential profile figure; only matching schematic and numerical figures. Restore it from the old style reference (normalized dimensionless potential, dashed tail only away from origin).
- The abstract is long, with process/availability commentary. Shorten it and keep accurate distinctions between implicit and explicit phase terms. Keep proof-status uncertainties in internal notes and mathematically appropriate scope statements; no invented claim of first result.
- Proof and figures should receive independent reading, not only symbolic scripts. The reported uncertainty budget is not an interval-certified absolute eigenvalue error.
- Full-text comparison with Shahverdyan & Ishkhanyan (DOI 10.1080/10652469.2026.2750861) remains OPEN per colleague's report. No full text was retrieved in this turn.
- Old Overleaf reference source is not the final mathematical source. Do not change author list without author approval; colleague's contribution merits a separate authorship discussion.

No eigenvalues were recomputed in this turn; no full numerical campaign, publication, remote GitHub repository creation, or live Overleaf edit occurred.
