# Running and reviewing the AI exposure analysis

This guide documents the existing Fall 2026 Break Through Tech AI Studio project with swytch. Start here to inspect the datasets, run the notebooks, and reproduce the analysis. The team README is maintained separately.

## Install locally

Use Python 3.12, the version used for the verification below. From a terminal:

```bash
git clone https://github.com/Break-Through-Tech/Swytch-1A-do-ai-job-risk-indices-agree.git
cd Swytch-1A-do-ai-job-risk-indices-agree
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pip install jupyterlab ipykernel scikit-learn
python -m ipykernel install --sys-prefix --name studio-analysis --display-name "Studio Analysis"
python -m jupyterlab
```

On Windows, use `py -3.12 -m venv .venv` and `.venv\Scripts\activate` for the first two environment commands. Select the **Studio Analysis** kernel in JupyterLab. Open notebooks from `notebooks/`; run their cells from top to bottom. Most analysis notebooks also support the repository root as the working directory.

`requirements.txt` installs the data-processing, Excel, statistics, and plotting dependencies. JupyterLab and ipykernel provide the notebook interface; scikit-learn supports clustering and the Task 18–19 regression models. No application server, API key, cloud account, or database is required for this analysis.

## Inspect the included data

All paths below are relative to the repository root. Keep occupation codes as strings, including their hyphens.

| Artifact | Purpose |
| --- | --- |
| [Raw/source datasets](data/datasets/) | Exposure indices, occupation crosswalk, O*NET workbooks, and BLS inputs |
| [Dataset dictionary](data/DATA-DICTIONARY.md) | Data descriptions and source context |
| [Merged table](data/datasets/processed/merged_v0.csv) | 798 occupations before complete-case exclusions |
| [Analysis sample](data/datasets/processed/agreement_analysis_sample.csv) | Fixed comparison sample of 663 occupations |
| [Sample definition](data/datasets/processed/agreement_sample_definition.md) | Inclusion rules and rank conventions |
| [Sample audit](data/datasets/processed/agreement_sample_audit.csv) | Audit of exclusions rather than silent imputation |
| [Feature dictionary](data/datasets/processed/onet_feature_dictionary.csv) | Detailed O*NET feature definitions |

For a small working example, open [Task 15](notebooks/task15.ipynb). It reads the included analysis sample and selects six real occupations from the case-study report. Assertions check the sample size, unique SOC codes, required values, and percentile-rank bounds. No additional sample download is needed.

Source references and attribution are in [the project overview](Challenge-Project-Overview.md), [the crosswalk notes](data/crosswalk_readme.md), and [the data dictionary](data/DATA-DICTIONARY.md). Dataset rights vary by source; inclusion here does not establish a new blanket license for all source data.

## Reproduce the analysis

For the complete ordered run through Task 20, use `python notebooks/reproduce.py`. Install `requirements-lock.txt` for the verified environment. The runner includes `cleaning_crosswalk.ipynb` before Task 4, a prerequisite omitted from the earlier sequence below. See [the verification report](reproducibility_report.md).

The repository already includes processed inputs. Work in a fresh clone when rebuilding: analysis notebooks and scripts overwrite their derived CSV, report, and figure outputs.

| Order | Notebook or script | Main purpose |
| --- | --- | --- |
| 1 | `notebooks/task2.ipynb` | Aggregate Eloundou occupation scores to six-digit codes |
| 2 | `notebooks/task4.ipynb` | Crosswalk AIOE and Frey–Osborne scores to the common SOC framework |
| 3 | `notebooks/task5_onet_prep.ipynb` | Prepare O*NET occupational features |
| 4 | `notebooks/task6_1.ipynb` | Merge indices and occupational features |
| 5 | `notebooks/task6_5.ipynb` | Audit coverage and source values |
| 6 | `notebooks/task7.ipynb` | Join the BLS employment-projections input |
| 7 | `notebooks/task8_eda_ranks.py` | Generate exploratory statistics, percentile ranks, and figures |
| 8 | `notebooks/task9.ipynb` | Define the fixed complete-case comparison sample |
| 9 | `notebooks/task10.ipynb` | Compute pairwise rank correlations and heatmaps |
| 10 | `notebooks/task11.ipynb`, then `notebooks/task12.ipynb` | Compare disagreement across exposure bands and calibrate interpretation |
| 11 | `notebooks/task13_consensus_tiers.py` | Apply the documented consensus-tier cutoffs |
| 12 | `notebooks/task14_agreement_confidence.py` | Compute disagreement flags and threshold sensitivity |
| 13 | `notebooks/task15.ipynb` | Inspect the six occupation case studies |
| 14 | `notebooks/task16.ipynb` | Optional exploratory K-Means comparison |
| 15 | `notebooks/task16_divergence_target.py`, then `notebooks/task17_grouped_onet_features.py` | Export divergence targets and grouped occupational features |
| 16 | `notebooks/task18_modeling_baseline.py` | Save the modeling table and shared split; fit mean, OLS, and ridge baselines |
| 17 | `notebooks/task19_random_forest.py` | Tune forests on training data and compare held-out results |

Run a script from the repository root with, for example:

```bash
python notebooks/task8_eda_ranks.py
python notebooks/task13_consensus_tiers.py
python notebooks/task14_agreement_confidence.py
python notebooks/task16_divergence_target.py
python notebooks/task17_grouped_onet_features.py
python notebooks/task18_modeling_baseline.py
python notebooks/task19_random_forest.py
```

