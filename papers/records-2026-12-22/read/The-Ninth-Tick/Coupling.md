[All studies](../../ORDER.md) · [Original source](../../collection/The-Ninth-Tick/Coupling.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A local step that can read directional stress

**Bounded Observer · A finite-range one-particle construction and a reciprocal measurement · 20 December 2026**

The static waiting model loses the current components required in [Source](Source.md). Here we add a specific capability to the [repaired walk](Repair.md). A small, smooth, prescribed symmetric perturbation can modify its velocity in any direction, including a common drift of both spin states. The same unitary gives a phase reading of the stress paired with that perturbation. A spin term is essential at nonzero momentum transfer. This construction assumes the extra controls and their calibration. It does not derive their dynamics.

[Independent spinor calculation](../../collection/The-Ninth-Tick/coupling.py) · [Measured numerical errors](../../collection/The-Ninth-Tick/coupling.json)

## 1. What has to be reproduced

Use a spatially periodic domain, a stationary field $g_{\mu\nu}=\eta_{\mu\nu}+s_{\mu\nu}(\mathbf x)$ with $s$ real symmetric and smooth, and signature $(-,+,+,+)$. Work to first order in $s$. Set $\hbar=c=1$ and use $p_j=-i\partial_j$, $H_0=\alpha_j p_j+m\beta$, $\alpha^0=I$, $\alpha^j=\alpha_j$ with repeated spatial indices summed. Let $\Sigma_k$ be spin matrices satisfying $\alpha_j\alpha_i=\delta_{ji}I+i\epsilon_{jik}\Sigma_k$.

We choose the local Hermitian response

```math
\begin{aligned}
V[s]&=-\tfrac14\{s_{00},H_0\}
-\tfrac14\{s_{0i},p_i\}-\tfrac14\{s_{0i}\alpha_i,H_0\}
-\tfrac14\{s_{ij}\alpha_i,p_j\}\\
&=\tfrac12\{M_j,p_j\}+Z,\\
M_j&=-s_{0j}I-\tfrac12 s_{00}\alpha_j-\tfrac12 s_{ij}\alpha_i,\\
Z&=-\tfrac12 m s_{00}\beta-\tfrac14\boldsymbol\Sigma\cdot(\nabla\times\mathbf s_0).
\end{aligned}
\tag{1}
```

Here $\mathbf s_0=(s_{01},s_{02},s_{03})$. For the second equality use
$`\{s_{0i}\alpha_i,H_0\}=\{s_{0i},p_i\}+\boldsymbol\Sigma\cdot(\nabla\times\mathbf s_0)`$.
The mass matrix anticommutes with each $\alpha_i$. The spin term therefore survives even though a constant-field dispersion test cannot see it.

For free plane waves with spatial momenta $\mathbf p,\mathbf p'$, energies $E,E'$ and normalized spinors $u,u'$, put $j^\mu=u'^\dagger\alpha^\mu u$, $P^\mu=(E+E',\mathbf p+\mathbf p')$. Each anticommutator in the first line contributes the sum of incoming and outgoing eigenvalues. Thus its matrix element is

$$
-\tfrac12\widehat s_{\mu\nu}(\mathbf p'-\mathbf p)X^{\mu\nu},\qquad
X^{\mu\nu}=\tfrac14(j^\mu P^\nu+j^\nu P^\mu).
\tag{2}
$$

This is the symmetric free Dirac stress vertex in the stated normalization. Compare [the fermion gravitational coupling](https://arxiv.org/pdf/gr-qc/0112032#page=7). The free spinor equations imply $q_\mu j^\mu=0$ for $q=(E'-E,\mathbf p'-\mathbf p)$, and the equal mass shells imply $q_\mu P^\mu=0$. Thus $q_\mu X^{\mu\nu}=0$. At equal energies, adding a stationary derivative $q_\mu a_\nu+q_\nu a_\mu$ to the test leaves (2) unchanged. This is an on-shell linear conservation check. It does not establish exact microscopic gauge invariance.

At zero transfer $u^\dagger\alpha_j u=p_j/E$ by the free anticommutator. The energy shift agrees with expanding the mass shell in the prescribed metric. In particular for $s_{00}=2\Phi$, $s_{ij}=2\gamma\Phi\delta_{ij}$, $s_{0i}=0$, the change is $-\Phi(E+\gamma|\mathbf p|^2/E)$ as in [Source §1](Source.md).

## 2. Realizing the perturbation by local shifts

Take the massless step $W$ of [Repair](Repair.md) at fixed $v=\sin\phi$ with $0<\phi<\pi/6$, spatial spacing $h$ and tick $\delta=vh$. Add a second set of four components. In zero field use $Q=\mathrm{diag}(W,-iI)$, with the second set called the spectator. Append the local mass rotation on the first four components, acting before $Q$. The change of dimension is an explicit cost.

For each direction put $G=vM_j$, with $`\|G\|<1`$. Define

```math
a=\sqrt{(I+G)/2},\quad b=\sqrt{(I-G)/2},\quad
C(G)=\begin{pmatrix}a&-b\\b&a\end{pmatrix},\qquad P=\mathrm{diag}(I,0).
```

These are on-site matrices. The roots commute by functional calculus, so $C$ is unitary. Let $S_\pm$ translate the first four components by $\pm h$ along direction $j$ while leaving the rest alone. Put $B_\pm(G)=C(G)S_\pm C(G)^\dagger$ and $P_G=C(G)P C(G)^\dagger$. Use the local correction

```math
K(G)=\tfrac12\big(CP\,\partial_j C^\dagger-(\partial_j C)P C^\dagger\big),
\qquad
D_j=e^{h[K(G)-K(-G)]}B_+(G)B_-(-G).
\tag{3}
```

One can use the centered nearest-neighbour difference of $C$ in $K$ throughout. It remains anti-Hermitian and approximates the derivative on fixed smooth data. Form the product $D_3D_2D_1$ after the free step, then apply $e^{-i\delta Z}$ on the first components. All operations are exactly unitary for any finite grid. No Fourier projection is a physical operation of the walk. The coordinates, the fields and the calibration in (1) are supplied.

For a positive shift, Taylor expansion gives
$`B_+(G)=I-h(P_G\partial_j+CP\,\partial_j C^\dagger)+O(h^2)`$
on smooth inputs. The coefficient $`CP\,\partial_j C^\dagger`$ splits as $\partial_j P_G/2+K(G)$. The negative shift has the opposite sign. Since $P_G-P_{-G}=\mathrm{diag}(G,-G)$, the result is

```math
D_j=I-\tfrac h2\{\mathrm{diag}(G,-G),\partial_j\}+O(h^2).
```

Consequently on smooth states initially occupying only the first four components the full update is $I-i\delta(H_0+V[s])+O(h^2)$ on those components, with spectator leakage of norm $O(h^2)$ per step. For a smooth solution on a fixed interval the global norm error is $O(h)$ by unitarity and summation. This realizes the Hamiltonian *linearized* in the perturbation. Terms nonlinear in a physical metric would require separate matching. In (3) the fields are smooth on the scale of the grid. Simply substituting rapidly varying bits into these rotations is unsupported by [the waiting proof](Clock.md).

## 3. Why the extra channels need a gap

For constant $G$, at momentum $k_j$,

```math
\|D_j-I\|=2|\sin(k_j/2)|\,\|G\|.
```

Indeed $B_+(G)B_-(G)=I$, and subtraction factors out $B_+(G)$, leaving the difference of two projectors times $e^{ik_j}-1$. The same cancellation gives a useful derivative estimate for variable $G$.

Let $`g_j=\sup_x\|G_j(x)\|`$, $`L_j=\max_\pm\sup_x\|\partial_j C(\pm G_j(x))\|`$ and $T_-$ denote ordinary translation of all components in this direction. Expanding

$$
B_-(G)=I+P_G(T_--I)+CP[T_-,C^\dagger]
$$

bounds the commutator term by $hL_j$. Factoring the opposite shifts as above and including the local correction gives

```math
\|(D_j-I)f\|\le g_j\|(T_--I)f\|+4hL_j\|f\|.
```

The free massless $Q$ commutes with translations and obeys
$`\|(Q-I)f\|\ge c_0\|h\nabla I_h f\|_2`$ by [Clock §3](Clock.md), where $c_0=\min(c(v),\sqrt2/(\pi\sqrt3))$. Telescope the products using unitary prefixes on $Qf$. Cauchy–Schwarz and $2|\sin(k/2)|\le |k|$ give, for the full update $V_h$,

```math
\|(V_h-I)f\|
\ge(c_0-\sqrt{\textstyle\sum g_j^2})\|h\nabla I_h f\|_2-O(h)\|f\|.
```

The on-site mass and $Z$ inputs contribute just $O(h)$ to this estimate. If $`\sqrt{\sum g_j^2}<c_0`$ and the derivatives stay bounded, every mode with bounded physical frequency has a uniform spatial $H^1$ bound. The same estimate from above on the correction shows $`\|(Q-I)f\|=O(h)`$ for such normalized modes. Thus the spectator norm is $O(h)/\sqrt2$. Strong compactness and smooth adjoint tests as in [Clock §5](Clock.md) leave only the intended continuum operator. The other phase edge stays separated when
$2\sum g_j<\min(2\cos(3\phi),\sqrt2)$, by the norm perturbation bound for the product. Both conditions allow a nonempty open set of weak fields.

This concerns the **resolved one-tick frequency**. At zero field the spectator has phase $-\pi/2$ per tick. Sampling only every fourth tick makes that sector appear stationary. High-energy differences between occupied modes, the microscopic ordering of the controls and a many-particle vacuum must be assessed separately.

## 4. A reciprocal readout on the very same gate

Let $V_h(\theta)$ denote the update with a small amplitude $\theta$ multiplying a chosen real field pattern $s$. Prepare a control in a superposition of two orthogonal settings corresponding to zero and $\theta$, with the same input spinor $\psi$ in each branch. After the controlled update, its Pauli $Y$ mean is

```math
\mathrm{Im}\,\langle\psi|V_h(0)^\dagger V_h(\theta)|\psi\rangle.
```

The derivative at zero divided by $-\delta$ gives the expectation of $iV_h(0)^\dagger\partial_\theta V_h(0)/\delta$. On smooth data it tends to the expectation of (1). The expansion of §2 can be differentiated for a fixed smooth pattern because the local matrix roots have spectra bounded away from zero and their spatial derivatives are bounded. Polarizing superpositions recovers complex transition matrix elements. A control localized at one component only tests the corresponding part of the pattern. A coherent comparison across the whole grid costs a shared reference and controlled settings across that grid.

This supplies a way to read what would source the reciprocal linear interaction. It is **not yet an equation that updates the metric**. A controlled phase can change the momentum conjugate to a setting while leaving its value distribution intact. Without motion of that setting or another update law, subsequent matter still sees the prescribed background.

## 5. Withheld transitions and a failed deletion

[coupling.py](../../collection/The-Ninth-Tick/coupling.py) forms the local gates of (3) and tests a mode transfer with incoming momentum $(0.6,-0.35,-1)$ and outgoing momentum $(0.6,-0.35,1)$ at $m=1.1$, $v=1/3$. The two transverse momenta specify Bloch sectors. For each of the ten independent symmetric perturbations take a profile $\cos(2z)$, using the same amplitude on both entries of an off-diagonal pair. The numerical derivative uses $\theta=\pm10^{-4}$. The two-by-two matrix on the positive-energy spin subspaces is compared with the continuum stress contraction in (2), including the cosine Fourier factor $1/2$. The test uses the continuum spinors as inputs to the finite walk. It does not identify them with exact finite-walk eigenvectors.

| Longitudinal sites | Worst operator error, ten components | Largest residual for a component involving $z$ | Error on $s_{01}$ without the spin term |
|---:|---:|---:|---:|
| 16 | 0.023665 | 0.006573 | 0.231972 |
| 32 | 0.006024 | 0.001857 | 0.232369 |
| 64 | 0.001511 | 0.000484 | 0.232591 |
| 128 | 0.000378 | 0.000123 | 0.232661 |
| 256 | 0.000094 | 0.000031 | 0.232681 |

The longitudinal components have zero target by conservation. Removing the spin term preserves the constant-field dispersion but misses the transverse current response at this nonzero transfer. The [saved comparisons](../../collection/The-Ninth-Tick/coupling.json) are numerical consistency checks against a target used to design the coupling. They are not independent physical evidence for it.
