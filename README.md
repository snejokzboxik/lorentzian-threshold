# Lorentzian threshold quantization

Private working repository for the English Journal of Physics A manuscript by Yaroslav Belov. The original 72-file V13.1 deposit is preserved on `main` at `a8c90e80881272e61ece7ee54818744b10ba7b31`. The revised text and its audit are on `manuscript/final-review`.

| Path | Contents |
| --- | --- |
| [Manuscript](manuscript/iopjournal-template.tex) | English article, original IOP class, BibTeX database and publication figures. The compiled article is [manuscript.pdf](manuscript/manuscript.pdf). |
| [Mathematical supplement](supplement/full_mathematical_proof.tex) | Detailed matching estimates, finite parts and near-critical proof, with a [compiled copy](supplement/full_mathematical_proof.pdf). |
| [Data](supplement/data/) | Original spectra, quadrature and convergence records. The V13.1 coefficient and latest residual CSVs supply the current tables. |
| [Code](supplement/code/) | Solvers, algebra checks, error propagation and plot generators. See the [reproducibility guide](supplement/reproducibility.md). |
| [Figure sources](supplement/figures/) | Editable numerical plots in SVG and their PDF counterparts. The potential is drawn by [PGFPlots](manuscript/figures/potential.tex) and the matching diagram by TikZ in the manuscript. |
| [Proof sources](supplement/proof_src/) and [reference](reference/) | Historical derivations, previous manuscript and bibliography. |
| [Review](review/FINAL_AUDIT.md) | Independent checks, corrections, numerical resolution and remaining questions. Earlier reviews are retained alongside it. |
| [Changelog](CHANGELOG.md) | Changes since the V13.1 import. |

## Building the documents

In `manuscript/`, run `latexmk -pdf iopjournal-template.tex` with pdfLaTeX and BibTeX. In `supplement/`, run `latexmk -pdf full_mathematical_proof.tex`. The supplement is a separate document. To package the article and mathematical supplement for Overleaf, run `python review/package_overleaf.py` from the repository root. The resulting `build/lorentzian-overleaf.zip` contains `main.tex` at its root, plus the independently compilable mathematical supplement in `supplement/`.

## Checking the calculations

Use a Python 3.12 virtual environment with the packages in `supplement/requirements.txt`. From the repository root run `python quick_check.py`. This checks the recurrence and matching algebra, evaluates the tail bound and recomputes residual diagnostics from existing roots in a temporary directory. To redraw the numerical figures in a separate directory run `python supplement/code/v13_plots.py --fig-dir build/plots`.

Inspect the changes with `git diff main...manuscript/final-review`. The input archive and revised branch can be compared without regenerating the spectrum.
