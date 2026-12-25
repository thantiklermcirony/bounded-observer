# Can two observers agree on every wave but disagree on one split?

**Daniel John Murray · Bounded Observer R148 · 25 December 2026 · Research draft**

[Try four lines](index.html) · [Lean](Doppler.lean) · [Algebra checks](Doppler-log.txt) · [Rational replay](check.py) · [Results](check.txt) · [Scope](Checks.md)

In [R147](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/relay-2026-12-25/Inside-R147/README.md), a fast wave can split into two slower waves. It can also carry an arbitrarily reliable message with the right preparation. **Let the split happen.** Have two observers compare their readings of the same event. Can they keep the same speed catalogue if the energy ratio changes?

There is a finite test. It uses readings in one longitudinal direction, with no assumed formula for changing observers. It needs independent identification of the waves, consistent units, an accounting of all significant transfers and a reason to expect the same set of lines. None of those follows solely from a finite memory.

## 1. The energy ratio counts possible readings [D]

Take positive energy $E$ and a signed scalar component $p$ of momentum. Use $\sigma=p/E$ in a fixed choice of orientation and units. For a gapless one-dimensional branch with $E=c|p|+o(|p|)$ its limiting value is a signed reciprocal speed. In higher dimensions keep the waves collinear in both descriptions to infer ray slopes. An oblique projection alone does not give a speed.

Suppose a single incoming wave becomes exactly two outgoing waves. Let $z$ be the parent reading, $l,u$ the daughter readings and $r=E_l/E_u>0$ their energy ratio. By conservation of additive momentum and energy,

$$
z=\frac{rl+u}{1+r},\qquad r=\frac{u-z}{z-l}\quad(l\ne u).
$$

The formula also holds for limiting rays if all three energies tend to zero, both limiting energy fractions are positive, and the untracked energy and momentum are little-o of the incoming energy in the chosen units. A matched pair of preparations can replace a decay **only if** both observers independently find equal totals for the two preparations. A common label in the first lab does not establish that.

If the observers agree that all three readings belong to a fixed set $S$ of $N$ distinct numbers, and the two daughter readings are distinct, the parent is strictly between them. There are at most

$$
2\binom N3=N(N-1)(N-2)/3
$$

different positive energy ratios. Each ordered triple in ascending order has only one middle member and two daughter orders. This count allows arbitrary changes of line identities from one reading to the next. A nonconstant continuous ratio over a connected family of comparisons contradicts such a finite catalogue. More than the displayed count of distinct ratios already suffices with exact readings. Even if a family approaches equal gains, a finite set permits no arbitrarily small nonzero ratio changes from an allowed value.

The criterion works without a fixed map on the entire momentum and energy plane. If the parent and both daughters stay on their original distinct lines then the energy ratio is unique and a single change suffices. A common rescaling of both energies cancels.

## 2. Choose the most informative change [P, algebra]

Suppose $`l<z<u`$ and there is no allowed line strictly between $l$ and $z$. Write $h=z-l$, $k=u-z$. In the first frame the energy fractions on $l,u$ are $k/(h+k),h/(h+k)$. For a second frame keep the endpoints fixed and multiply the first daughter's energy by a factor $a>1$ relative to the other daughter's gain. This is a measured relative shift. No boost law is assumed. The parent would now have to lie at distance

$$
b=\frac{h(h+k)}{ka+h},\qquad h-b=\frac{hk(a-1)}{ka+h}
$$

to the right of $l$. Both quantities are positive. The predicted line falls in the empty gap. Its distance to the nearest catalogue line is $\min(b,h-b)$. This is at most $h/2$ and reaches that maximum exactly at $a=2+h/k$. Very large relative shifts move the prediction back towards the endpoint. The optimum refers to this particular nearest-line test with fixed endpoints. It need not be attainable by physical observers. The [formal file](Doppler.lean) proves the algebra of the gap, optimum and tolerance.

## 3. Four lines and a second observer

Reverse the momentum coordinate of R147 so the favoured daughter lies on the left. The ideal four-line example is

```math
S=\{-3/2,-3/4,3/4,3/2\}.
```

The forward fast packet gives $z=-3/4$. Two oppositely moving slow waves give $l=-3/2$ and $u=3/2$. At the centre of the crossing their respective momenta before reversing the axis are $3p/2$ and $-p/2$. The energies are $p$ and $p/3$. The initial ratio is 3.

