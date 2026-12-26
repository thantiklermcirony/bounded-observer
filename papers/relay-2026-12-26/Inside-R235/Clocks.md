# When can clocks determine the material energy of a region?

**Daniel John Murray · The Bounded Observer · R235 · Analytical draft for review**

[Guide](README.md) · [Exact waves](Waves.md) · [Formal scope](Checks.md)

## The result

Two clocks leave the same event. One takes a short leg in direction $q$ and then another in direction $b$. The other takes those legs in the opposite order. They reunite, each having kept the duration of its own $q$ leg. How accurately must observers compare the two stored numbers to recover material energy across a region?

Here is a precise answer for one class of records. Use clocks between labelled events. Measure ordinary leg durations to relative precision and the **difference** of the two $q$ durations at scale $\ell^2$, where $\ell$ is the duration scale of one leg. Across starting positions on the slice, root mean square accuracy of these differences suffices. Among smooth local metric laws under the trial assumptions below, only the Einstein normal projection times a constant plus an offset then survives as a stable scalar energy rule.

Two failures locate the boundary.

* Allow the difference errors to grow relative to $\ell^2$ by **any** factor tending to infinity at short lengths. Only constant energy rules survive. Even a logarithmic loss is enough. In four dimensions an exact positive-energy gravitational wave comparison witnesses the failure of the Einstein projection.
* Keep the quadratic timing scale but replace the root mean square by an $L^p$ measure with $1\le p<2$. Again only constants survive on the full trial class. A spatially concentrated expansion pulse proves this second statement. The pulse need not solve an ordinary matter equation.

These statements concern continuity of a response to an entire family of possible readings. A finite implementation on compact priors follows in section 7. No finite resolution is assumed adequate for all possible worlds.

## 1 · Inputs, outputs and hypotheses

Work in $d+1$ dimensions, $d\ge2$, signature $(+,-,\ldots,-)$. Use a local identifying chart $z=(t,x)$ with spacelike cuts, the time coordinate increasing to the future, and timelike time lines. The labels are shared experimental control data. No metric is attached to the grid. The observer must be able to identify the indicated events, for example with material markers. Relabelling both events and metric together changes no proper times. The proposed experiments require access to a suitable grid. Different grids can define different protocols. Impose the requirement locally for every admissible choice.

Choose small $v>0$ and a fan of $D=(d+1)(d+2)/2$ displacements

```math
 Q=\{(1,0),\ (1,\pm v e_i),\ (1,v(e_i+e_j)),\ i<j\}.
```

Here the single-index entries run over every spatial direction. Choose $b$ in the spanning subset $`B=\{(1,0),(1,v e_i)\}`$. Use a compact starting patch $P$ in $t=0$ with nonempty interior and a slightly larger tube. All these directions are strictly timelike with a margin. Use $0<\ell\le\ell_0$ sufficiently small that the causal diamonds stay inside the tube. Work with the local time separation there. The initial event is $z$, the two intermediate events are $z+\ell q$ and $z+\ell b$, and the final event is $z+\ell(q+b)$. No comparison of the readings of distant synchronized clocks is required at the endpoints. Locating the four labels is a separate control problem.

Let $T_g(z,q,\ell)$ be the maximal proper time between $z$ and $z+\ell q$ along future causal curves in this local experiment. A freely falling maximizing clock realizes it, with no need to record its path. Use the same definition for the shifted leg. Define

$$
 C_g(z;q,b,\ell)=T_g(z+\ell b,q,\ell)-T_g(z,q,\ell).
$$

For two metrics let $\Delta$ mean the difference of like quantities. The distance between records is

```math
 d_{p,L}(g,f)=
 \sup_{\text{both leg starts},\,q,b,\ell,x}
 \frac{|\Delta T|}{\ell}
 +\sup_{q,b,\ell}\frac{\|\Delta C\|_{L^p(P)}}{\ell^2 L(\ell)} .
```

The two leg starts are $z,z+\ell b$. Use normalized coordinate volume on $P$, with the sup norm for $p=\infty$. These are fixed label weights. Smooth positive weights equivalent on the compact patch give the same result. $L(\ell)\ge1$ is a finite error multiplier and may vary with scale. Each of the two differences inside $\Delta C$ is an actual comparison in one geometry. The outer difference tests the ambiguity between geometries. This is a pseudometric. One can identify records at distance zero.

**Output.** In the notation of the [spatial classification](Base.md), a natural scalar $E(g,z,n)$ is read on the future unit normal $n$ of this slice. Compare all totals

```math
 I_g(w)=\int_P w(x) E(g,z,n_g)\sqrt{\det h_g}\,d^d x
```

