# Samarth Mathur — presenting notes

Read the simplified explanation first, then rehearse the script. The script appears in the deck's speaker notes too.

## Slide 2

### Understand your part

Think of three measuring tools, each asking a different question about the same job. A percentile describes where a job sits compared with the other jobs. 663 is a count of occupations, not workers. Code crosswalks help connect older job codes to newer codes.

### Read-aloud script

These measures cover related but different ideas. AIOE connects job abilities with AI capabilities. Eloundou beta considers task-time savings from language models and related software. Frey–Osborne comes from an older framework for broader computerisation. We harmonized occupation codes into the 2018 SOC system. We merged 798 occupations, and 663 had all scores needed for comparison. We compare percentile ranks because the original scales differ. Each occupation has equal weight. The 135 excluded occupations have insufficient coverage, so we leave their consensus tier blank.

### Evidence

Challenge-Project-Overview.md; data/datasets/processed/agreement_sample_definition.md

## Slide 3

### Understand your part

Plus one means the rankings line up. Zero means little rank association. Negative means they tend to order jobs in opposite directions. 0.86 is strong agreement about ordering. It is not 86 percent prediction accuracy. GPT-4 and human are alternative ratings of the Eloundou measure.

### Read-aloud script

The two modern measures broadly agree when we use Eloundou beta. Their correlations with AIOE are about 0.86 under either label source. A correlation close to plus one means similar ordering. The negative values involving Frey–Osborne mean its ordering tends to run in the opposite direction. That is consistent with the measures using different definitions and vintages. The result also depends on the Eloundou variant. For alpha, the AIOE correlation is 0.429 with GPT-4 labels and 0.745 with human labels. Switching beta label sources changes the consensus tier for 73 occupations. An average tier can hide meaningful differences.

### Evidence

data/datasets/processed/pairwise_correlations.csv; tier_method_note.md

## Slide 4

### Understand your part

The average can hide a large spread. Psychologists show that clearly. Contested means the indices are far apart, without proving that one is wrong. Agreed means the spread is smaller under our chosen rule. Neither label is a confidence probability.

### Read-aloud script

Psychologists make the issue concrete. AIOE places them near the top, at percentile 98.87, while Frey–Osborne places them near the bottom, at 3.54. Eloundou beta falls between those values and changes with the label source. The average gives a High tier, but the disagreement flag is contested. The flag screens for a rank gap above about 64.7 percentile points. It is an analyst-selected screening threshold. Credit Authorizers, Checkers, and Clerks provide a comparison. All four ranks are above 91, and the tier is Very High with an agreed flag. Even agreement leaves actual employment outcomes unresolved. Elizabeth will explain whether job characteristics help predict these disagreements.

### Evidence

occupation_case_studies.md; data/datasets/processed/agreement_confidence_validation.md
