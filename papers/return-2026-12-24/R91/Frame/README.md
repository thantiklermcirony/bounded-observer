# From return probabilities to a four-direction frame

Daniel John Murray · Bounded Observer programme · R91 · Conditional reconstruction

[Overview](../README.md) · [Control](../Control/README.md) · [Energy](../Composition/README.md) · [Formal parts](Frame.lean) · [Independent matrices](check.py) · [Output](results.txt)

## 1 · Ask what survives the trip

There are two different operations here. A **free delay** carries a state along the path. A **calibration** is a reversible change the same apparatus can make on its states. Restrict attention to infinitesimal calibrations $X$ whose order with the completed trip makes no difference. We use the full set of those changes and ask which of them act as a common reference. This is a choice of operational question, with consequences we can check.

Normalize the [saturated clock](../../R89/Clock/README.md) to arrive at time $T$. In the real gauge of [Control](../Control/README.md), the arrival $F$ sends each site to the opposite one with alternating signs. The bit rotation in [Delays](../Delays/README.md) at angle $\pi$ proves this directly. Thus $F^2=(-1)^{d-1}I$. Define the retained generators

```math
\mathfrak k=\{X\,:\, XF=FX\}
```

inside the available real skew generators or the traceless skew-Hermitian generators on the projective complex branch. Commuting up to a phase gives the same infinitesimal condition since a scalar discrepancy has zero trace. We remove global phase throughout. $F$ compares two **ends** of a trip. Requiring commutation with **every** free delay would leave only an abelian algebra for a simple spectrum. The distinction is essential and experimentally meaningful.

We impose three additional tests on this comparison system.

1. **A common tick.** There is precisely one line of generators commuting with all of $\mathfrak k$, its center. Choose one orientation and scale $C$ of that line. The rest is its orthogonal complement in $\mathfrak k$ under the invariant normalized trace pairing. Changing the overall unit of rate is immaterial.
2. **Interchangeable directions.** This complement is nonzero. Any two unit directions in it can be changed into one another by basis calibrations preserving the trip and the oriented tick. This is an isotropy premise on *all* retained directions. It never specifies how many there are.
3. **A common probe.** At least one allowed pure probe and one complementary direction give different short-time return losses when the direction is added to the tick or subtracted from it. On the real branch use the real probes obtainable from launch. On the complex branch use all complex rays.

**Conclusion.** Exactly two cases survive. Both have a one-dimensional center and a three-dimensional complement, and both yield the same ordered cone from probabilities. Their calibrated costs differ.

| Available controls | Clock size | Retained algebra | Time / spatial cost coefficient |
|---|---:|---|---:|
| Real rotations | 4 | $\mathfrak u(2)$ | 1 |
| Projective complex | 3 | $\mathfrak s(\mathfrak u(2)\oplus\mathfrak u(1))$ | 1/3 |

These are local algebras, with different global identifications. The label “time” below refers to a central calibration. Identifying this direction with physical proper time or the free delay would require a further argument. In both cases all the ingredients can be read as a finite laboratory comparison.

## 2 · Classification

**Real branch, even $d=2m$.** The full trip is an orthogonal complex structure $J=F$ since $F^2=-I$. Pair a real unit vector with its image and repeat on the orthogonal complement. In these coordinates $J$ is multiplication by $i$. Commuting real skew generators are exactly the complex-linear skew-Hermitian matrices $\mathfrak u(m)$. The center is $iI$. The complement is traceless. It is empty at $m=1$. For $m\ge3$, compare normalized imaginary diagonal generators with entries proportional to $(1,-1,0,\ldots)$ and $(1,1,-2,0,\ldots)$. Their ranks differ. At $m=2$ every unit traceless Hermitian direction has the same two eigenvalues and all are related by unitary conjugation.

**Real branch, odd $d=2m+1$.** The trip is a symmetric involution with eigenspace dimensions $m$ and $m+1$, by the paired sites and one middle site. Thus $\mathfrak k=\mathfrak{so}(m)\oplus\mathfrak{so}(m+1)$. Only a two-plane has a continuous nonzero center in these rotation algebras. At $d=3$ there is no complement. At $d=5$ there is a central plane and a full three-dimensional rotation algebra on a separate block. That model passes the dimension and isotropy checks, yet the clock and every other direction act on disjoint modes. Section 3 rules it out.