for smooth nonnegative windows supported in the interior with height and first spatial derivative bounded by one. Here $h$ is the positive spatial metric. Require that vanishing record distance to any smooth base gives vanishing worst difference over these totals. This must work in arbitrarily small such setups, with all sufficiently short legs. If a setup works only by including a long-distance auxiliary measurement, the local premise can fail.

**Trial scope.** The scalar law is defined on all smooth Lorentzian trials, uses only the local metric and the single unit direction, commutes with coordinate changes including spatial reflection, and is smooth of some finite derivative order. There is no prescribed order. Locality in this theorem is a real physical restriction. There is also a version using a regular linearization and a local linear error bound in place of finite order, as in [the base theorem](Base.md), section 7. The record supplies the error model. It is not an extra field in the scalar law.

## 2 · Statement

For $1\le p\le\infty$ there are two cases.

| Observer comparison | Exactly the stable scalar rules |
|---|---|
| $p\ge2$ and $\liminf_{\ell\downarrow0}L(\ell)<\infty$ | $E=aG(n,n)+b_0$ |
| $p<2$ or $L(\ell)\to\infty$ | $E=b_0$ |

Here $G=\mathrm{Ric}-R g/2$. The letter $b_0$ denotes a universal scalar, separate from the direction $b$. In the first row the answer also satisfies a local linear bound in record distance. The second row is a loss of identifiability under the stated uniform demand. It does not mean that a world with imperfect clocks must have constant material density.

If a fixed symmetric material tensor including instruments agrees with the first expression on an open set of unit clock directions at every event, homogeneity and polarization give $T=aG+b_0g$. A physical application requires this matching condition and a reason to expect a stable local law. Varying energy excludes $a=0$. No dimension, coupling, matter spectrum, physical scale cutoff or accuracy of real clocks is selected by this result.

## 3 · From smooth metric perturbations to clock records

We first prove the upper estimate

```math
 d_{p,L}(g,f)\le C\|g-f\|_{C^1}
```

for $f$ near any smooth $g$ on a sufficiently small fixed setup. No bound on second derivatives of the perturbed metric is needed.

