# Eniola's Milestone 3 handoff and work plan

## December 8 delivery update

The [findings memo](milestone3_findings_memo.md), [slides](presentation/swytch_final_presentation.pptx), [presenter scripts and simplified guides](presentation/presenter_guide.md), and [reproduction report](reproducibility_report.md) now accompany this historical plan. Task 20 preparatory work remains local and excluded from pushes and merges at Eniola's request. Feature-level conclusions and the full November milestone await Staneisha's reviewed deliverables. The release runner covers the included raw snapshots through Task 19.

## Historical plan

Checked November 30, 2026. This is a plan and handoff record, not the completed memo or presentation.

## Scope and branch

Eniola owns Task 22, the findings memo (issue #38; planned November 25), and Task 23, the presentation and reproducible final repository (issue #39; due November 30). The original dates have not been revised. The [November milestone document](https://docs.google.com/document/d/1MyZanl73skVrUyXYLk8yIcl9--3w4zxMvcHuxbIgE6w/edit) still labels all tasks To-do, so it is a scope reference rather than a current completion record.

Working branch: `codex/milestone3-memo-presentation`, based on the merge below. Keep this branch local until the memo, slides, and final checks are complete, then push it for review. A planning commit does not complete issues #38 or #39.

## Merge note

On November 30, Elizabeth's `task19` commit `12b5c2bf4107b83ea26a988d3516a72a6b59b862`, containing Tasks 18 and 19, was merged into `main` and pushed in [merge commit 720be28](https://github.com/Break-Through-Tech/Swytch-1A-do-ai-job-risk-indices-agree/commit/720be28c212e1bf0e66ee57315bf57fc7173c212).

The merge preserves Elizabeth's implementation and numeric results. It corrects the Random Forest report and its generator: variation across CV folds is not a significance test, and lower test scores do not establish that a harder sample, rather than overfitting, explains the gap. The run guide now includes Tasks 18 and 19 and identifies Task 20 as outstanding.

Merge verification passed:

- The saved modeling table rebuilt exactly: 663 occupations, 40 predictors, 530 train and 133 test.
- All 12 baseline result rows reproduced within CSV rounding.
- All four forest held-out R²/RMSE pairs reproduced within CSV rounding, covering both label sources and both missing-data treatments.
- The corrected report matched the generator's output, and the prediction chart rendered successfully.
- Only the report text and run guide were changed beyond integrating Elizabeth's commit. Training, splits, tuning, and numeric result files were preserved.

These checks did not rerun all forest nested-CV searches or the complete raw-source pipeline. The November 28 upstream execution record remains in [PORTFOLIO-GUIDE.md](PORTFOLIO-GUIDE.md); it is not a new end-to-end verification of the merged pipeline.

## Team readiness and branch audit

All five published branches were checked, along with the current issues and pull requests. Counts below describe their state immediately before the merge.

| Branch | Latest checked commit | Work not yet in main | Assessment |
| --- | --- | --- | --- |
| `main` | `5699f6d` | Base | Earlier analysis, case studies, and upstream verification guide available. |
| `task17-grouped-onet-features` | `8c11c26` | None | Samarth's feature work already merged. |
| `task18` | `1221349` | None | No separate baseline deliverable here; Tasks 18 and 19 were both in `task19`. |
| `task19` | `12b5c2b` | One commit | Elizabeth's modeling work, now integrated by `720be28`. |
| `NeishaCode` | `818ed13` | None | Earlier occupation case studies and clustering already merged; no new Task 20 or 21 implementation found. |

The published branch trees and Python/notebook sources contained no Task 20 permutation-importance implementation or Keras/TensorFlow comparison. Issues #36 and #37 remained open with no comments. This establishes what is available on GitHub, not whether a teammate has unpublished local work.

| Owner and task | Information available | Readiness for Eniola |
| --- | --- | --- |
| Samarth, 16: targets | [Targets](data/datasets/processed/divergence_targets.csv) and [definition](data/datasets/processed/divergence_target_definition.md), 663 occupations, GPT-4/human alternatives | Ready. |
| Samarth, 17: predictors | [Feature table](data/datasets/processed/grouped_onet_features.csv), [grouping dictionary](data/datasets/processed/onet_grouping_dictionary.csv), [methods](data/datasets/processed/grouped_onet_methods.md), and [coverage](data/datasets/processed/grouped_onet_coverage.csv) | Ready. There are 650 complete-feature occupations and 13 with Job Zone only. |
| Elizabeth, 18: baselines | [Modeling table](data/datasets/processed/modeling_table.csv), [baseline results](data/datasets/processed/task18_baseline_results.csv), and [methods](data/datasets/processed/task18_modeling_baseline.md) | Ready and merged. The saved split must be reused. |
| Elizabeth, 19: forests | [Comparison table](data/datasets/processed/task19_model_comparison.csv), [chosen settings](data/datasets/processed/task19_rf_best_params.csv), [report](data/datasets/processed/task19_random_forest.md), and [chart](figures/task19_predicted_vs_actual.png) | Ready and merged, with the interpretation correction. |
| Staneisha, 20: importance and validation | No deliverables found on published branches | Required handoff missing. Drafting can start; feature-level conclusions and the complete validation section cannot be finalized yet. |
| Staneisha, 21: optional Keras/BLS comparison | No completed comparison found; BLS input and merged data already exist | Optional. Omit or label deferred unless a checked result arrives; input availability does not establish that the analysis is complete. |

## Information still needed from Task 20

Use this as the handoff checklist when the work becomes available. It is not a claim that the results already exist.

- A runnable script/notebook and commit or branch reference, using the Task 18 saved split and Task 19 model settings.
- Held-out permutation-importance values and a labeled chart for GPT-4 and human targets, stating the scoring metric and permutation repeats.
- Stability results across seeds, with an explanation of whether model randomness, permutation randomness, or the train/test split was varied. Training and preprocessing must remain separate from held-out evaluation.
- A plain-language summary of which features, if any, have stable importance; weak or unstable findings must be reported too.
- Limitations covering correlated predictors, the 13 largely missing-feature occupations, the CV/test gap, and the fact that AIOE itself uses O*NET abilities. Importance is predictive association, not a causal explanation.

## Work plan for Tasks 22 and 23

### 1. Build the evidence outline now

- [ ] Assemble a claim-to-source list from the links above, [pairwise correlations](data/datasets/processed/pairwise_correlations.csv), [correlation sensitivity notes](data/datasets/processed/correlation_sensitivity_appendix.md), [consensus methods](data/datasets/processed/tier_method_note.md), [confidence validation](data/datasets/processed/agreement_confidence_validation.md), and [case studies](occupation_case_studies.md).
- [ ] Use the current artifacts when a dated milestone report says a later-completed task was still outstanding.
- [ ] Record the core scope: 798 merged occupations, 663 complete-index comparisons, 40 modeling features, and the same 133 held-out occupations for both targets. These are occupation counts, not worker counts.
- [ ] Preserve the model comparison below and distinguish held-out performance from cross-validation. Do not describe R² as accuracy.

| Target | Ridge test R² | Forest test R² | Forest test RMSE |
| --- | ---: | ---: | ---: |
| GPT-4 | 0.194772 | 0.359656 | 0.170503 |
| Human | 0.207929 | 0.364316 | 0.171054 |

The source is `task19_model_comparison.csv`, sample `all_663`. Forests explain approximately 36% of held-out variation in disagreement; RMSE is about 17 percentile-rank points. This describes disagreement prediction, not job-loss prediction.

### 2. Draft the findings memo

Proposed deliverable: `milestone3_findings_memo.md`, approximately one to two pages, with source links.

- [ ] Explain the question: whether occupational AI-risk indices agree and what their differences mean for swytch's career guidance.
- [ ] Describe the index definitions and SOC harmonization, then summarize the strongest agreement/disagreement patterns from the current correlation outputs.
- [ ] Explain consensus tiers alongside confidence flags: an average tier can hide disagreement. Use two checked occupation examples from the existing case studies.
- [ ] Summarize the baseline/forest comparison, both label sources, and the complete-feature sensitivity analysis.
- [ ] Leave the Task 20 findings section explicitly pending until its chart, numeric output, and validation notes are reviewed. Do not infer important features from model performance alone.
- [ ] State practical implications: communicate index differences and uncertainty; avoid treating one number as a definitive career recommendation. Explicitly state that exposure is not predicted job loss.
- [ ] Include limitations: different constructs and vintages, crosswalk/coverage gaps, complete-case selection, missing O*NET ratings, model uncertainty, and shared O*NET inputs to AIOE. Close the memo only after resolving the Task 20 handoff or clearly reporting the required work as incomplete.

### 3. Build the presentation from the checked memo

Prepare a short deck with these seven slides; keep the Task 20 slide provisional until the handoff is checked.

1. Project question and relevance to swytch.
2. Sources, harmonization, sample, and coverage limitations.
3. Where the indices agree and disagree, using an existing heatmap.
4. Consensus and confidence, with two occupation examples.
5. Predicting disagreement: baseline versus forest, with the held-out metrics and prediction chart.
6. Validated feature importance and stability, or an explicit statement that Task 20 remains incomplete.
7. Career-guidance implications, limitations, and next steps; exposure is not predicted job loss.

### 4. Finalize the repository and evidence

- [ ] Integrate and review Task 20 when available; recheck all remote branches before final publication.
- [ ] Keep optional Task 21 out of the required completion checklist unless a checked result is supplied.
- [ ] Replace the README template with the actual project summary, team contributions, setup, run order, results, limitations, and deliverable links.
- [ ] In a clean copy, rerun the documented pipeline from the included raw/source downloads through Tasks 18–19 and any added Task 20 script. Record the commit, environment, commands, successes, and failures; verify source/download provenance without silently changing dataset vintages.
- [ ] Confirm every quoted metric matches its CSV and every slide/chart label states the correct target, sample, and metric. Check links, figure readability, and memo/deck consistency.
- [ ] Update the milestone status to match the evidence when preparing the final submission. Do not mark required validation complete simply because a draft is finished.
- [ ] Commit the memo, deck, README changes, and verification record on this branch. Push the branch after this section is complete, then review and merge it into main. Close Tasks 22–23 only when their deliverables and reproducibility checks are actually complete.

## Readiness decision

Start the memo and presentation structure now: the inputs and model comparison from Samarth and Elizabeth are available and checked. The main missing team input is Staneisha's required Task 20 validation, not another dataset or a baseline model. Final feature-level conclusions and a claim that the entire milestone is complete must wait for that handoff. Task 21 is optional and does not block drafting or required delivery.
