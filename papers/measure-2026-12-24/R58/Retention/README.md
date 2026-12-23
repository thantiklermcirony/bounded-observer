# A sign that persists from the first crossing

**R58 · Pointwise retention in the one-dimensional periodic reduction**  
[First interaction](../Gate/README.md) · [Gravity](../Gravity/README.md) · [Exact checks](check.py) · [Transcript](results.txt) · [Lean](Retention.lean) · [Compiler log](Lean-log.txt)

A conserved charge is an integral over a whole slice. A later device acts at one place. Why should that place have the right sign before all the local waves decay?

Here the retarded kernel stays **positive inside the entire light cone**. The first source has one sign. Every subsequent image circling the periodic space contributes with the same sign. After one complete arrival there is a uniform margin at that point, even between returns. No late-time approximation or second clock reading is needed to select the branch.

| Where the value is used | Sufficient area time $t$ | Guaranteed signed field $\sigma v$ from then on |
|---|---:|---:|
| Station $x_0=1/4$ | 1.255 | $>6.65\times10^{-7}$ |
| Distance at most 0.005 from the station | 1.26 | $>6.65\times10^{-7}$ |
| Distance at most 0.02 from the station | 1.31 | $>6.94\times10^{-7}$ |
| Every point on the circle | 1.77 | $>6.94\times10^{-7}$ |

The first two rows exploit the interior of the write gate. The last two need only its support, sign and mass. **At the latter two deadlines, a signed source disturbance of weighted absolute mass at most 5% of the nominal charge and a separate absolute field error at most $4\times10^{-8}$ still leave the correct selector saturated at threshold $5\times10^{-7}$.** These are sufficient bounds. No optimal time or laboratory accuracy is claimed.

## 1. The input from the coupled problem

Write $d$ for shortest distance modulo one in the reduced coordinate $x$. This is the coordinate used by the light cone, distinct from a proper spatial length. The [first gate](../Gate/README.md) supplies
$$
 Dv=v_{tt}+v_t/t-v_{xx}=S,\qquad v(1,x)=v_t(1,x)=0.
$$
It supplies the actual source along a solution. No independence of $S$ from $v$ is required for the representation formula. With $a=1.23,\ b=1.27,\ r_0=0.02$, assume

```math
 \mathrm{supp}\,S\subset[a,b]\times\{y:d(y,x_0)\le r_0\},\quad
 \sigma S\ge0,\quad |S|\le0.0288,\quad \iint |S|\,dy\,ds\ge2\times10^{-6}.
```

Here $\sigma=\pm1$ is the relative packet sign. The equation $(t\bar v_t)'=t\bar S$ shows that after the source ends, the coordinate integral $`Q_v=\int t v_t\,dx`$ is constant. Its signed magnitude $M$ obeys

```math
 2.46\times10^{-6}\le M=\sigma Q_v=\iint s|S|\,dy\,ds
 \le b(b-a)\,2r_0\,0.0288=5.85216\times10^{-5}.
```

The proof works equally for the wound marker and the real pair of marks if they meet these assumptions. Later uses must leave this memory equation unchanged or account for their additional source.

## 2. Construct the retarded kernel

Let $s>0$ be the time of a unit velocity impulse on the line. For $t>s$, displacement $\xi$ and $|\xi|\le t-s$, set

```math
 z=\frac{(t-s)^2-\xi^2}{4ts},\qquad
 H(z)=\frac2\pi\int_0^{\pi/2}\frac{d\theta}{\sqrt{1+z\sin^2\theta}},\qquad
 G(t,s,\xi)=\frac12\sqrt{\frac{s}{t}}\,H(z).
```

Take $G=0$ outside the future cone. We use the interior trace at the two fronts, which does not affect convolution with ordinary sources. The angular integral is the hypergeometric function $`H(z)={}_2F_1(1/2,1/2;1;-z)`$. Its integral formula alone suffices.

To verify it, apply $z(1+z)\partial_z^2+(1+2z)\partial_z+1/4$ to the angular integrand. Writing $y=\sin^2\theta$, the result is

