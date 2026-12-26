# Identical reports, different material energy

**Daniel John Murray · The Bounded Observer · R235 · Analytical draft**

[Guide](README.md) · [Literature](Prior.md) · [Calculation](inversion.py) · [Output](inversion.txt)

A clock receives messages along light rays at times of its choice. It can change its next question after seeing each answer. Even if every answer is exact, it can miss almost the entire material energy passing it. A quantitative bound on how quickly a distortion changes restores a sharp inverse estimate.

## 1 · Two results

We use a linearly polarized family in the same Rosen geometry as the circular example. The target $Q$ is the mean material energy density along a particular freely falling clock, normalized to lie between zero and one.

* **Without a uniform regularity bound**, every deterministic protocol terminating after finitely many phase queries on each input has worst-case absolute error at least $1/2$. Returning $1/2$ achieves that bound. For any $\epsilon>0$ a pair can agree exactly on the entire report while giving $Q>1-\epsilon$ and $Q<\epsilon$.
* **With a known bound $|h''|\le K$, $K>0$**, the optimal worst-case error has order $m^{-2}$ for $m$ phase intervals, even allowing adaptive choices. The upper bound uses just one optical moment per interval. The lower bound survives much richer data, including all local metric derivatives at the sampled phases, the full geodesic transfer between these phases, parallel transport along those geodesics and free scalar and electromagnetic test-wave transfer in a specified sector.

The underlying Einstein–Maxwell solutions have positive material energy. These are inverse results within a solution family. They assume the gravitational field equation and do not derive it.

## 2 · The clock and its source

On $0\le u\le1$ use signature $+---$, $8\pi G=1$ and

```math
 ds^2=2du\,dv-b_1^2 dx^2-b_2^2 dy^2,\qquad
 b_1=a e^{h/2},\quad b_2=a e^{-h/2},\quad a=\cos u .
```

Allow arbitrary smooth $h$ with $|h'|<2$. The only nonzero Ricci component is

$$
 R_{uu}=-b_1''/b_1-b_2''/b_2=2-h'^2/2 .
$$

Scalar curvature is zero. In electromagnetic units with stress $T_{ab}=-F_{ac}F_b{}^c+g_{ab}F_{cd}F^{cd}/4$, take

```math
 F=b_1\sqrt{2-h'^2/2}\,du\wedge dx .
```

It is closed, its scalar contraction vanishes, and the only contravariant entries have indices $v,x$ and depend only on $u$. Hence $\partial_a(a^2 F^{ab})=0$. Its stress is precisely $`R_{uu}\,du^2`$. The source field itself gravitates.

Take the marked geodesic clock with $x=y=0,\ v=u$, unit tangent $(\partial_u+\partial_v)/\sqrt{2}$ and $`d\tau=\sqrt{2}\,du`$. Its proper-time mean material energy reading is

```math
 Q(h)=\int_0^1 (1-h'(u)^2/4)\,du .
```

A point reading could directly see local stress. The target is the mean over the whole trip. Specifying the clock and proper-time interval fixes a physical comparison between the solutions.

## 3 · What one report contains

Include phases 0 and 1. A query can add another phase, with arbitrary precision. Give the observer the following ideal data.

1. The germ of the background metric and electromagnetic field at each marked phase. Equality of germs means equality on some neighborhood whose width is unspecified. A fixed-width strip of continuous data is a stronger measurement.
2. The two numbers between every pair of marked phases $`l<r`$,

```math
 L_i(l,r)=\int_l^r b_i^{-2}\,du,\qquad i=1,2 .
```

These optical moments add over adjacent intervals. For a null displacement confined to transverse axis $i$, $2\Delta v=(\Delta x_i)^2/L_i$. The coordinate labels require calibration. Granting the full data gives a favorable test of observability. The upper bound assumes access to the indicated moments.

**Geodesics.** For any causal geodesic with nonzero phase rate, $u$ is affine. The conserved quantities are $p_i=b_i^2 dx_i/du$ and $C=g(dX/du,dX/du)$. Therefore

$$
 \Delta x_i=p_i L_i,\qquad
 2\Delta v=C\Delta u+\sum_i p_i^2 L_i .
$$

These equations fix the geodesic map, the relation between two events and elapsed proper time. The endpoint tangents determine observed Doppler shifts. At distinct phases the $L_i$ are positive. The inverse relation has no transverse singularity here. Near the marked endpoints these local transfer maps remain identical whenever the germs and moments agree, since varying an integration endpoint adds only local data. This includes the derivatives used for geodesic deviation. Causal geodesics with constant $u$ run along $\partial_v$.

