# Do AI-risk indices agree?

Break Through Tech AI Studio, Fall 2026, with swytch.careers.

We compare AIOE, Eloundou LLM exposure, and Frey–Osborne computerisation measures across harmonized occupation codes. The common sample contains 663 of 798 merged occupations. AIOE and Eloundou beta broadly agree on relative exposure, while Frey–Osborne often orders occupations differently. **Exposure is not predicted job loss.**

## Final deliverables

- [Findings memo](milestone3_findings_memo.md) explains the results for career advisers.
- [Presentation](presentation/swytch_final_presentation.pptx) uses Julie Young's swytch template. Scripts and plain-language guides are embedded in the speaker notes.
- [Presenter guide](presentation/presenter_guide.md) assigns slides to each fellow and supplies read-aloud scripts plus simplified explanations.
- [Reproducibility report](reproducibility_report.md) records the clean-source run and its limits.

## Team

| Contributor | Work represented in this release |
| --- | --- |
| Samarth Mathur | Divergence targets, grouped O*NET features, consensus work |
| Elizabeth Gorman | Regression baselines and Random Forest modeling |
| Staneisha Chambers | Occupation case studies and clustering. Task 20 validation awaits her review and publication. |
| Eniola Akinpelumi | Integration, interpretation, findings memo, presentation and reproduction checks |
| Julie Young | Challenge advisor and presentation template |

The speaking allocation is a proposed rehearsal plan. Eniola opens and closes, Samarth explains sources and agreement, Elizabeth explains modeling, and Staneisha explains validation status. Allow roughly 10–12 minutes plus questions.

## Reproduce from the included raw downloads

Use Python 3.12. The committed source files preserve the historical inputs used by the team. Run in a fresh clone because the pipeline overwrites generated artifacts.

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-lock.txt
python notebooks/reproduce.py
```

The runner executes clean notebook kernels using the invoking environment. It builds the SOC crosswalk, Eloundou rollup, O*NET features, merged tables, ranks, agreement analysis, tiers, flags, clustering, and Tasks 18–19 models in order. Full forest tuning and nested cross-validation can take substantial time. The [run guide](PORTFOLIO-GUIDE.md) explains each stage. [Input checksums](data/source_sha256.csv) identify the bundled source versions. [Source descriptions and links](Challenge-Project-Overview.md) and the [data dictionary](data/DATA-DICTIONARY.md) document provenance.

To verify the source bytes independently, compare SHA-256 checksums with `data/source_sha256.csv`. The raw-source verification removed all files in `data/datasets/processed/`, the derived `eloundou_6digit.csv`, and figures in a separate copy before running. Fresh downloads from publishers require checking versions and any source changes.

## Results and interpretation

Spearman correlation between AIOE and Eloundou beta is 0.863 for GPT-4 labels and 0.867 for human labels. Frey–Osborne correlates negatively with both. Changing Eloundou label source changes 73 occupations' consensus tiers. The consensus averages ranks with equal weights. The contested flag screens for large rank gaps and has no probability interpretation.

A forest predicts the size of index disagreement with test R² of 0.360 and 0.364, compared with ridge at 0.195 and 0.208. The saved split has 530 training and 133 test occupations. These models leave most test variation unexplained. Inspect the [model comparison](data/datasets/processed/task19_model_comparison.csv), [correlations](data/datasets/processed/pairwise_correlations.csv), and [occupation case studies](occupation_case_studies.md).

## Release status and limitations

Task 20 feature-importance and seed validation remains pending Staneisha's review. Local preparatory analysis is excluded from this release at Eniola's request. Feature-level conclusions and completion of the entire November milestone remain open. Task 21 is optional and deferred.

The measures differ in definition and vintage. Occupation-code crosswalks include splits and merges. The common sample excludes 135 occupations. Thirteen included occupations have Job Zone only among the grouped predictors. AIOE shares O*NET inputs with the models. Related occupations can also resemble one another across the train/test split. These limits affect interpretation and generalization.

The presentation can be rebuilt with `python presentation/build_presentation.py` after installing `python-pptx==1.0.2`. It preserves the bundled template's masters, layouts and logos. Template attribution comes from [Julie Young's PR #45](https://github.com/Break-Through-Tech/Swytch-1A-do-ai-job-risk-indices-agree/pull/45).