```math
 \frac{1}{4}\,\partial_\theta
 \frac{\sin\theta\cos\theta}{(1+zy)^{3/2}}.
```

The boundary term is zero. On the cone $z_t^2-z_\xi^2=z(1+z)/t^2$ and $z_{tt}-z_{\xi\xi}=(1+2z)/t^2$. The substitution $v=t^{-1/2}\psi$ gives
$$
 Dv=t^{-1/2}\left(\psi_{tt}-\psi_{\xi\xi}+\frac{\psi}{4t^2}\right).
$$
The angular equation therefore gives $DG=0$ inside. On each characteristic front $`\sqrt t\,G=\sqrt s/2`$ is constant, so extension by zero introduces no line source there. Equivalently, in the two null coordinates the wave operator is a mixed derivative and the tangential derivative of each boundary trace vanishes. Integrating $G$ against a smooth spatial test function as $t\downarrow s$ gives $(t-s)$ times its value at zero plus $O((t-s)^2)$. Thus the initial displacement is zero and the initial velocity is a unit point mass. This proves the retarded formula with its normalization.

Since $0\le\sin^2\theta\le1$, averaging the integrand gives
$$
 \boxed{\frac{s}{t+s}\le G(t,s,\xi)\le\frac12\sqrt{\frac{s}{t}}}
 \qquad (|\xi|\le t-s).
$$
Indeed the angular average for $G$ is of $s/\sqrt{4ts+[(t-s)^2-\xi^2]\sin^2\theta}$. The denominator lies between $2\sqrt{ts}$ and $t+s$.


## 3. How a local margin survives every return

Normalize by the charge weight and periodize,

```math
 K(t,s,x-y)=\frac1s\sum_{j\in\mathbb Z}G(t,s,x-y+j),\qquad
 v(t,x)=\int_1^t\!\!\int_0^1 K(t,s,x-y)\,sS(s,y)\,dy\,ds .
```

There are finitely many images at each finite time. For $\tau=t-s$ let $N$ count the integers in the interval $|x-y+j|\le\tau$. Its length is $2\tau$, so $2\tau-1\le N\le2\tau+1$. At any positive elapsed time,
$$
 \frac{N}{t+s}\le K(t,s,x-y)\le\frac{N}{2\sqrt{st}} .
$$
Before the first arrival $K=0$. Once $N\ge1$ and $s\le b$, use $t+s\le2s+(N+1)/2\le(2b+1)N$ to obtain
$$
 K\ge\frac1{2b+1}.
$$
Thus, as soon as **all** source points have reached the selected event,
$$
 \sigma v(t,x)\ge\frac{M}{2b+1}\ge6.94915\times10^{-7}.
$$
The sufficient time is $`b+\min\{1/2,r_0+d(x,x_0)\}`$. This gives the last two table rows. The bound persists because every one of those arrivals stays inside the cone. It does not require $v$ to be monotone in time.

**During the write.** The stronger gate estimate $\sigma S\ge0.0068$ holds on $1.24\le s\le1.26,\ d(y,x_0)\le0.01$. At the center by $t=1.255$, the backward cone includes a piece of this rectangle of coordinate area
$$
 0.02(1.255-0.01-1.24)+0.01^2=0.0002 .
$$
The full-width part and the triangle suffice. Its contribution is at least $0.0068\cdot0.0002\cdot1.24/(1.255+1.26)>6.70\times10^{-7}$. All other contributions are nonnegative. This same piece is included within distance 0.005 of the center by $t=1.26$. Up to time 1.275 use $1.275+1.26$ in the denominator to get the first two table margins. From 1.275 onward the entire inner rectangle has arrived throughout that strip. Its charge alone gives a persistent lower bound $0.0068\cdot0.0004\cdot1.24/(2b+1)>9.52\times10^{-7}$.

## 4. A uniform late estimate, including the gain

There is a useful independent estimate that improves at large time. For every $t>s$ and every offset,
$$
 \boxed{\left|K(t,s,x-y)-\log(t/s)\right|\le\frac1{\sqrt{st}}.}
