# Two independent signs on one self-consistent geometry

**R50 · Classical free fields with an ideal passive recorder**  
[Input profiles](../Control/README.md) · [Action and material clock](../Clock.md) · [Rational checks](check.py) · [Transcript](results.txt)

Can a late signal change while **every field** in the early experiment stays the same, even when the waves gravitate? In this model the answer is yes. A constant rotation of the field components leaves the total stress unchanged at every event. A change of the late sign changes only a wave that starts outside the first experiment's causal past.

The price of the construction is a countable family of matched free fields. A finite truncation keeps the same geometry across the four choices and gives both record signs with a strict margin. It gives only approximate agreement of the early fields. The distinction matters if a classical observer can measure arbitrarily small differences.

| Preparation | First scaled signed record | Second scaled signed record | Early fields at fixed first sign |
|---|---:|---:|---|
| Countable family | $>333.07$ | $>338$ | Identical for either late sign |
| Cutoff $M=160000$ | $>331.54$ | $>336.55$ | Discrepancy bounded in section 6 |

The two columns bound $R^2 d X_1/I$ and $R^2 e X_2/I$ throughout the receiver ball. The signs $d,e$ are chosen independently in $`\{-1,1\}`$. The same bounds hold for any normalized nonnegative spatial average in the ball. This is a statement about classical noiseless readings. The preparation, the clock and the calibration are supplied.

## 1. Source and detector

Use the torus with coordinates $x_i\in[-\pi,\pi]$, scale factor $b$, dimensionless proper time $\sigma$ and actual conformal time $s$ of [the clock model](../Clock.md). A prime means $d/ds$. Retain its gravity, fluid and homogeneous phase, with $C=6$ and expanding initial scale $b(0)=1$. Replace the six wave fields by independent copies of that free field with the same kinetic normalization. Use one measured direction and two blank passive records per location. Both conjugate pointer momenta vanish. Write

```math
 0<R\le1/2,\quad q=0.5/R,\quad V=1200/R^2=4800q^2,\quad
 N\ge10^{24}q^4
```

with $N$ an even integer. Here $V$ denotes a velocity scale.

Take the first pair of even, mean-zero profiles $D,E$ of [the four-input control](../Control/README.md). To specify the data, the unsmoothed bands in $|x|$ are

```math
\begin{array}{c|rrr}
 & \text{left} & \text{right} & \text{value}\\ \hline
 D&0&0.8005&0.295\\
 D&0.8005&1.0366475&-1\\
 E&1.038&1.7995&-1\\
 E&1.7995&3.1005&0.615\\
 E&3.1005&3.139115&-1
\end{array}
```

with zero elsewhere. Convolve in $dx$ on the circle with the unit-mass kernel

```math
 K_\epsilon(x)=\frac{35}{32\epsilon}(1-(x/\epsilon)^2)_+^3,\qquad
 \epsilon=0.00025.
```

The two smoothed supports are disjoint. In particular $|dD+eE|\le1$. For each $`r\in\{D,E\}`$ take real cosine coefficients

```math
 c_{r,n}=\frac2\pi\int_0^\pi r(x)\cos(nx)\,dx,\qquad
 r(x)=\sum_{n\ge1}c_{r,n}\cos(nx),\qquad
 L_r=\sum_{n\ge1}|c_{r,n}|.
```

### Bounds that justify the sum

The sums of absolute jumps of the unsmoothed bands on the positive half-circle are $J_D=2.295$ and $J_E=5.23$. Integration by parts on the bands gives $2J_r/(\pi n)$ as a coefficient bound before smoothing. The Fourier multiplier of smoothing is bounded by one, by $`\|K'_\epsilon\|_1/n`$ and by $`\|K'''_\epsilon\|_1/n^3`$. The first derivative has integral of its absolute value twice the kernel maximum. The scaled third derivative uses $72t-120t^3$ on $|t|\le1$ and has no boundary delta since the first two derivatives vanish at the ends. Hence
$$
 |c_{r,n}|\le\frac{2J_r}{\pi n}
 \min\left(1,\frac{8750}n,\frac{273}{8(\epsilon n)^3}\right).
$$
Since $\sum_{n=1}^{8750}1/n\le1+\log8750<11$ and $8750\sum_{n>8750}n^{-2}\le1$, we obtain $L_D<18$, $L_E<40$. Also $\sum n^2|c_{r,n}|<\infty$. This stronger estimate gives classical regularity of the field vector.

