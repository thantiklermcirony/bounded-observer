# Put the transmitting material back

**Daniel John Murray · The Bounded Observer · R241 · A further obstruction and a measurable tradeoff**

[Guide](README.md) · [Timing](Prefix.md) · [Quantum reduction](Quantum.md) · [Action checks](apparatus.py)

The two repairs avoid the specific zero-delay conflict for the original two signal species. But the material also moves. Use **one disturbance of that material as the second message**. In the simplest dynamical reduction both unmodified repairs now fail the same test.

This is a conditional result about a flat sector with a calibrated material and quantum matching. It also shows exactly where a physical realization could differ.

## 1 · A mixed coefficient fixed by the original calibration

Put the material on a unit transverse torus with unit winding and fixed flat metric. Work per unit transverse area with canonical vacuum calibration. As before,

$$
 M_{ij}=-\partial X_i\cdot\partial X_j,\quad
 C_{st}=\partial\psi_s\cdot\partial\psi_t,\quad
 J_{is}=\partial X_i\cdot\partial\psi_s,\quad b=\sqrt{\det M}.
$$

Use a twice continuously differentiable local function $\mathcal L(M,C,J)$ near $(I,0,0)$ satisfying throughout an open range of strains

```math
 \mathcal L(M,0,0)=-a\,{\rm tr}M/2-Tb,\qquad
 \mathcal L_C(M,0,0)=b I/2,\qquad
 \mathcal L_J(M,0,0)=0 .
```

These are only the vacuum and linear signal calibrations. In particular the trace, split and determinant examples all qualify. The last two conditions include how the calibration changes with strain. [Smooth §11](Smooth.md) explains one way to impose this dependence.

For arbitrary unit material and signal directions $m,n$, use the transverse zero modes

$$
 X_i=x_i+m_i\chi(t,z),\qquad \psi_s=n_s\psi(t,z).
$$

Put $H=a+T$ and canonically normalize $`r=\sqrt H\,\chi`$. Define $x=(\partial r)^2$, $y=(\partial\psi)^2$, $w=\partial r\cdot\partial\psi$ with the longitudinal Lorentzian contraction. Then

$$
 M=I-mm^{\mathsf T}x/H,\qquad C=nn^{\mathsf T}y,\qquad
 J=mn^{\mathsf T}w/\sqrt H .
$$

In particular $b=\sqrt{1-x/H}$. Define $\eta=D_J^2\mathcal L[mn^{\mathsf T},mn^{\mathsf T}]$ at the vacuum. The quadratic action is $(x+y)/2$. The part quartic in derivatives with exactly two legs of each chosen species is forced to be

$$
 \boxed{\mathcal L_{2,2}=-xy/(4H)+\eta w^2/(2H)} .
$$

The first term is the response of the signal normalization to moving material. The second is the previously unmeasured mixed Hessian. Pure quartics and terms with three of one species and one of the other do not enter this elastic vertex. Every perturbation of a Gram entry here is of second order, so there are no cubic axial zero-mode vertices around this vacuum. A free extra canonical scalar clock in a fixed metric is a spectator in this calculation. It need not be a spectator in gravity.

## 2 · The same coefficient is a transverse speed

At zero signal, hold the material gradients in their vacuum configuration and launch a transverse plane wave in spatial direction $m$. Its signal amplitude is polarized along $n$. The linear mixed variation is proportional to $mn^{\mathsf T}$ times the transverse wave number. The signal principal form on this polarization is

$$
 \omega^2-(1-\eta)|k_\perp|^2 .
$$

There is no rod mixing at quadratic order since $\mathcal L_J$ vanishes throughout the vacuum strain family. For fixed $m$ choose $n$ as an eigenvector of this symmetric signal stiffness. Then $c_\perp^2=1-\eta$ is the squared transverse speed. For arbitrary $n$ use the stiffness Rayleigh quotient. Requiring a real speed at most one gives $0\le\eta\le1$.

