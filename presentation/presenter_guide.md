# Presenter guide

Suggested speaking split for the four fellows. Julie Young is the challenge advisor. Plan about 10–12 minutes, then adjust after rehearsal. The timing is a planning assumption. Task 20 results await Staneisha’s review.


| Presenter | Slides | Suggested time |

| --- | --- | --- |

| Eniola Akinpelumi | 1, 7–8 | 3 minutes |

| Samarth Mathur | 2–4 | 4 minutes |

| Elizabeth Gorman | 5 | 2 minutes |

| Staneisha Chambers | 6 | 1–2 minutes |


## Slide 1 — Eniola Akinpelumi


### Read-aloud script


Our project asks whether different AI-risk measures tell the same story about occupations. We compared their rankings and then modeled where they disagree. For swytch.careers, the practical question is how much trust a career adviser should place in one number. Our main finding is that the answer depends on which measure produced it. Exposure is not predicted job loss. Samarth will explain what we compared.


### Simplified explanation


Your job is to introduce the question. Exposure means work may be affected by AI. It does not give a person a chance of losing a job. The project compares occupation rankings. Hand over to Samarth.


### Evidence


milestone3_findings_memo.md


## Slide 2 — Samarth Mathur


### Read-aloud script


These measures cover related but different ideas. AIOE connects job abilities with AI capabilities. Eloundou beta considers task-time savings from language models and related software. Frey–Osborne comes from an older framework for broader computerisation. We harmonized occupation codes into the 2018 SOC system. We merged 798 occupations, and 663 had all scores needed for comparison. We compare percentile ranks because the original scales differ. Each occupation has equal weight. The 135 excluded occupations have insufficient coverage, so we leave their consensus tier blank.


### Simplified explanation


Think of three measuring tools, each asking a different question about the same job. A percentile describes where a job sits compared with the other jobs. 663 is a count of occupations, not workers. Code crosswalks help connect older job codes to newer codes.


### Evidence


Challenge-Project-Overview.md; data/datasets/processed/agreement_sample_definition.md


## Slide 3 — Samarth Mathur


### Read-aloud script


The two modern measures broadly agree when we use Eloundou beta. Their correlations with AIOE are about 0.86 under either label source. A correlation close to plus one means similar ordering. The negative values involving Frey–Osborne mean its ordering tends to run in the opposite direction. That is consistent with the measures using different definitions and vintages. The result also depends on the Eloundou variant. For alpha, the AIOE correlation is 0.429 with GPT-4 labels and 0.745 with human labels. Switching beta label sources changes the consensus tier for 73 occupations. An average tier can hide meaningful differences.


### Simplified explanation


Plus one means the rankings line up. Zero means little rank association. Negative means they tend to order jobs in opposite directions. 0.86 is strong agreement about ordering. It is not 86 percent prediction accuracy. GPT-4 and human are alternative ratings of the Eloundou measure.


### Evidence


data/datasets/processed/pairwise_correlations.csv; tier_method_note.md


## Slide 4 — Samarth Mathur


### Read-aloud script


Psychologists make the issue concrete. AIOE places them near the top, at percentile 98.87, while Frey–Osborne places them near the bottom, at 3.54. Eloundou beta falls between those values and changes with the label source. The average gives a High tier, but the disagreement flag is contested. The flag screens for a rank gap above about 64.7 percentile points. It is an analyst-selected screening threshold. Credit Authorizers, Checkers, and Clerks provide a comparison. All four ranks are above 91, and the tier is Very High with an agreed flag. Even agreement leaves actual employment outcomes unresolved. Elizabeth will explain whether job characteristics help predict these disagreements.


### Simplified explanation


The average can hide a large spread. Psychologists show that clearly. Contested means the indices are far apart, without proving that one is wrong. Agreed means the spread is smaller under our chosen rule. Neither label is a confidence probability.


### Evidence


occupation_case_studies.md; data/datasets/processed/agreement_confidence_validation.md


## Slide 5 — Elizabeth Gorman


### Read-aloud script


We defined disagreement as the gap between the highest and lowest of the three component ranks. We used 40 grouped O*NET features to predict that gap. We trained on 530 occupations and evaluated on 133 held-out occupations. Tuning and imputation used training data. The forest explains about 36 percent of the variation in test disagreement, compared with about 20 percent for ridge. Its typical error, measured by RMSE, is about 17 percentile-rank points. Removing the 13 occupations with largely missing features gives forest R-squared around 0.37 to 0.38. These results leave substantial disagreement unexplained. Cross-validation scores were higher than test scores, and that gap needs cautious interpretation. Staneisha will explain the remaining validation.


### Simplified explanation


The model predicts how far apart the indices are for a job. It does not predict job loss. R-squared of 0.36 means it explains roughly 36 percent of the variation in this test set. Held-out means those occupations were kept out of training. RMSE gives the size of prediction errors in the target units.


### Evidence


data/datasets/processed/task19_model_comparison.csv; task19_random_forest.md


## Slide 6 — Staneisha Chambers


### Read-aloud script


The next question is whether the same job characteristics consistently help the model predict disagreement. Permutation importance checks this by shuffling one feature at a time in the test set. If prediction quality drops, the feature contains useful information for that model. We also need to compare random seeds and GPT-4 versus human targets. My feature-level results remain pending review and publication, so this presentation does not name a verified leading feature. Related features can share importance. Also, AIOE already uses O*NET abilities, which means shared inputs can contribute to the association. These checks can support predictive interpretation, while causal claims require other evidence. Eniola will close with what this means for swytch.


### Simplified explanation


Imagine mixing up one column of job information. If the model becomes worse, that column helped it. A seed controls the model’s random choices. We check several seeds to see whether the finding repeats. Avoid naming a top feature until the reviewed results are available.


### Evidence


GitHub issue #36; milestone3_handoff_plan.md. Task 20 work is excluded from this release at Eniola’s request.


## Slide 7 — Eniola Akinpelumi


### Read-aloud script


For swytch, we recommend showing the source of a score, its definition, and the component rankings alongside the consensus tier. When the measures disagree, make that visible. When changing labels changes the tier, explain that sensitivity. For missing occupations, show the coverage gap. An adviser speaking with a psychologist could say that the measures capture different kinds of change and then discuss the person’s actual tasks and responsibilities. A high exposure rank alone cannot determine whether someone should leave a career. Exposure is not predicted job loss.


### Simplified explanation


Your closing message is that a score starts a conversation. The source tells us what it measures. The spread shows whether other measures agree. Connect the result to the person’s work before giving career advice.


### Evidence


milestone3_findings_memo.md


## Slide 8 — Eniola Akinpelumi


### Read-aloud script


The repository includes an ordered runner that starts with the bundled raw source snapshots and rebuilds the analysis through the baseline and forest models. The verification report records the environment, commands, and comparison checks. This uses the included historical source files. Fresh downloads from the publishers can change over time and require a separate provenance check. Task 20 remains outside this release pending Staneisha’s review, and the optional Task 21 comparison is deferred. These boundaries are visible in the repository and findings memo. Thank you. We welcome questions about how swytch could communicate these results.


### Simplified explanation


Reproducible means another person can run the same steps with the same inputs and check the results. We preserve the historical input versions. Task 20 remains a team follow-up. Check the verification report before describing the exact run status.


### Evidence


reproducibility_report.md; PORTFOLIO-GUIDE.md