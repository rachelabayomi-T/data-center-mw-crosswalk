# Counting Data Center Capacity — revised preprint and replication companion

Rachael Abayomi • December 30, 2026 • Revision 0.2.1 (preprint, not peer reviewed)

This package supports the revised preprint, *Counting Data Center Capacity: IT Design, Interconnection, Contracted and Metered Megawatts in U.S. Public Statistics*.

- `preprint/main.tex` and `preprint/figures/`: authoritative manuscript source and ten vector figures.
- `preprint/main.pdf`: compiled manuscript.
- `data/processed/`: 23-row source crosswalk, completeness coding, extracted ERCOT and PJM values, threshold illustrations and worked example.
- `data/raw/PROVENANCE.txt`: source URLs, collection dates and fingerprints recorded in the initial package. The source documents themselves are not redistributed.
- `report/`: JSON numerical inputs from the initial package and recalculated preprint statistics.
- `code/`: analysis and figure scripts, source inventory and crosswalk row definitions.
- `docs/REVIEW_NOTES.md`: editorial and methodological changes, scope of validation and author checks before deposit.
- `data/processed/qa_report.txt`: marker-phrase and number checks, rerun on the revised data. `docs/initial-source-qa-log.txt` is the earlier log.

## Reproduce figures and manuscript

From the package root, using Python 3.10+ and a standard TeX Live installation:

```sh
python -m pip install -r requirements.txt
python code/07_preprint_analysis.py
python code/08_preprint_figures.py preprint/figures
cd preprint
pdflatex -interaction=nonstopmode -halt-on-error main.tex
pdflatex -interaction=nonstopmode -halt-on-error main.tex
```

To repeat the source checks, first run `python code/01_fetch.py` (it names two EIA files to save by hand), then `python code/02_build.py` and `python code/03_qa.py`.

The calculation script works from the extracted inputs; it does not automatically refetch or re-verify original documents. The figure script uses the updated stats JSON and selected transcribed PJM time series stored in its source. The manuscript source, not the older technical-note generator, is authoritative. The package omits the superseded technical note; this version is archived on Zenodo.

The source set is dated and purposive. Read the limitations in the preprint and review notes. Retain the original source snapshots if publishing or extending the dataset. Licenses: CC BY 4.0 for text and data; MIT for code. DOI: https://doi.org/10.5281/zenodo.25802513
