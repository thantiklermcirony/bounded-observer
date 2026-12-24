[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R121/Latch/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# Can a physical pointer keep the result after the encounter?

**Extension.** [Any finite number of readers](Many.md) can carry the same coarse decision when the apparatus and background calibration scale together.

**Daniel John Murray · Bounded Observer · R121 · 25 December 2026 · Research draft**

[Error proof](Proof.md) · [Rational checks](../../../../papers/records-2026-12-25/Inside-R121/Latch/bounds.py) · [Numerical checks](../../../../papers/records-2026-12-25/Inside-R121/Latch/check.py) · [Lean inequalities](../../../../papers/records-2026-12-25/Inside-R121/Latch/Lasting.lean) · [Expansion criterion](../Horizon/README.md) · [Overview](../README.md)

A system scatters past a marker. If its position keeps changing, a late observer may lose all information about how quickly it got there. Here the packet motion approaches a limit while two material pointers keep running. One pointer goes through and the other usually stays behind. The energy of the pointers enters the same gravitational constraint as the system they read.

## Result

Set $u=\log(V/V_0)$, with $V$ the physical volume. Prepare once at $u=0$. Use the same apparatus, incident packet and volume calibration for both proposed values of the gravitational coupling. At **any one chosen** $u\ge350$, read whether pointer A has crossed 1 while B remains below 1.

| Coupling in the chosen units | Probability of A alone | Interpretation |
|---|---:|---|
| $\kappa=0.8$ | $>0.77$ | The packet usually falls short of the marker |
| $\kappa=0.4$ | $<0.36$ | The packet usually gets through |

With probability above 0.97 exactly one pointer is across and its identity agrees with the simultaneous angular sign specified below. Count all trials including double crossings and unfinished readings. For 100 independent preparations at the same chosen final volume, classify as 0.8 for 58 or more A-alone results and 0.4 otherwise. Each conditional decision error is below $7.5\times10^{-6}$. These are bounds inside a model. No measured coupling or laboratory rate enters this calculation.

The physical Hamiltonian never switches. The split at $u=72$ occurs only in the proof. By then the incident field has almost stopped and the pointers are still approaching the gates. The construction uses an enormous volume ratio, at least $e^{350}$ for this sufficient bound, continuous coordinates, fine calibration and a supplied positive background density.

## 1. The fields, signs and scales

Use $\hbar=1$, signature $(-,+,+,+)$, ordinary Einstein gravity $\mathcal R/(2\kappa)$ and a spatially flat unit-coordinate three-torus. Retain homogeneous modes. Take a real scalar $r$ and four period-$`2\pi`$ fields $\Phi=(\theta_1,\theta_2,\chi_1,\chi_2)$. The scalar Lagrangian is the usual negative half of the spacetime contraction of the target metric

```math
 dr^2+d\Phi^T K^{-1}d\Phi,\qquad
 K=\begin{pmatrix} B/2+W/4+c&-W/4\\-W/4&B/2+W/4-c\end{pmatrix}\oplus dI_2,
```

$$
 W=-2\lambda^2\mathrm{sech}^2(\lambda(r-R)),\quad
 B=3\lambda^2,\quad d=\lambda^2/2,\quad
 c=\sqrt{B(B+W)/4-\lambda^4/2},\quad
 \lambda=8192,\quad R=1.46 .
$$
The first block has positive trace and determinant $\lambda^4/2$. Its norm is at most $3\lambda^2$. The full determinant is constant. This engineered profile supplies two soluble scattering channels.

Supply constant vacuum energy $\rho=Q^2/2>0$. Equivalently include a free four-form with Lagrangian $-F^2/(2\cdot4!)$. Its field equation fixes $F=Q\varepsilon$ with constant $Q$. Its stress is $-Q^2g_{\mu\nu}/2$. Fix the flux in the Hamiltonian reduction, or use the corresponding boundary term. Substituting the field directly into a potential-fixed action can reverse the sign. See [Bousso and Polchinski, section 2](https://arxiv.org/pdf/hep-th/0004134#page=4).

Use a conserved timelike material current with first-order action

```math
 S_j=\int\sqrt{-g}\,d^4z\,
 \left[j^\mu(\partial_\mu T+\sum_{i=a,b}P_i\partial_\mu y_i)-n m_* M\right],
 \qquad n=\sqrt{-j^\mu j_\mu}.
```

$T$ imposes current conservation. Varying $j$ sets its contracted first-order term to $`nm_*M`$ on shell. At fixed internal coordinates the energy density is $`nm_*M`$ and the pressure is zero. In the comoving sector with $nV=1$ the first-order term is $\dot T+\sum P_i\dot y_i$ and the lapse multiplies $`m_* M`$. Angular variation includes the reaction torque. This is a choice of internal mechanics in a current action, with [Brown's fluid actions](https://arxiv.org/abs/gr-qc/9304026) as background. We use volume as the relational variable. Other reductions exist, including [dust time](https://arxiv.org/abs/1108.1145).

Write $\alpha_i=\theta_i-\chi_i$, $\alpha=\alpha_1$. Let $S(x)$ be zero up to 0, $10x^3-15x^4+6x^5$ on $[0,1]$, and one above 1. It is monotone and twice continuously differentiable. Choose
$$
 f_a=S(-\cos(2\alpha)/0.01),\quad f_b=S(\cos(2\alpha)/0.01),
 \quad M=\sum_{i=a,b}\left(1+\frac{P_i^2}{2k}+L f_i S(y_i)\right),
 \quad k=2000,\quad L=200000 .
$$
With $\cos(2\alpha)\ge0$, A is free. Except near zero B faces a positive step. The roles reverse for negative sign. Equalities on boundaries have zero probability.

## 2. One gravitational constraint

Choose $`m_*=Q>0`$, $QV_0=128$, $D=QV=128e^u$, $C=\sqrt{2/(3\kappa)}$. The flat gravitational kinetic Lagrangian is $-\dot V^2/(3\kappa N V)$ with lapse $N$. Multiply the lapse constraint by $2V$ and use $p_u=Vp_V$. The result is
$$
 -p_u^2/C^2+A+D^2+2DM=0,\qquad A_{\rm cl}=p_r^2+P_\Phi^TKP_\Phi .
$$
Solve on the expanding branch with negative $p_u$, then quantize on the fixed slice space of square-integrable functions with Lebesgue measure for the real coordinates and normalized angular Haar measure. The chosen scalar Laplace–Beltrami ordering gives
$$
 i\partial_u\Psi=C X(u)\Psi,\quad X=(A+D^2+2D M)^{1/2},\quad
 A=-\partial_r^2-\sum_{ij}K_{ij}(r)\partial_{\Phi_i}\partial_{\Phi_j},
 \quad P_i=-i\partial_{y_i}.
$$
The root is positive. This choice of reduced quantization is an input. Squaring a time-dependent first-order equation produces a derivative of the generator. A different second-order quantization needs its own analysis. All angular modes remain present. Generally $[A,M]\ne0$.

For existence, drop just the gate potentials to get $M_0,X_0$. The commuting free family has an explicit spectral propagator. For each finite interval the full root differs by a strongly continuous bounded perturbation,

```math
 X-X_0=\int_0^\infty e^{-sX}\,2D(M-M_0)\,e^{-sX_0}\,ds,\qquad
 \|X-X_0\|\le2L .
```

Differentiate the integrand with the two roots on opposite sides to verify the Sylvester equation. Both roots are bounded below by $D$. Functional calculus on the common form domain and the bounded perturbation expansion give unitary evolution. The energy identity on regular solutions is
$$
 \frac{d}{du}\left\langle M+\frac{A}{2D}\right\rangle
 =-\frac{\langle A\rangle}{2D}\le0 .
$$
At each instant the operator inside the expectation commutes with $X$. Time slicing the positive forms gives the inequality by approximation. The left observable is material energy divided by $Q$, excluding the background. A constant density throughout growing volume is a substantial separate resource.

## 3. Preparation and the observable

Initially each pointer has normalized wave

```math
 g(y)=N_g\,\sin^6(\pi(y+120)/20)e^{iky}\,\mathbf1_{[-120,-100]}(y).
```

Prepare the scalar state using the two incident channels
$$
 |00\rangle=2\cos\alpha_1\cos\alpha_2,\quad
 |11\rangle=-2\sin\alpha_1\sin\alpha_2,\quad
 |\pm\rangle=(|00\rangle\pm|11\rangle)/\sqrt2 .
$$
Direct substitution gives the free radial operator $-\partial_r^2+4\lambda^2$ on $+$ and the same plus $W$ on $-$. At $p=\lambda q$ take unit incident waves
$$
 e^{ipr},\qquad e^{ipr}\frac{p+i\lambda\tanh(\lambda(r-R))}{p-i\lambda}.
$$
Give them equal amplitudes $1/\sqrt2$, with zero additional phase and common envelope in $dq$

```math
 f(q)=\delta^{-1/2}\cos\!\left(\frac{\pi(q-1/2)}{2\delta}\right)
 \mathbf1_{|q-1/2|\le\delta},\qquad \delta=0.02.
```

This is an incident spectral preparation with small spatial tails and no localized eigenmode. Indeed $J_r=-i\partial_r+i\lambda\tanh(\lambda(r-R))$ obeys
$J_r^\dagger J_r=-\partial_r^2+\lambda^2$ and $J_rJ_r^\dagger=-\partial_r^2+\lambda^2+W$. Hence $J_r(-i\partial_r-i\lambda)^{-1}$ is an isometry from the free channel into the continuum of the affected one.

Let the scalar comparison evolve by a phase $\varphi(E)$ with $E=p^2+4\lambda^2$. Write $\mathcal F_\varphi[v] (r)=\sqrt{\lambda/(2\pi)}\int v(q)e^{i\lambda qr-i\varphi(E)}dq$. Subtract the two waves to get
$$
 \Psi_{11}=h(r-R)\mathcal F_\varphi[mf] (r),\qquad
 h(z)=(1+\tanh(\lambda z))/2,\qquad m(q)=-i/(q-i).
$$
If $`P_{11}=\|\Psi_{11}\|^2`$, tracing out the other pair and $r$ gives angular density $1+(1-2P_{11})\cos(2\alpha)$ relative to Haar measure. Thus
$$
 \Pr(\cos(2\alpha)\ge0)=\tfrac12+(1-2P_{11})/\pi .
$$
The comparison links the angular sign to the incident motion. The actual output is two position tests on the full state. [The estimate](Proof.md) transfers probabilities from the comparison to that output.

## What the result leaves open

The two couplings are stipulated alternatives in fixed matter units. An unknown launch phase, other stress or a different prior can change the inference. A read at a chosen late volume has a uniform guarantee. Repeated reads of one realization, irreversible dissipation, local signaling between separated observers, finite-dimensional storage, individual outcomes and a derivation of the background remain open. The probability rule and Einstein dynamics enter at the start. The example answers an existence question under those inputs.