In a small tube with uniformly bounded cones, causal trajectories parametrized by $t$ have bounded coordinate speed. The short diamonds lie inside the chart with a buffer. One can restrict to a globally hyperbolic local region, for instance the interior of a wider flat comparison diamond whose cones contain all the local cones strictly. Causal curves between interior events remain in a compact interior subdiamond. Time separation is attained by the usual maximizing geodesic theorem, see also [Kunzinger and Sämann, theorem 3.30](https://arxiv.org/pdf/1711.08990#page=35). Straight timelike chords make the maxima positive. Smooth maximizing curves are timelike geodesics.

With $X^0=t$, $V=dX/dt$, the nonaffine geodesic equation is

$$
 \dot V^\mu=-\Gamma^\mu_{\alpha\beta}V^\alpha V^\beta
     +\Gamma^0_{\alpha\beta}V^\alpha V^\beta V^\mu .
$$

Thus on a uniformly $C^1$ bounded family with nondegenerate metric, the acceleration is bounded. The mean of $V$ along the chord is $q$. Consequently $V=q+O(\ell)$ all along any maximizing path. For sufficiently small $\ell_0$ these paths are uniformly timelike for **both** metrics. No common injectivity-radius bound or uniqueness of a maximizer is necessary.

Put $r_g(z,V)=\sqrt{g_z(V,V)}$. On the relevant compact velocity neighborhood bounded away from null directions, the difference $r_f-r_g$ and its first derivatives in position and velocity are bounded by $`C\|f-g\|_{C^1}`$. Evaluate the proper-time difference along a maximizer in either geometry. Since the positions stay within $O(\ell)$ of the start, the result is

```math
 \ell\,(r_f-r_g)(z,q) + O(\ell^2\|f-g\|_{C^1}).
```

One path gives a lower bound and the other an upper bound on $T_f-T_g$. Subtract this estimate at the two starts, whose separation in labels is $O(\ell)$. The first-order terms differ by $`O(\ell^2\|f-g\|_{C^1})`$. This proves the estimate. The same proof applies to clocks guided along straight label segments, by direct integration. It does not require access to their derivatives.

It follows that every scalar stable for the clock comparison satisfies R234's spatial continuity requirement. The local gain version also transfers. For clarity, the [included proof](Base.md) uses three steps. Small oscillations in individual derivative directions force polynomial dependence on the highest derivatives. A periodic array of polynomial patches selected by low-contrast windows eliminates every order above two and every degree above one at order two. Finally a short normal pulse removes the electric curvature trace. These steps leave exactly $aG(n,n)+b_0$. The starting point here is a protocol with elapsed times. No observer is handed a bound on the derivative of a metric component.

## 4 · What the clocks recover

Fix one smooth metric at a time. Uniformly on the starting patch,

$$
 T_g(z,q,\ell)
 =\ell r_g(z,q)+\tfrac12\ell^2 \partial_q r_g(z,q)+O_g(\ell^3).
$$

Indeed the maximizing path differs from $z+s q$ by $O(\ell^2)$ and its velocity differs from $q$ by $O(\ell)$. Expand the integrand around $(z,q)$. The constant linear coefficient of the velocity error integrates to zero by the endpoint constraint. The displacement and quadratic errors contribute $O_g(\ell^3)$. Subtract the two versions to find

$$
 \lim_{\ell\downarrow0}T_g/\ell=r_g(z,q),\qquad
 \lim_{\ell\downarrow0} C_g/\ell^2=\partial_b r_g(z,q).
$$

Suppose $L$ has finite lower limit and take a single sequence of baselines tending to zero along which $L\le M<\infty$. For a pair of smooth trials the first limit bounds the uniform rate difference by their record distance $D$. The second bounds the $L^p$ difference of directional rate derivatives by $M D$. These are pairwise limits, taken before considering different trials. No Taylor remainder uniform across trials is needed.

Square the rates to get $Q_g(q)=g(q,q)$. Write $q_0=(1,0)$, $q_i^\pm=(1,\pm v e_i)$ and $q_{ij}=(1,v(e_i+e_j))$. With $Q=Q_g$,

```math
 \begin{aligned}
 g_{00}&=Q(q_0),\\
 g_{0i}&=\frac{Q(q_i^+)-Q(q_i^-)}{4v},\\
 g_{ii}&=\frac{Q(q_i^+)+Q(q_i^-)-2Q(q_0)}{2v^2},\\
 g_{ij}&=\frac{Q(q_{ij})-Q(q_i^+)-Q(q_j^+)+Q(q_0)}{2v^2}\quad(i<j).
 \end{aligned}
```

Apply the same formulas to the derivatives of $Q$, using $\partial_b Q=2r\partial_b r$ and $\partial_i=(\partial_{q_i^+}-\partial_{q_0})/v$. Rates are uniformly close and the derivative of the base is bounded. For $D$ sufficiently small we have

```math
 \|\Delta g\|_{\infty,P}+\|\Delta(\partial g)\|_{p,P}\le C_g D.
```

All spacetime derivatives in the last expression are evaluated on the cut. There is no pointwise derivative guarantee for finite $p$. The factors $1/v$ and $1/v^2$ show why a very narrow fan can be poorly conditioned.

## 5 · Why the square matters

When $p\ge2$ the recovered derivative error controls its $L^2$ norm. Write $K$ for the normal rate of the positive spatial metric with the conventional factor of one half. The Gauss identity is

```math
 2G(n,n)={}^{(d)}R_h+(\mathrm{tr}_h K)^2-|K|_h^2 .
```

Including the spatial volume, integrate each spatial second derivative in the curvature once by parts. For a fixed window every term is now a sum of terms of the forms

```math
 w A(g),\qquad \partial_iw\,B(g)\partial g,\qquad
 w\,C(g)\partial g\,\partial g .
```

Here each letter represents smooth coefficients and a finite list of contractions. The displayed products use first derivatives of the spacetime metric on the cut. Uniform closeness to a smooth base keeps coefficients in a compact nonsingular region. Their differences are $O_g(D)$. For the quadratic terms use

```math
 \|xy-uv\|_1\le\|x-u\|_2\|y\|_2+\|u\|_2\|y-v\|_2 .
```

Both derivative norms stay bounded locally. Window heights and slopes are uniformly bounded, so the output difference is $O_g(D)$ for all windows at once. This proves sufficiency for the first row. The volume term alone is stable by the uniform rate estimate for every $p,L$.

The use of squares comes from energy containing products of geometric rates. It is a result about the requisite spatial error control. It does not assume Gaussian noise, independent samples, quantum probabilities or the Born rule.

## 6 · Two sharp obstructions

### A · Relaxing the small-scale tolerance

On a fixed tube compare the conformally flat metrics $g_N=e^{2A_N}\eta$ to Minkowski space, with $A_N=N^{-1}\sin Nt$ in fixed units. Values approach flat uniformly and first derivatives are bounded. On the initial slice the spatial metric equals the Euclidean one and $K=h$. Consequently $G(n,n)=d(d-1)/2$ at every point of the cut, compared with zero for flat space.

Every leg time differs by at most $C\ell/N$ by conformal comparison, since the causal curves agree and lengths are multiplied pointwise by a factor near one. Section 3 also gives $|\Delta C|\le C\ell^2$ uniformly, using only a bounded first derivative and common cone and velocity margins on short links. Thus the second part of the record distance is at most

$$
 C\sup_{0<\ell\le\ell_0}\frac{\min(1,1/(N\ell))}{L(\ell)} .
$$

If $L(\ell)\to\infty$, first make the short-baseline tail small uniformly using $1/L$. On the complement the bound tends uniformly to zero. The ordinary leg term tends to zero too. The integrated Einstein projection therefore has a fixed discrepancy at vanishing record distance. No nonzero coefficient $a$ survives. This proof uses trial metrics. [The wave paper](Waves.md) supplies exact Einstein histories with nonnegative material energy and an identical bound in four dimensions.

### B · Allowing the timing error to concentrate

Consider instead

```math
 g_\delta=e^{2A_\delta}\eta,\qquad
 A_\delta=\sqrt\delta\,F(t/\delta)\,\psi(x^1/\delta)
```

with smooth bumps supported in $(-1,1)$, $F(0)=0$, $F'(0)=1$ and $\psi$ nonzero. On the initial cut $h$ is flat and $K=\delta^{-1/2}\psi(x^1/\delta)h$. Hence

$$
 G(n,n)=\tfrac12 d(d-1)\delta^{-1}\psi(x^1/\delta)^2.
$$

Its integral against a fixed window positive near the central plane has a strictly positive limit by substitution. The first leg error divided by $\ell$ is uniformly $O(\sqrt\delta)$, for both starts.

In the second term either leg can encounter the perturbation only if $|x^1|\le2\delta$, since the Minkowski causal cone also bounds the speed of every curve from the common departure event, and all perturbations end by $t=\delta$. Translate a candidate path from the unshifted leg by $\ell b$ to the shifted leg. Conformality makes the path classes identical after translation. The conformal factor has gradient at most $C/\sqrt\delta$. The two lengths then differ by at most $C\ell^2/\sqrt\delta$, uniformly in the path. This passes to their suprema. In flat space $C_g=0$. Thus

$$
 d_{p,L}(g_\delta,\eta)\le C\left(\sqrt\delta+\delta^{1/p-1/2}\right)
$$

for finite $p$, since $L\ge1$. For $p<2$ this tends to zero. At $p=2$ the concentration no longer disappears in the unrelaxed quadratic comparison. The proof concerns the spatial distribution of errors. It uses an ideal continuous array of possible starting points.

Together with section 3 these obstructions prove the table for all admissible $p,L$. A spatial pulse in an otherwise unrestricted trial is a demanding test. The available material in nature may impose a bandwidth or prevent this concentration.

## 7 · From all potential experiments to finitely many actual clock queries

A fixed clock protocol at a fixed location and scale gives a continuous scalar coordinate on this record space because the first term bounds the error of each leg time. Equality of all such coordinates implies zero record distance. The output is the bounded function of windows with the sup metric. The following result also applies to other measurement problems.

**Finite-probe theorem.** On a compact prior of records, if the desired response is continuous and agreement on all individual probes forces the same response, then at each positive tolerance some **finite** menu of probes and a common **positive** accuracy suffice.

For a requested error $\epsilon$, the pairs in the prior with output distance at least $\epsilon$ are compact. For each pair there is a probe and a positive threshold such that the two scalar readings differ by more than that threshold. These strict inequalities define open sets covering the bad pairs. A finite subcover supplies a menu. The smallest threshold $\delta$ works for every pair. If there are no bad pairs no query is needed. When each measurement error is at most $\delta/2$, any two inputs consistent with the readings have outputs differing by less than $\epsilon$. Use smaller error to allow quantization. Compactness bounds each selected reading, so a finite number of symbols suffices. This is the theorem [finite_probes](Record.lean) with the decoding argument supplied here.

Separation by all probes alone does not ensure a stable finite menu on an unrestricted set. An unlimited family of fine waves can leave any fixed finite accuracy inadequate. [An exact indistinguishability construction](Inversion.md) even permits certain finite adaptive endpoint queries with zero measurement error. Its histories need not lie in a compact prior in the decisive record distance.

## 8 · What a physical observer would need

If the two stored durations each have worst absolute error $\eta$, the comparison error is at most $2\eta$. To guarantee comparison error at most $\epsilon\ell^2$ using only that bound one needs $\eta\le\epsilon\ell^2/2$. Halving the baseline quarters this worst-case allowance. Common errors may cancel. A different sensor that measures the difference directly faces a different budget. The table classifies a choice of observable and error model. It does not imply every possible observer must implement this apparatus.

The clock experiment requires event placement, direction control, a maximizer or guided path, memory during a route, and adequate precision. The theorem supplies neither a physically unlimited supply of clocks nor an argument that observations choose the stated topology. The [material device calculation](Device.md) studies a different sensor that is itself part of the gravitating solution. A derivation tying the resources of such an instrument to the general four-event protocol remains open.
