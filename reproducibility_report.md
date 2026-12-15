# Reproducibility verification

December 8, 2026: the raw-source pipeline was verified through Task 19. The Task 20 release and its separate verification are recorded below.

## Inputs and environment

The run began from source commit `ecf6f9a` with the new ordered runner. A separate copy at `/tmp/swytch-raw-verification` excluded Git metadata, environments and caches. Before execution, all `data/datasets/processed/` files, all figures, and the derived `data/datasets/eloundou_6digit.csv` were removed. The run retained the historical source CSVs/workbooks and grouping configuration. `data/source_sha256.csv` records SHA-256 values for all retained source files.

This verifies rebuilding from the included raw/source snapshots. It does not verify fresh retrieval from publishers or that their current downloads retain the same versions. The Frey–Osborne input is the team's curated extract. Source descriptions and retrieval links remain in `Challenge-Project-Overview.md` and `data/DATA-DICTIONARY.md`.

Python 3.12 ran in an isolated environment. `requirements-lock.txt` records the exact analysis environment, including pandas 2.3.3, scikit-learn 1.9.1, scipy 1.18.1, matplotlib 3.11.2 and openpyxl 3.1.5. The lock records the tested macOS environment. Other operating systems may need platform-specific dependency resolution.

## Execution

From a fresh clone, install `requirements-lock.txt`, then run `python notebooks/reproduce.py`. The runner uses clean notebook kernels bound to the invoking Python interpreter, with explicit kernel cleanup, and stops on an error. Outputs overwrite derived artifacts within that checkout.

The verification executed the crosswalk-cleaning prerequisite, Tasks 2, 4, 5 O*NET preparation, 6.1, 6.5, 7, 8, 9, 10, 11, 12, 13, 14, 15, exploratory 16, divergence-target 16, grouped-features 17, baseline 18 and forest 19. The forest step includes all training-only hyperparameter searches and nested cross-validation for both targets and both missing-feature treatments.

The earlier run guide omitted `cleaning_crosswalk.ipynb` before Task 4. The runner now includes it. An initial runner attempt stopped before analysis because of duplicate kernel arguments. That call was corrected. The clean-source sequence restarted successfully. The final kernel cleanup was also checked with Task 15.

## Checks

The rebuilt merged table, common comparison sample, pairwise correlations, consensus tiers, divergence targets, grouped features, modeling table, and baseline results match committed CSVs with pandas structural/type checks and numeric tolerance of relative 1e-6, absolute 1e-8. Sample counts remain 798 merged, 663 comparable, 650 with complete features, and 530/133 train/test for the main models.

All 16 model-comparison rows, all four forest parameter rows, and the generated forest report reproduced. Numeric CSV comparisons used relative tolerance 1e-6 and absolute tolerance 1e-8. The four forest test R² values are 0.359656, 0.364316, 0.369901 and 0.375260 for GPT-4/main, human/main, GPT-4/complete features and human/complete features. All four full nested-CV searches completed. The ordered run exited successfully. A trailing Task 20 placeholder in the verification copy explicitly skipped execution after the user excluded that work. The released runner ends at Task 19.

The [execution log](verification_pipeline.log) preserves the run through Task 19. The checks confirm that the reported metrics reproduce from the bundled source snapshots.

The presentation contains eight editable slides. All slides rendered for visual inspection, the cover and overflow issues were repaired, and the final package integrity check passed. All eight notes sections contain both a read-aloud script and a simplified guide. The individual presenter files reproduce those notes. Native PowerPoint playback was not tested. Font rendering depends on the template's Plus Jakarta Sans being installed.

## Remaining work

Optional Task 21 is deferred. Historical exploration notebooks outside the documented sequence were omitted from the reproduction run. Staneisha's review of Task 20 interpretation remains open.

## Task 20 release verification, December 14, 2026

The Task 20 script refits the four Task 19 configurations with unchanged saved hyperparameters on the Task 18 split. It checks three forest/permutation seeds, two label sources and both feature-coverage samples. Each feature receives 20 held-out shuffles per seed. The script asserts the expected row count and finite results. The generated CSVs, chart and [validation note](data/datasets/processed/task20_validation.md) were compared with the prior local preparation. This is a separate Task 20 run on the committed modeling table, not a second raw-source rebuild. The ordered runner now includes Task 20 for future full rebuilds. Its rankings are conditional on the saved split and do not establish causal effects or job-loss predictions.
