[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R131/Echo/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# A reflection read by two binary questions

**Daniel John Murray · Bounded Observer R131 · 25 December 2026 · Model and proof**

[Reduced trial budget](Zoom.md) · [Spatial comparison](Join.md) · [The six-trip test](../Law/README.md) · [Synthetic replay](../../../../papers/signal-2026-12-25/Inside-R131/Law/check.txt) · [Clock versions](Clock.md) · [Arithmetic](../../../../papers/signal-2026-12-25/Inside-R131/Echo/bounds.py) · [Output](../../../../papers/signal-2026-12-25/Inside-R131/Echo/bounds.txt) · [Lean](../../../../papers/signal-2026-12-25/Inside-R131/Echo/Echo.lean) · [Dependencies](../../../../papers/signal-2026-12-25/Inside-R131/Echo/Echo-log.txt)

Two waves start on the same patch, travelling in opposite directions. One points at a wall. The other is a reference copy of the wave we would like to receive after reflection. Mark the alternatives coherently with two values of a single bit. A comparison of that bit with a radiation clock can say when the echo arrives, even though nobody resolves the list of energies or looks at a selected moment of the history.

The **short** trip calibrates the single-channel load of R130 without counting bright lines. The **long** trip measures an integrated travel time in the cell of R129. Neither procedure proves which individual eigenvalue moved. The [weak-line example](../Blind/README.md) explains the difference.

## The fixed observation law

Assume the homogeneous spatially flat Einstein cell, radiation time and quantization of R129. Take scale $a\in[0,9W]$, $P=W^4$ with $W\ge2^{20}$ and Dirichlet walls. In the rescaled constraint
$$
 C=q+H,\qquad H=(4P)^{-1}\partial_a^2+2P g(a)+V(a)
$$
the radiation clock has a conserved offset $q$ with proper-lapse energy $(P+q)/a$. These dynamical inputs are hypotheses. See [Lemos on radiation time](https://arxiv.org/abs/gr-qc/9511082). The continuous clock uses the [group averaging prescription](https://arxiv.org/abs/gr-qc/0011112) discussed in the [gate construction](../Gate/README.md). It gives a physical inner product on weak solutions.

Write $I,O$ for normalized incident and outgoing reference packets. Give both the same $H$ and an extra degenerate marker. Start with
$$
 \Psi=(|0\rangle I+|1\rangle O)/\sqrt2 .
$$
The constant clock profile on $|q|<1024$ selects the band projection $B$ of $H$. Put $p=\langle\Psi|B|\Psi\rangle$. At delay $T$ define $D_T=e^{iqT}|1\rangle\langle0|$. Read $D_T+D_T^\dagger$ or $(D_T-D_T^\dagger)/i$ on independently prepared copies. Both tests have outcomes $\pm1$ and commute with the constraint. The first mean plus $i$ times the second mean is
$$
 Z(T)=\frac{\langle O|B e^{-iHT}|I\rangle}{p}.
$$
This follows term by term from $q=-E$ and includes whole eigenspaces. Orthogonality of $I,O$ is unnecessary. See [Clock.md](Clock.md) for a finite approximation. The ability to implement a delay conjugate to radiation energy and prepare the relative coherence is a resource.

If each packet loses at most $b_0$ in norm outside the band, $1-p\le b_0^2$. The numerator changes by at most $b_0^2$ by Cauchy–Schwarz on the rejected subspace. Its retained magnitude is at most $p$ by the arithmetic and geometric mean inequality. Thus $|Z(T)-\langle O|e^{-iHT}|I\rangle|\le2b_0^2$.

## A reflected trial wave

Use a coordinate $x$ measured from the reflecting wall and a packet center $x_0$ where $g=1,V=0$. Define

```math
 X(x)=\int_0^x g^{-1/2}\,ds,\quad
 \Phi(x)=2P\sqrt2\int_0^x\sqrt g\,ds+\int_0^x V/\sqrt{2g}\,ds .
```

Write $X_0=X(x_0)$ and $\Phi_0=\Phi(x_0)$. The short trip is scalar in the incident direction wherever the trial wave is supported. The long trip uses a scalar cell. Let $h$ be a real even unit envelope of width $w$ supported on $[-w/2,w/2]$. Put
$$
 I(x)=e^{2iP\sqrt2(x-x_0)}h(x-x_0),\qquad O(x)=\overline{I(x)} .
$$
The positive carrier moves toward smaller $x$ because the kinetic term has the gravitational sign. With $A=g^{-1/4}$ use
$$
 u(x,T)=A e^{-i\Phi_0}
 \left[e^{i\Phi(x)}h(X-X_0+\sqrt2 T)
       -e^{-i\Phi(x)}h(-X-X_0+\sqrt2 T)\right].
$$
The first term equals $I$ at zero time and the second term starts outside. The difference vanishes at the reflecting wall. The sum of squared norms before interference is one, by $A^2dx=dX$ and reflection. The same identity holds for a differentiated envelope with one replaced by the corresponding squared norm, until support hits the other wall.

Strip the leading phase $\exp(\pm 2iP\sqrt2\int_0^x\sqrt g)$ from each branch. Call the remainder $F_\pm$ including its amplitude and the smaller phase. The leading kinetic term cancels $2Pg$. The first derivatives give transport at speed $\mp\sqrt{2g}$, since $2\sqrt g A'+(\sqrt g)'A=0$ and $\sqrt g X'=1$. The extra phase cancels $V$. The exact residual in $i\partial_T-H$ is the sum of the two remaining second derivatives $-F_\pm''/(4P)$ with their leading phases. Its integrated norm bounds the error by unitarity. Compact trial support bounds this error even though the exact evolution can spread at once.

## Short trip · calibrating a local load

Take $x=9W-a$, $x_0=3/4$, $w=1/2$, and $h\propto\cos^{20}(\pi x/w)$ on its support, extended by zero. For $x\le1$ let $g=1$ and place the R130 load in one fixed internal direction. In that direction use $V=t f$, $t=\gamma s\in[0,8]$, with $f=280(2x)^3(1-2x)^3$ on $[0,1/2]$ and zero elsewhere. The profile integrates to one. Beyond $x=1$ allow **any fixed bounded Hermitian potential**. At $T_s=2x_0/\sqrt2$ the reflected envelope fits the reference exactly. Neither branch of the trial state reaches the unknown region during this comparison.

The local phase correction has first derivative bounded by 25 and second derivative by 600 since $|V|\le35$ and $|V'|\le840$. The envelope has derivative norms up to order 20 bounded by $B_s^j$ with $B_s=40\pi$ by its finite Fourier expansion and zero boundary jets. Hence the norm error is at most
$$
 \frac{\sqrt2 T_s}{4P}(B_s^2+50B_s+625+600).
$$
At launch the conjugated operator acts as $\pm i\sqrt2\partial_x+\partial_x^2/(4P)$. The packet is in the domain of $H^{10}$ because of the boundary jets. Applying the spectral theorem gives the tail norm $b_0\le[(\sqrt2 B_s+B_s^2/(4P))/1024]^{10}$. The unperturbed huge carrier phase is common, so
$$
 Z_t(T_s)=-e^{-4iP\sqrt2 x_0}e^{-i\sqrt2 t}+\epsilon,\qquad |\epsilon|<10^{-13}.
$$

Suppose $0\le\gamma\le8$. Compare settings 0 and $s=1/4$. Project the two empirical complex means onto the unit disk and multiply the second by the conjugate of the first. With total complex error at most $\eta$ on each mean, including propagation, this product is within $2\eta$ of $e^{-i\sqrt2\gamma/4}$. Fit the nearest point on the allowed arc. The chord between the fit and the true phase is at most $4\eta$. The arc length is below $\pi$, so $\lvert\widehat\gamma-\gamma\rvert\le4\sqrt2\pi\eta$. This assumes the same phase convention between runs. With no upper bound a single such comparison has aliases.

For a bright baseline in the R130 band the first strength has $`|t_*-\pi\sqrt2|\le2\sqrt2\,10^6/P`$ by its local phase estimate. A positive gain bracket thus gives a bracket on $`s_*=t_*/\gamma`$. It predicts the setting. It cannot identify the branch or guarantee detection of all intervening peaks. Uncontrolled changes to the reference phase can even imitate a change of gain.

## Long trip · measuring a travel time without the carrier phase

Use $x=a$, $x_0=8.5W$, $w=W/2$, $h=\sqrt{8/(3w)}\cos^2(\pi x/w)$ on its support. Use $V=0$, $1\le g\le4$, $g=1$ on $[8W,9W]$, $|g'|\le56/W$, $|g''|\le2560/W^2$. These include the [six profiles](../Law/Cell.md). Write
$$
 \ell=2X_0/W\in[9,17],\qquad z=\sqrt2 T/W.
$$
Only use $8\le z\le\ell$. The incident branch has no overlap with the reference in this range. The reflected trial packet stays short of the far wall throughout. The useful overlap is an ordinary autocorrelation since the reference is supported in the free part. With $u=2(\ell-z)$ it gives
$$
 Z(T)=-e^{-2i\Phi_0}K(u)+\epsilon,\qquad
 K(u)=\tfrac13\left[(1-u)(2+\cos(2\pi u))+\tfrac{3}{2\pi}\sin(2\pi u)\right]
$$
for $0\le u\le1$, and $K=0$ for $u>1$. Integrate the product of the two cosines squared on their overlap to obtain this expression. Taking the magnitude removes the phase, even if it differs between settings. If it varies between individual preparations inside one setting the measured coherence can be lost.

For the long trip, $|A''/A|\le1620/W^2$, $|2A'X'/A+X''|\le56/W$ and $(X')^2\le1$. The envelope and first derivative vanish at its endpoints. The first two derivative norms are at most $(4\pi/W)^j$ for $j=1,2$. The trial residual therefore gives a norm error at most
$$
 \frac{\sqrt2 T}{4PW^2}(1620+56\cdot4\pi+(4\pi)^2).
$$
Use $b_0\le(\sqrt2 B_l+B_l^2/(4P))/1024$ with $B_l=4\pi/W$ at launch. Together these give $|\epsilon|<10^{-15}$.

### A bounded search

The rising edge of the echo crosses $1/6$ at $z=\ell-1/4$. The envelope is symmetric and strictly decreasing away from its center. Its autocorrelation decreases strictly for positive displacements up to one width, as follows by writing each envelope as a positive mixture of centered interval indicators. Intersection lengths never increase on separation, and positive sets of pairs strictly decrease between any two such displacements. On $0.45\le u\le0.55$,
$$
 -K'(u)=\tfrac23(1-\cos(2\pi u)+\pi(1-u)\sin(2\pi u))>0.9
$$
using $\cos(2\pi u)<-0.95$ and $|\sin(2\pi u)|<0.315$.

Allow absolute complex error at most $\eta=0.000015$ including all systematics and sampling. Starting at 8, advance by $1/8$ until the magnitude first comes within $\eta$ of the threshold or clears it. A value within $\eta$ implies the true magnitude is within $2\eta$. Hence $u$ must be in the derivative interval, and the estimated $\ell=z+1/4$ has error below $2\eta/1.8$. A value farther from the threshold decides which side of the crossing we are on. The first grid point at or above the true crossing is still at least $1/8$ short of $\ell$, so no argument assumes the formula after the wave reaches the far wall. On a strict bracket, bisect twelve times with the same early stopping rule. The final half-width is at most $1/65536$. In all cases **the time error in $\ell$ is below $0.00002$**.

Allow 73 grid points and 12 bisections per setting. With $3\cdot10^{11}$ independent repetitions on each of two axes at each queried delay, each empirical mean has error at most $10^{-5}$ except with probability at most $2e^{-15}$ by Hoeffding. A union bound over six settings and all queries costs below 0.001. Adaptive choices use fresh independent preparations conditional on past choices. This leaves room for $5\cdot10^{-7}$ complex systematic error in addition to the ideal propagation bound. The worst budget is 306 trillion binary trials. This is a sufficient bound for a conservative design. No trial count of this size was executed or shown necessary.

The test uses the trial clock scale of the assumed cell. To test a rival from raw observations, require it to supply the same delay-to-time extraction with the stated accuracy or independently measure travel time. A rival with a different dispersion, packet distortion or measurement law can change this conversion. The [sign theorem](../Law/README.md) concerns travel times once obtained.

The [adaptive version](Zoom.md) substantially reduces this sufficient cost by varying the packet width.

The [formal proof](../../../../papers/signal-2026-12-25/Inside-R131/Echo/Echo.lean) covers clock and search error arithmetic. The packet construction, physical inner product, autocorrelation and probability statements are analytic arguments.
