# Can the observing apparatus obey the law it is testing?

**Daniel John Murray · The Bounded Observer · R222 · Main synthesis**

[Guide](README.md) · [Tested law](Motion.md) · [Timer estimate](Reference.md) · [Independent records](Separate.md) · [Calculation](recoil.py)

A small momentum kick normally presumes something else absorbs momentum. A clock switch normally presumes a stationary support. Both can be put inside the experiment. The construction below uses six carriers per station, all having the same initially unknown dispersion. It works for the successful band and the counterexample. It requires engineered interactions. It establishes compatibility of the test with energy and momentum conservation within this model.

## 1 · The apparatus can erase the very signal we need

Use one station of [Separate](Separate.md) with $a=\delta(y-x)$ and central momentum $p$. A single identical recoil particle changing momentum from $p+a/2$ to $p-a/2$ conserves momentum and removes the unwanted linear phase. It also contributes a cubic phase. In the triple test $y=-x$ this just exchanges the momenta of the target and the recoil particle. Their total energy is unchanged **for every dispersion** on the central rays. Such a test would report perfect contrast even in the failed model.

We need the recoils to remove the linear term while **retaining** the target cubic. For centred collinear recoils a solution is

$$
 \gamma_1=\gamma_2=g,\qquad \gamma_3=1-2g,\qquad
 g=1/(2-\sqrt[3]{2}),\qquad
 \sum_i\gamma_i=1,\qquad\sum_i\gamma_i^3=0. \tag{9}
$$

One particle takes momentum in the opposite direction from the other two. Two real coefficients with sum one have cube sum $3(\gamma_1-1/2)^2+1/4>0$. Thus three are minimal **for this split into symmetric collinear recoils cancelling an arbitrary cubic**. No general lower bound on apparatus size is claimed.

## 2 · A translation-invariant transition

Prepare the target at $p+\delta x$ and the three recoils at $p+\gamma_i a/2$, with independent bounded momentum offsets of order $\delta^3$ around all four centres. Each slot uses the same $E$. Give the target a degenerate two-state tag. For target position $X$ and recoil positions $Y_i$ put

```math
 M=\exp\left(i a\cdot \left(X-\sum_i\gamma_iY_i\right)\right),\qquad
 S=\begin{pmatrix}0&M^\dagger\\M&0\end{pmatrix}.
```

On tag zero this bounded position multiplier adds $a$ to the target and $-\gamma_i a$ to each recoil. A second application restores all four. It commutes with common translations because the coefficients in the position combination sum to zero. The recoil contribution to the forward energy difference at the centres is

$$
 \sum_i [E(p-\gamma_i a/2)-E(p+\gamma_i a/2)]
 =-\nabla E(p)\cdot a-\tfrac{1}{24}
       \left(\sum_i\gamma_i^3\right)D^3E(p)[a,a,a]+O(|a|^5).
$$

The remainder uses the same local smoothness as Motion. The middle term vanishes. A common momentum displacement $O(\delta^3)$ on either side of any one particle's transition changes its energy difference by $O(\delta^4)$ by the Hessian bound. For $F$ the sum of the four energies we thus have, on the initial support,

$$
 SFS-F=E(p+\delta y)-E(p+\delta x)-\nabla E(p)\cdot a+O(\delta^4). \tag{10}
$$

Here the right side denotes a multiplication operator with a uniformly bounded remainder. The signs reverse on the image. The gap is $O(\delta^2)$, including for the pair experiment. The tag has no tuned energy. The linear contributions cancel across the stations by the zero sums of offsets in each species. The experiment requires no numerical estimate of the third derivatives to remove apparatus recoil.

## 3 · The timer needs no absolute origin

Use two more carriers with dispersion $E$, positions $Z_1,Z_2$ and fixed central momenta $k_1,k_2$ with different velocities. Positive Hessian supplies such a pair. Choose a covector $n$ with $n\cdot(\nabla E(k_1)-\nabla E(k_2))=1$. Set

```math
 q=n\cdot(Z_1-Z_2),\qquad
 H=F+E(D_1)+E(D_2)
 +|1\rangle\langle1|_{\rm path}\otimes \theta'(q)(I-S)/2 .
```

The path bit is degenerate. $D_i$ are the timer momenta. Use the two positive ramps of [Reference](Reference.md). Their separation is now specified in a **relative coordinate**. The entire interaction commutes with simultaneous translations of all six carriers. The free part also commutes. Hence the full autonomous evolution conserves total momentum and energy. Its lower bound is the sum of the free lower bounds, and the added interaction norm is $O(1/b)$. Path superposition and readout act on the internal bit.

For clarity take affine coordinates on the two-timer configuration space whose first coordinate is $q$ and whose remaining coordinates annihilate the joint central velocity. Such a basis of covectors exists because $q$ evaluates to one on that velocity. The free timer band in dual coordinates is the sum of the two original energies after a fixed linear change. It satisfies the quadratic tangent-error estimate of Reference at the chosen pair. Use its scaled envelope with initial $q$ near $-3b$. All the estimates there apply without a support at rest. Both ramps are crossed in the relative motion. The sign of the tag kick is programmed locally by the trial setting.

## 4 · What follows for the observable?

Use three or four independent stations as in Separate. The entries of the product of complex records have the same expectation up to $O((T\delta^4)^{1/3}+T\delta^4)$ as in that calculation. In particular the limiting balanced triple and two-pair tests are unchanged. The number of carriers is fixed and the mean energy stays bounded for fixed central settings. Even the first derivative contribution of the recoil is supplied by the common band itself. No other species with an assumed relativistic law has been introduced. Under a small error in the cube sum with the first sum still one, a sufficient tolerance is $o(1/(T\delta^3))$ on the cube sum, by (10). Exact cancellation is a calibration idealization.

The construction concerns relative coordinates and conserved quantities. A profile coupling six positions simultaneously over growing separations is a strong many-body assumption. This calculation does **not** derive a short-range force, limiting signal speed for interactions, a physical apparatus for preparing the packets or the reason nature would preserve every tested fringe. The path and tag are carried as supplied degenerate labels. One must also have calibrated time units, gradients for the relative timer speed and momentum shifts. Those are independent of the unknown cubic condition.

A precise next test is to reproduce (10) with bounded-range interactions on a fixed set of carriers, including the free propagation and coherent restoration of the apparatus. An error $o(1/T)$ in the net phase rate is sufficient. If that construction changes the cubic coefficient, the measured quantity would be a property of the combined apparatus. Section 1 gives an explicit instance where the apparatus hides the answer altogether.

## 5 · A simpler experiment if only the pass condition matters

There is a useful distinction between preserving the numerical cubic and preserving its zero set. In the triple experiment, $a=-2\delta x$ in each station. The apparatus multiplies the original cubic by $1-\sum_i\gamma_i^3$ for any centred split with sum one. Higher odd terms have smaller phase under the stated scaling. **Two equal recoils suffice for the yes or no question.** They retain $3/4$ of the cubic. They leave the leading Hessian comparison in the pair experiment unchanged because its quadratic term comes entirely from the targets. A possible cubic correction there requires care as $T\delta^3$ grows. In each pair the two kicks are opposite, so the centred recoil contributions cancel exactly at the central rays, including the cubic. Packet errors still cost $O(T\delta^4)$.

Thus five carriers per station suffice for the limiting criteria in Motion. This version has no irrational weight to calibrate. A single symmetric recoil destroys the triple test. Two equal ones preserve its zero set. Three suitably signed ones preserve its leading coefficient. [Recorded values](recoil.txt) compare these mechanisms with a further control of three equal positive weights.
