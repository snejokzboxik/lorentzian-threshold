# Changelog

## Unified scientific revision — 3 December 2026

- Preserved the preceding state with tag final-review-round2-start and imported the newly supplied earlier manuscript, original scripts and numerical records in a separate commit.
- Adopted the higher-order title and reorganized the article around A(g), B_sigma(g) and C(g) as a single quantization result.
- Split the implicit main theorem from the explicit corollary and moved critical coefficient limits and the Rabi application to dedicated sections.
- Expanded the parity-coefficient derivation with both Wronskian constants, an explicit Mellin derivation, subtraction continuation and parity difference.
- Added a differentiated residual-source lemma and finite-source induction to justify the formal coefficients in exact solutions.
- Corrected two explanatory identities in the supplement and clarified homogeneous propagation between inhomogeneous orders.
- Derived the Rabi spinor reduction, units, parity correspondence and the two energy-ratio coefficients.
- Corrected the description of solver boundaries from the implementation. Added a stored-root comparison of Bessel and full-potential WKB derivatives, without root searches.
- Reworked the error-progression plot to display all four momentum approximants for both parities and removed obsolete theorem labels from numerical plots. Enlarged figure typography.
- Added MATHEMATICAL_AUDIT.md, NOVELTY_AUDIT.md, NUMERICAL_VALIDATION.md, NOTATION.md and REMAINING_ISSUES.md, with saved-data validation code and metadata evidence.

## Final review — 3 December 2026

- Preserved all 72 original file contents in a baseline commit on main. Created the private GitHub repository and the manuscript/final-review branch.
- Corrected the general Bessel connection coefficient to Gamma(-q) 2^(-q)/2 and the sign of the inner homogeneous Wronskian term. Reconciled the finite-part derivation with the existing B_sigma formula.
- Checked the resonant coefficient c_tau^2/2, determinant phase transfer, weighted Cauchy-data bounds, explicit coefficient 2A^2, energy coefficients 5A^2/2 and 6A^2, and dominated-convergence argument. Added the explicit uniform first-iterate error estimate near criticality.
- Revised the abstract, Rabi motivation, literature comparison, discussion and conclusion. Retained the detailed mathematical supplement and historical proof sources.
- Restored the potential profile as editable PGFPlots source in the IOP document and moved the matching schematic to the proof section.
- Recomputed the displayed coefficient and momentum-error tables from saved decimal strings. Redrew the convergence figure to include eight previously clipped threshold points. Sampled the reference remainder curve across its range.
- Recorded the unresolved 5.7% diagnostic and the open fourth-order single logarithm, spectral uniformity and Heun full-text comparison in review/FINAL_AUDIT.md.
- Added clean Overleaf packaging, project structure and build instructions. Extended ignore patterns for temporary LaTeX and Python artifacts.
- Built and inspected the article and mathematical supplement PDFs. Compiled the article from an extracted import archive. Original numerical CSVs, historical manuscripts and proof sources retain their baseline contents.
