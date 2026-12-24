# Five identical readings, then one that separates the devices

[Map](../README.md) · [Tag construction](../Label/README.md) · [Local test](../Bank/README.md) · [Selector proof](../Mask/Mask.lean) · [Weights proof](Gains.lean) · [Logs](../Checks.md) · [Exact calculation](check.py) · [Replay](results.txt)

**Conditional reconstruction theorem.** For the two R96 register families, allow arbitrary positive and independent squared gains on phase and spin. A single apparatus, three neutral preparations and six conditional frequencies determine which family is present, both gains relative to the changed channel and the detector's conditional response. No common waiting law, common sampling time, absolute efficiency, calibrated assigned probabilities or nondegenerate gap ordering is required. A fourth preparation then gives a prediction with nothing left to fit.

The key resource is modest in mathematical terms and demanding in hardware. The occupied output stores which edge acted, and which end changed if a change occurred. A selector must be able to send different subsets of those labels through the **same** binary detector. The detector may confuse the labels and lose records. The selector must implement its specified partitions faithfully. All probabilities below are exact population values.

## 1 · What is left free

Use the [R96 unequal-gain family](../../R96/Exchange/README.md). Fix the common squared gain of the changed channels as the unit. Write $T,X>0$ for the central and the three spin channels respectively, with the same gain on all spin channels. Each site couples uniformly to all eleven partners. Keep one shared excitation, a common detuning and $N=12$ on each side.

| Family | $A$ | $B$ | Changed weight $O$ | Left share of changes in $G$ |
|---|---:|---:|---:|---:|
| Real four-mode | 1 | 1 | 528 | $1/2$ |
| Complex three-mode | $2/9$ | $2/3$ | 1056 | $7/16$ |

The central and spin self-squares in both banks sum to $2N$ and $6N$. Thus
$$
\xi_{k,\ell}=O+288(T+3X)-2[T k^2/A+X\ell(\ell+2)/B].
$$
For $G,A,B,AB$ use $(k,\ell)=(2,0),(4,0),(2,2),(4,2)$. As elsewhere, letters $A,B$ also name preparations. Use the oriented states, with $+k$ on the left. Their strengths are $x,x-a,x-b,x-a-b$ with $a=24T/A$ and $b=16X/B$.

## 2 · Six settings and a held-out prediction

For each changed endpoint, number its possible partners $1,\ldots,11$ in any fixed order. This is a list of destinations, independent of a spatial metric. Each directed changed path has the action of its changed endpoint, up to sign, and a separate output label. Holding this endpoint fixed, each partner therefore carries the same squared weight. Accepting a subset of $m$ partners as positives keeps exactly $m/11$ of the changed weight, **even if the sites have different local populations**. Other occupied records are negatives. Blanks are separate. This grouping happens after the dynamics and before detector losses.

Use a common fractional-linear response $F$ on the fraction of true positives among occupied records, as in [Label](../Label/README.md). Require no pole on $[0,1]$, both endpoints in $[0,1]$ and nonzero determinant. Set $q=O/x$ and $H(t)=F(qt)$.

| Setting | Input | Which occupied labels are positive | Observed frequency |
|---|---|---|---|
| 1 | $G$ | All changes | $H(1)$ |
| 2 | $G$ | Changes with partner numbers 1 through 5 | $H(5/11)$ |
| 3 | $G$ | Changes with partner number 1 | $H(1/11)$ |
| 4 | $A$ | All changes | $H(x/(x-a))$ |
| 5 | $B$ | All changes | $H(x/(x-b))$ |
| 6 | $G$ | Changes in the left bank | $H(1/2)$ or $H(7/16)$ |

The first three rows determine the entire fractional-linear map $H$ by [three-point interpolation](../Calibrate/README.md). Equivalently, the cross product of two candidate formulas is a polynomial of degree at most two with three roots. The detector can reverse the order of readings. Its orientation is learned from the same three rows.

