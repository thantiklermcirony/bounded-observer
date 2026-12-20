# A changing mass ratio has to pass a whole-particle test

[One common cone](Reversal.md) · [Exact offsets](HiddenMass.md) · [The exchange](OnShell.md) · [Calculation](Drift.py) · [Output](Drift.txt)

The [exact classification](HiddenMass.md) leaves some species offsets invisible at a fixed setting. A real laboratory cannot decide whether a measured mass ratio is rational. There is a way to test for a **change** in that ratio without having to decide its arithmetic type at one chosen point.

**[P] Within a continuously adjustable family of the recovered massive shells, the common first-order momentum calibration of [Reversal, section 5](Reversal.md) is equivalent to constancy of all rest-mass ratios.** This assumes fixed reaction and charge assignments, regular motion and the full mixed collision conditions there. With the additional stationary phase rule, cancellation on just one shape of a charge triangle at every exact whole-particle match forces those ratios to stay constant. No bound on compensating an inexact reaction is needed for the exact statement.

## 1. Which scalar is left?

Let $z$ range over a connected open interval of uniform external conditions called loads. At each $z$ assume the hypotheses of the shell and shared cone theorems. Let the resulting coefficients vary $C^1$ with load. Use a single reference species of mass $m_0$ to absorb the common mass scale into the clock metric $\tilde g=m_0^2g$. The reference mass in these units is one. Write $r_s=m_s/m_0$. The centered quadratic on canonical covectors is now $G=\tilde g^{-1}$ with squared level $r_s^2$.

For a common first-order assignment preserving all pair and reaction balances, [the collision argument](Reversal.md) gives a single linear part $M$ and separate translations. Differentiate the centered shell equation at every momentum $P$ on that shell. With the difference between the translation in centered labels and the actual center drift written $b_s$, the result is

```math
 (G'+M^tG+GM)(P,P)+2G(P,b_s)=2r_s r'_s .
```

By uniqueness of the quadratic vanishing on an open shell this forces $b_s=0$ and the common matrix to be a scalar multiple of $G$. The reference level is fixed, so the multiplier must be zero. Hence every $`r'_s=0`$. Conversely, for fixed ratios take $M=-G^{-1}G'/2$ on centered labels, adding the actual center derivatives. This assignment satisfies the differentiated equation identically and preserves all sums, since the centers are conserved at reactions. It integrates along the interval by the linear evolution equation for the centered labels. The forward branch is preserved by continuity. This proves the equivalence for the kinematic balance sets. Which reactions have nonzero amplitude remains an input.

For the propagation phase $\pi(\Delta X)$ of [Reversal](Reversal.md), the centered contribution is $-r_s$ times elapsed proper time in $\tilde g$. A varying ratio therefore adds a term $`-r'_s\,d\tau`$ to the phase derivative. Other variations come from the common metric and the species center covectors. Endpoint terms cancel by stationarity and full momentum balance. Require the derivative of any additional contact, switching or reference phase to be known and subtracted. A separate clock at a bend can change the answer, as in [Inertial](Inertial.md).

## 2. One triangle, repeated at different loads

Use a neutral reference and fix one massive species at a time, with $r=r_s$. Whenever $r(z)=k/N$ for positive integers, compare $N$ particles of that species against $k$ references travelling together. The total centered momentum on either choice is the same. As in [OnShell, section 3](OnShell.md), use both a detour and a direct line, putting the marked group on opposite routes in the two histories. Common inputs and outputs at the bend ensure full balance. The number of each species is the same across the two alternatives at each exchange, so species offsets balance as well. We assume access to such a coherent exchange at each matching load, with a channel that allows taking its local phase derivative. This is stronger than just being able to find the equality of two energies on paper.

In local coordinates calibrated to $\tilde g$ at the comparison setting choose $u=(5/4,3/4)$ and $v=(5/4,-3/4)$. Each has unit proper duration. Their sum has duration $5/2$. Scale all legs by $d$. The universal metric contribution to the frozen variation cancels on each segment because $Nr=k$. Any uniform center covector cancels by addition along the two routes. At that setting, for marked detour minus marked direct, the derivative of the phase difference per unit size is

```math
 Y_N(z)=-Nr'(z)\,[1+1-5/2]=Nr'(z)/2 . \tag{1}
```

Use a local first variation with the nominal routes calibrated at the match. Do not continuously retune to keep a match as $z$ varies. If the amplitude vanishes away from exact resonance and a derivative cannot be measured, the physical test is unavailable. In a slowly varying field the equation concerns the frozen coefficient after controlling gradients and size errors.

If every such coefficient vanishes, $r'$ vanishes wherever $r$ takes a positive rational value. If $r$ were nonconstant, its derivative would be nonzero somewhere by the mean value theorem. Continuity gives an open subinterval where that derivative stays nonzero. Its image contains an open interval, hence a rational value. This contradicts (1). Apply to each species. On a connected load domain one can apply the result along paths. Even a mass ratio transcendental at a chosen background cannot conceal **smooth drift throughout the family** under these assumptions.

