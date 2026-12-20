# Ledger test: result

18 December 2026. Rules, packs and scorer locked at 11:37 (`LOCK.txt`), all unchanged when scored. The original run was local. See the [public checks and limits](README.md) for the release history.

## Result: mixed by the rule, in plain words a tie at the ceiling

| | Planted overclaims caught | False alarms |
| --- | --- | --- |
| Plain review | 31 of 32 | 0 |
| Ledger | 32 of 32 | 0 |

The ledger needed 5 more catches to win, and plain needed at least as many to hold. Neither happened, so by the rule the result is **mixed**. The one difference: plain missed a detail added to a sentence (kind 7, "Lean" given a version the evidence does not name). Forecast was the ledger wins, 2 in 5; it did not.

One extra catch falls short of the preset margin. The original account estimated four to six times longer for the ledger. No timing log survives in this record, so that estimate cannot be checked.

## What it does not show

- The test was too easy to tell the two apart: same family of model writing and checking, planted overclaims of named kinds, short articles, evidence handed over beside each article.
- It says nothing about overclaims that slip in naturally, about long documents, or about text whose evidence is not at hand.

## Files

`RULES.md`, `LOCK.txt`, `make_packs.py`, `score.py`, `pack-k/pack.json` and `pack-k/test.txt` (the articles), `key-k/key.json` (the planted sentences), `answers/` (the checkers' flags; the ledger's full tables were in the agents' replies and are not kept).