Let $t_A,t_B$ be the inverse images of readings 4 and 5. Compute
$$
u=a/x=1-1/t_A,\quad v=b/x=1-1/t_B .
$$
Require positive $u,v$ with $u+v<1$. Row 6 must match exactly one of the two candidates, since $H$ is injective. The two shares follow from [the site count](../Bank/README.md), independently of $T,X$. Thus row 6 tests a family difference that the whole spectrum of these four preparations can miss.

With $A,B,O$ now known, the $G$ strength equation gives
$$
\boxed{q=1-(12A-1/3)u-54Bv,\qquad x=O/q,\qquad
T=xAu/24,\qquad X=xBv/16 .}
$$
Check $`0<q<1`$, each $O/\xi_s\in[0,1]$ and that $F(p)=H(p/q)$ is physical on the full probability interval. These checks are also sufficient within this family. Indeed substituting the recovered gains gives exactly the four strengths, and a pole-free fractional-linear response with physical endpoints can be implemented with retention proportional to its positive denominator and positive-report weights proportional to its numerator, scaled down together. Absolute retention stays free.

**Held out.** Before observing $AB$, predict its all-change reading $H(1/(1-u-v))$. Predict the external paired-gap product ratio $u/v$ via [Lines](../../R96/Lines/README.md) if the same levels radiate. Uniformity of all channels is now the test $T=X=1$. Uniformity of the two retained channels is $T=X$, a weaker statement. None of this forces uniformity in an arbitrary device.

## 3 · A counterexample that passes the first five

Consider two devices with the same detuning and mass offset. Set

| Device | $T$ | $X$ | Detector on positive fraction $p$ | Squared coupling |
|---|---:|---:|---|---|
| Four modes | 1 | 1 | $p$ | $g^2$ |
| Three modes | $44/195$ | $44/65$ | $(33/65)p$ | $(65/66)g^2$ |

Every listed strength of the second device is $66/65$ times the first. The squared splittings $\Delta^2+4g^2\xi_s$, the four pairs of masses and the raw occupancy curves at **all times** agree. Changed fractions differ by a factor $65/33$, which the detector cancels exactly. All five readings match, as does the all-change $AB$ control. Yet the sixth probability is
$$
\boxed{24/152\quad\text{versus}\quad21/152 .}
$$
The contrast uses the bank labels discarded by the energy comparison. This exhibits the need for some additional information beyond this five-setting design. Other designs could do better.

## 4 · An independent way to break the ambiguity

Suppose instead that [five Twin settings](../Calibrate/README.md) have supplied $f_i=\xi_i/S$, $S=\xi_G+\xi_{AB}$ and a calibrated conditional response for $a>b>0$. Put $u=a/S$, $v=b/S$ in this paragraph only. If the same detector reads just one single-device $G$ tag with output $y$, then
$$
f_G F^{-1}(y)=O/S=f_G-(12A-1/3)u-54Bv.
$$
The complex candidate exceeds the real candidate by $(28/3)u+18v>0$. Thus a single full tag reading with the shared detector selects at most one family, even without access to the bank of origin. A positive matching remainder gives $S$, then both gains. This version costs a second device and a precisely matched joint restriction.

## 5 · Failure controls

Rotate the partner numbering and repeat. Check the left and right readings on reversing the charge. Fail the fit if the inferred response has an unphysical endpoint, if the masks do not obey their assigned weights, or if the held-out value misses its independently established uncertainty. Very small yields, gain or differences make inference unstable. Exact inversion of empirical frequencies is generally inappropriate.

The [script](check.py) independently sums the two banks and checks 96 single-device inversions including reversed detectors, plus 60 Twin comparisons. [Mask](../Mask/Mask.lean) checks the three-point uniqueness, detector injection, scaling and separation. [Gains](Gains.lean) checks the reconstruction algebra and the alternative margin. These results test the model using exact synthetic records. They supply no lab observations.
