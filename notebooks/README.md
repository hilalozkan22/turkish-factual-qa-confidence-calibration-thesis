# Research Notebooks

This directory contains **20 Jupyter notebooks** covering the thesis research workflow. The notebooks are shared without saved cell outputs or execution counts.

## Research stages

The notebook filenames identify the corresponding dataset creation, validation, model-selection, answer-generation, confidence-signal, calibration, monitoring-evaluation, and analysis stages. Dataset-version identifiers in filenames and code distinguish historical experiment states.

Both Stage 05 notebooks are included: `05_self_confidence_verification_versioned_v2.ipynb` works with `validated_v002`, while `05_self_confidence_verification_versioned_v3_repair.ipynb` targets `validated_v007` and includes a separate self-confidence repair stage.

## Environment and inputs

The notebooks were developed for **Google Colab**, with dependencies such as PyTorch, Transformers, scikit-learn, XGBoost, NumPy, pandas, SciPy and other libraries imported by individual notebooks. Several scripts reference Google Drive paths and intermediate experiment artifacts that are not included in this source release. Re-running a notebook may require adapting its paths and providing its expected inputs.

## Dataset and splits

The released dataset and evaluation splits are in [`../data/`](../data/). The `monitoring_v005` question-level split is designated `development_monitoring_not_final_holdout` in its manifest.

## Integrity

From the repository root:

```bash
python scripts/verify_release.py
```