**Projective complex branch.** The two eigenvalues of $F$ have multiplicities $r=\lceil d/2\rceil$ and $s=\lfloor d/2\rfloor$. For even $d$ they are conjugate imaginary eigenvalues. For odd $d$ they are opposite signs. The retained algebra is $\mathfrak s(\mathfrak u(r)\oplus\mathfrak u(s))$. Its center is the relative phase line. The complement is $\mathfrak{su}(r)\oplus\mathfrak{su}(s)$. If both summands are nonzero, a direction in one cannot be converted to a direction with nonzero parts in both, even allowing a discrete block exchange. If both vanish there is no complement. The sole survivor is $d=3$. Its two-mode block and one-mode reference have a relative phase, an observable inside the apparatus.

For real $d=4$ the trip is exactly $e^{(\pi/2)J}$. For complex $d=3$ the trip is a relative phase of $\pi$. In both cases $C$ comes from the symmetry of the **arrival**, even though the free generator generally includes other directions.

## 3 · Use only return probabilities

For a normalized probe $v$ and generator $X$ compare the input with its increment. Taylor expansion gives

```math
1-|\langle v,e^{sX}v\rangle|^2=s^2 L_v(X)+O(s^4),\qquad
L_v(X)=\|Xv\|^2-|\langle v,Xv\rangle|^2 .
```

The absence of odd powers follows from reversal. Use the measured cross term

$$
D_v(C,X)=\frac{L_v(C+X)-L_v(C-X)}4.
$$

This is a covariance and is unchanged by adding a global phase rate. The term is exactly zero on real $d=5$ for every complementary $X$, since the real skew means vanish and the images are orthogonal. In fact changing the sign on the separate block leaves the entire real return probability unchanged. This countermodel is why counting four directions alone is insufficient.

On real $d=4$ use the complex structure found above, $C=iI$ and $X=iH$ on two complex coordinates, $H$ Hermitian. All real four-vectors are available, equivalently all complex two-vectors. Here $L_v(C)=1$, and $D_v(C,X)=(Cv)^\top Xv=v^\dagger H v$ with the last expression in complex coordinates.

On complex $d=3$ represent $C$ by $i\mathrm{diag}(I_2,0)$ and $X$ by $i\mathrm{diag}(H,0)$, subtracting their trace means if desired. A unit probe $`v=(\sqrt p\,u,e^{i\phi}\sqrt{1-p})`$ with $u^\dagger u=1$ has

$$
L_v(C)=p(1-p),\qquad D_v(C,X)=p(1-p)u^\dagger H u.
$$

Thus the same signed response is available in both cases by dividing by $L_v(C)$ whenever positive. Either branch passes the third test by taking $H=\mathrm{diag}(1,-1)$, probing the first coordinate, and including a reference component in the three-mode case.

Write $H=tI+\mathbf x\cdot\boldsymbol\sigma$ in the identity and Pauli basis. A purely operational order is to require that adding $X$ yield at least as much quadratic loss as subtracting it **for every probe**. The ratio above sweeps the interval between the two eigenvalues $t\pm|\mathbf x|$. Consequently

$$
\boxed{\ D_v(C,X)\ge0\ \text{for every probe}\quad\Longleftrightarrow\quad
t\ge|\mathbf x|.\ }
$$

This recovers the future Lorentz cone as a **comparison rule** without positing a metric on physical space. The minimum and maximum response also give $t$ and $|\mathbf x|$ by their half-sum and half-difference. Separating the probes into three calibrated pairs yields the components of $\mathbf x$. Reversing $C$ reverses the order. No arrow of cosmic time has been proved.

The determinant $t^2-|\mathbf x|^2$ vanishes on the boundary. On its positive unit sheet $`(t,\mathbf x)=(\cosh r,\sinh r\,\mathbf n)`$ the induced length element is $`dr^2+\sinh^2r\,d\Omega^2`$. Locally $\sinh r=r+O(r^3)$, so an ordinary Euclidean tangent map is an accurate first approximation. This is a hyperbolic space of normalized **responses**. It does not determine the curvature of the universe.

## 4 · The positive cost is a different reading

For the normalized trace cost $Q(X)=\mathrm{Tr}(X^\dagger X)/d$ on skew matrices, remove the mean phase in the projective case. In the preceding rate units one obtains

$$
Q_{\rm real}=t^2+|\mathbf x|^2,\qquad
Q_{\rm complex}=\frac29 t^2+\frac23|\mathbf x|^2 .
$$

Indeed the realification doubles the trace on two complex dimensions. The projective representative has scalar coefficients $(1/3,1/3,-2/3)$ and a two-dimensional traceless block. The relative price of a unit tick and a unit spatial increment differs by a factor of three. The rates must be calibrated in the indicated units, including the scale of $C$. An arbitrary rescaling of the time axis erases this comparison. A second distinction uses no energy law. In the real case **no** allowed pure probe has zero central loss. In the complex case a probe wholly on either arm has zero central loss. These are tests of proposed laboratory implementations.

