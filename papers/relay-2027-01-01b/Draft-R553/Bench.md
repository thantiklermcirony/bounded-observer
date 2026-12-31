# What would make the factor two a physical test?

**Companion to [the reconstruction](Joint.md) · Proposed test only**

A finite observer can report two tiny readings separately and a larger one together. A finite maximum reading does not exclude an arbitrarily large ratio. Something more is needed to give the theorem a physical interpretation.

## A sufficient condition, with all conversions exposed

Take two ordinary lists $U,V$ on the same number of slots. Exchangeable trials with known exposure must realize the three scores $Q(U), Q(V), Q(U+V)$ on a common scale. These are unnormalized scores. A frequency conditioned on a successful preparation needs its success probability restored before the comparison. The scale may depend on the full trial design as long as it is the same for all three scores in that comparison.

Suppose the following hold for the pairs used in the calibration proof.

* The two separate inputs carry nonnegative quantities $E_U,E_V$ with joint budget $E_U+E_V$. The preparation and any external pump are accounted for. There is no uncounted source that turns on only in the joint trial.
* The selected output uses at most that budget, $E_{\rm out}\le E_U+E_V$. No assumption about another output's phase is needed.
* Independent checks establish $E_U+E_V\le b_k[Q(U)+Q(V)]$ and $E_{\rm out}\ge e_k Q(U+V)$, with $e_k>0$ and $b_k$ finite. These inequalities are assumptions about the score-to-resource conversion, including losses. They cannot be inferred by fitting the same joined readings that test the bound.

Then $C_k=b_k/e_k$ is an upper bound by substitution. A common finite bound on those ratios, or a subsequence with $C_k/\sqrt k\to0$, suffices in [section 1](Joint.md). When using only the scaled pairs, the subsequence claim requires the same bound at each selected order for all the relative scalings used in (2), with idle padding. No numerical value such as two is put into the conversion. If only one physical realization is available, the result covers its accessible lists. Using the full theorem also requires their extension to the stipulated mathematical operations.

This reasoning shows precisely what conservation alone leaves open. A weak port can coexist with large hidden inputs. The upper bound on **inputs in terms of separate scores** is a lower sensitivity guarantee for the separate readings. It fails when the scores ignore a resource used in joining.

## Explicit bounded counterexample to conservation alone

Use the table in [section 4](Joint.md). In the parity comparisons each list has weight one. Supply one unit per input, so the pair has two units. For any list of total weight $w>0$ at order $k$ with normalized score $q_k$, define the recorded output amount as $q_k/w$ and discard the rest of the $w$ units. The table has entries at most one after order normalization, so $0\le q_k/w\le w$. Every trial respects its budget. Multiplying the output by the known $w$ recovers the intended score. Yet the separate amounts are $W_m$ each and the combined amount is $1+W_m$. The fraction seen separately goes to zero. The score ratio is unbounded.

This is an abstract readout assignment with allowed disposal. It is not a construction of a passive interference device. It disproves an inference from the budget inequality and calibrated exposure alone. Additional apparatus structure has to enter.

## Finite decision

Start from independently scaled, background-corrected, **simultaneous** uncertainty intervals for the three scores. Write $L_J$ for the joint lower limit and $H_U,H_V$ for the two separate upper limits. The observable rejection condition is
$$
 L_J>2(H_U+H_V).
$$
It avoids dividing by a noisy near-zero estimate. Choose the settings and simultaneous coverage before looking at the data. If several settings are searched, the limits must cover the search. Verify that blank, exposure, independent power, position, conditioning, and the order of acquisition do not account for the difference. A violation would reject at least one part of the joint model. It would not identify the failing premise. A pass cannot settle the all-size condition.

The [CUSAC replay](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/relay-2027-01-01b/Draft-R552/Optical.md) illustrates the calibration problem. Those three scans cannot establish the needed conversion. The factor two is shared with ordinary positive quadratic models and is not a distinctive prediction against standard quantum theory.