**Parallel transport.** Use components $Z_i=b_i V^i$ of a transported vector $V$. Its $V^u$ stays constant. The connection gives $Z_i'=p_i(1/b_i)'V^u$. Put $q_i=p_i\Delta(1/b_i)$. The map is

$$
 Z_{\rm out}=Z_{\rm in}+q V^u,\qquad
 V^v_{\rm out}=V^v_{\rm in}+q\cdot Z_{\rm in}+\tfrac12|q|^2 V^u .
$$

The last identity follows by preserving the norm and extending linearly from $V^u\ne0$. Thus the same report fixes every such transport, including linked segments.

**Finite wavelengths.** For a free, minimally coupled test scalar of mass $\mu$, consider a Fourier mode $\phi(u)e^{-ipv+ik\cdot x}$ with $p\ne0$. The Klein–Gordon equation gives

$$
 -2ip(\phi'+a'\phi/a)+(\mu^2+\sum_i k_i^2 b_i^{-2})\phi=0 .
$$

The transfer multiplier from $l$ to $r$ is

$$
 \frac{a(l)}{a(r)}
 \exp\left[-\frac{i}{2p}\left(\mu^2(r-l)+\sum_i k_i^2 L_i(l,r)\right)\right].
$$

For an independent test Maxwell field in gauge $A_v=0$, the $u$ Maxwell equation gives $\partial_v A_u=\sum_i b_i^{-2}\partial_i A_i$ when $p\ne0$. Substitution in the transverse equations gives, with $D_i=a^2/b_i^2$,