Now apply the leading scattering conventions of [Quantum §3](Quantum.md) to the chosen zero modes. Here $h=\eta/H$ and $g_{12}=(2\eta-1)/H$. Writing $s$ for invariant energy squared,

$$
 S_{r\psi\to r\psi}=1+\frac{i s}{4H}(1-c_\perp^2)+o(s),\qquad
 S_{r\psi\to\psi r}=-\frac{i s}{8H}c_\perp^2+o(s).
$$

The target can be prepared in the $m$ species and the derivative current of $n$ read out, or the other way round. Denote the forward slope by $\xi$ and the magnitude of the leading swap coefficient by $\zeta$. Two calibrations become three checks,

$$
 \boxed{4H\xi+8H\zeta=1,\qquad 8H\zeta=c_\perp^2 .}
$$

This ties a transverse linear wave test to an axial two-quantum measurement without using the nonlinear signal function at all.

* **No direct mixed dependence.** All three unmodified laws have $\eta=0$. The forward slope vanishes and the swap is nonzero. The [real-time](Prefix.md) or [complex](Quantum.md) test excludes that combination under its respective assumptions.
* **No leading exchange.** This requires $\eta=1$. The signal then has no quadratic transverse restoring force in that polarization. Strict transverse propagation and exact preservation of the two moving labels cannot coexist in this calibrated class.
* **Positive delay and positive transverse speed.** Both can occur for $0<\eta<1$. Exchange is then unavoidable. This removes the immediate zero-slope contradiction. It does not by itself make a consistent quantum theory.

For example, if the swap probability is at least $q$ on $[s_0,s_1]$, the real-current sum rule implies

$$
 c_\perp^2\le 1-\frac{4Hq}{\pi}(1/s_0-1/s_1).
$$

This is conditional on that full response channel. The vacuum speed measurement is in the same underlying theory but uses a nonzero transverse mode. On a compact torus one would have to resolve that mode inside the range of the derivative action. The axial low-energy scattering trial can be below the first transverse excitation.

## 3 · A partial projection repairs the immediate defect

For the determinant example, leave every aligned background intact and take

```math
 \mathcal L_\eta=-a\,{\rm tr}M/2
 -b\sqrt{\det(TI-C-\eta J^{\mathsf T} M^{-1}J)} .
```

At $J=0$ the value and first derivatives are unchanged. Thus the delayed classical [Einstein solution](Crossing.md) and its joint boundary relation remain exact. For purely axial probes on aligned gradients, the **signal** speeds remain paired and unchanged, since the mixed variation is then a rod variation only. Off axis the mode count changes.

Use the notation of [Determinant §5](Determinant.md) at an aligned preparation, $B=bV$, $G=(TI-C)^{-1}$, $g=\Gamma^{\mathsf T}G\Gamma$. Compared with the original symbol the extra term is

$$
 \eta B\sum_i(U_i\Gamma-p_i v)^{\mathsf T}G(U_i\Gamma-p_i v).
$$

At $\eta=1$ the symbol becomes

$$
 l\sum_i aL_i^2 U_i^2+
 B(l+|p|^2+g)(|U|^2+v^{\mathsf T}Gv) .
$$

For a purely spatial unit covector with axial fraction $x=k_z^2$, the last scalar factor in parentheses multiplying the positive norm is $-xT/(T+Z)$. Hence the endpoint is spatially nonpositive with exact transverse zero modes. It is positive on timelike covectors. The intermediate symbols are convex combinations of the endpoints. For $0<\eta<1$ the strict spatial estimate from the original endpoint survives, with positive time form and nonnegative null form. This proves the all-angle linear cone and stability tests at aligned backgrounds. Since the additional term vanishes only if $U_i\Gamma=p_i v$, it lifts the old oblique null direction when $p,\Gamma\ne0$. In fact the $\eta=1$ formula is strictly positive there.

The lifting is important. We no longer have the oblique equality that selected the original determinant function. We keep the aligned response as a candidate.

