# Amendment 1 to atlas_transfer_protocol.md

Written on 14 December 2026 after the instrument checks on control cells and before any knockdown value
was computed for either arena. The protocol file itself is unchanged
(SHA-256 099bde76862d51fec59e02467f2aedd81cb469f1b994bd269a33a67c49dc0d95).

What the control-cell checks showed about arena B (every gene by itself):
- IB1 passed (AUC 0.498 raw, 0.497 own-frame on control pseudo-knockdowns).
- IB2: a planted signal gave the own-frame similarity the same advantage over the raw one whether it was
  planted "the same in each line's own units" or "the same in raw units" (+0.02 to +0.05 in both cases).
  Dividing by the control spread also weights each gene by its noise, and that alone gives the advantage.
- IB3: scoring each line's own scale against one common per-gene scale does not separate the two
  readings either (separates = False). Across genes the two lines' control spreads are nearly
  proportional: the HepG2 to Jurkat ratio runs from 0.61 to 1.09 between the 10th and 90th percentile.

Consequence, fixed before the run:
- QB2 and QB3 are still computed and reported exactly as frozen.
- A pass on QB3 will NOT be read as evidence for the own-frame reading over the flat one, because arena B
  cannot tell them apart. Arena B is reported as description only: how alike the same knockdown is across
  the lines in gene space, with no PCA.
- Arena A is the only arena that can separate the readings. There the two frames differ by up to 13-fold
  in spread, and the control-cell checks showed each statistic flags the other reading's truth
  (61% and 48% of pairs at 1 SD).
