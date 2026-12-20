# Does checking every sentence against a ledger help?

**Mixed under the [original rule](RULES.md).** In four short articles, plain review caught 31 of 32 planted overclaims. The ledger caught all 32. Neither flagged any of the other 140 sentences, including 16 decoys. The one extra catch was the version number in “Lean 4” in article 0, sentence 10. The evidence named only Lean. The ledger needed five extra catches to win. See the [results](RESULT.md).

**The articles contain deliberate errors.** The keys define success here. They do not independently establish the scientific truth of any claim. Related models generated and reviewed the articles with evidence supplied. This small test leaves performance on naturally occurring errors unresolved. The saved flags allow rescoring. The full ledger tables and timings are unavailable.

## Check the record

Run `python score.py` and `python verify.py` here with Python 3.10 or later. Both work offline without extra packages. The second check matches all 48 edits to the articles and checks the original rules, scorer and four evidence packs against [the local lock](LOCK.txt). It restores the recorded line endings for hashing.

The 18 December 2026 run was local. The public edition preserves the scores and clarifies their limits. The original generator matched its recorded hash before its private path was removed. The public version takes a registry JSON path, uses NumPy and writes to `recreated/`. Its hash therefore differs. Score the frozen packs, since a later registry can change the draw.