## 2. Encoding the signs in the whole field

Give each $(r,n)$ a block of six components, with spatial pattern
$$
 h_n(x)=(\cos nx_1,\sin nx_1,\cos nx_2,\sin nx_2,\cos nx_3,\sin nx_3).
$$
A base solution has blocks $\Phi_{r,n}=A_{r,n}(s)h_n(x)$, where

```math
 A_{r,n}(0)=0,\qquad A'_{r,n}(0)=\sqrt2\,V\sqrt{L_r|c_{r,n}|}.
```

The internal space is the real square-summable space of components. In the first cosine component of each block of profile $r$, set

```math
 (u_r)_{r,n,1}=\mathrm{sgn}(c_{r,n})\sqrt{|c_{r,n}|/L_r}
```

and set all other entries to zero. These two vectors are orthonormal. In particular $\langle u_r,\Phi'(0,x)\rangle=\sqrt2 V r(x_1)$.

Prepare four solutions by applying the constant orthogonal map
$$
 O_{d,e}=1+(d-1)u_Du_D^T+(e-1)u_Eu_E^T,\qquad
 \Phi_{d,e}=O_{d,e}\Phi .
$$
This operation acts on the complete field vector. Reversing individual Fourier coefficients in the initial data could expose the late bit to an observer inspecting those components separately. Here the **entire difference** at fixed $d$ has a single internal direction,
$$
 \Phi_{d,+}-\Phi_{d,-}=2u_E\langle u_E,\Phi\rangle .
$$

The detector always couples to the same unit direction $a=(u_D+u_E)/\sqrt2$. Put $\psi=\langle a,\Phi_{d,e}\rangle$, $v=\psi'$. The initial values are
$$
 \psi(0,x)=0,\qquad v(0,x)=V[dD(x_1)+eE(x_1)].
$$
This projection is pointwise in space. It requires calibration across species. Equivalently apply a common additional orthogonal transformation to all four preparations taking $a$ to one named field, and couple only to that component.

For compact phases these are prescriptions for periodic real lifts anchored at zero on the initial slice. After preparing the lifts one can reduce each phase modulo its period. There is no winding. An arbitrary orthogonal transformation need not preserve the lattice of periods. We use no such symmetry of a compact target or of quantized charge labels. The measured derivative is unambiguous.

In the action replace the wave sum by the component sum and the pointer term by $\sum_j i_j(\partial_\mu X_j-g_j\partial_\mu\psi)$ contracted with the material current density. Set $i_j=0$ **after variation**. The clock and wave source terms then vanish, the current equation has no pointer contribution, and
$$
 X_j(0,x)=0,\qquad X_j'=G_j(u(\sigma))v .
$$
The material clock still advances. These ideal degenerate memories cost no separate energy in this passive solution. Detecting a derivative at a point and collecting a macroscopic record are distinct tasks.

## 3. The common classical geometry

Each free wave obeys $\Phi''+2(b'/b)\Phi'-\Delta\Phi=0$. Although different spatial frequencies mix in a reflected component, the full free equation commutes with the constant orthogonal map. Before reflection each block satisfies
$$
 h_n\cdot h_n=3,\qquad h_n\cdot\partial_i h_n=0,\qquad
 \partial_i h_n\cdot\partial_j h_n=n^2\delta_{ij}.
$$
After reflection every internal dot product of the spacetime derivatives of the **full** vector is unchanged. The stress stays homogeneous and isotropic with zero momentum flux at every point. Thus all four signs have exactly the same geometry. This argument does not replace any local stress by its spatial average.

Let $w$ be the frequency ratio of the material clock, $`v_{r,n}=A'_{r,n}`$ and $\mathcal H$ the proper expansion rate divided by $H_0$. The equations including the wave energy are

```math
\begin{aligned}
 v_{r,n}'&=-n^2 A_{r,n}-2(b'/b)v_{r,n},\\
 S&=\sum_{r,n}(v_{r,n}^2+n^2 A_{r,n}^2),\qquad
 E_{\rm wave}/H_0=\tfrac32 w b S,\\
 b'&=b^2\mathcal H/w,\qquad \sigma'=b/w,\qquad
 \mathcal H^2=(1+b^{-3})^2+\frac{w S}{4Nb^2}.
\end{aligned}
```

In fact $S'=-4(b'/b)\sum v_{r,n}^2\le0$. Differentiating the wave energy gives the pressure work $-\tfrac32 w b'\sum(3v_{r,n}^2-n^2 A_{r,n}^2)$. The continuity equation and expanding constraint give the remaining homogeneous Einstein equation. The matter conservation and spatial constraints are those of the passive branch of [the clock action](../Clock.md).