**This is a proposed list of single-wave readings.** The fast mode in R147 is a resonance with a small relative energy uncertainty in the limit, and its model uses only one fast direction. Including the opposite direction here is a symmetric extension. A comparison with a second physical observer needs a rule for identifying that resonance again. If every two-wave combination is counted as a single wave, the list already contains an interval and the finite test fails.

* At ratio 2 a relabelling fits, using $l=-3/2$, $z=-3/4$ and $u=3/4$. Requiring the original two endpoints would have missed that possibility.
* At ratio 7 the relative gain is $7/3$. The new prediction is $-9/8$, midway in the first gap. **No reassignment to three distinct lines works.** The full set of positive ratios for this catalogue is $1/3,1/2,2,3$.
* The [control calculation](check.txt) uses the shear $E'=E-vP,\ P'=P$ in the original momentum coordinate with $v=-4/15$. It conserves the same sums, gives ratio 7, and yields $-15/14,-5/8,5/2$ for the three signed readings. The list changes. A medium with a preferred rest frame can consistently do this. The shear is a possible change of readings, with no assertion of vacuum covariance.

## 4. When measurement errors matter

For an observed positive ratio in an interval $I$, minimize the following mismatch over that interval and all assignments of three distinct catalogue entries,

$$
D=\inf_{r\in I}\min_{l,z,u\in S\ \mathrm{distinct}}\left|z-\frac{rl+u}{1+r}\right|.
$$

If every assigned line can move by at most $\epsilon$ and the physical balance can miss by at most $\delta$ in the same signed units, agreement requires $D\le 2\epsilon+\delta$. The parent contributes at most $\epsilon$. The daughter average is a convex combination and contributes at most another $\epsilon$. For an untracked transfer $E_m,p_m$ from the parent to the surroundings, the exact departure is $|p_m-z_{\rm true} E_m|/(E_l+E_u)$. Count apparatus recoil, transverse geometry and calibration effects where relevant. Error limits need independent justification.

Let $W$ be the span of $S$ and $\Delta$ its smallest positive gap. The daughter average lies within $W/(1+r)$ of the favoured line. A distinct parent therefore leaves mismatch at least $\Delta-W/(1+r)$. For the four-line example with $r\ge6$ this gives $D\ge9/28$. Taking $\epsilon=0.10,\delta=0.12$ leaves a positive exclusion margin of $1/700$. Those are illustrative tolerances. At exactly 7 the mismatch is $3/8$. Moving the two endpoints up by $3/16$ and the middle down by $3/16$ restores equality, so the common line tolerance is sharp for this example with no other errors. If identities can merge, counting all three readings on one ray trivially satisfies balance and invalidates the test.

## 5. How far this reaches

**Conditional route [D].** In any direction with usable lines of both signs, suppose there are finitely many longitudinal single-wave ratios invariant as a set across the tested observers. If a third distinct line exists, require just one accessible balanced comparison between an interior wave and two bounding waves whose resolved energy ratio varies continuously and nontrivially between observers. These requirements are incompatible. Thus under this availability premise only the two outer lines remain. All waves of each sign agree on one slope. The two signs can still have different magnitudes.

In the finite Hermitian matrix class of [R146](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/relay-2026-12-25/Inside-R146/README.md), this substitutes a comparison premise for the ban on crossings. Apply it to both signs on each required line, with complete spectral coverage, balanced multiplicities and the nondegeneracy checks of that study. The resulting centred symbol has a common quadratic square. This implication does not require that long-lived messages be protected. It still requires physical comparisons that an isolated wave, a truncated medium or a charged sector might not allow. It does not derive observer equivalence.

A useful next test is to construct the two instruments together with their energy references and momentum reservoirs. Price what the reservoir must absorb to keep the catalogue fixed at a forbidden ratio. If its recoil accounts for the entire mismatch, the observed ratio supplies no evidence of a common speed. The analysis here counts the transfers algebraically. It has no experimental outcome.

The earlier [four-move comparison](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/signal-2026-12-25/Inside-R136/README.md) assumed a calibrated common affine change. A different physical route from microcausality and positivity in every Lorentz frame to dispersion laws is due to [Bros and Epstein](https://arxiv.org/abs/hep-th/0204118). This test assumes neither of those results. Its narrower question is whether two lists of three readings can describe the same conserved event.
