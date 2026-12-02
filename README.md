# Turkish Factual QA Confidence Calibration — Thesis Research Materials

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24761756.svg)](https://doi.org/10.5281/zenodo.24761756)

Research materials for post-hoc confidence calibration in Turkish factual question answering (QA), including a **7,584-question source-verified Turkish QA dataset**, evaluation splits, and Jupyter notebooks.

**Author:** Hilal Özkan  
**Version:** 1.0.0

## Repository contents

| Location | Contents |
|---|---|
| [`data/validated_dataset_v046.jsonl`](data/validated_dataset_v046.jsonl) | Turkish questions, reference answers, accepted aliases, categories, answer types, source citations, and validation metadata |
| [`data/splits/monitoring_v005/`](data/splits/monitoring_v005/) | Question-level split identifiers, assignments, and the original split manifest |
| [`notebooks/`](notebooks/) | 20 research notebooks with saved execution outputs removed |
| [`docs/dataset_card.md`](docs/dataset_card.md) | Dataset construction, composition, intended use, and limitations |
| [`docs/data_dictionary.md`](docs/data_dictionary.md) | Data schema and field representations |
| [`docs/split_protocol.md`](docs/split_protocol.md) | Split selection and membership details |
| [`scripts/`](scripts/) | Data-integrity verification and checksum utilities |

## Dataset

The 7,584 factual questions were originally generated with AI assistance and then checked against external factual references. Each released record includes its source name and URL, alongside verification metadata.

| Property | Value |
|---|---:|
| Questions | 7,584 |
| Subject categories | 13 |
| Answer types | 9 |
| Records marked `verified` | 7,584 |
| Records marked `ACCEPT` | 7,584 |
| Records with HTTP(S) source links | 7,584 |

## Evaluation splits

| Split | Questions |
|---|---:|
| Clean development | 5,869 |
| Development-monitoring test | 1,685 |
| Excluded model-selection questions | 30 |
| **Total** | **7,584** |

`monitoring_v005` is defined in the source manifest as a **development-monitoring split** (`development_monitoring_not_final_holdout`). It contains 1,119 test questions retained from the previous split and 566 additional test questions chosen using joint category/answer-type balancing. The same question-level split applies to all three evaluated models. See the [split protocol](docs/split_protocol.md).

## Loading the dataset

```python
import json
from pathlib import Path

path = Path("data/validated_dataset_v046.jsonl")
with path.open(encoding="utf-8") as f:
    records = [json.loads(line) for line in f if line.strip()]

print(len(records))  # 7584
```

Split CSVs contain `question_id` values that can be joined with the dataset on the same field.

## Data integrity

```bash
python scripts/verify_release.py
```

The script checks file checksums, record counts, question-ID coverage, split membership, and required fields. External webpages are not fetched by this script.

## Research notebooks

The [notebooks directory](notebooks/) contains code for dataset preparation, model generation, confidence features, calibration, monitoring evaluation, and analyses. Saved execution outputs and execution counts have been removed. Some notebooks use Google Colab and intermediate experiment artifacts not bundled with this repository. See [`notebooks/README.md`](notebooks/README.md).

## Citation

The sole author of the original dataset and research code is **Hilal Özkan**. Use the repository's [`CITATION.cff`](CITATION.cff) for scholarly attribution, citing the specific version used.

## License

- **Original data and documentation:** [CC BY 4.0](DATA_LICENSE.md)
- **Original Python and notebook code:** [MIT License](LICENSE)

The [license scope](LICENSE_SCOPE.md) describes coverage. Linked third-party sources and external software retain their respective rights and licenses.
