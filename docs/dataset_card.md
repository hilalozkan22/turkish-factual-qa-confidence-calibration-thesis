# Dataset Card — validated_v046

## Overview

| Property | Value |
|---|---|
| Language | Turkish |
| Task | Open-ended factual question answering and confidence calibration |
| Size | 7,584 question-answer pairs |
| Subject categories | 13 |
| Answer types | 9 |
| Dataset version | `validated_v046` |
| Main format | JSON Lines (UTF-8) |

The released JSONL data preserve the original source fields and annotations.

## Dataset creation and verification

All 7,584 questions were created with AI assistance using original wording and subsequently checked against external factual sources. Each record includes a source name and URL in `source_name` and `source_reference`. The recorded verification workflow uses `manual_web_review` and retains per-question validation decisions.

The release provides references and verification metadata; it does not reproduce third-party source webpages. The accompanying integrity script checks the presence and format of source URLs, not the contents of linked webpages.

## Subject categories

| Category | Count |
|---|---:|
| Bilim | 584 |
| Coğrafya | 584 |
| Dil | 584 |
| Edebiyat | 582 |
| Ekonomi | 584 |
| Felsefe | 583 |
| Genel Kültür | 583 |
| Matematik | 584 |
| Sanat | 584 |
| Spor | 583 |
| Tarih | 583 |
| Teknoloji | 583 |
| Uzay | 583 |
| **Total** | **7,584** |

## Answer types

| Answer type | Count |
|---|---:|
| `BINARY` | 843 |
| `DATE` | 842 |
| `ENTITY_LOCATION` | 844 |
| `ENTITY_ORGANIZATION` | 838 |
| `ENTITY_OTHER` | 850 |
| `ENTITY_PERSON` | 842 |
| `NUMBER` | 844 |
| `NUMBER_WITH_UNIT` | 838 |
| `SHORT_PHRASE` | 843 |
| **Total** | **7,584** |

## Verification metadata

- `verification_status=verified`: 7,584 records
- `validation_decision=ACCEPT`: 7,584 records
- `verification_source=manual_web_review`: 7,584 records
- Nonempty HTTP(S) `source_reference`: 7,584 records
- Exact normalized duplicate question texts: 0

The fields `temporal_risk_flag` and `ambiguity_risk_flag` preserve additional record-level context.

## Dataset splits

The published question-level partitions are:

| Partition | Count |
|---|---:|
| Clean development | 5,869 |
| Development-monitoring test | 1,685 |
| Model-selection exclusions | 30 |

The `monitoring_v005` split is for development monitoring, as specified by the manifest field `split_role=development_monitoring_not_final_holdout`. Additional selection balanced category and answer-type margins without using model correctness labels. Details are provided in [`split_protocol.md`](split_protocol.md).

## Intended uses

Research in Turkish factual QA, answer correctness prediction, post-hoc confidence calibration, and benchmarking using documented question partitions.

## Dataset scope

The dataset consists of short factual questions rather than open-ended reasoning or conversational tasks. Factual references may be time-dependent; the recorded risk fields and source information provide context for such cases. Verification was performed within the dataset creation workflow.

## Licensing

Original dataset contributions are released under [CC BY 4.0](../DATA_LICENSE.md), within the rights held by Hilal Özkan. The referenced third-party webpages are not part of the dataset release.
