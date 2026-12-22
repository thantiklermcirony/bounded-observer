[All studies](../../ORDER.md) · [Original source](../../collection/Local-Gravity/Fluctuations.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Three preparations that gravity cannot distinguish here

[Guide](README.md) · [Excess stress law](Excess.md) · [Classical geometry](../Clock-Tail/Curvature.md) · [Clock sign](../Clock-Tail/Turning.md)

Can a small collection of smooth waves carry quantum fluctuations into the local Einstein equation? There is a precise distinction between the **whole quantum covariance** and a **change in covariance**. The first needs infinitely many degrees of freedom, even in a small ball. A change can have rank one.

Here is a consequence for a particular hybrid law. Let gravity and the apparatus controllers respond to differences of quadratic expectation values between two states on the same geometry. A displaced field, a centred Gaussian mixture and a non-Gaussian quantum preparation can then produce **exactly the same spacetime and clock readings**. A bounded measurement in a small region distinguishes the last preparation from the Gaussian mixture in repeated trials. Its signature is absent from all the quadratic sources. The construction keeps the full continuum commutator.

## 1. What a finite collection of modes misses

Use signature $(-+++)$ and $D_g=-\Box_g$. Let $L$ denote the classical clock and rod fields, including any passive clock. The quantum field $\widehat\Phi$ is a real multiplet with equation
$$
 (D_g+A(L))\widehat\Phi=0,\qquad A=A^{\mathsf T}.
$$
For the signal and two probes take $\Phi=(\psi,\boldsymbol\chi)$ and
$$
 \tfrac12\Phi^{\mathsf T}A(L)\Phi
 =\tfrac{m^2}{2}|\boldsymbol\chi-m^{-2}\mathbf g(T,\mathbf R)\psi|^2 .
$$
The smooth switch $\mathbf g$ depends on material fields. For given $g,L$ this is an exact linear equation, even when the controllers are moving. The system as a whole is nonlinear. An idle quantum field as in [Excess](Excess.md) can be included by appending a zero row and column to $A$. Here $\hbar$ denotes the commutator scale in the chosen units, called $\eta$ there.

On any spacelike Cauchy surface let $q(f)$ and $p(f)$ smear one component of the field and its future unit normal derivative against a real smooth test function using proper volume. The canonical commutation relations (CCR) require

```math
 [q(f),p(k)]=i\hbar\int f k\,d\Sigma\;\mathbf 1,\qquad
 \mathrm{Var}\,q(f)\mathrm{Var}\,p(f)\ge
 \frac{\hbar^2}{4}\|f\|_2^4 .
```

Both conditions already apply to tests inside one arbitrarily small open ball.

* Any finite linear combination of fixed mode profiles with oscillator operators gives a finite-rank pairing in the first equation. Choose a nonzero test orthogonal to all position profiles. The pairing fails for $k=f$. The same null direction argument applies to a finite-rank position covariance and the variance inequality.
* Even an infinite-rank **smooth** symmetric two-point kernel fails as a complete covariance. In a ball with compact closure the equal-time position and momentum kernels obtained by restriction and normal differentiation would both be smooth. Their integral operators are compact on $L^2$ of the ball. On an orthonormal sequence of smooth real tests supported there, both variances tend to zero by weak convergence and compactness. The lower bound stays $\hbar^2/4$. Appending a singular antisymmetric commutator to a smooth symmetric part therefore fails positivity.
* A finite mode model can satisfy the CCR of its own projected system. Its equal-time kernel is a projection. For a nonzero smooth finite-rank orthogonal projection this kernel is nonzero on some pair of disjoint open sets, by continuity near a nonzero diagonal value. Suitable disjoint position and momentum smears then fail equal-time locality.

These are obstructions to specific replacements of the field. They permit finite calculations of changes in expectation values.

## 2. Add smooth fluctuations to a full state

Fix a smooth globally hyperbolic development and a centred quasifree (Gaussian) Hadamard reference $\omega_0$ for the multiplet. Its two-point distribution is $W_0$. Hadamard specifies the short-distance singularity. Such references exist for the normally hyperbolic, formally self-adjoint multiplet with positive internal metric used here. See [Moretti, Murro and Volpe, Theorem 5.14 and Corollary 5.20](https://arxiv.org/pdf/2109.06685#page=50) and [Sahlmann and Verch on the vector-valued Hadamard condition](https://arxiv.org/abs/math-ph/0008029). The choice is additional data.

Take smooth real multiplet solutions $u_j$ on **this same** $g,L$ and define
$$
 C_{AB}(z,z')=\sum_{j=1}^{N}u_{j,A}(z)u_{j,B}(z'),\qquad W=W_0+C .
$$
The sum is a positive symmetric bisolution, meaning that the wave equation holds in each variable. It preserves the commutator, positivity and the Hadamard singularity. More explicitly, draw independent real standard Gaussian numbers $\xi_j$ once and displace $\widehat\Phi$ by $\sum_j\xi_j u_j$. Each displacement by a solution is an automorphism of the field relations. Averaging the displaced references gives a state whose characteristic function for a real spacetime smear $F$ is

```math
 \omega(e^{i\widehat\Phi(F)})
 =\omega_0(e^{i\widehat\Phi(F)})\,\exp[-\tfrac12\sum_j u_j(F)^2].
```

This proves the asserted Gaussian realization. The same covariance addition works for any smooth real symmetric positive bisolution by the quasifree positivity criterion, or by taking consistent Gaussian distributions on all finite lists of smears. Only the finite-rank case gives the finite local system below directly.

For a single solution $u$, a deterministic displacement $xu$ instead has mean $xu$ and unchanged connected covariance. A Gaussian displacement $x\xi u$ has zero mean and excess covariance $x^2u\otimes u$. Both have the same **uncentred** two-point difference $W-W_0=x^2u\otimes u$. It is this last quantity that enters the quadratic sources.

## 3. What is conserved and what propagates

Postulate that both the Einstein source and the controller forces use the difference of expectations in $\omega$ and $\omega_0$. Use a common prescription for local quadratic products. Their common geometric subtractions cancel, so all differences here can be evaluated by differentiating $C$ and taking coincident arguments. The excess stress and controller equations for canonical massless labels are

```math
 \begin{aligned}
 \Delta T_{\mu\nu}
 &=\sum_j\left[\partial_\mu u_j\cdot\partial_\nu u_j
 -\tfrac12g_{\mu\nu}
   \left(\nabla_\alpha u_j\cdot\nabla^\alpha u_j+
   u_j^{\mathsf T}A u_j\right)\right],\\
 D_g L^a&=-\tfrac12\sum_j u_j^{\mathsf T} A_{,a}u_j,\\
 G_{\mu\nu}&=8\pi G\big(T_{\mu\nu}[L]+\Delta T_{\mu\nu}\big).
 \end{aligned}
```

Here $A_{,a}=\partial A/\partial L^a$. Add the ordinary equations and stresses for any extra classical matter consistently. The equations displayed follow directly from the local action density divided by $\sqrt{-g}$,
$$
 \frac{\mathcal R}{16\pi G}
 -\frac12\sum_a(\nabla L^a)^2
 -\frac12\sum_j\big(\nabla u_j\cdot\nabla u_j+u_j^{\mathsf T}A u_j\big).
$$
This action generates the closed equations for the excess and controllers. Its auxiliary waves describe the change in a quantum state.

The sign of energy exchange matters. On the wave equations,

```math
 \nabla^\mu\Delta T_{\mu\nu}
 =-\tfrac12\sum_j u_j^{\mathsf T}A_{,a}u_j\,\partial_\nu L^a
 =-\nabla^\mu T_{\mu\nu}[L],
```

with $a$ summed. Keeping the excess stress and omitting the force on the switches would generally violate the Einstein constraint propagation identity. Using a reference propagated on another metric or another switch history would also invalidate the common bisolution argument.

In harmonic gauge the action gives local wave equations with the metric light cone as their common characteristic cone. For constraint-compatible smooth data in a regular development the classical domain of dependence therefore controls the excess evolution. On that development the full quantum commutator is the causal propagator times $i\hbar$ with the CCR sign convention, so it vanishes for spacelike separated smears. Correlations in the prepared state need not vanish. These two locality statements concern deterministic evolution from initial data and the field algebra on a fixed solution. They give no prescription for feeding a selective measurement or instantaneous state update back into the metric.

## 4. A non-Gaussian preparation with the same positive rank-one excess

The following example also rules out an explanation by *any* probability mixture of displacements of the chosen reference. It uses one distinguished canonical pair **inside** the full field and keeps its entire complement.

Let $u$ have compact smooth Cauchy data, with signal position $f$ equal to one near the centre and all other data zero. Choose a real smooth $h$ supported in a small central ball with $`\int fh\,d\Sigma=1`$. Let $v$ have only signal normal derivative $h$ initially. For the conserved real symplectic form

```math
 \sigma(u,v)=\int_\Sigma(u\cdot n v-v\cdot n u)\,d\Sigma
```

we have $\sigma(u,v)=1$. The exact operator decomposition is
$$
 Q=-\sigma(v,\widehat\Phi)=q(h),\qquad
 P=\sigma(u,\widehat\Phi)=p(f),\qquad
 \widehat\Phi=uQ+vP+\widehat\Phi_\perp .
$$
Thus $[Q,P]=i\hbar$ and the remainder commutes with both. The remainder has the complementary commutator required to recover the causal propagator. Dropping it would reintroduce the failure in section 1.

**Choose the reference for this example.** Restrict a centred quasifree Hadamard state to the symplectic complement of this pair. Tensor that restriction with an independent oscillator ground state on the pair. This defines a positive quasifree state on the full Weyl algebra by the symplectic direct sum. It is still Hadamard. In fact the alteration of the two-point function is smooth. Terms removed from the old two-point function are products of smooth modes with correlations of one field against $Q$ or $P$. Each such correlation is smooth because the compact smooth Cauchy smear can be represented by a compact spacetime smear using a time cutoff on its solution. The Hadamard wavefront set has no element with a zero covector in one slot, so smearing that slot leaves a smooth function. The added oscillator terms are smooth mode products. We call this new product reference $\omega_0$ throughout the example.

Use canonical oscillator units $a=\hbar/2$, $Q=\sqrt a(b+b^\dagger)$, $P=i\sqrt a(b^\dagger-b)$ with $[b,b^\dagger]=1$. Choose $`0<d<1`$ and prepare the oscillator in

```math
 |\zeta\rangle=\sqrt{1-d}\,|0\rangle+i\sqrt d\,|3\rangle .
```

Then squeeze it by a unitary whose Heisenberg action is $Q\mapsto\gamma Q$, $P\mapsto P/\gamma$ with $\gamma=\sqrt{1+6d}$. Leave the complement in exactly its reference state. Before squeezing, both means and the symmetrized cross moment vanish. Each variance equals $a(1+6d)$ because a linear or quadratic monomial cannot connect levels zero and three. After squeezing,

```math
 \mathrm{Var}\, Q=a(1+6d)^2,\qquad
 \mathrm{Var}\, P=a,\qquad
 \tfrac12\langle QP+PQ\rangle=0 .
```

The means still vanish. For any $`0<x^2<48a`$ choose
$$
 d=\frac{\sqrt{1+x^2/a}-1}{6}.
$$
The full two-point difference is then **exactly** $x^2u\otimes u$. The two-point Hadamard property follows immediately. Higher connected functions beyond second order are smooth finite sums of products of $u,v$, since the independent complement is Gaussian and the oscillator has all moments.

The upper bound on $x^2$ refers to this choice of oscillator units and reference. For any nonzero $x$ one may instead start with the symplectic pair $c u,v/c$ and oscillator excess $(x/c)^2<48a$, choosing the reference ground state in that pair. This retains the same physical excess. The formulas below use $c=1$.

### A local test of the difference

Choose a real smooth central smear $j$ equal to one on the support of $h$, and normalize $h$ within the region where $f=1$. Then $B=p(j)=P+B_\perp$ with $B_\perp$ an independent centred Gaussian of finite variance $V_\perp$. This local smear differs from the extended mode momentum $p(f)$. Its mean and variance in the new state are unchanged from the reference. Its third moment is

```math
 \langle B^3\rangle
 =-\frac{2\sqrt{6}\,a^{3/2}\sqrt{d(1-d)}}{\gamma^3}\ne0
```

because $`\langle0|P^3|3\rangle=i\sqrt{6}\,a^{3/2}`$. Equivalently, the bounded observable $\sin(tB)$ gives for real $t$ and $z=t\sqrt a/\gamma$

```math
 \boxed{\displaystyle
 \langle\sin(tB)\rangle
 = \frac{2\sqrt{d(1-d)}}{\sqrt6}\,z^3
       \exp[-z^2/2-t^2V_\perp/2].}
```

To see this, factor $e^{itP/\gamma}=e^{-z^2/2}e^{-zb^\dagger}e^{zb}$. The two off-diagonal matrix elements between zero and three have opposite signs and magnitude $|z|^3 e^{-z^2/2}/\sqrt6$. The complement supplies the Gaussian factor. The Cauchy smear can be represented inside an arbitrarily small spacetime neighbourhood of its support by the same time cutoff argument and finite propagation.

In any mixture of classical displacements of $\omega_0$, the random shift of $B$ adds its variance to the reference variance. An unchanged variance and zero mean force the shift to vanish almost surely. Such a mixture gives zero sine expectation. Hence the prepared state lies outside this entire class. This is a specific nonclassicality test relative to the chosen reference. The sign of the sine expectation reverses on changing $i$ to $-i$ in the preparation, leaving every quadratic source fixed. The test is a comparison of state predictions on the initial algebra. Implementing a detector during a run would require accounting for its disturbance.

### A stronger local example with negative Wigner function

With additional freedom to choose the reference one can even exclude mixtures of arbitrary Gaussian states on a **central canonical pair**. First consider the distinguished oscillator before squeezing. For $D(\alpha)=\exp(\alpha b^\dagger-\bar\alpha b)$ and parity $\Pi=(-1)^{b^\dagger b}$ use the displaced parity $D(\alpha)\Pi D(\alpha)^\dagger=D(2\alpha)\Pi$. Its expectation has the sign of the Wigner function at $\alpha$. Indeed in position space parity about $(q,p)$ sends $\varphi(y)$ to $e^{2ip(y-q)/\hbar}\varphi(2q-y)$, so tracing it against a density matrix gives the Wigner integral times a positive constant. For a Gaussian state this integral is nonnegative by Fourier transformation of its Gaussian characteristic function.

For $d>1/2$ the parity at the origin is already negative. For $`0<d\le1/2`$ take $\arg\alpha=-\pi/6$ and put $r=4|\alpha|^2$. Factoring $D(2\alpha)$ into creation and annihilation exponentials as above gives

```math
 e^{r/2}\langle\zeta|D(2\alpha)\Pi|\zeta\rangle
 =\left(\sqrt{1-d}-\sqrt{d/6}\,r^{3/2}\right)^2
   +d(-1+3r-\tfrac32r^2).
```

The diagonal level-three polynomial before the parity sign is $1-3r+3r^2/2-r^3/6$. The selected phase makes the interference term negative. At $r=[6(1-d)/d]^{1/3}\ge6^{1/3}>1+1/\sqrt3$ the square vanishes and the remainder is strictly negative. Squeezing just rescales the phase-space axes inversely, preserving this sign at the corresponding transformed point.

Now $Q=q(h)$ and $B=p(j)$ are both supported in the small ball and $[Q,B]=i\hbar$. The extra noise $P_2=B-P=p(j-f)$ belongs to the complementary algebra. It has a conjugate $Q_2=q(k)$ there. Choose smooth compact $k$ with $`\int kf\,d\Sigma=0`$ and $`\int k(j-f)\,d\Sigma=1`$, possible since $j$ and $f$ are linearly independent. Also $`\int h(j-f)\,d\Sigma=0`$. Thus the second pair commutes with the first. In the reference construction split off this second oscillator as well, placing it in an independent squeezed Gaussian with $`\mathrm{Var}\,P_2=\delta>0`$. This is another smooth finite-mode change preserving the Hadamard property.

The characteristic function of $(Q,B)$ equals that of $(Q,P)$ times the Gaussian momentum-noise factor $e^{-\delta t_P^2/2}$, where $t_P$ multiplies momentum in the characteristic function. Its Wigner function is therefore convolved only in momentum with a Gaussian of variance $\delta$. For each fixed nonzero preparation above it tends to the smooth oscillator Wigner function at the chosen negative point as $\delta\downarrow0$. Some **finite positive** $\delta$ preserves negativity. This excludes every Gaussian mixture on the local pair, including restrictions of full Gaussian mixtures. The corresponding displaced parity is a bounded observable of that pair in its regular representation. This stronger example can require extreme squeezing. There is no uniform noise tolerance or energy budget as $x$ goes to zero. The same second-oscillator preparation is included in the reference and both compared states, so its cost is absent from the postulated excess stress.

## 5. Implication for the two clocks

Use the compact plateau and taper of [the sign experiment](../Clock-Tail/Turning.md). In each classical solution with nonzero loading $x$, divide its signal and probes by $x$ to obtain $u$ on the actual metric and actual controller history. The wave equation is linear on this history. All three preparations below give the same exact quadratic excess, including spatial derivatives, interaction energy and forces on the rods.

| Preparation on the full field | Mean | Excess connected two-point function | Central sine test |
|---|---|---|---|
| Displacement by $xu$ | $xu$ | $0$ | Zero |
| Gaussian displacement by $x\xi u$ | $0$ | $x^2u\otimes u$ | Zero |
| Squeezed superposition in section 4 | $0$ | $x^2u\otimes u$ | Nonzero for $t\ne0$ |

Consequently the classical solution already satisfies the hybrid equations for all three preparations. This argument constructs compatible states on each solution and needs no universal choice of vacuum across different metrics. With the passive slope $\sqrt2$, the limiting clock coefficient in all three cases is the one in [Turning](../Clock-Tail/Turning.md),
$$
 \frac{8\pi\langle T-S/\sqrt2\rangle_s}{H^3x^2}
 \longrightarrow I-(s+1.5)E_0,
 \qquad H\downarrow0,\quad x\ne0,\quad x^2/H\longrightarrow0 .
$$
Here $x^2$ measures the prepared excess, $I$ is the time integral of the unit-response energy through switch closure, and $E_0$ is its value at closure. The two centred preparations have zero linear probe mean. Their clock prediction gives no amplitude calibration by a mean probe reading. The shared geometry distinguishes the two switch designs under the earlier hypotheses while remaining insensitive to these differences of quantum preparation within each design.

**Scope.** The field on every solved geometry is a continuum quantum field. Only the excess of its quadratic expectations gravitates in this model. Subtracting an entire evolving reference is an extra dynamical postulate. A change of reference can remove or add a smooth physical wave stress even with the same local geometry, so this choice goes beyond state-independent geometric counterterms. A general difference of two Hadamard states need not be positive. The positive auxiliary-wave action above covers the stated special class. The construction leaves out the absolute reference stress, its gravitational effects, stochastic stress fluctuations and quantization of the metric and controllers. In particular it supplies no general solution of the semiclassical Einstein equation with the full renormalized stress. The exact degeneracy of the three predictions is a limitation of coupling through quadratic expectations alone.