$$
First, the spatial integral of $G$ on the line is $s\log(t/s)$, since its mean-mode equation is $(t I')'=0$, $I(s)=0$, $I'(s)=1$. The characteristic fronts are included in the distributional equation just proved.

To compare the sum with this integral, fix $s,t$ and write $J(u)=G(t,s,u)/s$ for $0\le u\le\tau$. This function is increasing by the angular integral. The even kernel with zero extension equals

```math
 J(0)\mathbf1_{|\xi|\le\tau}+
 \int_0^\tau J'(u)\mathbf1_{u<|\xi|\le\tau}\,du .
```

On any translated integer grid the absolute difference between the count in one interval and its length is at most one. The second indicator has two intervals. The discrepancy between sum and integral therefore has magnitude at most $J(0)+2[J(\tau)-J(0)]\le2J(\tau)=1/\sqrt{st}$. This works at a return front as well.

Let $`\log s_* = M^{-1}\iint s|S|\log s\,dy\,ds`$, so $`a\le s_*\le b`$. The nominal signed gain obeys

```math
 \left|\frac{\sigma v(t,x)}{M}-\log(t/s_*)\right|\le\frac1{\sqrt{at}}\qquad (t\ge b).
```

The error bound holds at once over **all** positions for both launches. Their charges and effective times may differ. This proves the logarithmic asymptotics with a specific offset and uniform remainder. For early operation use the image bound instead. The field itself grows, but a saturated selector has no gain beyond its plateau.

## 5. Quantitative robustness to signed disturbances

Take the actual post-perturbation source to be $S+\delta S$. Allow arbitrary signs and circle positions in $\delta S$, including times after the nominal interaction, starting at $s\ge a$. Assume

```math
 E=\int_a^\infty\!\!\int_0^1 s|\delta S|\,dy\,ds\le M/20.
```

For a finite test it suffices to integrate through its final time. This is a bound on **net changes to the source function in weighted absolute norm**, including feedback. A bound only on the difference of the total charges would permit large source errors of opposite sign at different times. Let $\tilde v$ solve the perturbed equation with the same initial zero data. At any event after all nominal contributions have arrived, we claim
$$
 \sigma\tilde v\ge0.22 M .
$$

* **Up to $t=3$.** For $a\le s\le t\le3$, $\sqrt{st}\ge(16/25)t$. The count bound gives $K\le(t-s+1/2)/\sqrt{st}\le6/5$. Thus $\sigma\tilde v/M\ge1/(2b+1)-6/100>0.22$.
* **From $t=3$.** Put $L=\log(t/b)$. The nominal signed gain is at least $L-0.521$ since $1/\sqrt{3a}<0.521$. At every contributing source time $s\ge a$, the upper bound is $K\le L+\log(b/a)+0.521$. The elementary bounds $\log x\ge 2(x-1)/(x+1)$ and $\log x\le x-1$ for $x\ge1$ give $L\ge0.81$ and $\log(b/a)<1/30$. Consequently $\sigma\tilde v/M\ge L-0.521-(L+1/30+0.521)/20>0.22$.

This proves a field floor of $5.412\times10^{-7}$. With additive readout error $|e|\le4\times10^{-8}$, the signed reading remains at least $5.012\times10^{-7}$. The argument bounds the effect of errors within this reduced equation. It does not turn an arbitrary source perturbation into a solution of the full Einstein equations.

An initial velocity error $p(x)$ at $a$ spends $`a\int|p|\,dx`$ of the source budget, by the velocity kernel. Initial displacement error $u(x)$ instead can be charged against the readout budget at a cost $`|\bar u|+\|u_x\|_2/\sqrt{12}`$. Indeed its free evolution with zero starting velocity has constant mean and decreasing integrated wave energy, by integration by parts. The mean-free supremum bound follows by writing the deviation from the mean as an integral of the derivative against the translated unit sawtooth $x-1/2$, whose squared norm is $1/12$. Source deviations generated by either error must still be included in $E$.


## 6. What can actually carry the bit?

Use a local, smooth material function $P(v)$ equal to one for $v\ge m$ and zero for $v\le-m$, with $m=5\times10^{-7}$. From $t=1.77$ any local evaluation gives $(1+\sigma)/2$. This holds at all locations, for either marker choice, for either launch sign and for every later read time. A normalized positive average over such events also works. The 5% source allowance and $4\times10^{-8}$ field allowance in §5 apply **together at this fixed threshold**. To also permit an outward threshold shift of $10^{-7}$, use the stronger inner rectangle of §3. It gives $M\ge1.24\cdot0.0068\cdot0.0004=3.3728\times10^{-6}$, so even the disturbed reading exceeds $7.02\times10^{-7}$ in signed units.

There is an advantage to a plateau. On a branch where $P(v)$ is constant its derivative vanishes. If the only new dependence on $v$ in the action is through that function in a later local gate, one can construct the prospective coupled solution with $P$ frozen to the branch value and with the original $v$. Verify that the new gate acts only after the deadline, that the earlier interaction remains off, and that the reduced operator $D$ is unchanged. The computed margin then makes the frozen value exact, with no extra source in the memory equation. Uniqueness within the smooth evolution identifies this solution. The [second interaction](../Use/README.md) checks these conditions for a particular switch. A general detector could disturb the record.

The reading is a scalar evaluated at a material event. Changing spacetime coordinates does not change it. The symmetry-orbit area $t$ in this proof need not be an observer's proper time or a control supplied to the gate. The real scalar $v$ has a calibrated origin in its preparation and couplings. Shifts preserve the free equation alone. They are not gauge transformations that preserve the whole device with its fixed calibration. Relabeling the target coordinate would relabel its calibration functions too. Derivative-only devices cannot distinguish a constant shift, and the free stress of $v$ is invariant under $v\mapsto-v$. A compact angle would wrap under logarithmic growth. Neither that case nor a sign inferred from gravity alone follows from this argument.

The memory costs stress. For a free continuation, integration by parts and Cauchy–Schwarz give

```math
 E_v=\tfrac12\int_0^1(v_t^2+v_x^2)\,dx,\qquad
 E_v'=-\frac1t\int_0^1 v_t^2\,dx,\qquad E_v\ge\frac{Q_v^2}{2t^2}.
```

The first gate bounds $|v_t\pm v_x|\le0.001152$ at $b$, hence $E_v(b)\le0.001152^2/2$. In the [metric equations](../Gravity/README.md) the mean mode contributes $Q_v^2/(2t)$ to the spatial mean of $A_t$. The normal-frame energy density of the free scalar is $e^{-2A}(v_t^2+v_x^2)/2$. This accounting leaves the other sources, including the clock and spatial mark, in the budget. The selector also requires $\sup|P'|\ge1/(2m)=10^6$ by the mean value theorem. This is an explicit sensitivity in the chosen field units. The result establishes one robust binary output of a specified classical field model. It assumes continuous fields and calibrated couplings and makes no assertion about quantum precision or lifetime of a microscopic detector.

## 7. Reproduction and proof scope

Run `python check.py` with Python 3.8 or later, assertions enabled. The [script](check.py) verifies the rational margins and encloses 105 periodic kernel samples, including fronts. For $B=(t-s)^2-\xi^2\ge0$ and $y=B/(4ts+B)$ it uses
$$
 G/s=(4ts+B)^{-1/2}\sum_{n=0}^\infty
 \left[\binom{2n}{n}/4^n\right]^2 y^n .
$$
Factor the denominator in the angular integral, expand $(1-y\cos^2\theta)^{-1/2}$ and integrate each term. The omitted sum from term 64 is at most $y^{64}/(1-y)$. Integer square-root brackets and the positive odd-power series for $\log x$ in $(x-1)/(x+1)$ give the remaining rational enclosures. The line intervals have width below $10^{-14}$. Image-bound comparisons allow explicit enclosure slack. The [sample checks](results.txt) supplement the all-time proof in §§2–5.

The [Lean file](Retention.lean) contains nine checked theorems on the polynomial identities for the wave operator and angular equation, pointwise integrand bounds, the image lower bound, the early upper bound, and the early and late robustness estimates through the selector threshold. See the [compiler and axiom log](Lean-log.txt). The differentiation, propagation, image counting, integration and coupled-system arguments are analytic proofs in the text.
