# Findings memo for swytch.careers

December 8, 2026. For career advisers and the project team.

## How much trust should one AI-risk number receive?

A single number gives an incomplete account of how AI may affect an occupation. In this project, two modern exposure measures rank occupations similarly, while an older computerisation measure often ranks them differently. swytch should show the score's source and the spread across measures alongside any consensus tier. **Exposure is not predicted job loss.** These occupation-level measures cannot estimate an individual's probability of losing employment.

The team harmonized occupation codes using the official 2010-to-2018 SOC crosswalk, including splits and merges. Of 798 merged occupations, 663 have all scores needed for a common comparison. The remaining 135 lack sufficient index coverage and receive no consensus tier. All ranks describe occupations, with each occupation receiving equal weight. They do not describe shares of workers. [Sample definition](data/datasets/processed/agreement_sample_definition.md), [coverage](coverage_report.md).

## What the measures agree on

AIOE measures overlap between occupational abilities and AI capabilities. Eloundou beta measures potential task-time savings with LLMs and complementary software, using GPT-4 or human ratings as alternatives. Frey–Osborne estimates computerisation susceptibility under an older and broader automation framework. Their different definitions and vintages help explain disagreement. Comparing percentile ranks makes their ordering comparable, while preserving those conceptual differences. [Source definitions](Challenge-Project-Overview.md), [rank methods](data/datasets/processed/correlation_sensitivity_appendix.md).

For the 663 occupations, Spearman rank correlation between AIOE and Eloundou beta is 0.863 with GPT-4 labels and 0.867 with human labels. A correlation near +1 means similar ordering. Frey–Osborne correlates negatively with AIOE (−0.368) and Eloundou beta (−0.267 GPT-4, −0.340 human), meaning higher rankings in one tend to accompany lower rankings in the other. Those relationships concern rankings rather than predictive validity against job losses. The beta qualification matters. AIOE's correlation with Eloundou alpha is 0.429 for GPT-4 labels and 0.745 for human labels. [Correlation results](data/datasets/processed/pairwise_correlations.csv).

The location of peak disagreement also depends on how exposure is defined. Averaging all three indices puts the peak in the fourth quintile. Using the two modern measures puts it in the highest quintile. Advisers should avoid describing a universal exposure level where all measures become reliable. [Calibration](data/datasets/processed/agreement_calibration.md).

## What a career adviser can say

Clinical and Counseling Psychologists illustrate how an average can hide disagreement. AIOE places them at the 98.87th percentile, while Frey–Osborne places them at the 3.54th. Eloundou beta places them at the 58.75th with GPT-4 labels and 83.56th with human labels. The project assigns a High consensus tier and a contested flag under either label source. An adviser could say, “These measures see different kinds of change in your occupation. Let's examine which of your tasks involve abilities or text work that AI may affect, alongside the responsibilities and relationships your role requires.” [Occupation profiles](occupation_case_studies.md).

Credit Authorizers, Checkers, and Clerks provide a comparison where the measures agree. Their ranks are 98.34, 93.44, 93.51, and 91.03 across AIOE, Frey–Osborne, GPT-4 beta, and human beta. They receive a Very High tier and an agreed flag under either label source. Agreement supports a consistent task-exposure discussion, while leaving actual adoption and employment outcomes unresolved. [Consensus data](data/datasets/processed/consensus_tiers.csv).

The consensus averages three component ranks with equal weight. Its tiers use fixed boundaries of 0.25, 0.50, and 0.75. Changing the Eloundou label source changes 73 occupations' tiers, about 11%. The contested flag identifies rank gaps above 64.687 percentile points, the pooled 75th-percentile threshold. This screening rule expresses relative disagreement and has no probability interpretation. Present both the tier and the component ranks. [Tier methods](data/datasets/processed/tier_method_note.md), [flag validation](data/datasets/processed/agreement_confidence_validation.md).

## What modeling adds

The team predicted the size of index disagreement from 40 grouped O*NET features. Disagreement means the largest gap among the three component ranks. The saved split contains 530 training and 133 test occupations. Random Forest explains about 36% of variation in disagreement on the test set, compared with about 20% for ridge regression. Forest test R² is 0.360 for GPT-4 labels and 0.364 for human labels. Its RMSE is about 17 percentile-rank points. Substantial variation remains unexplained. Restricting to the 650 occupations with complete features gives forest R² of 0.370 and 0.375. [Model comparison](data/datasets/processed/task19_model_comparison.csv).

Task 20's [held-out permutation analysis](data/datasets/processed/task20_validation.md) is now published. Ability_verbal leads on the full sample across the tested seeds and both label sources. Staneisha's interpretation review remains pending. Correlated features can share importance, and AIOE already incorporates O*NET abilities. A feature's importance cannot establish why AI changes work; these checks use one saved split. The held-out/CV gap also leaves uncertainty about generalization. [Model methods](data/datasets/processed/task19_random_forest.md).

## Implication for swytch

Display the named source, its definition and vintage, the component ranks, and a visible disagreement flag alongside a consensus tier. Explain label sensitivity when it changes a profile's tier. For occupations outside the common sample, show the coverage limitation. Use the result to begin a conversation about tasks and skills, then consider the person's context and current labor-market evidence before giving career advice. Occupation-code mapping, complete-case selection, and the 13 occupations with largely missing O*NET ratings limit generalization. The project evaluates agreement and disagreement among measures. **Exposure is not predicted job loss.**
