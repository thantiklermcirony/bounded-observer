# Can two readings expose a hidden record with an unknown phase?

[Probe model and notation](README.md) · [Numerical tests](rays.py) · [Counterexample](rays.txt) · [Four Lean statements](RayRead.lean) · [Reports](RayRead-log.txt)

At one setting a bit flip and a pure phase both require a drive of **1.48832685**. At a second setting the drives split to **1.51176471** and **1.32499428**. The phase can imitate one measurement perfectly. Can it imitate two?

**In a calibrated range, no.** Two perpendicular phase settings suffice to decide whether the marker states are distinguishable at all, even with an unknown fixed phase around the loop. Outside the range two can fail. Three equally spaced settings work throughout the model. The six-setting method answers the more detailed question of estimating the complex overlap itself.

## 1. A directly measurable statistic

Keep the single-cycle experiment, preparation and calibrated weights of [the probe](README.md). Allow arbitrary fixed scalar phases on the links. Absorb their total into the loop unitary. In the spectral distribution of this unitary on the prepared vector, let $\theta$ denote the eigenphase. The underlying random point is $Z=(\cos\theta,\sin\theta)$. Put

```math
V=1-\|\mathbb E Z\|^2=1-|\langle\xi,U\xi\rangle|^2.
```

This is the sum of the coordinate variances and equals the **squared distinguishability** for equal-prior pure alternatives with full marker access. It vanishes exactly when the loop carries this vector into the same ray, allowing any overall phase. A fixed scalar phase rotates all points together and leaves $V$ unchanged.

For an added phase $\phi$, set $X=\cos(\theta+\phi)$. With reciprocal drive $F$ and the notation from the probe, form

$$
r=\frac{2\gamma}{R+2\gamma},\quad
T=\frac{(R+2\gamma)\gamma}{R}(F-g_o+1/\gamma)
=\mathbb E\frac1{1-rX},\quad H_\phi=\frac{1-1/T}{r}.
$$

Here $`0<r<1`$. On the unit square at energy $5/2$, $r=32/257$ and the **drive itself** gives $`H_\phi=(257-170\,\mathrm{drive})/32`$. A single such setting cannot answer the question. The reciprocal mean $1/T$ lies between the extremes of $1-rX$, so every $H_\phi$ lies in $[-1,1]$ and is matched by some scalar phase.

**Key bound.** The transformed reading lies just above the mean projection, by an amount comparable to the variance.

$$
\frac{r}{1+r}\mathrm{Var}(X)\ \le\ H_\phi-\mathbb E X
\le\ \frac{r}{1-r}\mathrm{Var}(X).
$$

Indeed, put $D=1-rX$, $h=1/T$. For any real $a$ expand

$$
\mathbb E[(D-a)^2/D]=\mathbb E D-h+(a-h)^2 T.
$$

The minimum is $\mathbb E D-h=r(H_\phi-\mathbb E X)$. Sandwich the minimum using $1-r\le D\le1+r$ and $\min_a\mathbb E(D-a)^2=\mathrm{Var}(D)=r^2\mathrm{Var}(X)$. This proves the bound.

## 2. Two settings away from the band edge

Take $\phi=0,-\pi/2$, so the projections are the two coordinates. Put $A=(H_0,H_{-\pi/2})$, $`G=1-\|A\|^2`$ and $c=r/(1-r)$. For $r<1/3$,

$$
(1-2c)V\le G\le(1+2c)V.
$$

The coordinate bounds give $`\|A-\mathbb E Z\|\le c V`$ since each bias is nonnegative and their sum is at most $cV$. With $`m=\|\mathbb E Z\|`$ we have $`\|A\|\le m+c(1-m^2)\le1`$ when $c<1/2$. The difference of the squared radii has magnitude at most $2cV$. Thus $G=0$ exactly when the two routes carry the same ray. Two settings suffice and one cannot suffice for this single-energy drive readout with unrestricted unknown phase. The range is sufficient. No sharp cutoff is claimed.

On the example square the coefficients are $161/225$ and $289/225$. If each drive has absolute error at most $\delta$ and all other calibrations are exact, each coordinate has error at most $\eta=170\delta/32$. The error in $G$ is at most $2\sqrt2\eta+2\eta^2$ by expansion of the squared norm. A measured interval containing zero may leave the experiment inconclusive.

## 3. Three settings and a failure of two

Take $0,2\pi/3,4\pi/3$. The three projections sum to zero. The sum of their variances is $3V/2$ since the three squared projections of any centred planar vector sum to $3/2$ times its squared length. Therefore

$$
\frac r{1+r}V\le \frac23\sum_\phi H_\phi\le\frac r{1-r}V .
$$

This decides the question at every $`0<r<1`$ with ideal readings. The middle statistic has error at most $2\eta$ for coordinate errors bounded by $\eta$. Small $r$ can mean poor sensitivity.

**Exact collision.** Compare the single eigenphase $\pi/4$ with two equally weighted eigenphases $\pi/4\pm\pi/3$. Their $V$ values are zero and $3/4$. Take $r=1/\sqrt2$. In either perpendicular direction the first case has $T=2$. In the second, the two denominators are $(3\pm\sqrt3)/4$ and the mean of their reciprocals is also two. On the square $r=1/(z^4/2-2z^2+1)$ by substituting the four-site inverse. Energy $z=\sqrt{2+\sqrt{2+2\sqrt2}}$ realizes this collision. Both perpendicular drives then equal about 0.31414028 in both devices. The three-setting statistics are zero and about 0.61645. The [full matrix check](rays.txt) also compares these devices at the recommended energy and evaluates 800 synthetic examples.

## 4. From one loop to a network

If individual links can be turned off without changing any retained update, choose a spanning tree rooted at the preparation. Keep the tree and add one omitted link at a time. Each resulting graph has one cycle. Recompute its calibrated weights using the hopping magnitudes and site energies. Absorb the unknown scalar phase into its loop. With $b$ links outside the tree, $3b$ ideal readings suffice, or $2b$ if each experiment meets the two-setting condition.

Zero on every loop means each added edge carries the ray from its tree representative to the ray at the other end. Tree edges already do. Induction along arbitrary walks proves agreement of rays for every common endpoint. Conversely such agreement forces zero on every loop. This applies the [finite walk argument](../Trace/README.md) to rays. A tree alone needs no test. No Euclidean embedding, bound on the marker dimension or shared absolute phase reference is required.

This removes the need for known static link phases **at a price**. The operator that drives the prepared state, the scalar weights and the relative phase steps must still be calibrated. Changing the apparatus could change the marker. An uncontrolled multicycle network is outside the protocol. A positive result detects potentially distinguishable alternatives for this preparation. Whether a particular local reader can extract them remains a separate question.