This argument uses neither a continuum of masses at any one setting nor a single experiment with infinitely many particles. It still asks about every setting and permits unbounded group size over the family. It also uses a common action law. Without that link, independently chosen offsets at each load need not be derivatives of the masses.

## 3. A bound for limited group sizes

**[P]** Let $|r''|\le M$ and allow at least a forward load interval of length $L>0$ from $z_0$. Suppose every crossing of an accessible value in a mesh obeys $|r'|\le e$, inferred from (1) with all errors. Take $\delta$ to bound the distance to the next accessible value in either direction from $r(z_0)$. If the starting point is itself a mesh value the bound there holds directly. Use a bracket in the positive accessible range. A grid of all positive $k/N$ within the bracket at fixed group size $N$ has gap $1/N$. The reference count $k$ must also fit the apparatus. Then

```math
 |r'(z_0)|\le
 \max\left\{\sqrt{e^2+2M\delta},\,\frac{\delta}{L}+\frac{ML}2\right\}. \tag{2}
```

Suppose the speed $s=|r'(z_0)|$ exceeds both terms. Orient the change in its initial direction. Until time $t$ the oriented speed is bounded below at elapsed load $a$ by $s-Ma$. If $M>0$ and $(s-e)/M\le L$, by that point the oriented change is at least $(s^2-e^2)/(2M)>\delta$. Otherwise take $t=L$ and the change is at least $sL-ML^2/2>\delta$. In both cases a mesh value is crossed earlier with speed greater than $e$. The second case covers $M=0$. One may shorten the interval for a stronger bound.

**[H] Finite test.** Establish the load range, mass calibration, reference and species counts, conversion visibility, smoothness allowance and phase error independently. At a verified crossing use $e=2(|Y_{\rm read}|+\sigma)/N$ with absolute error $\sigma$, taking a common upper bound across required crossings. Bracketing a crossing at a load error of at most $a$ costs at least the allowance $Ma$ for transferring a bound on $r'$ and requires a separate phase and detuning error model. A measured initial lower bound above (2) rules out the joint premises. Missing an inaccessible crossing cannot be scored as zero. For example, with $N=100$, $\delta=1/100$, $e=1/1000$, $M=1/5$, $L=1/3$, equation (2) gives at most $19/300$. This is a designed numerical illustration.

**Why this matters.** There are now two logically distinct ways to remove the exact ambiguity. A uniform bound on phase cost for near meetings works at one setting. A smooth loading family with a phase tied to the mass shell tests exact meetings at changing settings. Neither condition follows from bounded records alone. The second route narrows a question about all phase assignments to the material dependence of a dimensionless ratio.

## 4. An existing clock comparison

There is already a measurement sensitive to the scalar left in section 1. Use the proton-to-electron mass ratio $\mu$ and a dimensionless load $z=\Phi/c^2$ representing the annual solar potential variation in the analysis of [Lange et al., Table II and page 4](https://arxiv.org/pdf/2010.06620#page=4). This load is an empirical parametrization of a possible anomaly. A response to an absolute gravitational potential is not being postulated as an observable of general relativity. The reference in the mathematical test can be any fixed species if its center contribution is counted on both branches. The ratio of two massive levels is independent of the neutral unit chosen for other calculations.

The authors combine clock ratios and transition sensitivities, including the dependence on the fine structure constant and a quark mass ratio. They report

```math
 \frac{d\log\mu}{dz}=(7\pm45)\,10^{-8},\qquad
 \frac{d\log\mu}{dt}=(-8\pm36)\,10^{-18}\ {\rm yr}^{-1}.
```

At their approximate annual potential amplitude $1.65\times10^{-10}$, the first coefficient corresponds to a fractional mass-ratio amplitude of $`(1.155\pm7.425)\,10^{-17}`$. This is direct rescaling of their fitted coefficient. It is not a new fit. A common linear reassignment preserving all the indicated balances predicts zero for both derivatives if applied to these species and loads. Both estimates are compatible with that prediction. They do not single out this framework or constrain arbitrary functions on all load intervals.

**Why this is a serious sensitivity limit.** If a model had a sinusoidal fractional amplitude equal to the quoted one-error scale, a guaranteed crossing for any unknown starting position in a *uniform* $k/N$ grid would require the full ratio excursion to cover a grid spacing. Thus $2\mu N(7.425\times10^{-17})\ge1$. At the illustrative scale $\mu\approx1800$, $N$ would have to be about $3.74\times10^{12}$ and the reference count about $6.73\times10^{15}$. These counts characterize this sufficient coverage strategy. Particular ratios can have closer rational matches. The true amplitude may be zero. Large ensembles alone do not implement a coherent reaction. For this scale the published clock ratios give a much more accessible measurement of possible drift than the proposed whole-particle triangle.

[Drift.py](Drift.py) checks the clock conversion and the mesh arithmetic. The [earlier satellite test](Measured.md) concerns differential acceleration of two alloys, which is a different observable. Neither experiment tests every collision, the phase rule or whether the proposed reactions are available.