Run each at its appropriate position in the table. Task 14 imports Task 13 and reruns its validation. Keep both files in `notebooks/`.

## Results and evaluation

- [Rank-correlation appendix](data/datasets/processed/correlation_sensitivity_appendix.md): compare Spearman and Kendall coefficients, sample sizes, and GPT-4 versus human label sources.
- [Task 10 heatmaps](figures/task10_gpt4_beta_heatmaps.png): visual overview of the rank comparisons.
- [Case studies](occupation_case_studies.md): six illustrated occupation profiles and their limitations.
- [Agreement-confidence validation](data/datasets/processed/agreement_confidence_validation.md): formal flag definitions and checks.
- [Grouped-feature methods](data/datasets/processed/grouped_onet_methods.md): 40 features for 663 occupations, including coverage limits.
- [Baseline methods and results](data/datasets/processed/task18_modeling_baseline.md): shared 530/133 split, preprocessing, regression results, and missing-feature sensitivity.
- [Random Forest comparison](data/datasets/processed/task19_random_forest.md): training-only tuning, nested CV, held-out results, and limitations.

The K-Means notebook fits two through five clusters to standardized rank features and compares silhouette scores. This is an exploratory, unsupervised analysis, not a held-out prediction of job loss. Tasks 18–19 fit supervised models of index disagreement, using the same saved split for GPT-4 and human targets. Forest held-out R² is approximately 0.36 for both targets, versus 0.20–0.21 for ridge. These are regression results, not classification accuracy or job-loss predictions. [Task 20](data/datasets/processed/task20_validation.md) checks held-out permutation importance across seeds and labels on the saved split.

The milestone reports are dated snapshots. For example, a snapshot that says confidence flags or clustering were deferred does not replace the later Task 14 and Task 16 artifacts. Check the corresponding script, notebook, and validation note for current status.

## Script interface reference

These are local analysis entry points, not a web API. Run scripts directly; no command-line arguments are required.

| Entry point | Input | Output |
| --- | --- | --- |
| `task8_eda_ranks.main()` | Merged table and source files | Rank table, EDA report, SVG distributions |
| `task13_consensus_tiers.main()` | Fixed analysis sample and documented cutoffs | Consensus CSV, method note, tier-distribution SVG |
| `task14_agreement_confidence.main()` | Sample ranks and Task 13 outputs | Enriched consensus CSV, cross-tabs, sensitivity and validation notes |
| `task16_divergence_target.main()` | Fixed sample and consensus information | Divergence targets and definition note |
| `task17_grouped_onet_features.main()` | Fixed sample and `config/task17_onet_groups.json` | Grouped features, coverage, grouping dictionary, and methods note |
| `task18_modeling_baseline.main()` | Divergence targets and grouped features | Modeling table, saved split, baseline results, and methods note |
| `task19_random_forest.main()` | Task 18 modeling table and baseline results | Model comparison, best settings, prediction chart, and methods note |

For usage, prefer running the files rather than importing their internal helper functions. Assertions deliberately stop execution when data invariants fail; investigate the input or ordering rather than bypassing a check.

## Verification record

Verified on November 28, 2026, against source commit `1221349`, with the repaired Task 15 walkthrough:

- **11 existing notebooks passed clean-kernel execution:** Tasks 2, 4, 5 (O*NET prep), 6.1, 6.5, 7, 9, 10, 11, 12, and 16.
- **The repaired Task 15 notebook passed clean-kernel execution** and all its assertions.
- **Five scripts completed successfully:** Tasks 8, 13, 14, 16 (divergence target), and 17.
- Task 13 reproduced tier counts of 40/315/244/64 for GPT-4 and 38/320/241/64 for human labels, with 73 tier changes.
- Task 17 exported 663 occupations and 40 features; 650 occupations had complete grouped-feature coverage, while 13 had Job Zone only.

Tests ran in a separate local copy. Historical exploration notebooks outside the sequence above were not executed. The notebook checks used Python 3.12 with pandas 2.3.3, openpyxl 3.1.5, scipy 1.18.1, matplotlib 3.11.2, and scikit-learn 1.9.1. Dependency ranges are not an exact environment lock.

### Task 18–19 merge verification, November 30, 2026

Elizabeth's `task19` commit `12b5c2b` contains both modeling tasks. Merge checks rebuilt the saved modeling table exactly, reproduced all 12 baseline result rows and all four forest held-out R²/RMSE pairs within CSV rounding, rendered the prediction chart, and confirmed that the corrected report matches its generator. Checks used Python 3.12 and the package versions listed above; generated check outputs were kept outside the repository. The review correction qualifies claims about statistical significance and the CV/test gap; it does not change training, tuning, splits, or numeric results.

These November 30 merge checks did not rerun the full forest nested-CV searches or the raw-data pipeline. Later verification is recorded in the [reproducibility report](reproducibility_report.md).

## Troubleshooting and next steps

- **Missing input:** confirm the clone includes `data/datasets/` and run the preceding step.
- **Missing package:** install dependencies in the same environment used by the notebook kernel.
- **Wrong paths:** open the notebook in `notebooks/` and retain the directory structure.
- **Missing or incomplete occupation features:** consult the coverage reports before modeling; document exclusion or imputation decisions explicitly.
- **Task 20 validation:** inspect the [importance results and limitations](data/datasets/processed/task20_validation.md). Preserve the saved split and keep the held-out set out of tuning. Further split stability and teammate interpretation review remain open.

Occupation-level exposure, automation potential, consensus tiers, and disagreement flags have different meanings. None is a direct forecast of an individual's employment outcome.
