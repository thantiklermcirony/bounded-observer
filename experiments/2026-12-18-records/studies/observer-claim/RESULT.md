# A pooled pass can hide individual failures

[Overview](README.md) · [Scoring rule](CLAIM.md)

## Reported historical results

The original secondary analysis reported 18 participants and 96 planned trials each. The score was 0.254 in the screened file and 0.265 before screening. The shuffled comparison was approximately 1.00. The forecast favouring a loss missed. These are archived figures. The replay instructions are provided so that readers with source access can check them.

**[F] Deterministic shared reading.** A positive ratio with positive denominator requires a positive numerator. Since each summand is the smaller of two nonnegative counts, at least one person-delay stratum contained both disagreement directions. That is enough against the strict model. The test cannot separate response slips from changes in criteria, additional cues or other explanations.

## Post hoc checks

- Nine of 18 people answered the two questions alike on at least 90% of trials. Four always did. The first nine scored about 0.03 together. Removing them gave about 0.59 among the others. That exclusion was chosen after seeing answers. It cannot replace the pooled verdict.
- A reported 10,000-draw bootstrap of participants gave a central 95% range of about 0.09 to 0.45 and about 70% of scores below 0.30. Resampling a small set of people does not account for changes of task or apparatus.
- The original exploratory comparison found that, for 13 of the 14 people with unequal classification contrasts, the agency answer distinguished actual controllers better. The contrast is the yes rate on self-controlled trials minus that on computer-controlled trials. Different thresholds alone can influence it. The [diagnostic script](attack.py) also compares the synchrony response with an interpolated rating curve. These are descriptive, data-selected checks.

## Numerical checks for this edition

[check.py](check.py) constructs an example with four artificial participants. One has both disagreements at their expected counts under independence. Three give identical answers. With equal expected counts the pooled score is 0.25, a pass. The script also tests loss and intermediate verdicts, repeated rows and output privacy.

[power.py](power.py) simulates 36 independent participant-delay strata of 48 trials each, with 4,000 runs per setting. Under its particular shared Gaussian reading, 2% and 5% independent answer flips gave median scores 0.14 and 0.31. At correlation 0.6 with 2% flips, the two-reading simulation lost in 99.9% of runs. At correlation 0.95 it passed in 64.8%. Those rates depend on the simulated thresholds and noise. The two delays of one real person need not be independent.
