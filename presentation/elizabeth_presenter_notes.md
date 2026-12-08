# Elizabeth Gorman — presenting notes

Read the simplified explanation first, then rehearse the script. The script appears in the deck's speaker notes too.

## Slide 5

### Understand your part

The model predicts how far apart the indices are for a job. It does not predict job loss. R-squared of 0.36 means it explains roughly 36 percent of the variation in this test set. Held-out means those occupations were kept out of training. RMSE gives the size of prediction errors in the target units.

### Read-aloud script

We defined disagreement as the gap between the highest and lowest of the three component ranks. We used 40 grouped O*NET features to predict that gap. We trained on 530 occupations and evaluated on 133 held-out occupations. Tuning and imputation used training data. The forest explains about 36 percent of the variation in test disagreement, compared with about 20 percent for ridge. Its typical error, measured by RMSE, is about 17 percentile-rank points. Removing the 13 occupations with largely missing features gives forest R-squared around 0.37 to 0.38. These results leave substantial disagreement unexplained. Cross-validation scores were higher than test scores, and that gap needs cautious interpretation. Staneisha will explain the remaining validation.

### Evidence

data/datasets/processed/task19_model_comparison.csv; task19_random_forest.md
