# Evaluation Split Protocol — monitoring_v005

## Split metadata

| Field | Value |
|---|---|
| Dataset version | `validated_v046` |
| Split schema | `evaluation_split_v4_lineage_joint_balanced` |
| Split name | `monitoring_v005` |
| Split role | `development_monitoring_not_final_holdout` |
| Selection level | Question |
| Shared across models | Yes |

## Released partitions

| File | Partition | Count |
|---|---|---:|
| `clean_development_question_ids.csv` | Clean development | 5,869 |
| `test_question_ids.csv` | Development-monitoring test | 1,685 |
| `model_selection_excluded_question_ids.csv` | Model-selection exclusions | 30 |
| `split_assignments.csv` | One assignment per question | 7,584 |

Each question belongs to exactly one partition; membership is consistent across the three studied models.

## Split construction

The test partition contains **1,119 questions** carried forward from `monitoring_v004` and **566 additional questions** selected from newly added data. The resulting **1,685-question** test partition is approximately 22.22% of the entire dataset.

Additional selection used binary mixed-integer linear programming (MILP) to balance the subject-category and answer-type marginals. The objective preferred higher question identifiers among solutions satisfying the minimum feasible balance tolerance. The selection did **not** use model correctness outcomes (`model_correctness_used_for_selection=false`). This is a deterministic recorded split rather than a random stratified sample.

## Reusing the partitions

The CSV files provide the exact question identifiers and can be joined with `data/validated_dataset_v046.jsonl` on `question_id`. The full original configuration and lineage information are recorded in [`evaluation_split_manifest_v4.json`](../data/splits/monitoring_v005/evaluation_split_manifest_v4.json). Paths referring to historical Google Colab/Drive environments in that manifest describe the original computation context.