## 4 · Why every tilt respects the metric cone on the positive branch

There is a more general identity hiding in the partial projection. Write $D$ for the array of all field gradients and $\mathcal G$ for its spacetime Gram matrix. Assign each gradient a fixed real two-component unit vector $s_i$. Define a matrix by entrywise multiplication,

```math
 K_{ij}=(K_0)_{ij}-(s_i\cdot s_j)\mathcal G_{ij}.
```

For both rods take $s_i=(1,0)$, and for both signals $(\sqrt\eta,\sqrt{1-\eta})$. With $K_0=\mathrm{diag}(0,0,T,T)$ the block matrix is

```math
 K=\begin{pmatrix}M&-\sqrt\eta J\\-\sqrt\eta J^{\mathsf T}&TI-C\end{pmatrix}.
```

Block elimination gives exactly the nonlinear part $-\sqrt{\det K}$ of our action. The two-component vectors encode an assumed positive correlation matrix of rank at most two. They are internal parameters, without a claim that spacetime is flat or that an observer must select this parametrization.

At **any** background with $K>0$ vary each gradient by $w_i k$. Write $Z_i=D_i\cdot k$ and let the rows of $`B,D_*`$ be $w_i s_i,Z_i s_i$. With $l=k^2$,

```math
 K'=-(BD_*^{\mathsf T}+D_*B^{\mathsf T}),\qquad K''=-2l BB^{\mathsf T}.
```

For $N=K^{-1/2}K'K^{-1/2}$ direct differentiation gives

```math
 \frac{(-\sqrt{\det K})''}{\sqrt{\det K}}
 =l\,{\rm tr}(K^{-1}BB^{\mathsf T})+
 \tfrac12{\rm tr}(N^2)-\tfrac14({\rm tr}N)^2 .
```

The sum of the last two terms is nonnegative. The quadratic form of $N$ vanishes on the kernel of $B^{\mathsf T}K^{-1/2}$, a subspace of codimension at most two. Thus its positive and negative spectral subspaces each have dimension at most two. If the trace is positive, drop the negative eigenvalues to bound it above and square the sum of at most two positive numbers. If negative, apply the same argument to $-N$. In either case $`(\mathrm{tr}\,N)^2\le2\mathrm{tr}(N^2)`$. The first term is strictly positive for every nonzero polarization when $l>0$. The linear material term adds another nonnegative contribution there.

Hence tilted states anywhere on this positive branch satisfy the metric-null and timelike tests. The strictly negative spatial sign is guaranteed in a neighborhood of each strictly stable aligned state by continuity. It is a separate test farther away. A forbidden timelike characteristic and a complex frequency are different failures.

**Why two matters.** For three mutually orthogonal internal directions, take a three-field example with $K$ positive diagonal, all three $Z_i$ nonzero at one null probe. Choose $w_i=-K_{ii}/(2Z_i)$. Then $N=I_3$ and the last two terms sum to $-3/4$. One can use three small timelike gradients and $K_0=I_3$. Thus the universal sign guarantee is sharp in this construction. Some higher-rank correlations might pass on restricted backgrounds. The example does not select the number of spacetime dimensions or matter species.

## 5 · What has and has not been put back

The zero modes of two actual material labels now fluctuate. Translation symmetry in the transverse coordinates keeps this ansatz closed classically on a fixed metric. The quantum conclusion requires a matching statement about the low-energy coefficients after including virtual modes, stable one-particle channels and a physical choice of time reference. For example, a clamped medium can lack the massless rod state. A fluctuating metric can change the exchange and the definition of in and out states. The canonical clock here supplies no independent derivation of asymptotic timing. No hard truncation of an interacting quantum field theory has been justified.

The immediate question becomes quantitative. Is there a range of partial coupling that survives arbitrary spatial stability tests and the quantum response bound in the same physical model? The calculation shows why ignoring the material during the quantum test requires a physical justification.
