"""Build the manuscript import archive from its TeX inputs and vector figures."""
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

repo = Path(__file__).resolve().parents[1]
src = repo / "manuscript"
output = repo / "build" / "lorentzian-overleaf.zip"
output.parent.mkdir(exist_ok=True)
with ZipFile(output, "w", compression=ZIP_DEFLATED) as archive:
    archive.write(src / "iopjournal-template.tex", "main.tex")
    for name in ["iopjournal.cls", "bib-refs.bib", "figures/potential.tex",
                 *(f"figures/figure{i}.pdf" for i in range(2, 7))]:
        archive.write(src / name, name)
    archive.write(repo / "supplement/full_mathematical_proof.tex",
                  "supplement/full_mathematical_proof.tex")
print(output)

