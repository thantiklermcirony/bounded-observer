# Can one long wave split into two at a wide angle?

**Daniel John Murray · Bounded Observer · R337 · Conditional mathematical result**

[Guide](README.md) · [Numerical check](balance.py) · [Results](balance.txt)

A thermometer can miss a speed difference. Even when every contact has zero mean energy current at one temperature, one family of waves can outrun the other. A more selective experiment is to offer one incoming wave a route into two outgoing waves. Can they conserve frequency and translation phase while leaving at different angles?

For the reciprocal waves of R336, with the conversion contact below, **a persistent opening angle at arbitrarily long, comparable wavelengths is possible exactly when the speeds differ**. In the symmetric split constructed here its limiting angle $\beta$ satisfies

$$
\cos(\beta/2)=\min(R,1/R),\qquad R=\text{face speed}/\text{vertex speed}.
$$

The angle uses the metric measured by the acoustic modes. The test concerns resonances of the **free positive branches** and the first derivative in the contact strength. Excluding such resonances is an additional physical hypothesis.

## One reversible contact

Take the real signed, gapless case of R336, *Return*, sections 2–4. The one-pulse generator $H$ connects vertices and faces to edges by $X=C^{1/2}BM^{-1/2}$ and $Y=C^{-1/2}DN^{-1/2}$, with $X^\dagger Y=0$. Write $H=H_v+H_f$ for its two incidence blocks including their adjoints. Their products in either order vanish.

On any finite repetition take a one-pulse sector and a two-pulse sector with distinguishable registers. Set

$$
K_0=H\oplus(H\otimes I+I\otimes H)=E_v+E_f,
$$

where $E_s$ uses $H_s$ in the same formula. Thus $[E_v,E_f]=0$. At a marked edge $e$ let $x_e$ and $y_e$ be the adjoint rows of $X,Y$, extended by zeros to the one-pulse space. They read a difference of two endpoints or a difference of the two incident faces. Add the map

$$
T_e=|y_e\otimes y_e\rangle\langle x_e|
     +|x_e\otimes x_e\rangle\langle y_e|,\qquad
K=K_0+g\sum_e V_e,\quad V_e=T_e+T_e^\dagger .
$$

Use one marked edge and all its period translates, with real $g$. Both directions of conversion are available. This is a finite Hermitian device. The matrix elements involve only the four nearby sites. The sector restriction is imposed globally. No general theory of particle creation is assumed.

The local contribution to the change of $E_v$ is $J_e=ig[V_e,E_v]$. In a common Gibbs state $`\rho=\exp(-\zeta K)/\mathrm{tr}\,\exp(-\zeta K)`$, $\mathrm{tr}(\rho J_e)=0$ **separately at each edge** for every $R$. Indeed $\rho$ is real symmetric and $J_e$ is antisymmetric under transpose. The same holds for $E_f$. The currents can be nonzero operators. For instance a vertex input with nonzero overlap with $x_e$ is sent to two face amplitudes on which $E_f$ acts nontrivially, while $E_f$ annihilates the input. Total energy $K$ is conserved. Contact energy is included and $[V_e,K_0]=0$ is not required. This counterexample assumes an equilibrium state without asserting relaxation to it.

## What a weak probe can read

Let $k=p+q$ be the parent and daughter translation phases near zero, and set $\Delta=\omega_{\rm out}(p)+\omega_{\rm out}(q)-\omega_{\rm in}(k)$. Between normalized free modes the magnitude of the derivative of the transition amplitude at $g=0$ after time $T$ is

```math
|A|\left|\int_0^T e^{i\Delta t}\,dt\right|,
\qquad A=\langle p,q|\sum_e V_e|k\rangle .
```

This follows by differentiating the evolution equation once and integrating with the free propagator. At resonance the factor is $T$. For nonzero mismatch it is bounded by $2/|\Delta|$. A sum over $L$ cells cancels unless momentum matches modulo periods. At a match, $\sqrt L A$ is the product of three within-cell overlaps, because the sum contributes $L$ and the three states contribute $L^{-3/2}$.

Call a split wide if the three momenta go to zero with their norms in bounded ratios, and the angle between $p,q$ stays bounded away from zero. Take the norm $`|k|_G^2=k^tGk`$ from the positive winding matrix in R336. The two continuous bands have

