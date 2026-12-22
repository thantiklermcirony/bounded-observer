[All studies](../../ORDER.md) · [Original source](../../collection/Charge/Selection.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Can the observer distinguish the law with finite energy?

**A charge test for the phase hidden from internal measurements**

Daniel John Murray’s Bounded Observer programme · Research draft · 22 December 2026

[Overview](README.md) · [Interactive test](../../collection/Charge/index.html) · [Independent field calculation](Field.md) · [Checks and scope](Checks.md)

## 1. Question and results

In the [previous calculation](../Scattering/Inverse.md), a common phase was invisible to every measurement of internal labels at fixed momenta. The [thermal test](../Scattering/Equilibrium.md) selected the standard phase by requiring a finite thermal sum at every temperature. Capping the number of particles defeated that argument.

Here is a different question. **How much energy must an observer supply to put a known amount of a conserved quantity into a known space?** Loading charge costs energy in a microscopic field. A candidate scattering law predicts that cost from the arrangement of allowed momenta. The two answers have to agree for the same system.

The results have three distinct levels.

1. **Finite system.** An operator inequality gives a lower bound in a regulated four-component spin model. A particular candidate spectrum, at matched parameters, falls below it by more than a factor of two. The discrepancy places a lower bound on the corrections needed to make that candidate work. It does not establish that those corrections are small.
2. **All allowed sizes.** A nonconstant analytic phase multiplier imposes a uniform upper bound on energy per charge for a family of polarized Bethe states. The reference has no such bound. This can be tested without thermal sums, without counting exponentially many states and without assuming the trial states minimize energy.
3. **Physical selection.** If the charged states transfer with controlled errors, the cap conflicts with the [independent high-density response of the field](Field.md). We identify another sufficient transfer condition directly at the regulator. Neither follows from limited observation alone.

## 2. A finite lower bound using the field itself

Take $M$ sites around a circle, lattice spacing $a$, and a unit vector $s_j\in S^3$ at each site. The isotropic nearest-neighbor coupling is $F>0$. Each link contributes $\exp(F s\cdot t)$ to the weight. This is the $O(4)$ spin model of [Hasenbusch and Horgan, §5, Eq. 5.4](https://arxiv.org/pdf/hep-lat/9511004#page=18), distinct from the $SO(4)$ matrix model in that paper. We also allow an arbitrary positive bounded, rotation-invariant within-slice factor $W$. The symmetric transfer operator has kernel

$$
 T(s,t)=W(s)\exp\left(F\sum_{j=1}^M s_j\cdot t_j\right)W(t).
$$

For the isotropic model $W(s)=\exp[(F/2)\sum_j s_j\cdot s_{j+1}]$. Work in the product of normalized spherical measures. The strictly positive kernel has a largest eigenvalue $v>0$ and an invariant vacuum. The operator is positive semidefinite by expansion of the exponential in tensor powers. Let a state of charge $Q>0$ under a common rotation of coordinates 1 and 2 have eigenvalue $s_Q>0$. Its energy above the vacuum is $`a\,\Delta E_Q=\log(v/s_Q)`$. Charge here is internal angular momentum. It is unrelated to electricity.

**Twist inequality.** Insert a common rotation $R_\alpha$ on the output configuration in the kernel, before acting on the charged eigenfunction. Its eigenvalue picks up $e^{iQ\alpha}$ with the choice of sign defining positive charge. Continue to $\alpha=-ih$. The real-angle identity continues because only a finite product of entire link factors depends on $\alpha$ and the integration domain is compact. The invariant weights can be left unchanged. No analytic continuation of a wave function is required.

For real unit vectors the difference in the real part of a rotated dot product is $(\cosh h-1)s_{\parallel}\cdot t_{\parallel}\le\cosh h-1$. Taking absolute values in the integral yields a pointwise bound by $e^{FM(\cosh h-1)}T$ acting on the modulus of the state. Taking the norm gives

```math
 e^{hQ}s_Q\le e^{FM(\cosh h-1)}v,\qquad
 a\,\Delta E_Q\ge hQ-FM(\cosh h-1).
```

Maximize at $h=\mathrm{arsinh}(Q/(FM))$. With $z=Q/(FM)$ and mass calibration $ma=1/\xi$,

```math
 \boxed{\displaystyle
 \frac{\Delta E_Q}{mQ}\ge
 G(Q,M,F,\xi)=\xi\left[\mathrm{arsinh}\,z-
 \frac{z}{1+\sqrt{1+z^2}}\right].}
```

This is a constraint on every state in the charge sector. No sum over particle numbers, temperature, continuum limit, phase fit or subtraction of an unknown vacuum offset occurs in the bound. It is an inequality about eigenvalue ratios. [Lean checks](../../collection/Charge/Twist.lean) formalize the logarithm and optimization after the operator inequality.

**Continuous time provides a check.** On the same spatial grid let $H=-\sum_j\Delta_j/(2Fa)+V$ for a real invariant potential. In a charge eigenstate the derivative of its phase along the simultaneous rotation is $Q$. The squared norm of the rotation vector is at most $M$. The decomposition of the wave function into its modulus and phase, followed by Cauchy–Schwarz, gives an additional kinetic energy at least $Q^2/(2FaM)$ relative to the modulus alone. Equivalently apply the pointwise identity $|\nabla\Psi|^2-|\nabla|\Psi||^2=|\mathrm{Im}(\bar\Psi\nabla\Psi)|^2/|\Psi|^2$ wherever $\Psi\ne0$, with the lower bound zero at a node. The modulus is a variational trial vector for the vacuum. Thus $\Delta E_Q\ge Q^2/(2FL)$, $L=Ma$. This recovers the leading small-$`z`$ term of the discrete bound. The [earlier trace kinetic law](../Return-Field/Composition.md) motivates this check. It does not imply either regulator or the choice of $O(4)$.

## 3. The cost predicted by the scattering law

A highest-weight component of the massive multiplet carries one positive unit under this rotation. Put $N=Q=2n$ such excitations on a ring, all in this polarization. Write $\ell=mL$, $t_i$ for their real rapidities and $\mathcal E=\Delta E/m$. Test the level with consecutive ordered labels $J_i=i-(N+1)/2$ in the [previous quantization model](../Scattering/Equilibrium.md).

$$
 \ell\sinh t_i+\sum_{j=1}^N\Phi(t_i-t_j)=2\pi J_i,\qquad
 \mathcal E=\sum_i\cosh t_i .
$$

Each smooth nondecreasing odd $\Phi$ gives unique roots by strict convexity. Reflection symmetry makes the momenta sum to zero. We use the state as a candidate. A lower energy at another set of labels cannot remove a violation of a bound on **every** state.

Use $\Phi=\Phi_0+\psi$, where for the [standard amplitude](../Scattering/Source.md)

```math
 \Phi_0(t)=4\int_0^\infty\frac{\sin(tq)}{q(e^{\pi q}+1)}\,dq .
```

In the analytic class of [the phase sum rule](../Scattering/Inverse.md), the multiplier is $F_{\rm phase}(t)=e^{i\psi(t)}$, normalized to one at zero. It is holomorphic on the open physical strip, regular at the boundary, crossing symmetric, unitary for real rapidities and polynomially bounded in $\sinh t$ throughout the closed strip. Then $\psi$ is odd and everywhere increasing unless identically zero. The notation $F_{\rm phase}$ is independent of the lattice coupling $F$.

### A sharp lower bound in the reference model

The normalized derivative $`\Phi'_0/(2\pi)`$ is a symmetric probability density. Its characteristic function in the convention $\widehat f(q)=\int f(t)e^{iqt}dt$ is

```math
 \frac{2}{1+e^{\pi |q|}}=
 e^{-\pi |q|/2}\,\mathrm{sech}(\pi q/2).
```

Thus it is the convolution of a Cauchy density of scale $\pi/2$ with $1/(\pi\cosh t)$. The second Fourier pair follows by substituting $u=e^{2t}$ and using the beta integral. Each density is symmetric decreasing away from zero, so their convolution is too. To see this, decompose both into positive mixtures of centered interval indicators. The overlap length decreases with displacement. Hence the deficit $D(t)=\pi-\Phi_0(t)$ is positive, decreasing and convex for $t\ge0$. The mass of any centered interval cannot increase on adding independent noise to the symmetric Cauchy variable. In particular

```math
 D(t)\ge 2\arctan\!\left(\frac{\pi}{2t}\right)
 \ge \frac{\pi}{t+\pi/2}\quad(t>0).
```

Split the ordered rapidities into the top and bottom halves. Subtract their summed equations. Interactions within a half cancel. For arbitrary strictly increasing allowed labels the right side is at least that of the consecutive labels. Hence

$$
 \ell\left(\sum_{\rm top}\sinh t_i-\sum_{\rm bottom}\sinh t_j\right)
 \ \ge\ 2\sum_{\rm top,bottom} D(t_i-t_j).
$$

Put $u=\mathcal E/N$, $\nu=N/\ell$. Concavity of $\sqrt{x^2-1}$ on $x\ge1$ bounds the parenthesis above by $N\sqrt{u^2-1}$. Convexity of $\cosh$ bounds the average absolute rapidity by $`\mathrm{arcosh}\,u`$. The mean cross-half difference is at most twice that. Apply Jensen's inequality to $D$ to obtain

```math
 \boxed{\displaystyle 2\sqrt{u^2-1}\ \ge\
 \nu D(2\mathrm{arcosh}\,u).}
```

A pair with opposite momenta in its first allowed level attains equality. The right side is strictly positive for every finite $u$. Therefore the energy per charge of the reference spectrum must grow without bound as the charge density grows. A bound assuming a uniformly positive deficit is unnecessary. [Charge.lean](../../collection/Charge/Charge.lean) verifies finite scalar inequalities used in this argument under explicit hypotheses.

### Every nonconstant allowed change has an energy cap

For the alternative, write $\Phi=\Phi_0+\psi$. Since $\Phi_0(t)\uparrow\pi$ and $\psi$ is strictly increasing from zero, there are $`a_*>1`$ and $R>0$ with $`\Phi(t)\ge a_*\pi`$ for $t\ge R$. The following argument needs only one state per even $N$.

Multiply the equations for the consecutive labels by $t_i$ and sum. Since $`2\sum_i J_i t_i=\sum_{i<j}(t_j-t_i)`$ and $t\sinh t\ge0$, the pair inequality $`t\Phi(t)\ge a_*\pi(t-R)`$ for $t\ge0$ implies

```math
 \sum_{i<j}|t_i-t_j|\le\frac{a_*R\,N(N-1)}{2(a_*-1)} .
```

Let $B=\max_i t_i$. The largest-root equation forces at least $fN$ roots within $R$ of $B$, where $`f=1-1/a_*`$. By reflection the same is true near $-B$. When $B>R$ the two sets are disjoint. Using the zero average of $t_i$ gives $`\sum_{i<j}|t_i-t_j|\ge N\sum_i|t_i|/2\ge fN^2(B-R)`$. Thus for every $\ell>0$ and every even $N$ the proposed state satisfies

```math
 \frac{\mathcal E}{N}\le K_*=\cosh\left(R+\frac{a_*R}{2 f(a_*-1)}\right).
```

The cap can be very large. The point is that it does not depend on particle count or circumference. A change arbitrarily far from experimentally accessible momenta can make the scale at which we distinguish the theories arbitrarily remote.

### Which extra phase looks like a change of ruler?

Consider a change $\psi(t)=\lambda\sinh t$ with $\lambda\ge0$. Its scalar multiplier is an allowed bounded analytic function. On a zero-momentum state

$$
 \sum_j\lambda\sinh(t_i-t_j)=\lambda\mathcal E\sinh t_i .
$$

Thus the **exact** effect on the quantization equation is to replace $\ell$ by $\ell+\lambda\mathcal E$. In dimensional length units the change is $\lambda\Delta E/m^2$. Conversely, if a common length change proportional to energy must work at every zero-momentum two-particle configuration, setting the rapidities to $t,-t$ forces $\psi(2t)=\lambda\sinh(2t)$. The continuous phase and fixed level indexing matter. This special gravitational dressing has established precedents in [two-dimensional $`T\bar T`$ theory](https://arxiv.org/abs/1706.06604) and [the length dependence of its spectrum](https://arxiv.org/pdf/1805.07386#page=2). It is different from the four-dimensional gravity model in the earlier work.

An observer with only this level reading could absorb the change into an energy-dependent ruler. A separately counted number of lattice sites and an independent mass scale make that reinterpretation testable.

The conclusion extends to any extra phase with $\psi'(t)\ge\lambda\cosh t$ throughout the gaps between the candidate roots. To see this, write the remainder as $\gamma=\psi-\lambda\sinh$. For any positive root $x_i$, the contribution from each pair of opposite roots $x_j,-x_j$ is $\gamma(x_i-x_j)+\gamma(x_i+x_j)\ge0$ by oddness and monotonicity. At effective length $\ell'=\ell+\lambda\mathcal E$, the reference left side evaluated on the positive candidate roots is therefore no larger than its target.

The Jacobian of the reference equations on positive roots has off-diagonal entries $`-\Phi'_0(x_i-x_j)+\Phi'_0(x_i+x_j)\le0`$ and row sums $`\ell'\cosh x_i+2\sum_j\Phi'_0(x_i+x_j)>0`$. These signs hold along the straight segment to the reference solution. The integrated Jacobian has a nonnegative inverse by the minimum principle. Hence each candidate positive root is bounded above by the corresponding reference root at $\ell'$. With $\mathcal E_0$ the reference energy for the same labels,

$$
 \mathcal E\le\mathcal E_0(\ell+\lambda\mathcal E).
$$

The reference energy decreases strictly with length, since differentiating the full equations gives $`\mathcal E'_0=-(\sinh t)^T J^{-1}(\sinh t)<0`$ for their positive definite Jacobian $J$. The pure length change therefore gives the largest energy among these alternatives. If even that energy falls below the independently determined minimum, the entire subclass fails the matching test.

## 4. A finite comparison using a published calibration

Use [Hasenbusch and Horgan, Table 6](https://arxiv.org/pdf/hep-lat/9511004#page=18), $F=2.60$, $\xi_\infty=47.07(8)$ in lattice spacings. Their [mass convention](https://arxiv.org/pdf/hep-lat/9511004#page=2) is $m=1/(a\xi_\infty)$. The published calculation concerns the correlation length and low-lying mass gap. **We chose** $M=377$ sites so the circumference is approximately eight inverse masses. The large charges and the two candidate energy columns below are our calculations. They are not data from the lattice paper.

Besides $\Phi_0$, use the [earlier example](../Scattering/Inverse.md) with the same matrix of internal amplitudes, normalized at zero and at $\theta=\pi$,

```math
 \psi(t)=8\arctan\!\left(\frac{\sinh t}{\sinh\pi}\right).
```

Assume a candidate level represents a physical state of that charge, with the stated calibration and an allowed matching error. The next table uses $u=\Delta E/(mQ)$.

| Charge | Rigorous lattice floor at central calibration | Reference level | Modified level | Shortfall of modified level |
|---:|---:|---:|---:|---:|
| 16 | 0.3842 | 1.9619 | 1.3038 | none |
| 58 | 1.3922 | 4.2388 | 1.4139 | none |
| 60 | 1.4402 | 4.3370 | 1.4157 | 0.0245 |
| 64 | 1.5361 | 4.5317 | 1.4189 | 0.1173 |
| 96 | 2.3032 | 6.0197 | 1.4353 | 0.8678 |
| 128 | 3.0690 | 7.4185 | 1.4439 | 1.6251 |

The two neighboring even charges 58 and 60 lie on opposite sides of this inequality. At 128, an exact identification of the modified level with a lattice state is impossible. Any correction would have to raise the predicted energy by **at least 112% of that prediction** at the central calibration, or the state assignment would have to fail. The reference passes this necessary condition. No claim is made that its energy is the exact lattice value.

A sensitivity interval $46.83\le\xi\le47.31$ spans three times the paper's quoted uncertainty on each side. This is a parameter check, without any claim about statistical coverage or systematic errors. The lower bound increases linearly with $\xi$. At fixed labels the modified candidate energy also increases with $\xi$ by the same positive-Jacobian derivative argument used for the reference. Comparing the lowest floor with the highest modified energy still leaves a shortfall exceeding **1.60**. The original Monte Carlo data did not estimate the error of applying a continuum spectral formula in this sector.

At $Q=128$ the pure length shift gives $u=3.0689905$ for $\lambda=0.05369$ and $3.0688132$ for $\lambda=0.05370$. The central lattice floor is $3.0689868$. Thus the critical value for exact matching lies **between 0.05369 and 0.05370**, and every additional nondecreasing odd remainder leaves the excluded side excluded. This narrow bracket reflects numerical precision at fixed calibration. The physical precision is much lower.

The [interval calculation](../../collection/Charge/finite.py) uses trial roots from a numerical solver, then checks the residual by ball arithmetic. The coordinate of largest absolute error has a signed interaction difference of the same sign as its error by phase monotonicity. The bare $\ell\sinh$ difference there has magnitude at least $\ell$ times that error. Thus the maximum residual divided by $\ell$ bounds the maximum root error, with no conditioning estimate from a floating point solver. [All tested rows](../../collection/Charge/finite.txt)

## 5. What remains if the regulator is removed?

**At a single fixed regulator** the energy per charge lower bound diverges as $Q\to\infty$. A continuum particle approximation is not expected to be accurate for arbitrary occupation of a fixed lattice. A more instructive comparison lets the lattice spacing decrease.

Suppose $\xi\to\infty$ and $F/\xi\to0$. Choose even charges and circumferences with $Q/(FM)=C/\xi+o(1/\xi)$ for a fixed positive $C$. For example one can take $M/\xi$ growing sufficiently quickly to make charge rounding negligible. Then

$$
 Q/M\longrightarrow0,\qquad G=\frac C2+o(1).
$$

For any fixed analytic competitor take $`C>2K_*`$. Its capped states cannot approximate states of this lattice with vanishing error in energy per charge along that sequence. Every comparison uses a finite lattice with finite charge. Even the mean charge per site tends to zero. This proof still requires the possibility of using a sequence of finer lattices and a **uniform** matching of the selected levels as physical density $Q/(mL)\sim CF$ varies. Fixed-density convergence by itself is insufficient. Taking $F\to\infty$ at fixed physical density first makes this particular lower bound tend to zero.

An independent route takes the thermodynamic limit at each fixed density first. The [continuum field calculation](Field.md) then predicts unbounded growth of minimum energy per charge. A family of actual states with the proposed uniform cap would contradict it. The two arguments use different physical inputs. Both concern the flat $O(4)$ model. This calculation supplies no derivation of its field content or of an elementary observer from the laws of nature.

## 6. The logical limit of a finite experiment

For any fixed finite list of these levels and any positive energy resolution, a sufficiently small positive $\lambda$ produces a distinct allowed interaction with all energy changes smaller than that resolution. This follows from the continuous length-shift equation at each level and taking the minimum of finitely many positive tolerances. The [example at charge 32](../../collection/Charge/finite.txt) illustrates the scale. The same reasoning applies to a finite family of continuous, finite-precision response measurements away from singular levels.

A finite observer can eliminate a proposed law or restrict a class, without uniquely determining every continuous degree of freedom in the microscopic dynamics. To reach the stronger conclusion one must justify why the same proposed law and state assignments continue to apply as observational capacity grows. This is the role of the extra physical premise in the selection result.