**Existence of the summed solution.** In variables $(nA_{r,n},v_{r,n})$ the undamped part is the direct sum of rotations of frequencies $n$. These define a strongly continuous isometry group on the square-summable space by finite truncation and uniform norm control. In the rotating frame the remaining vector field, including $b,\sigma$, is continuous in $s$ and locally Lipschitz in the state for $b>0$, with bounds uniform on bounded sets away from $b=0$. The integral equation is a contraction on a sufficiently short interval. The estimate for $S$ holds by summing the individual mode dissipation identities. Each individual squared mode norm decreases, including when weighted by $n^2$. The initial sum with that weight is finite by section 1. These bounds give uniformly convergent tails in internal norm for all spacetime derivatives of the field up to second order on the interval below. In particular the summed free equation holds classically. The bounds on $S$ and $b$ ensure continuation through the observation period.

## 4. The actual clock and gates

The material uses the response schedule from the reference history
$$
 B=(2e^{3\sigma}-1)^{1/3},\quad
 u=w\int_{1/B}^1\frac{dt}{1+t^3},\quad
 w=\frac{\pi}{\int_{2^{-1/3}}^1 dt/(1+t^3)} .
$$
At $\sigma_f=\log(3/2)/3<0.14$ one has $u=\pi$, $B=2^{1/3}$. Bounding $2^{-1/3}$ between $0.79$ and $0.8$ gives $`22<w<32`$. The schedule is implemented by the material's own proper time. The wave propagates according to $s$, with $ds/du=B/b$.

Since $S(0)=2V^2(L_D^2+L_E^2)$, we have
$$
 S\le3848(4800q^2)^2,\qquad
 0\le\frac{w S}{4Nb^2}<7.1\times10^{-13}.
$$
Use $\delta=10^{-12}$. The difference $\mathcal H-(1+b^{-3})$ lies in $[0,\delta]$. In proper time the reference logarithmic expansion rate is $1+B^{-3}$, decreasing in $\log B$. Scalar comparison from identical initial scales gives
$$
 0\le\log b-\log B\le\delta\sigma,\qquad
 0\le u-s\le w\delta\sigma^2/2<3.2\times10^{-13}.
$$
The second bound integrates $w(1/B-1/b)$ using the Lipschitz constant one for $e^{-x}$ on $x\ge0$. Thus $b<1.26$ and $`1-\delta<B/b\le1`$ through the specified interval. For $s\le0.3$ we have $1/b\ge1-0.3(2+\delta)/22>0.97$ by the scale equation.

Let $T=0.6R$, $u_1=0$, $u_2=2.6-T$. Each $G_j$ equals $16t^2(1-t)^2$ at $t=(u-u_j)/T\in[0,1]$ and vanishes otherwise. Then $`\int G_j\,du=I=0.32R`$. After each gate the corresponding pointer freezes at

```math
 X_j(x)=\int G_j(u)\,v(s(u),x)\,\frac{B}{b}\,du .
```

## 5. What can be known at the first reading?

