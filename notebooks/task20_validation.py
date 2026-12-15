"""Held-out permutation importance across model seeds and target labels."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.impute import SimpleImputer
from sklearn.inspection import permutation_importance
from sklearn.metrics import r2_score
from sklearn.pipeline import make_pipeline

from task19_random_forest import DATA, ROOT, TARGETS, load

SEEDS = (42, 7, 2026)
REPEATS = 20


def main():
    table, features = load()
    settings = pd.read_csv(DATA / 'task19_rf_best_params.csv')
    rows, scores = [], []
    for sample in ('all_663', 'complete_650'):
        data = table if sample == 'all_663' else table[~table.rating_features_missing]
        train, test = data[data.split == 'train'], data[data.split == 'test']
        for label, target in TARGETS.items():
            config = settings[(settings.target == label) & (settings['sample'] == sample)].iloc[0]
            max_features = config.max_features
            if max_features != 'sqrt':
                max_features = float(max_features)
            for seed in SEEDS:
                model = make_pipeline(SimpleImputer(strategy='median'), RandomForestRegressor(
                    n_estimators=int(config.n_estimators), max_features=max_features,
                    min_samples_leaf=int(config.min_samples_leaf), random_state=seed, n_jobs=1))
                model.fit(train[features], train[target])
                score = r2_score(test[target], model.predict(test[features]))
                scores.append(dict(sample=sample, target=label, seed=seed, test_r2=score))
                importance = permutation_importance(model, test[features], test[target],
                    scoring='r2', n_repeats=REPEATS, random_state=seed, n_jobs=1)
                for feature, values in zip(features, importance.importances):
                    for repeat, value in enumerate(values):
                        rows.append(dict(sample=sample, target=label, seed=seed,
                                         feature=feature, repeat=repeat, r2_decrease=value))
                print(f'{sample} {label} seed={seed} R2={score:.6f}', flush=True)
    values = pd.DataFrame(rows)
    scores = pd.DataFrame(scores)
    assert len(values) == 2 * 2 * len(SEEDS) * len(features) * REPEATS
    assert values.r2_decrease.notna().all() and scores.test_r2.notna().all()
    values.to_csv(DATA / 'task20_permutation_importance.csv', index=False, float_format='%.8f')
    scores.to_csv(DATA / 'task20_seed_scores.csv', index=False, float_format='%.8f')
    summary = values.groupby(['sample', 'target', 'seed', 'feature']).r2_decrease.mean().reset_index()
    summary['rank'] = summary.groupby(['sample', 'target', 'seed']).r2_decrease.rank(ascending=False)
    summary.to_csv(DATA / 'task20_importance_summary.csv', index=False, float_format='%.8f')
    fig, axes = plt.subplots(1, 2, figsize=(13, 6))
    for ax, label in zip(axes, TARGETS):
        subset = summary[(summary['sample'] == 'all_663') & (summary.target == label)]
        grouped = subset.groupby('feature').r2_decrease.agg(['mean', 'min', 'max']).nlargest(8, 'mean').sort_values('mean')
        ax.barh(grouped.index, grouped['mean'], color='#154D71')
        ax.errorbar(grouped['mean'], grouped.index,
                    xerr=[grouped['mean']-grouped['min'], grouped['max']-grouped['mean']],
                    fmt='none', color='#BC592B', capsize=3)
        ax.axvline(0, color='gray', linewidth=.8)
        ax.set(title=f'{label} labels, 133 test occupations', xlabel='Decrease in test R² after shuffling')
    fig.tight_layout()
    fig.savefig(ROOT / 'figures/task20_importance.png', dpi=180)
    note = '''# Task 20 validation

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

'''
    for sample in ('all_663', 'complete_650'):
        for label in TARGETS:
            sub = summary[(summary['sample'] == sample) & (summary.target == label)]
            top = sub.groupby('feature').r2_decrease.mean().nlargest(5)
            sc = scores[(scores['sample'] == sample) & (scores.target == label)].test_r2
            note += f'### {sample}, {label}\n\nR² across seeds ranges from {sc.min():.3f} to {sc.max():.3f}. Mean importance leaders\n\n'
            for feature, value in top.items():
                ranks = sub[sub.feature == feature]['rank']
                note += f'- {feature}, mean R² decrease {value:.3f}, rank {ranks.min():g}–{ranks.max():g} across seeds.\n'
            note += '\n'
    (DATA / 'task20_validation.md').write_text(note)


if __name__ == '__main__':
    main()
