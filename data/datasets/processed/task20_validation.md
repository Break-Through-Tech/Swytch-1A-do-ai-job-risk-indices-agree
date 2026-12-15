# Task 20 validation

Computed by Eniola with Codex assistance to complete the required validation.

The Task 18 split stays fixed. Task 19 settings stay fixed for each sample and
label source. Seeds 42, 7 and 2026 vary forest randomness and permutation
randomness together. Each feature receives 20 held-out permutations per seed.
The scoring metric is decrease in R². Positive values indicate predictive
information. Negative values indicate that shuffling improved the score.
Error bars span seed means and are descriptive, without confidence-interval
coverage. Both the 663-occupation and 650-complete-feature samples are checked.

This evaluates sensitivity to randomness and labels within the saved split.
It does not assess stability across alternative splits. Test data are used for
diagnostics after model selection. These diagnostics must not guide retuning.
Correlated features can share or mask importance. AIOE already uses O*NET
abilities, so predictive associations partly reflect shared measurement inputs.
The 13 occupations with Job Zone only remain a coverage limitation. Importance
cannot establish causation or predict job loss.

## Results

### all_663, gpt4

R² across seeds ranges from 0.340 to 0.360. Mean importance leaders

- ability_verbal, mean R² decrease 0.094, rank 1–1 across seeds.
- skill_systems_problem_solving, mean R² decrease 0.045, rank 2–2 across seeds.
- skill_communication, mean R² decrease 0.032, rank 3–4 across seeds.
- ability_reasoning_creativity, mean R² decrease 0.029, rank 4–5 across seeds.
- job_zone_preparation, mean R² decrease 0.026, rank 3–5 across seeds.

### all_663, human

R² across seeds ranges from 0.356 to 0.364. Mean importance leaders

- ability_verbal, mean R² decrease 0.073, rank 1–1 across seeds.
- skill_communication, mean R² decrease 0.032, rank 2–3 across seeds.
- skill_systems_problem_solving, mean R² decrease 0.031, rank 2–3 across seeds.
- ability_reasoning_creativity, mean R² decrease 0.022, rank 4–4 across seeds.
- job_zone_preparation, mean R² decrease 0.013, rank 5–5 across seeds.

### complete_650, gpt4

R² across seeds ranges from 0.370 to 0.381. Mean importance leaders

- ability_verbal, mean R² decrease 0.045, rank 1–2 across seeds.
- ability_reasoning_creativity, mean R² decrease 0.038, rank 1–2 across seeds.
- skill_communication, mean R² decrease 0.029, rank 3–3 across seeds.
- skill_systems_problem_solving, mean R² decrease 0.023, rank 4–4 across seeds.
- job_zone_preparation, mean R² decrease 0.013, rank 5–5 across seeds.

### complete_650, human

R² across seeds ranges from 0.367 to 0.375. Mean importance leaders

- ability_verbal, mean R² decrease 0.050, rank 1–2 across seeds.
- skill_communication, mean R² decrease 0.042, rank 1–4 across seeds.
- ability_reasoning_creativity, mean R² decrease 0.038, rank 2–3 across seeds.
- skill_systems_problem_solving, mean R² decrease 0.030, rank 3–5 across seeds.
- activity_information_processing, mean R² decrease 0.016, rank 4–5 across seeds.

