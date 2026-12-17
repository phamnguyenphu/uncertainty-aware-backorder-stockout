# Reproduce the verified FULL run

Kaggle is the reference environment. The notebook prioritises the explicitly configured input directories and otherwise searches the mounted Kaggle inputs. Verify dataset access before starting a GPU session.

| Setting | Archived value |
|---|---|
| `MODE` | `"FULL"` |
| `DEVICE_PREFERENCE` | `"cuda"` on one Tesla T4 |
| `SUPPLEMENTARY` | `False` |
| `FULL_BOOTSTRAPS` | 2,000 |
| `FULL_SIMULATION_DRAWS` | 50 |
| `CHECKPOINT_INPUT` and `RESUME_CHECKPOINTS` | Empty path and `False` |
| Training epochs | 12 |
| Alert and review budgets | 5% each, with per-batch rounding in the protocol |

The recorded wall interval before final packaging was 3,801.6 seconds (about 63 minutes). Hardware and runtime versions affect timing. The archive records Python 3.13.16, PyTorch 2.11.0+cu130, NumPy 2.1.3, pandas 2.3.3, PyArrow 23.0.1, scikit-learn 1.6.1 and Matplotlib 3.10.0. The dependency list is a setup aid for a compatible Linux or Kaggle environment. The exact CUDA build must match the runtime if replicating the recorded environment. The original run did not record versions for every dependency.

The notebook writes a timestamped output directory and ZIP. Within the generated archive, `main/RQ*/` contains 21 thesis figures and seven summary tables. `supplementary/` contains additional estimates and diagnostics. `audit/` contains the execution status, timing, input checks, split support, and manifests. `protocol.json` records settings and software versions. The seven-figure journal layout is a selection of the thesis displays.

`evidence/audit/execution_validation.csv` records validation of the 13 applicable dataset–RQ experiments. RQ5 is the single FreshRetail-only question. Audit logs and the shipped results describe the archived run. The repository validation command checks packaging and syntax without executing the experiment.
