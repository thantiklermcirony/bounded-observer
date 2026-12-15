# Gap test protocol: does the same knockdown preserve the distance between two cell lines?

Frozen on 14 December 2026 (Sydney), before any knockdown cell was read for this test.

## 1. Claim under test

(a) Invertible common operator. If knockdown a acts on cell states in Jurkat and in HepG2 as the same
    invertible affine map, the Hilbert projective distance between the two lines' records is unchanged:
    d_H(P_J(a), P_H(a)) = d_H(P_J(0), P_H(0)).
(b) Common positive channel (a mixture of such maps). The distance cannot grow (Birkhoff):
    d_H(P_J(a), P_H(a)) <= d_H(P_J(0), P_H(0)).
(c) The effect must be specific. Different knockdowns in the two lines carry no such guarantee, so
    mismatched pairs are the control that shows whether the test could have failed.

## 2. Data

GEO GSE264667 (Nadig 2025), raw single-cell counts, CRISPRi, one harvest: Jurkat (262,956 cells) and
HepG2 (145,473 cells). Controls are the cells labelled non-targeting (Jurkat 12,013; HepG2 4,976).
Knockdowns are the 521 open knockdowns listed in crossline_open_half.csv (at least 40 cells in each line).
The 555 sealed knockdowns are not read.

Already seen before this freeze: the mean effects of the open knockdowns in flat terms (cosines, size
factors). Not computed for any knockdown before this freeze: any covariance, record or gap.

## 3. Coordinates

- Per cell: counts divided by the cell's total, times 10,000, then log(1 + x). Genes: the 6,686 genes
  measured in both lines that are not themselves eligible knockdown targets.
- Subspace: the top 16 eigenvectors of the pooled control covariance S = (S_J + S_H) / 2, where S_k is the
  covariance of line k's control cells about that line's own control mean. Control cells only.
  Primary dimension d = 8 (the first eight axes); d = 4 and d = 16 are sensitivity runs.
- A cell's coordinates x are its uncentred projections on these axes. Both lines share one coordinate
  system, so their mean positions differ.

## 4. Records and rulers

- Record of a group of n cells: P = (1/n) * sum of z z^T over its cells, with z = (x, 1). P is a
  (d+1) x (d+1) positive matrix holding the group's mean and spread. A common affine map x -> g x + b on
  the cells acts on P by congruence; a mixture of such maps acts on P as a positive linear channel.
- Curved ruler (primary): d_H(P, Q) = log(lambda_max / lambda_min) of P^-1 Q.
- Flat ruler (benchmark): Euclidean distance between the two groups' mean vectors in the same subspace.
- A knockdown with more than 400 cells in a line is randomly subsampled to 400 cells (seed 20261214).

## 5. Size-matched control gap

Small groups inflate the gap by themselves. For a pair of groups with n_J and n_H cells, the reference is
the gap between random control subsets of exactly those sizes: B = 400 draws without replacement.
G is the log gap of the two knockdown groups and G0_1..G0_B the log gaps of the control subsets.
  z     = (G - mean(G0)) / sd(G0)
  p_up  = (1 + number of G0 >= G) / (B + 1)      p_low = (1 + number of G0 <= G) / (B + 1)
  two-sided p = min(1, 2 * min(p_up, p_low))
Under claim (a), with knockdown cells an affine image of control-state cells, G has exactly the
distribution of G0.

## 6. Pairs

- Matched: the same knockdown in both lines (521 pairs).
- Strength-matched mismatches (8 per knockdown a): the Jurkat cells of a against the HepG2 cells of the 4
  knockdowns nearest to a in HepG2 shift size (ranks -2, -1, +1, +2; at the ends the nearest 4), and the
  HepG2 cells of a against the Jurkat cells of the 4 nearest to a in Jurkat shift size. Shift size is the
  Mahalanobis distance of the knockdown's mean from the control mean in the d = 8 subspace, with that
  line's control covariance.
- Shuffled: two random derangements of the 521 (reported, not decisive).

## 7. Instrument checks, on control cells only, before any knockdown cell is read

I1. Calibration. 2,605 pseudo-pairs of control subsets with the open knockdowns' sizes (5 per knockdown),
    drawn apart from the reference draws: the share with p_up < 0.05 and the share with two-sided
    p < 0.05 must each lie between 3% and 7%, for both rulers.
I2. Exactness. One random affine map applied to both subsets leaves the curved z unchanged to rounding
    error, and a random mixture of congruences never increases d_H (2,000 random matrix cases).
I3. Power. Line-specific shifts of 0.25, 0.5 and 1 control SD, and line-specific linear maps, are applied
    to control subsets: detection rates are reported for both rulers. No threshold.
If I1 or I2 fails, the code is fixed before any knockdown cell is read. If it cannot be fixed the test is
NOT EVALUABLE.

## 8. Decision rule (primary analysis: d = 8, all 521 open knockdowns)

Q1 The law. Non-expansion holds if the share of matched knockdowns with p_up < 0.05 on the curved ruler
   is at most 8%. Exact invariance holds if the share with two-sided p < 0.05 is at most 8%; it is
   reported separately and tells an invertible operator from a contracting channel.
Q2 Specific. AUC_H is the probability that a matched pair's z is below the z of one of its
   strength-matched mismatches. Q2 passes if AUC_H >= 0.55 and the one-sided permutation p < 0.01
   (the matched z is exchanged at random with its 8 mismatches, 10,000 permutations).
Q3 Curved beats flat. AUC_E is the same quantity on the flat ruler. Q3 passes if AUC_H - AUC_E > 0 and its
   paired bootstrap 95% interval (2,000 resamples of knockdowns) excludes 0.

Verdict
- SUPPORTED: Q1 (non-expansion), Q2 and Q3 all pass.
- NOT SUPPORTED: any of them fails. The failing questions are named.
- NO POWER, a sub-case of not supported: Q2 fails and the strength-matched mismatches themselves show
  two-sided p < 0.05 in at most 8% of pairs. The data could not have shown a difference.

## 9. Reported alongside, not decisive

d = 4 and d = 16; the affine-invariant Riemannian distance; spread-only records (covariance without the
mean); coordinates with sequencing depth regressed out (per gene, on log10 of the cell's total counts,
slopes from control cells of that line, subspace recomputed); the knockdowns that visibly move both lines
(within-line p < 0.05 against size-matched control subsets); shuffled pairs; the plain ratio of gaps with
the full control groups as the denominator; the correlation of z with the knockdown's change in depth.

## 10. Rules

One run. Errors found before knockdown cells are read may be fixed. Anything changed after that is
reported as a deviation beside the first result. A pass here is not confirmation: the 555 sealed
knockdowns are the confirmation set and stay closed until asked for. Two cell lines, one dataset and one
harvest day limit any conclusion.
