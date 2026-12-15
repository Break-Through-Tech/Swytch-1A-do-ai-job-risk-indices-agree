# Do AI-risk indices agree? Research for swytch.careers

A Fall 2026 Break Through Tech AI Studio project comparing occupational AI exposure and computerisation measures, then modeling where their rankings disagree.

**Exposure is not predicted job loss.** Our results help career advisers explain the source, meaning and uncertainty behind an AI-risk score. The analysis evaluates occupation-level agreement and disagreement. It cannot estimate an individual worker's probability of losing employment.

[Findings memo](milestone3_findings_memo.md) · [Presentation](presentation/swytch_final_presentation.pptx) · [Run guide](PORTFOLIO-GUIDE.md) · [Data dictionary](data/DATA-DICTIONARY.md) · [Verification record](reproducibility_report.md)

## Project highlights

- Harmonized three research indices to six-digit 2018 SOC occupation codes, retaining **798 occupations** and documenting missing coverage.
- Compared the same **663 occupations** across both Eloundou label sources. AIOE–Eloundou beta Spearman correlation is **0.863 for GPT-4** and **0.867 for human ratings**.
- Built consensus tiers and disagreement flags. Switching label source changes **73 occupations' tiers**, about **11%** of the comparison sample.
- Evaluated mean, OLS, ridge and Random Forest models on a saved **530/133 train/test split**. Forest test R² is **0.360/0.364**, with RMSE of approximately **17 percentile-rank points**.
- Reproduced the included source-snapshot pipeline through Tasks 18–19, including full forest tuning and nested cross-validation. Task 20 checks held-out permutation importance across three seeds and both label sources on the saved split.

## Team

