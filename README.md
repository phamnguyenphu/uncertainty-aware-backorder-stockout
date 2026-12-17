# Uncertainty-aware backorder and stockout risk prediction

Reproducibility package for a seven-question study of operational features, probability calibration, predictive uncertainty, review under input degradation, temporal and category transfer, explanation stability, and the simulated value of review. **RQ5 uses FreshRetail only.** The Backorder task is snapshot classification. The FreshRetail task evaluates next-day stockout events.

## Start here

1. Download `notebooks/shortage_risk.ipynb` and import it into a new Kaggle notebook.
2. Attach the original publisher files listed in [Data access](docs/data.md). Set the two directory paths in the first code cell if automatic discovery is ambiguous. With both inputs attached, the workflow can run with Internet disabled.
3. For an input check, set `MODE = "AUDIT"` and `DEVICE_PREFERENCE = "cpu"`, then run all cells. For a small pipeline check use `SMOKE`, or use `PILOT` for development-only diagnostics.
4. To reproduce the archived protocol, restore the FULL settings in [Reproduce the verified run](docs/reproduce.md) and run from a clean session. The final cell validates and archives the run.

## Files

| Path | Contents |
|---|---|
| `notebooks/shortage_risk.ipynb` | Standalone implementation for all seven RQs |
| `docs/data.md` | Publisher links, exact inputs, and scope |
| `docs/reproduce.md` | Run settings, environment and output layout |
| `evidence/` | 21 figures, seven original tables, four supporting tables, exhibit mapping, and run validation |
| `CITATION.cff` | Citation metadata for the review copy |
| `docs/release.md` | GitHub and Zenodo release steps |
| `tools/check_package.py` | Offline notebook and evidence validation |

Run `python tools/check_package.py` to validate the notebook structure, compile each code cell for syntax, and verify the evidence checksums. The GitHub workflow runs the same check. It requires no benchmark files or GPU.

The archived FULL run is a frozen-protocol re-evaluation of previously examined holdouts. It completed all 13 applicable dataset–RQ experiments. This package preserves its executable code and the complete figure and table set used for the journal submission. See [Evidence scope](evidence/README.md) and [Rights and access](RIGHTS.md).
