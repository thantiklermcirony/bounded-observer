[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R114/Moments/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# How many derivatives of expansion reveal a wave spectrum?

[R114](../README.md) · [Field equations](../../Inside-R112/Equations/README.md) · [Clock stress](../../Inside-R113/Material/README.md) · [Exact checks](../../../../papers/observation-2026-12-24/Inside-R114/Moments/check.py) · [Output](../../../../papers/observation-2026-12-24/Inside-R114/Moments/results.txt)

**A single local expansion history determines the whole finite distribution of squared wave numbers in this model.** The launch geometry, scalar data, coupling and clock law must be fixed first. Recovery concerns the total squared launch velocity at each wave number magnitude. It leaves some information about the fields inaccessible.

For the seven waves in R112, with R113 clocks, the distinction between a known and an unknown list of possible frequencies is sharp.

| Prior knowledge | Last required derivative of log volume at launch |
|---|---:|
| Only the seven listed wave numbers are allowed | 14 |
| Any finite spectrum compatible with the original $2\pi$ period is allowed | 28 |

Both entries are worst-case exact requirements **at that launch**, allowing the weights to vary. The examples below show why one fewer derivative does not suffice. No precision estimate for a real apparatus is implicit.

## 1. The observable and the result

Use proper time $t$ with launch at zero. Let $V=abc$, $s=\log(V/6)$, $H=\dot s=H_a+H_b+H_c$, $F=e^{-\phi}$, $P=\dot\phi$. The clock energy per coordinate volume is a supplied function $u(s)$ with $r=u/V$ and $p=-u_s/V$. Work near launch, before the first density cutoff, where the R113 law is analytic. Assume the known initial data include $P_0$, the three expansion rates, scale factors, material constants and $\eta$. Any preceding inference of those inputs has its own domain of validity.

For each independent sine and cosine pair let $x_i(0)=0,\ \dot x_i(0)=v_i$, $z_i=k_i^2\ge0$. Define

```math
 \nu=\sum_i v_i^2\delta_{z_i},\qquad
 M_j=\int z^j\,d\nu(z),\qquad
 K=\sum_i\dot x_i^2,\qquad W=b^{-2}\sum_i z_i x_i^2 .
```

The zeroth moment includes any zero wave number. At launch $W=0$. The Hamiltonian constraint fixes

$$
 M_0=\frac{2\rho_0-2u(0)/V_0-P_0^2-C/a_0^2}{F_0}
      -\dot Y_0^2-q^2/a_0^2,\qquad
 \kappa\rho_0=H_{a0}H_{b0}+H_{b0}H_{c0}+H_{c0}H_{a0}.
$$

A negative result is inadmissible. Zero forces the empty weighted spectrum.

Summing the spatial Einstein equations gives the observable

$$
 S=\frac{\dot H+H^2}{\kappa}-\frac{3(u+u_s)}{2V}
   = A+T W,\qquad
 A=\frac{C+Fq^2}{a^2},\qquad T=F+\frac{\eta P^2}{a^2}.
$$

Set $L=(1-\eta P^2/(Fa^2))/b^2$. Write $\Delta$ for the difference of two solutions with the same launch controls and equal $M_0,\ldots,M_{n-1}$, where $n\ge1$. Their $S$ derivatives below order $2n$ and $s$ derivatives below order $2n+2$ all agree. The first possible differences are

```math
\boxed{
 \Delta s^{(2n+2)}(0)
 =\kappa\,\Delta S^{(2n)}(0)
 =\kappa T_0 b_0^{-2}\,2^{2n-1}(-L_0)^{n-1}\Delta M_n .
}
```

Thus each new moment costs two more derivatives of $s$. For the physical range of the stated launch $T_0,L_0>0$, so the coefficient alternates in sign and never vanishes. The first moment enters the fourth derivative, the second enters the sixth and the third enters the eighth.

## 2. Why gravitational feedback cannot cancel that coefficient

All pairs solve one equation with different parameters. On each evolving background set $x_i=v_i X(t,z_i)$ with

$$
 \ddot X=R\dot X-LzX,\quad R=P-H,\quad X(0,z)=0,\quad \dot X(0,z)=1 .
$$

Use ordinary coefficients $X_j=[t^j]X$. With the background series fixed,

$$
 (j+2)(j+1)X_{j+2}
 =\sum_{\ell=0}^j \big[R_\ell(j-\ell+1)X_{j-\ell+1}
                        -L_\ell z X_{j-\ell}\big].
$$

For $j\ge1$, $\deg_z X_j\le\lfloor(j-1)/2\rfloor$. To get degree $m$ as early as $t^{2m+1}$ requires the $-L_0 z$ term at every step. Consequently

$$
 [z^m t^{2m+1}]X=\frac{(-L_0)^m}{(2m+1)!}.
$$

Both $[t^j]K$ and $[t^j]W$ use moments only through $M_{\lfloor j/2\rfloor}$ for fixed background coefficients. In $W$ the earliest product for $M_n$ comes from two odd powers of $X$. Its coefficient at order $2n$ is

$$
 b_0^{-2}(-L_0)^{n-1}\sum_{m=0}^{n-1}
 \frac{1}{(2m+1)!(2n-2m-1)!}
 = b_0^{-2}(-L_0)^{n-1}\frac{2^{2n-1}}{(2n)!}.
$$

The last equality sums the odd binomial coefficients. This leading coefficient has the same value as for a frozen oscillator. We still have to show that the evolving geometry does not contribute another term of the same order.

Choose as background variables $a^{-2},b^{-2},V^{-1},s,H_a,H_b,H_c,F$ and the momentum $J=(1+\eta W/a^2)P$. Then

$$
 \dot J=-HJ-\tfrac12 F(\dot Y^2+K-W-q^2/a^2),
 \qquad P=J/(1+\eta W/a^2),\qquad \dot Y=q/(VF).
$$

The background is a first-order system using $K,W$ without their derivatives. The computation at order $j$ has a strict order of dependence.

1. Background coefficients at order $j>0$ require only earlier coefficients of the background, $K,W$ and $P$.
2. To compute $K_j$ the latest needed mode coefficient is $X_{j+1}$. It uses $R,L$ only through order $j-1$. In $W_j$, $X_0=0$ leaves only $X_{j-1}$ and earlier terms, and the factor $b^{-2}$ contributes at most through order $j-2$.
3. After obtaining $W_j$ one evaluates $P_j$ by division, since the denominator starts at one. This closes the step.

Induction gives identical $K,W,P$ through order $2n-1$ and identical background coefficients through $2n$ when the lower moments agree. In particular $A_{2n}$ is common. A possible change of $P_{2n}$ in $T$ cannot contribute at that order, since $W_0=W_1=0$. The first difference in $S$ therefore has exactly the coefficient computed above. Since the three expansion rates already agree through order $2n$, the $H^2$ and material terms in $S$ are common there. This proves the boxed identity for the fully coupled solution.

The calculation is constructive. To recover $M_n$, evaluate the series with its already determined lower moments and set $M_n=0$ formally. Subtract that predicted derivative from the observed one and divide by the boxed factor. A signed interpolation on $n+1$ distinct nodes realizes the required temporary moment list. Its only purpose is coefficient arithmetic.

## 3. Knowing when to stop

Let $`r_*`$ be the unknown number of distinct positive-weight nodes, including zero if present. Form

```math
 B_m=(M_{i+j})_{i,j=0}^{m},\qquad
 B_m^+=(M_{i+j+1})_{i,j=0}^{m}.
```

Their quadratic forms on polynomial coefficients are $`\int p(z)^2\,d\nu`$ and $`\int z p(z)^2\,d\nu`$. Both are nonnegative. Each successive moment allows the next ordinary or shifted matrix to be checked.

* $B_m$ is positive definite until $`m=r_*`$. At singularity a monic kernel polynomial vanishes at every node. The first such polynomial has degree $`r_*`$ and its roots are exactly the support.
* $B_m^+$ ignores any atom at zero. Its first singularity gives the polynomial for the strictly positive nodes. Add zero as a possible node.

In either case solve the Vandermonde equations for the weights, removing a zero weight. Distinct nodes give an invertible system. The null polynomial confines **every** competing nonnegative measure to those nodes, so this is also a stopping certificate against larger spectra. Validate positivity, allowed wave numbers and remaining observations. A negative quadratic form, an inadmissible root or a failed check conflicts with the proposed input class.

| Spectral assumption | Highest moment sufficient | Highest derivative of $s$ |
|---|---:|---:|
| $`r_*`$ distinct unknown nodes, count supplied | $`2r_*-1`$ | $`4r_*`$ |
| Count unknown and no zero atom in the true spectrum | $`2r_*`$ | $`4r_*+2`$ |
| Count unknown and a zero atom in the true spectrum | $`2r_*-1`$ | $`4r_*`$ |

For a supplied count, solve the monic polynomial equations using $`B_{r_*-1}`$ and the column $`(M_{r_*},\ldots,M_{2r_*-1})`$. This uses the count assumption. The other rows need no such assumption. For a supplied list of $`r_*\ge2`$ possible nodes the weights alone require at most $`M_{r_*-1}`$, hence derivative $`2r_*`$. A single supplied node needs only the launch mass $M_0$.

## 4. A delayed difference already present in the seven waves

Take the actual R112 weights $d_j=(2-\delta_{j0})\binom{12}{6+j}/4096$, $k_j=10j$, $0\le j\le6$, $M_0=1/100$. Prepare an even launch with squared velocities $2M_0d_j$ at even indices and zero elsewhere. Prepare an odd launch in the complementary way. Their supports are disjoint. Their average spectral measure is the original one.

Symmetrizing to indices $-6,\ldots,6$, the moment difference is a twelfth finite difference of $j^{2n}$. Therefore

```math
 \Delta M_0=\cdots=\Delta M_5=0,\qquad
 \Delta M_6=M_0\,10^{12}\frac{12!}{2^{11}} .
```

The two launches and the original have identical $s$ derivatives through order **13**. At $\eta=12$, $T_0=1217/3000$ and $L_0=261/1000$. The exact Taylor coefficient is

$$
 [t^{14}]\big(s_{\rm even}-s_{\rm odd}\big)
 =-\frac{491328390998439}{36400000000}.
$$

Every nontrivial mixture between the two extremes keeps all seven nodes occupied and still agrees through order 13. This proves the lower bound for a known list of seven possibilities.

**Another observable sees the difference immediately.** Choose positive launch amplitudes and project the cosine components with the original coefficients $\sqrt{d_j}$. Their initial velocities are

$$
 \frac{\sqrt{M_0}}{\sqrt2}
 \big[\cos^{12}(5y)\ \pm\ \sin^{12}(5y)\big].
$$

Indeed shifting $y$ by $\pi/10$ multiplies each mode by $(-1)^j$. At $y=\pi/10$ these projected velocities have opposite signs. A suitably calibrated field probe could use that contrast at launch. The delay belongs to the expansion record.

For **unknown support**, the original spectrum contains zero and six positive nodes. The shifted matrix $B_6^+$ closes at $M_{13}$, hence derivative 28. To see that derivative 27 is insufficient, interlace the original nodes with seven new ones on the same torus. Put $z_j=(5j)^2$, $0\le j\le13$, and

$$
 c_j=\left(\prod_{\ell\ne j}(z_j-z_\ell)\right)^{-1}.
$$

Lagrange interpolation, comparing the highest polynomial coefficient, gives $\sum c_j z_j^m=0$ for $m<13$ and one for $m=13$. The $c_j$ are negative precisely at the original even indices. Add a sufficiently small positive multiple of this signed measure to the original one. All fourteen weights become positive, the first thirteen moments $M_0,\ldots,M_{12}$ stay fixed, and $M_{13}$ changes. This proves sharpness when any finite number of paired components compatible with the period is allowed. A known restriction to multiples of ten would rule out this particular competitor.

The same interpolation construction on $n+1$ distinct allowed nodes gives two nonnegative spectra by separating positive and negative parts and normalizing to the same mass. They first differ in $M_n$. Thus no finite derivative order works uniformly for unbounded support counts.

## 5. Limits

* The theorem requires $F_0>0$, nonzero scales and $T_0\ne0$. If $L_0=0$, the formula still holds but loses its higher diagonal entries. Higher terms of $L$ may then matter. If $L$ vanishes identically, $X$ is independent of $z$ and only $M_0,M_1$ enter. This degeneracy lies outside the stated regular launch. For $0\le\eta\le12$ at the original geometry with $P_0^2\le1/36$, $L_0\ge1/4$.
* Equal measures give equal background histories by grouping repeated nodes in the evolution. The history leaves the signs of velocities, the orientation of $k$, orthogonal rotations of components at a common frequency, and empty modes unresolved. It identifies $k^2$ in the chosen coordinate normalization. Nonzero initial displacements, stresses outside the paired ansatz or unknown material laws change the inverse problem.
* A single derivative difference is a local statement. At order $m=2n+2$ the small-time difference is proportional to $t^m/m!$ times the derivative difference, up to higher orders. There is no bound on the rest of the series from that coefficient alone. Even on a fixed interval, arbitrarily small positive extra weights can change support count while changing a regular finite-dimensional solution arbitrarily little by continuous dependence. A noisy rank decision needs additional separation or weight assumptions. A finite set of stored phases does not supply arbitrary derivatives.

## Replay

Run **python -B check.py** with standard Python. The independent forward calculation evolves $P$ directly with $\dot W$, checks the Hamiltonian constraint at every computed order and compares exact series for twelve pairs of launches. It recovers three unknown finite spectra from log volume. It also checks the seven-wave example in the exact quadratic field generated by $\sqrt{217/9000}$ and verifies the fourteen-node alternative by rational arithmetic. The arbitrary-order and uniqueness results are written proofs.
