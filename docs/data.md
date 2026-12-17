# Data access and scope

Obtain the original inputs from the two publishers and check the terms applicable to your use. Put each benchmark's files in its own directory. The configuration cell lists the expected SHA-256 digests and row counts. `evidence/protocol.json` records the same values from the verified run.

| Benchmark | Publisher | Expected files |
|---|---|---|
| Predict Product Backorders (CLU) | [Kaggle data](https://www.kaggle.com/competitions/clu/data) and [competition rules](https://www.kaggle.com/competitions/clu/rules) | `train.csv` (15,243 rows). Optional unlabelled `test.csv` (3,810 rows). |
| FreshRetailNet-50K v1.0 | [Dingdong-Inc dataset](https://huggingface.co/datasets/Dingdong-Inc/FreshRetailNet-50K/tree/08c1fab7f9257bc73679d415d65d644165d351d4) | `train.parquet` (4,500,000 rows) and `eval.parquet` (350,000 rows). |

Set `BACKORDER_DIR` and `FRESHRETAIL_DIR` to the mounted directories containing the files. A matching filename alone is insufficient. If an input fails the release audit, check that it is the publisher's matching release and use the checksum to resolve ambiguities. The optional FreshRetail download uses the pinned revision and is off in the archived configuration.

The CLU release contains SKU snapshots with an undocumented prospective horizon. FreshRetail evaluation uses the registered chronological split and a separate two-category transfer track for RQ5. The benchmark data are obtained under their source terms and stay outside this repository. For the distinction between derived research outputs and competition files, see [Rights and access](../RIGHTS.md).

## FreshRetail attribution

FreshRetailNet-50K v1.0 by Dingdong-Inc, [dataset and attribution](https://huggingface.co/datasets/Dingdong-Inc/FreshRetailNet-50K), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The evidence files report analyses of both benchmarks. RQ5 applies only to FreshRetail. Numeric table values are retained from the verified FULL outputs.