The [composition proof](../Composition/README.md) establishes the positive trace cost on the projective complex branch given continuity, positivity, conjugation invariance, centered block averaging, erasure and tensor addition at every finite size. Here is the corresponding real version. Assume these properties for real skew tuples, using real orthogonal calibrations and real block pinching. Then $E=\sum_{ij} C_{ij}\mathrm{Tr}(X_i^\top X_j)/d$ for one positive semidefinite coefficient matrix $C$.

* Commuting real skew tuples split into joint real planes with rates $x_a\in\mathbb R^m$ and fixed lines. This follows by joint complex diagonalization and pairing conjugate eigenvectors. Tensoring two planes gives planes with frequencies $x+y$ and $x-y$. Thus the cost of a plane obeys the parallelogram identity and is quadratic by continuity. Real block averaging gives exactly the claimed trace form on commuting tuples.
* The real two-block mixer and erasure yield convexity. The same single-slot bound, dimension-independent Lipschitz estimate, fourth moments and small commutators for normalized tensor sums as in [Composition §2](../Composition/README.md) apply to the Hermitian representatives $iX_j$. The only issue is whether commuting approximants can be chosen purely imaginary.
* They can. Complex conjugation sends each Hermitian representative to its negative. Use odd spectral clipping. In each rounding step pair every existing spectral block with its conjugate, allowing fixed blocks. On the positive half-line place bin edges at $u+kh$, $k\ge0$, $u$ uniform in $(0,h)$. Reflect these boundaries to the negative half. Round the central interval to zero and paired bins to opposite centers, clipping to the original range. The error is at most $h$. Two eigenvalues are separated with probability at most their distance divided by $h$ by counting the expected intervening boundaries, including across zero. Pinching the remaining matrices into this conjugation-paired family preserves their odd symmetry. Use one offset across all blocks. The estimates of the approximation argument now apply with $h$ in place of $h/2$. The pinching in this construction is only a proof of approximation in matrix norm. It makes no claim that the apparatus can erase complex blocks separately.
* Multiplying the resulting commuting approximants by $-i$ gives real skew matrices. Comparing costs on the unnormalized tensor sums by the Lipschitz estimate and dividing by the number of copies gives equality, exactly as in the projective proof.

Hence the same **form** of cost follows on either branch with the corresponding composition inputs. It does not follow from the availability of clock controls alone.

## 5 · Does this close the spacetime step?

The earlier Return-Field obstruction survives both cases. To see this, suppose a single full-rank frame is used as local coordinates with common phase $\alpha$ and spatial $SU(2)$ coordinates. Its ordered cone gives the conformal class of $g_0=-d\alpha^2+d\Omega_3^2$. The positive cost gives a target metric $`h=a\,d\alpha^2+b\,d\Omega_3^2`$ with constant positive $a,b$. Assume as in that test the free wave-map equation for this frame and the trace-reversed Einstein equation $\mathrm{Ric}(g)=\Lambda g+k h$ with no other sources.

Exact cone identification would give $g=e^{2\omega}g_0$. The two product metrics $g_0$ and $h$ have the same connection for either price ratio. In these coordinates the wave-map tension is $2e^{-2\omega}g_0^{-1}d\omega$, from contraction of the conformal connection difference in dimension four. Therefore $\omega$ is constant. Write $R=e^\omega$. The two curvature equations reduce to

$$
0=-\Lambda R^2+ka,\qquad 2=\Lambda R^2+kb.
$$

They require $k=2/(a+b)$ and $\Lambda R^2=2a/(a+b)$. The latter is **1** on the real branch and **1/2** on the projective complex branch. Both metrics are locally static. Changing the price ratio does not produce expansion.

This is a negative result with a specific scope. Any proposal identifying the cone of this single free frame directly with the physical light cone in an expanding solution must change a premise. Even extra stress alone does not remove the wave-map obstruction if the same free full-rank field still sets the cone. An interacting or coarse-grained relation needs its own derivation. A local coordinate comparison alone cannot supply one.

## Evidence boundary

The [Lean proof](Frame.lean) checks the polarization of quadratic loss, disjoint-mode obstruction, relative phase factor, dual unit-sphere inequality, cost coefficient and static balances. The classification, reduction to the sphere, real approximation argument and differential geometry above are written proofs. The [matrix replay](results.txt) constructs the arrivals directly from the clock Hamiltonians, solves the commutants for sizes 2 through 12 and tests both probability formulas on 128 probe examples. The calculations are synthetic. The three operational tests, clock saturation and quantum setting are hypotheses.
