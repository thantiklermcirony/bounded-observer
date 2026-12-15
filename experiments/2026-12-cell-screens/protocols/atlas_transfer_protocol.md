# Own-frame transfer protocol: is a knockdown the same move in each cell line's own frame?

Frozen on 14 December 2026 (Melbourne), after the gap test failed and before any transported record,
own-frame shift or cross-line similarity in own-frame units was computed for any knockdown.

## 1. Claim under test (the Operator Atlas claim, sections 2 and 3 of the pasted note)

A knockdown is one operator acting at the origin of each cell line's own frame. A line's frame is set by
its untreated cells: pull back with the line's own mean and spread, apply the operator, push forward.
The pasted formula is T = M0^(-1/2) M M0^(-1/2), the perturbed record seen in the base state's own metric.
If the operator at the origin is the same in both lines, the response measured in Jurkat, carried through
the two frames, lands on the response measured in HepG2:
    x_H = mu_H + S_H^(1/2) S_J^(-1/2) (x_J - mu_J)          mu, S: control mean and covariance of a line
This is a different claim from the gap test's (the same matrix in one shared frame), which failed.

## 2. What was already seen
- The gap test on these 521 knockdowns and the same records: gap-change z, flagged shares, the medians of
  the per-line shift sizes in own units, and those sizes for ten named knockdowns.
- The first cross-line analysis (flat): same-knockdown cosine 0.14 in gene space; a plain lookup tells
  knockdowns apart.
Not computed before this freeze: any transported record; any own-frame (standardised) shift vector of a
knockdown; any cross-line similarity in own-frame units; any comparison of step sizes across the lines.

## 3. Data
GEO GSE264667, Jurkat and HepG2, as in gap_test_protocol.md. The 521 open knockdowns only. The 555 sealed
knockdowns are not read.

## 4. Arena A: eight programs, full records
Coordinates, records, cell cap (400, seed 20261214) and pairs are exactly those of gap_test_protocol.md
sections 3, 4 and 6: per-cell log(1 + counts per 10,000); the 16-axis control subspace, primary d = 8;
record P = mean of z z^T with z = (x, 1); matched pairs, the same 8 strength-matched mismatches per
knockdown, the same two derangements.

Transports, each computed from all control cells of the two lines and nothing else:
- Own-frame, as pasted (primary): L = S_H^(1/2) S_J^(-1/2), symmetric square roots.
- Geodesic (alongside): L = (S_H S_J^-1)^(1/2). It does not depend on the coordinates chosen inside the
  subspace.
- Flat copy (benchmark): L = I, the response copied across unchanged.
Each acts on a cell as x -> mu_H + L (x - mu_J), and on a record as E P E^T with E = [[L, mu_H - L mu_J], [0, 1]].

Statistics for a Jurkat group A and a HepG2 group B:
- Curved: G = log d_H(E P_J(A) E^T, P_H(B)), Hilbert distance after own-frame transport.
- Flat: G = log |delta_J(A) - delta_H(B)|, with delta the group's mean minus its line's control mean.
Reference: the same 400 control-subset draws as the gap test, of exactly the two group sizes, put through
the same transport. z, p_up, p_low and the two-sided p as in gap_test_protocol.md section 5.
If knockdown cells are control-state cells moved by one operator at each line's own origin, the curved G
has exactly the reference distribution. If they are control-state cells moved by one shared shift vector,
the flat G has exactly its reference distribution.

Instrument checks on control cells only, before any knockdown record is transported:
IA1 Calibration. 2,605 independent control pseudo-pairs of the knockdowns' sizes: the share with
    p_up < 0.05 and the share with two-sided p < 0.05 must each lie between 3% and 7%, curved and flat.
IA2 Exactness. One operator applied at each line's own origin leaves the curved z unchanged to rounding
    error; one shared shift vector leaves the flat z unchanged to rounding error.