| Team member | GitHub | Contributions represented in the repository |
| --- | --- | --- |
| Eniola Akinpelumi | [@eni-akin](https://github.com/eni-akin) | Eloundou rollup, merged-data and coverage audits, fixed comparison sample, correlations, occupation case studies and clustering, integration, findings memo, presentation and reproduction checks. |
| Samarth Mathur | [@samarthmathur04](https://github.com/samarthmathur04) | O*NET preparation, EDA and ranks, consensus tiers and disagreement flags, divergence targets and grouped occupational features. |
| Elizabeth Gorman | [@elizabethg16](https://github.com/elizabethg16) | Calibration work, modeling table and shared split, regression baselines, forest tuning, evaluation and model comparisons. |
| Staneisha Chambers | [@EECEschambers](https://github.com/EECEschambers) | SOC crosswalk application to AIOE and Frey–Osborne. Task 20 interpretation awaits her review. |

Thank you to **Julie Young**, our swytch Challenge Advisor, for the challenge materials and presentation template, and to Break Through Tech and our coach/TA for their support. Contributions can be inspected in the [pull-request history](https://github.com/Break-Through-Tech/Swytch-1A-do-ai-job-risk-indices-agree/pulls?q=is%3Apr+is%3Aclosed).

## Project overview

swytch.careers supports career guidance. A single AI-risk number can appear definitive even when different measures rank the same occupation very differently. We ask where the measures agree, whether disagreement changes with exposure level, and whether occupational features help predict its size.

The project combines data harmonization, exploratory analysis, consensus labeling and supervised regression. A useful outcome is a reproducible comparison that lets an adviser show the source and spread behind a score, then discuss the person's actual tasks and context. Source definitions and observed employment outcomes are separate questions. We have no job-loss outcome labels with which to establish which index best predicts displacement.

The main analysis is unweighted across occupations. Counts and correlations describe occupations, with each job receiving equal weight. They do not describe shares of workers. The [memo](milestone3_findings_memo.md) gives the plain-language interpretation for swytch.

## Reproduce from the included raw downloads

Install **Git and Python 3.12**. These commands use the verified macOS dependency lock and run from a fresh clone. No API key, paid service or database is needed. The data are already included in the source snapshots.

```bash
git clone https://github.com/Break-Through-Tech/Swytch-1A-do-ai-job-risk-indices-agree.git
cd Swytch-1A-do-ai-job-risk-indices-agree
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-lock.txt
```

On Windows, use `py -3.12 -m venv .venv` and `.venv\Scripts\activate` for environment creation and activation. For Windows or Linux, install `requirements.txt` and record the resolved package versions. [requirements-lock.txt](requirements-lock.txt) records the exact macOS environment used for the December 8 verification and includes platform-specific dependencies. Broader dependency ranges can select newer library versions and change numerical results.

### First useful result

Inspect two real occupations from the included common sample before running the full pipeline. Run this Python snippet from the repository root, in a notebook or Python interpreter.

```python
import pandas as pd

sample = pd.read_csv(
    "data/datasets/processed/agreement_analysis_sample.csv",
    dtype={"soc2018": str},
)
assert len(sample) == 663 and sample.soc2018.is_unique
columns = ["soc2018", "title", "rank_aioe", "rank_fo", "rank_elo_dv"]
selected = sample.loc[sample.soc2018.isin(["19-3033", "43-4041"]), columns]
print(selected.to_string(index=False))
```

This returns Clinical and Counseling Psychologists and Credit Authorizers, Checkers, and Clerks. The `rank_*` fields range from 0 to 1. Psychologists have a large AIOE/Frey–Osborne rank gap, while the credit-clerk rankings are much closer. The annotated [Task 15 walkthrough](notebooks/task15.ipynb) expands this example to six occupations.

### Full rebuild and evaluation

The pipeline overwrites derived CSVs, figures and reports in its checkout. Use a fresh clone when rebuilding.

```bash
python notebooks/reproduce.py
```

The runner executes clean notebook kernels in the invoking environment. It runs crosswalk cleaning before Task 4, then source rollups, O*NET preparation, merging, sample/rank construction, agreement analysis, tiers, flags, clustering, features, Tasks 18–19 models and Task 20 validation. The forest step includes all tuning searches and nested cross-validation and can take substantial time.

A successful run prints `PASS` for each stage and finishes at `PASS task20_validation.py`. Inspect `data/datasets/processed/task19_model_comparison.csv` for evaluation results and [Task 20 validation](data/datasets/processed/task20_validation.md) for feature importance. The [execution log](verification_pipeline.log) and [reproducibility report](reproducibility_report.md) document the earlier complete rebuild through Task 19; Task 20 was verified separately. That run used the bundled historical downloads. Fresh publisher retrieval is a separate version/provenance check.

### Repository organization

| Path | Purpose |
| --- | --- |
| `notebooks/` | Analysis notebooks, regression scripts and the ordered reproduction runner. |
| `data/datasets/` | Source CSV/Excel snapshots and generated `processed/` tables and methods notes. |
| `config/` | Explicit O*NET feature-group definitions. |
| `figures/` | EDA, agreement, clustering and model-evaluation plots. |
| `presentation/` | Published presentation, its build script and presenter notes. |
| Root Markdown reports | Coverage, methodology, findings and reproduction evidence. |

## Data exploration

### Sources, sizes and structure

| Source | Included input and unit | Main use |
| --- | --- | --- |
| AIOE, Felten, Raj and Seamans | `AIOE_appendixA.xlsx`, 774 six-digit 2010 SOC occupations with standardized exposure scores. | AI capability overlap with occupational abilities. |
| Eloundou et al., GPTs are GPTs | `occ_level.csv`, 923 detailed O*NET-SOC 2019 occupations with GPT-4 and human alpha/beta/gamma ratings. Rolls up to 798 six-digit occupations. | Potential task-time savings with LLMs and supporting software. Beta is the main comparison. |
| Frey–Osborne | `frey_osborne_probabilities.csv`, 653 occupations in the supplied machine-readable extract, compared with 702 in the paper's appendix. | Broader computerisation susceptibility under the older framework. |
| BLS SOC crosswalk | `soc_2010_to_2018_crosswalk.xlsx`, code/title mappings with splits and merges. | Harmonize older indices to 2018 SOC codes. |
| O*NET 30.3 | Job Zones, Abilities, Skills, Work Activities and Work Context workbooks in occupation/element/scale/value format. | Construct 40 grouped predictors for the fixed 663-job sample. |

Crosswalk splits can map one source occupation to multiple 2018 codes. The 653 Frey–Osborne source rows and the 663 common-sample occupations therefore describe different units.

These are occupation aggregates without worker demographic attributes or personal records. The papers and features use different historical vintages. O*NET 30.3 postdates the 27.2 features used by Eloundou. Exact source references, fields and reuse terms are in the [data dictionary](data/DATA-DICTIONARY.md) and [project overview](Challenge-Project-Overview.md). [Source checksums](data/source_sha256.csv) identify the bundled versions. The BLS employment-projections join is available as an optional input and contributes no validated employment-outcome finding here.

### Preprocessing and assumptions

1. Roll detailed Eloundou occupations up to six digits using unweighted means. Crosswalk AIOE and Frey–Osborne to 2018 SOC with documented split/merge handling. Keep SOC codes as strings.
2. Left-join onto the 798-occupation Eloundou base. Preserve missing scores and source flags, then use the same 663 complete-index occupations for every headline comparison. The remaining 135 receive no consensus tier.
3. Use ascending average-tie percentile ranks so measures with different raw scales can be compared. Keep GPT-4 and human Eloundou ratings as alternatives.
4. Average three component ranks equally for consensus tiers, using fixed boundaries of 0.25, 0.50 and 0.75. Flag rank gaps above the pooled 75th-percentile threshold as contested. This is a screening rule with no probability interpretation.
5. Build 40 grouped O*NET predictors from documented feature memberships. Of the 663 modeling occupations, 650 have all features and 13 have Job Zone only. Preserve those missing values until training-fitted median imputation.

Details are in the [coverage audit](coverage_report.md), [sample definition](data/datasets/processed/agreement_sample_definition.md), [tier methods](data/datasets/processed/tier_method_note.md) and [grouped-feature methods](data/datasets/processed/grouped_onet_methods.md).

### EDA finding 1 — modern beta measures align

![Annotated Spearman and Kendall heatmaps for AIOE, Frey–Osborne and Eloundou GPT-4 beta, using the same 663 occupations](figures/task10_gpt4_beta_heatmaps.png)

**How to read it.** Each cell compares the ordering of the same occupations under two measures. Values near +1 indicate similar rankings, while negative values indicate opposing tendencies. The left panel shows Spearman correlation and the right shows Kendall correlation.

**What to notice.** AIOE and Eloundou beta have Spearman correlation **0.863**, while Frey–Osborne correlates negatively with both (**−0.368** and **−0.267**). The human-label AIOE–Eloundou result is **0.867**. These are rank associations. They do not establish which measure accurately predicts job losses. [Full correlation results and variant sensitivity](data/datasets/processed/correlation_sensitivity_appendix.md).

### EDA finding 2 — exposure-band definitions change the pattern

![Annotated disagreement-versus-exposure plots with individual occupations, observed quintile medians and shuffled-rank reference intervals for GPT-4 and human labels](figures/task11_disagreement_vs_exposure.png)

**How to read it.** Gray points represent occupations. Blue points are observed quintile medians. The dashed line and gray band summarize the shuffled-rank reference. The top row defines exposure bands from the average of all three indices, while the bottom row uses only AIOE and Eloundou.

**What to notice.** The primary three-index definition peaks in **Q4**. The modern-index sensitivity peaks in **Q5**, the highest exposure band. The peak depends on the band definition, so a universal claim that disagreement always rises with exposure is unsupported. This EDA figure uses **rank standard deviation** as its disagreement summary. The later regression target uses the **maximum-minus-minimum rank gap**, preserving the Task 14 definition. [Calibration and interpretation](data/datasets/processed/agreement_calibration.md).

## Model development

### Why these methods

The target is continuous disagreement, so regression metrics fit the question. A mean predictor gives a no-signal reference. OLS tests a simple linear relationship. Ridge regularizes the correlated occupational predictors. A Random Forest can represent nonlinear relationships and feature interactions. Comparing these models tests whether the added flexibility improves held-out performance. Python, pandas, scikit-learn and Matplotlib provide a reproducible local analysis without an external prediction service.

### Training and evaluation

- Define separate GPT-4 and human targets as the largest gap among three component ranks. The same 663 occupations and 40 features support both.
- Reuse the saved 530/133 split, stratified on quintiles of the mean of the two targets. Exclude rank, consensus and audit fields from predictors because they would reveal the target.
- Learn median imputation and linear-model scaling inside each training fold. The forest uses training-fitted imputation without scaling.
- Tune ridge over 29 alpha values from 0.001 to 10,000. Tune 300-tree forests over four `max_features` values and five `min_samples_leaf` values, using five-fold training CV. Nested CV evaluates those searches within training data.
- Evaluate chosen models on the held-out occupations. Report R² against the held-out-mean reference and RMSE in rank-gap units. Repeat with the 650 complete-feature occupations to assess sensitivity to missing ratings.

The full-cohort percentile ranks define the study's descriptive target. This evaluation concerns prediction within that fixed occupation cohort. Related occupations may resemble each other across the split. [Baseline methods](data/datasets/processed/task18_modeling_baseline.md), [forest methods and settings](data/datasets/processed/task19_random_forest.md).

### Code highlights

| File/function | Responsibility |
| --- | --- |
| [`notebooks/reproduce.py` — `main()`](notebooks/reproduce.py) | Runs the full ordered notebook/script sequence and stops on a failed stage. |
| [`task18_modeling_baseline.py` — `build_table()`](notebooks/task18_modeling_baseline.py) | Checks upstream hashes, assembles the 663-row modeling table and saves the shared split. |
| [`task18_modeling_baseline.py` — `models()`](notebooks/task18_modeling_baseline.py) | Defines the mean, OLS and ridge pipelines with training-fitted preprocessing. |
| [`task19_random_forest.py` — `search()` / `fit_one()`](notebooks/task19_random_forest.py) | Performs training-only forest search, nested CV and held-out scoring. |
| [`task14_agreement_confidence.py`](notebooks/task14_agreement_confidence.py) | Exports disagreement scores, agreed/contested flags and threshold sensitivity. |
| [`task17_grouped_onet_features.py`](notebooks/task17_grouped_onet_features.py) and [`config/task17_onet_groups.json`](config/task17_onet_groups.json) | Build the 40 grouped predictors with coverage and grouping dictionaries. |

## Results and interpretation

All rows below use the same 133 test occupations from the main 663-job cohort. RMSE is on the 0–1 rank-gap scale. Multiply by 100 for percentile-rank points.

| Model | GPT-4 test R² | Human test R² | GPT-4 RMSE | Human RMSE |
| --- | ---: | ---: | ---: | ---: |
| Mean baseline | −0.000 | −0.001 | 0.213 | 0.215 |
| OLS | 0.152 | 0.178 | 0.196 | 0.195 |
| Ridge | 0.195 | 0.208 | 0.191 | 0.191 |
| Random Forest | **0.360** | **0.364** | **0.171** | **0.171** |

The forest explains about **36% of held-out variation** in disagreement and reduces RMSE by about **20% versus the mean baseline**. Its RMSE is approximately **17.1 percentile-rank points**. Substantial variation remains unexplained. The complete-feature sensitivity gives forest R² of **0.370/0.375**. [Saved model comparison](data/datasets/processed/task19_model_comparison.csv).

![Held-out actual-versus-predicted disagreement for ridge and Random Forest, with both label sources and a perfect-prediction reference line](figures/task19_predicted_vs_actual.png)

**How to read it.** Points on the dashed diagonal are perfect predictions. Points far from it are large errors. The forest improves average performance, but predictions still pull toward the middle and miss some low- and high-disagreement occupations. These predictions concern index disagreement. **Exposure is not predicted job loss.**

### What worked, what did not, and what we learned

**What worked.** Explicit code harmonization and coverage audits made source losses inspectable. A fixed sample kept label-source comparisons on equal footing. The nonlinear forest improved on linear baselines in held-out scoring and nested CV. The result is similar across label sources and the complete-feature sensitivity.

**What remains difficult.** Averages can hide opposing index rankings. Psychologists rank at the 98.87th percentile on AIOE and 3.54th on Frey–Osborne, despite a High consensus tier. Different constructs and source vintages help explain why one summary can be incomplete. Missing feature coverage required training-based imputation, and model error remains substantial.

**What the evidence cannot explain yet.** Training CV exceeds test performance. Forest training-CV R² is 0.542 ± 0.097 for GPT-4 and 0.526 ± 0.110 for human labels. These SDs describe variation across outer folds. They are neither confidence intervals nor a significance test, and the gap does not identify sampling variation or overfitting as its cause. AIOE shares O*NET inputs with our predictors, and correlated features can share importance. [Task 20](data/datasets/processed/task20_validation.md) identifies ability_verbal as the leading feature on the full sample across tested seeds and labels, but does not establish stability across alternative splits or causation.

Our main lesson is to reconcile the occupation codes first, preserve missingness and uncertainty, and inspect component rankings before interpreting a consensus score. [Occupation cases](occupation_case_studies.md), [model interpretation limits](data/datasets/processed/task19_random_forest.md).

## Next steps

1. Obtain Staneisha's review of the published Task 20 interpretation and test stability across alternative splits.
2. Test whether career advisers understand a display containing the score's source, component ranks, coverage and disagreement flag.
3. Assess generalization across alternative splits or related-occupation groups, correlated-feature sensitivity and source vintages before expanding model claims.
4. Consider the optional employment-projections comparison after checking the BLS input version. Optional Task 21 remains deferred and contributes no current validated finding.

## Final deliverables

- [Findings memo](milestone3_findings_memo.md) translates the verified results into guidance for swytch.
- [Presentation](presentation/swytch_final_presentation.pptx) and [presenter guide](presentation/presenter_guide.md) cover the published results and pending validation status.
- [Reproducibility report](reproducibility_report.md), [execution log](verification_pipeline.log) and [run guide](PORTFOLIO-GUIDE.md) document inputs, commands, checks and limitations.
- [Source dictionary](data/DATA-DICTIONARY.md), [coverage report](coverage_report.md), [feature dictionary](data/datasets/processed/onet_grouping_dictionary.csv) and [methods notes](data/datasets/processed/) provide the evidence behind the summaries.

The public release contains Task 20 code, outputs and validation notes. Its feature rankings are descriptive for the saved split, and teammate interpretation review remains pending. The presentation predates this release and still describes Task 20 as pending.

## License and source attribution

No project-wide open-source license is currently declared for the team's original code and documents. The source-specific licenses below describe the supplied data and do not establish a blanket license for the repository.

| Source | Recorded terms and attribution |
| --- | --- |
| Eloundou data and the supplied Frey–Osborne CSV extract | [MIT license included with the source data](data/LICENSE-GPTs-are-GPTs-MIT.txt). Retain the copyright/license notice and cite the underlying research. |
| O*NET 30.3 Database | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Credit the O*NET Database and the U.S. Department of Labor, Employment and Training Administration. |
| BLS SOC crosswalk | Public-domain source according to the project dictionary. Cite the U.S. Bureau of Labor Statistics. |
| AIOE appendix | The project dictionary records no posted license. Consult the [authors' repository](https://github.com/AIOE-Data/AIOE) and cite Felten, Raj and Seamans. |

Source papers include Felten, Raj and Seamans (2021), Eloundou et al. (2024), and Frey and Osborne (2017). [Full references, retrieval links and source limitations](Challenge-Project-Overview.md), [dataset licensing notes](data/DATA-DICTIONARY.md).
