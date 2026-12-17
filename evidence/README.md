# Verified FULL evidence

The journal manuscript uses seven figures and seven tables. Its supplement uses 14 figures and four tables. See [the exhibit index](exhibit_index.csv) for the original IDs, manuscript placement, and paths within the verified FULL run.

- `figures/main/` and `figures/supplementary/` contain all 21 unchanged PDFs from the final Overleaf project. These include the published probability scatter in supplementary Figure S2 (original Figure 1.3) and the published matched-case caption in supplementary Figure S12 (original Figure 6.3). The repository excludes standalone case-level prediction files.
- `tables/main/` contains the seven original, complete FULL CSVs. The four CSVs in `tables/supplementary/` retain each archived row and its stored precision. Where the source records are split by benchmark, their rows are concatenated with the dataset label intact. RQ5 uses FreshRetail only.
- `protocol.json`, `audit/execution_validation.csv`, and `audit/run_timing.csv` are intact run records. `manifest.json` contains file checksums and the executable notebook cell digest.

The original complete research archive remains separate. These repository presentations use the verified run artifacts and require no new fitting, scoring or experiments.
