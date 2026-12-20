# Did I cause it? Did it happen immediately?

18 December 2026 · Secondary analysis

**The pooled score passed. The strict individual prediction failed.** The same data can support both statements because the score lets participants who answer both questions alike outweigh those who disagree in both directions.

| Question | What would count against it? | Status |
|---|---|---|
| Does a single ordered reading with two fixed thresholds determine both answers for everyone, without slips? | Both disagreement directions in one person under one adapted delay | **[F] Deterministic shared reading.** The positive score implies at least one such case. |
| Was the less common disagreement rare overall? | The local rule called a score above 0.45 a loss, below 0.30 a pass and all other values undecided. | Reported **0.254** after screening and **0.265** before. Both pass that rule. |

[Model and rule](CLAIM.md) · [Result and sensitivity](RESULT.md)

The mathematical statement about ordered records supplies motivation. A psychological model needs separate assumptions. Even perfect agreement could arise if a participant simply repeated their first answer.

## Reproduce

With Python 3 and NumPy, run from this directory. The checks use synthetic data only.

```sh
python -I -B check.py
python -I -B power.py
```

The historical aggregates are transcribed from the accompanying research record. No human records were bundled or reanalysed in this public edition. For an independent replay, obtain the [Sugano dataset](https://doi.org/10.6084/m9.figshare.12607697) under the source terms. Extract `afterScreening_18pps.csv` and `beforeScreening_18pps.csv` to a private folder, then run the following. Compare source coding to the [article](https://doi.org/10.3389/fpsyg.2021.580441).

```sh
python -I -B score.py /path/to/private/folder
python -I -B attack.py /path/to/private/folder
```

[Original hashes](ORIGINAL_LOCK.txt) matched all three local originals. Timestamps are self-recorded. They do not independently establish when anyone saw the data. The hashes refer to those originals. The public notes give the scientific content without personal material. Scoring output is aggregated, and the diagnostic script skips invalid binary responses. The empirical scoring scripts were outside the original hash list. None of these records is a public preregistration.