$$
 2\partial_u\partial_v A_i+(D_i'/D_i)\partial_v A_i
 -\sum_j b_j^{-2}\partial_j^2 A_i=0 .
$$

The remaining equation follows from the divergence identity and $p\ne0$. Each polarization has the scalar phase with $\mu=0$ and prefactor $\sqrt{D_i(l)/D_i(r)}$. Thus matched reports give equal test-wave transfer for **every** such momentum, including superpositions with smooth compact momentum support away from $p=0$. No short-wavelength approximation is used. This does not include charged probes interacting directly with the source, probe backreaction, the $p=0$ sector or detectors monitoring the path continuously.

## 4 · Exact ambiguity for any finite deterministic protocol

Run the protocol on $h_0(u)=\kappa u$ for $0<\kappa<1/4$. Keep the finitely many phases it chooses fixed for the construction. Modify the metric in the intervening intervals while leaving both moments unchanged on each interval.

Let $\chi$ be a smooth cutoff between zero and one, supported strictly inside the union of these gaps, equal to one except on a set of arbitrarily small length. Let $P$ be a smooth periodic function with $|P'|\le1$ and period mean $\langle P'^2\rangle$ arbitrarily close to one. For example integrate $\tanh(B\sin\theta)$ over phase, using its zero mean, and take $B$ sufficiently large. Put $d=2-2\kappa$ and take

$$
 \widetilde h_n=h_0+\frac d n\chi(u) P(nu).
$$

The perturbation tends uniformly to zero. Its derivative is $d\chi P'(nu)+O(1/n)$.

### Repairing the two moments exactly

On each gap select two nonnegative, nonzero smooth bumps $U,V$ with disjoint supports strictly inside it, $U$ to the left of $V$. Add $\alpha U+\beta V$ to $\widetilde h_n$. The constraints are the two integrals of $w e^{\pm h}$ with $w=\sec^2u$. At $h_0$ the Jacobian columns are

$$
 \left(\int w e^{h_0}U,\ -\int w e^{-h_0}U\right),\qquad
 \left(\int w e^{h_0}V,\ -\int w e^{-h_0}V\right).
$$

They are independent. The magnitude ratio of the two entries in a column is a weighted mean of the strictly increasing function $e^{2\kappa u}$ on that bump. The implicit function theorem with the perturbation as a continuous-function parameter gives exact corrections $(\alpha_n,\beta_n)\to(0,0)$. Only the perturbation's value needs to be small in uniform norm for this step. The corrections therefore vanish also in first derivative. Finitely many gaps can all be corrected for the same sufficiently large $n$.

The resulting $h_n$ agrees with $h_0$ near every marked phase and has $|h_n'|\le\kappa+d+o(1)<2$. All earlier answers are identical, step by step, so deterministic adaptive choices produce precisely the same later queries and stopping decision.

### Size of the hidden difference

The cross term with $h_0'=\kappa$ integrates to zero because the perturbation vanishes at the endpoints. Periodic averaging on the fixed gaps gives

```math
 Q(h_n)\longrightarrow
 1-\kappa^2/4-(d^2/4)\langle P'^2\rangle\int_0^1\chi^2\,du .
```

Choose $\kappa$ small, then choose $P$ and the cutoff after the reference run, then $n$ large. The two means approach opposite ends of the allowed interval. Every common estimate incurs at least half the gap on one of the two histories. The supremum of the error is at least $1/2$ for every deterministic procedure, even though every sampled answer has infinite precision. A constant midpoint attains this worst-case guarantee.

The reference has a small **nonzero** shear. Setting $\kappa=0$ at the start would lose Jacobian rank. In fact equality of both moments to those for $h=0$ forces $\int w(\cosh h-1)=0$ and hence $h=0$. This exceptional case is why a direct comparison with the completely undistorted metric would miss the obstruction.

### A common signal that gravitates

Reserve a fixed fraction $0<\theta<1$ of the unit density for a second polarization of the source field itself. Replace $F$ by

```math
 F=du\wedge\left(b_1\sqrt{2(1-\theta)-h'^2/2}\,dx
                 + b_2\sqrt{2\theta}\,dy\right).
```

Both components solve the source-free Maxwell equations. Their squared physical amplitudes add in $T_{uu}$, so the metric equation is unchanged. The second component contributes exactly $\theta$ to the marked clock's density in both histories. Restrict $|h'|<2\sqrt{1-\theta}$. In section 4 take $\kappa$ sufficiently small and $d=2\sqrt{1-\theta}-2\kappa$. The moment correction still works and the two means can approach 1 and $\theta$ respectively. The deterministic minimax error becomes $(1-\theta)/2$ with the midpoint of this range attainable. This explicitly budgets a co-propagating electromagnetic signal. It leaves the stress of a timelike receiver and its control system unresolved.

## 5 · A known bound restores inference

Suppose $|h''|\le K$. This restricts the change in shear in the chosen clock normalization. Put $s=\tan u$, $S=\tan1$, $W=1+s^2$, $f(s)=h(\arctan s)$. For $m\ge3$ take $m$ equal bins in $s$ of width $\Delta=S/m$. Then

```math
 L_2=\int_{\rm bin} e^f\,ds,\quad
 Q=1-\tfrac14\int_0^S W f'^2\,ds,\quad
 W f'=h',\quad |f''|\le K+2.
```

Indeed $f''=(h''-2s h')/W^2$ and $2s\le W$. The primes on $h$ still denote $u$ derivatives. Suppose each $\log L_2$ is known to absolute error $\eta$. If two compatible profiles $f,g$ give the same noisy report, in **each bin** there is a point where $|f-g|\le2\eta$. Their moment ratio is a weighted mean of $e^{f-g}$.

For any $s$ choose three consecutive bins containing $s$ in their union. Use those points from the first and third bins, separated by at least $\Delta$. Linear interpolation or extrapolation to $s$ has sum of absolute coefficients at most five. The interpolation error is bounded by $`\frac12\|(f-g)''\|_\infty`$ times the product of the distances to the two points. Thus

```math
 \|f-g\|_\infty\le10\eta+9(K+2)\Delta^2 .
```

Integrate $\int W(f'+g')(f-g)'$ by parts. The two endpoint terms cost at most $`8\|f-g\|_\infty`$ altogether. The integral of $|(W(f'+g'))'|$ is at most $2K$ by returning to $u$. Consequently

```math
 |Q(f)-Q(g)|\le(2+K/2)\,[10\eta+9(K+2)\Delta^2].
```

Return the midpoint of the infimum and supremum over the compatible profiles. Its error is at most half this bound. This is an existence estimate for an estimator, with no efficiency claim for constrained optimization. Taking $\eta$ of order $m^{-2}$ suffices to preserve the rate.

## 6 · Why no adaptive choice beats the exact-data rate

Fix $\kappa=1/2$ now and run any exact protocol using at most $m$ intervals on $h_0=\kappa u$. For an arbitrary resulting gap $[l,l+D]$, set $z=(u-l)/D$ and seek a change

$$
 h=h_0+\delta D^2\Phi(z),\qquad
 \Phi=F_0+A U+B V .
$$

Here $F_0,U,V$ are three fixed nonnegative, nonzero smooth bumps on disjoint closed supports inside $(0,1)$, with $U$ to the left of $V$. We need exact moment corrections with a single $\delta>0$ independent of how short the gap is.

Write $E(x)=(e^x-1)/x$ with $E(0)=1$ and define

```math
 J_\pm=\int_0^1 w(l+Dz)e^{\pm\kappa D z}
       \Phi(z) E(\pm\delta D^2\Phi(z))\,dz .
```

The corresponding changes in the two moments are $\pm e^{\pm\kappa l}\delta D^3 J_\pm$. Solve for $(A,B)$ by requiring both expressions below to vanish.

$$
 \frac{J_++J_-}{2},\qquad \frac{J_+-J_-}{2D}.
$$

The quotient is smooth at $D=0$ since its numerator vanishes there for all parameters. The pair at $D=0$ is $w(l)(\int\Phi,\kappa\int z\Phi)$. At $\delta=0$ the system is affine in $(A,B)$ with invertible matrix for every $D>0$ by the ordered-support argument of section 4. At $D=0$ invertibility follows from the different means of $z$ on the two supports. The solution at $\delta=0$ consequently varies continuously on the compact triangle $0\le D\le1,\ 0\le l\le1-D$. The ordinary implicit function theorem and a finite subcover give a common positive range of $\delta$ in which exact solutions exist with uniformly bounded coefficients. No uniqueness across different local branches is needed.

Now $\Phi'$ and $\Phi''$ are uniformly bounded. Choose a common $\delta>0$ small enough for $|\kappa+\delta D\Phi'|<2$ and $|\delta\Phi''|\le K$ in every gap. Glue the profiles at all marked phases, where they already agree on neighborhoods. The same adaptive protocol gives the same reports. The mean difference satisfies

$$
 Q(h_0)-Q(h)
 =\frac{\delta^2}{4}\sum_j D_j^3\int_0^1(\Phi_j')^2 dz
 \ \ge\ \frac{\delta^2\int_0^1(F_0')^2 dz}{4m^2}.
$$

The cross term vanishes as before. The disjoint supports give the integral bound and convexity gives $\sum D_j^3\ge1/m^2$. Thus at least half the displayed lower bound applies to the worst-case error of every deterministic estimator. Together with section 5 this proves the optimal order for fixed $K>0$. The lower constant depends on $K$ and can go to zero with it.

## 7 · An explicit pair on the uniform optical grid

Here no implicit correction is necessary. Use the equal bins in $s$ of section 5. Take the smooth periodic function $P(z)$ equal on the unit period to $\exp(1-1/(1-t^2))$ when $|t|<1$, $t=3(z-1/2)$, and zero elsewhere. Compare

$$
 f_j(s)=\delta\Delta^2P(js/\Delta),\qquad j=1,2,\qquad \delta=1/200 .
$$

Both profiles vanish near all bin boundaries. Each optical moment is identical for both profiles because each bin averages one or two complete copies of the same integrand in $s$. The source remains positive. Indeed $|P'|\le9$ follows from $q^2 e^{1-q}\le4/e$ for $q=1/(1-t^2)\ge1$, and $|h_j'|=|W f_j'|<4\delta\cdot2\cdot2\cdot9<2$. The second derivatives stay uniformly bounded because $\Delta^2$ cancels the two differentiation factors.

The hidden difference is exactly

```math
 Q(f_1)-Q(f_2)=\tfrac34\delta^2\Delta^2(S+S^3/3)\int_0^1 P'(z)^2\,dz .
```

On a bin starting at $l$ in the $s$ coordinate, substitute the period variable in each copy. The resulting difference in weight factors is
$2W(l+\Delta z/2)+2W(l+\Delta(1+z)/2)-W(l+\Delta z)$.
Its quadratic term cancels. Symmetry of $P'^2$ replaces $z$ by $1/2$ when integrating that affine expression. The result is three times the bin average of $W$, times $\int P'^2$. Summing gives the formula. In [the numerical example](inversion.txt) multiplying the gap by $m^2$ gives approximately $0.0011630134$ for every tested mesh.

## 8 · Interpretation and escape routes

The relevant extra information is a quantitative bound on how quickly shear can change. Smoothness alone does not provide a *common* bound. Higher carrier frequency alone also fails when the only data are transfers across fixed gaps. Continuous coupling to matter through a gap, a trigger that monitors curvature until a threshold is reached, or a report of a whole time interval can access different information. The marked geodesic clock and the added probe signals here are ideal test systems.

The minimax result concerns a deterministic guarantee. With independent uniform random phases and direct exact local density readings, the sample mean is unbiased and its variance is at most $1/(4n)$ for $n$ samples. That is a different probabilistic guarantee. A finite instrument would still need an account of its coupling, errors and stress.

[The calculation](inversion.py) checks the two-moment construction, a distinct example with exact equality by periodic tiling, the transfer algebra and the effect of finite sampling. The existence and worst-case arguments are analytical. They await external review.