The measured wave depends only on $s,x_1$. For $r_\pm=v\pm\partial_1\psi$ one has
$$
 (\partial_s\mp\partial_1)r_\pm=-(b'/b)(r_++r_-).
$$
Integrating along either ray after multiplication by $b$ gives the direct term $v(0,x_1\pm s)/b(s)$ plus the integral of the opposite component weighted by $-b'(t)/b(s)$. The absolute weights sum to one. In detail, if $`m=\max_\pm\|r_\pm\|_\infty`$ then $`b(s)m(s)\le V+\int_0^s b'(t)m(t)\,dt`$. Grönwall gives $m\le V$, also on a backward cone when the initial bound holds only on its base. This yields $|X_j|/I\le V$ and finite propagation for differences.

For the first window, $|x|\le R$ and $s\le u\le T$ put the entire initial domain in $|x_1|\le1.6R\le0.8$. Here $D=0.295$ and $E=0$ after smoothing. The wave $\langle u_E,\Phi\rangle$ has zero initial field and velocity there. It vanishes on that domain of dependence. By the vector difference in section 2, **all components**, their derivatives, the geometry, the material and the records agree throughout the early experiment at fixed $d$ for either $e$. The plateau has a strict spatial margin. The measured velocity is the spatially constant solution there, giving
$$
 R^2 d v=1200(0.295)/b^2\ge333.0786 .
$$

For the second window the two direct rays start at
$$
 1.8-\delta\le |x_1\pm s|\le3.1 .
$$
These values lie inside the smoothed positive $E$ plateau. Both direct terms have the requested sign and the indirect terms together cost at most the remaining absolute weight. Therefore
$$
 R^2 e v\ge1200\left(\frac{1+0.615}{1.26}-1\right)>338.09 .
$$
Integrating against $G_j B/b$ and dividing by $I$ proves the first row of the table.

For independent fair private choices and no side channel, a decision using only the history from initialization through the first gate in that ball succeeds on the late bit with probability at most $1/2$. Equal histories give identical inputs to any such decision rule. Access to preparation data, prehistory, other locations or later signals changes the problem. The late bit was encoded outside the early region from the start. No choice propagates faster than light.

## 6. Finite truncation and the limit of the secrecy claim

Keep harmonics $1\le n\le M$ with $M\ge160000$. The joint absolute coefficient tail satisfies

```math
 \sum_{r}\sum_{n>M}|c_{r,n}|
 \le\frac{2(J_D+J_E)\,273}{24\pi(\epsilon M)^3}
 <0.000852\left(\frac{160000}{M}\right)^3 .
```

This follows by integrating $t^{-4}$ from $M$ to infinity. Take $\eta=0.001(160000/M)^3$. Replace $L_r$ by the corresponding partial sum in **both** the amplitude and the unit vectors. Each sum is positive since each profile reaches modulus one and the omitted tail is smaller than one. Replace $V$ in the preparation by $V/(1+\eta)$. This keeps the exact initial ceiling $V$ for the measured velocity. The energy and clock bounds only improve. At $M=160000$ there are at most 1,920,000 free wave fields, a sufficient count with no claim of minimality.

The four preparations at a common cutoff still give **exactly equal total stress and geometry across signs**. The scale may differ from that for the infinite preparation. For the record comparison, evolve a test wave with the full profiles on the **finite solution's** metric. Its direct-ray bounds from section 5 still hold there. Before amplitude rescaling, the difference in measured initial velocity is bounded by $V\eta$ everywhere. The characteristic estimate preserves that bound for the velocity difference. If $m$ is the corresponding scaled velocity lower bound from section 5, each scaled signed record therefore exceeds
$$
 \frac{(m-1200\eta)(1-\delta)}{1+\eta}.
$$
Use $m=333.0786$ and $m=1200(1.615/1.26-1)$ for the first and second gates. This proves the finite row.

At fixed $d$ the initial field difference between the two late choices remains zero. Inside the first backward domain the only velocity difference is in the truncated $u_E$ direction, of norm at most $`2\sqrt2\,V\eta/(1+\eta)`$ since the full profile $E$ vanishes there. The same bound holds for the internal norm of the velocity difference and of the spatial gradient difference throughout the early experiment by the characteristic estimate. The field difference is bounded by $s$ times this number. These bounds tend to zero at fixed $R$.

Exact equality of all initial fields and velocities on an open ball for two finite Fourier preparations would give equality everywhere by analyticity, preventing any later distinction under this common free evolution. Thus the finite construction gives reliable noiseless signs but no exact secrecy guarantee against arbitrary precision. This restriction concerns finite Fourier data. It places no general restriction on other uses of finitely many species.

## 7. Scope and reproduction

Run `python -B check.py` with Python 3. The [transcript](results.txt) includes rational bounds for the kernel, both label profiles, the scale and cone margins, both gates and the finite tail. A separate rational example checks the reflection algebra on four inputs. The differential equations, existence argument and causal conclusion are analytic.

The construction assumes a classical gravitational action, equal free kinetic terms, synchronized clocks, prepared profiles and a passive detector. It does not establish a quantum state of an infinite matter sector, stability under generic perturbations, or a noise and energy budget for reading and amplifying the memories.
