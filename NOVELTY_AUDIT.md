# Literature and novelty audit

## Evidence and limits

Bibliographic metadata for the six requested works was fetched from the Crossref works API and saved in `review/literature_metadata.json`. Full texts were consulted for the two Moritz papers, the leading Lorentzian phase paper and Lo. The across-scales paper was compared at abstract level. Full-text access to the Heun quantization paper remains unavailable. Earlier internal claims about absent coefficients are not sufficient to establish priority.

| Work | Verified scope and comparison |
| --- | --- |
| Moritz, Eltschka and Friedrich, PRA 63, 042102 | Section II gives geometric accumulation and the leading threshold prefactor for supercritical inverse-square tails. The shorter-range term can be repulsive, as is the u⁻⁴ correction of the Lorentzian tail. Their constants set the leading placement. This provides a direct conceptual antecedent. The revised article studies the energy-dependent departures for the full Lorentzian core. |
| Moritz, Eltschka and Friedrich, PRA 64, 022101 | The main regime is a weak inverse-square tail, −1/4<gamma<3/4 in their sign convention. Their potential contains +gamma/r², so the present supercritical case corresponds to gamma=−g<−1/4. The paper also discusses the strongly attractive and critical regimes. Its coefficient called B is part of a different quantization parametrization. Equality with the present B_sigma cannot be inferred from its name. |
| Ishkhanyan, DOI 10.1038/s41598-026-72109-6 | The zero-energy connection coefficients, geometric scale and absolute phase lift are inherited inputs. The present analysis adds the energy-dependent implicit coefficients and the sharper remainder. The complex connection amplitude in that paper is not the real spectral A(g). Its suggestion of a logarithmic correction does not itself specify the coefficient used here. |
| Ishkhanyan and Apkarian, DOI 10.1002/prop.70166 | The available abstract covers strong-coupling, intermediate WKB and leading threshold descriptions. This supports the across-scales context. Full-text absence limits any negative claim about its subleading formulas. |
| Shahverdyan and Ishkhanyan, DOI 10.1080/10652469.2026.2750861 | Title, authors, journal and page range are verified from Crossref. The supplied research reports describe a first finite-width correction to Jost solutions. Its exact equation-level relation to A, B_sigma, C and the phase remainder remains OPEN. A wave-function correction must be passed through a connection determinant to become a spectral coefficient. This distinction does not establish that the other paper omitted that passage. |
| Lo, DOI 10.1038/s41598-020-71637-z | The Lorentzian reduction is known. Its Eq. (23) gives the scaled eigenvalue −kappa⁴, so p=kappa² and the binding gap is linear in p. The manuscript derives the reduction directly to clarify units and parity. The application of the spectral corrections is the contribution under study. |

## Wording used in the manuscript

The manuscript states its analytical results and their assumptions without an absolute first-result claim. It treats A, B_sigma and C as one quantization result. C is determined algebraically by A once the cancellation and the implicit error bound have been established. The difficult additional step is therefore the exact-solution matching and cancellation, while B_sigma requires the global finite-part calculation. The results are not described as a complete fourth-order expansion.

## Primary sources

- [PRA 63 full text](https://epub.uni-regensburg.de/8971/1/PhysRevA.63.042102.pdf)
- [PRA 64 full text](https://epub.uni-regensburg.de/8972/1/PhysRevA.64.022101.pdf)
- [Leading Lorentzian phase paper](https://www.nature.com/articles/s41598-026-72109-6_reference.pdf)
- [Across-scales paper](https://doi.org/10.1002/prop.70166)
- [Heun quantization paper](https://doi.org/10.1080/10652469.2026.2750861)
- [Lo full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC7481210/)

The Heun full-text comparison is a submission-review blocker for any claim of priority relative to that work. The currently scoped wording can be evaluated without assuming its unseen equations.

The direct PDF endpoints for the Heun and across-scales articles returned HTTP 403 in this review. The attempts are recorded in review/fulltext_access_check.json. Their unexamined equations are not characterized as absent or present.
