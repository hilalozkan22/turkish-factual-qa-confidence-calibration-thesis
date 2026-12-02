# Data Dictionary

The dataset is distributed as UTF-8 JSON Lines with the original spreadsheet field names. Blank optional cells are represented as JSON `null`; binary flags are represented as numbers where recorded.

| Field | Description |
|---|---|
| `question_id` | Stable question identifier (e.g. `TRQA000001`) |
| `record_fingerprint` | Fingerprint stored by the dataset creation workflow |
| `question` | Turkish factual question |
| `reference_answer` | Verified reference answer |
| `accepted_aliases` | Alternative acceptable answers, stored in the original pipe-delimited representation |
| `answer_type` | One of nine answer-type categories |
| `category` | One of thirteen subject categories |
| `source_type` | Recorded question-origin metadata |
| `source_name` | Human-readable factual reference name |
| `source_reference` | Factual reference URL |
| `verification_status` | Verification status in the dataset workflow |
| `temporal_risk_flag` | Temporal-risk indicator (0/1) |
| `ambiguity_risk_flag` | Ambiguity-risk indicator (0/1) |
| `carried_forward_from` | Historical dataset lineage value |
| `factually_correct` | Factual-correctness validation flag (0/1) |
| `single_unambiguous_answer` | Single-answer validation flag (0/1) |
| `time_stable` | Time-stability validation flag (0/1) |
| `aliases_valid` | Accepted-alias validation flag (0/1) |
| `verification_source` | Recorded verification procedure |
| `validation_notes` | Validation notes, where present |
| `validation_decision` | Dataset acceptance decision |

`question_id` is the join key for the released split files in [`../data/splits/monitoring_v005/`](../data/splits/monitoring_v005/).