IA3 Power, reported: unrelated shifts in the two lines; one shared matrix in the shared frame (the gap
    test's claim); one shared shift vector seen by the curved statistic; one own-frame operator seen by
    the flat statistic.
If IA1 or IA2 fails, the code is fixed before any knockdown record is transported, or the arena is
NOT EVALUABLE.

Decision rule (d = 8, all 521, own-frame transport as pasted). Same bars as the gap test.
QA1 The law. The share of matched knockdowns with curved p_up < 0.05 is at most 8%.
QA2 Specific. AUC_H, the probability that a matched pair's curved z is below that of one of its
    strength-matched mismatches, is at least 0.55, with one-sided permutation p < 0.01 (10,000 permutations).
QA3 Curved beats flat. AUC_H - AUC_E > 0 with a paired bootstrap 95% interval (2,000 resamples of
    knockdowns) that excludes 0. AUC_E is the same quantity for the flat copy and flat statistic.
Verdict for arena A
- LAW SUPPORTED: QA1, QA2 and QA3 pass.
- TRANSFER SUPPORTED, LAW NOT: QA1 fails, QA2 and QA3 pass. Own-frame transport carries the same
  knockdown across the lines better than a flat copy, but the lines still differ beyond it.
- NOT SUPPORTED: QA2 or QA3 fails.

Reported alongside, not decisive: d = 4 and 16; the geodesic transport; the Riemannian distance; spread
only; depth regressed out; the knockdowns that move both lines; random mismatches; own-frame transport
scored with the flat statistic and the flat copy scored with the curved one; and whether the size of the
step inside a line carries across the lines (Spearman correlation of the size-matched z of the within-line
step, curved and flat).

## 5. Arena B: every gene by itself, no PCA, mean shifts in gene space
For one gene a population is a point (mean, spread) in the half-plane, and the own-frame transport is
unique: divide by the line's own control spread. No axes are chosen.
- Per-cell values as in arena A, the same 6,686 genes. Controls of line k: mean m_k(g), SD s_k(g).
- Gene set: genes with a count above zero in at least 10% of control cells in both lines.
- Knockdown a in line k: mean over all its cells, ybar_k(a, g). Raw shift d_k(a, g) = ybar_k(a, g) - m_k(g).
  Own-frame shift u_k(a, g) = d_k(a, g) / s_k(g).
- Each line's shifts are centred by subtracting their average over the 521 open knockdowns.
- Similarity of Jurkat knockdown a and HepG2 knockdown b: the cosine of the two centred vectors, in raw
  units (flat) and in own-frame units.
- AUC: the probability that a matched pair is more similar than one of its 8 strength-matched mismatches
  (the same partners as arena A).
QB2 Specific. AUC_own >= 0.55 with one-sided permutation p < 0.01.
QB3 Own frame beats raw. AUC_own - AUC_raw > 0 with a paired bootstrap 95% interval that excludes 0.
Verdict for arena B: OWN FRAME BEATS RAW if QB2 and QB3 pass; otherwise NOT SUPPORTED.
Instrument checks on control cells only: IB1, pseudo-knockdowns made of control subsets must give both
AUCs between 0.47 and 0.53. IB2, reported: a planted signal shared in own-frame units and one shared in
raw units, to see whether this arena can tell the two readings apart.
Reported alongside: uncentred shifts; all genes with nonzero spread in both lines; Spearman rank
correlation in place of the cosine; the mean matched and mismatched similarities; the rank of the matched
partner among all 521.
This arena tests the mean part of the claim only. Per-gene spread from about 100 sparse cells is too noisy.

## 6. Choices that come from our end and are not forced by the framework
The per-cell chart (log of counts per 10,000). The record as mean and spread. In arena A, the eight
programs, which are a linear projection chosen from control cells. The symmetric square root in the
pasted formula, which depends on the coordinates; the geodesic transport does not. A different lawful
choice for any of these would be a new rule, frozen before it is run.

## 7. Rules
One run per arena. Errors found before any knockdown value is computed for this test may be fixed.
Anything changed after that is reported as a deviation beside the first result. This is the second
curved test on the same 521 knockdowns, so any supported verdict is provisional: the 555 sealed
knockdowns are the confirmation set and stay closed until asked for. Two cell lines, one dataset and one
harvest day limit any conclusion.