```math
\omega_s(k)=v_s |k|_G+o(|k|_G),\qquad v_f/v_v=R.
```

These estimates are uniform in direction. The lowest squared frequency in each sector is a simple root at zero, so the finite characteristic polynomial and local implicit differentiation give a smooth squared frequency near zero. Its quadratic term is the winding form.

**Equal speeds.** Even $`\Delta=o(|k|_G)`$ would require $`|p|_G+|q|_G-|p+q|_G=o(|k|_G)`$. Multiplying by the sum of those three lengths gives $`2|p|_G|q|_G(1-\cos\beta)=o(|k|_G^2)`$. This rules out every wide split in the stated channels. Collinear conversion and other bands are separate questions.

**Unequal speeds.** Launch on the faster branch into two modes of the slower one. For a $G$-orthonormal pair $d,n$ take

$$
k=h d,\qquad p,q=h(d/2\pm t n).
$$

As $h\downarrow0$, $\Delta/h$ tends uniformly on bounded $t$ intervals to $2v_{\rm slow}\sqrt{1/4+t^2}-v_{\rm fast}$. It changes sign across

```math
t_* = \tfrac12\sqrt{(v_{\rm fast}/v_{\rm slow})^2-1}>0 .
```

Continuity gives an **exact root of the full dispersion** between any two fixed nearby bounds straddling $`t_*`$ for all sufficiently small $h$. The roots there tend to $`t_*`$. Since $\beta=2\arctan(2t)$, this proves the opening-angle formula on this path.

## Why the contact actually sees the split

Write $`U,U_*`$ for the minimizing unit-period edge differences of R336, called $`H,H_*`$ there. Choose an edge whose row $U_e$ is nonzero. One exists since $G=U^tCU$ is positive definite. Its partner $`U_{*e}`$ is nonzero by $`U_*=CUG^{-1}J`$ with $J$ the invertible skew intersection matrix. The two rows are orthogonal as covectors because $`U_e G^{-1} U_{*e}^t=0`$.

For a normalized positive vertex mode, the site part has norm $1/\sqrt2$ since the edge part is $X$ times the site part divided by the frequency. Consequently the marked vertex overlap, up to phase, is

```math
i\sqrt{c_e/(2M_0)}\, U_e k+O(|k|_G^2).
```

Indeed the constant physical site mode has first-order twisted differences minimizing the winding energy. Expanding the eigenvalue equation to first order gives zero weighted divergence, which uniquely picks that representative. The face formula uses $`1/c_e,N_0,U_{*e}`$ instead. Here $M_0,N_0$ are the cell mass totals. Smooth site eigenvectors follow by fixing one nonzero component of the simple eigenvector and solving the remaining linear equations near zero.

Choose $d$ along the metric dual of the parent row and $n$ along that of the daughter row. The three leading projections are then nonzero multiples of $h,ht,-ht$. Only one term of $T_e$ connects these modes. Thus $|\sqrt L A|/h^3$ tends to a **strictly positive** number. In the continuous calculation this product is the reduced matrix element with the volume factor removed. An unmarked sum over inequivalent bonds could cancel.

## Boundary of the claim

Exact roots use the periodic continuation. On an $m\times m$ finite repetition take $h=m^{-1/2}$, round $k,p$ to the allowed phase grid and set $q=k-p$. The error in each momentum is $O(1/m)=o(h)$, so the same wide angles, $\Delta=o(h)$ and nonzero scaled overlaps follow. A single fixed room need not have an exact resonance. The coupling becomes weak at long wavelength. This argument supplies neither a finite conversion probability independent of size nor a decay rate.

The [calculation](balance.txt) uses the regular triangular cover. It finds $131.81^\circ$ and $120.00^\circ$ close to zero momentum for $R=1/\sqrt6$ and $R=2$. At $R=1$ the right-angle test retains the relative mismatch $\sqrt2-1$ in the limit. The equilibrium check uses a separate 42-state projection onto one real momentum triple, with the volume factor absorbed in the coupling. This projection need not be invariant under the full interaction. The transpose proof applies directly to the full finite device.

The stronger observation is the shape of the conversion channel, even when mean heat flow is silent. Nothing in the one-pulse model requires this contact, forbids such splitting or guarantees observers can resolve an arbitrarily small amplitude.
