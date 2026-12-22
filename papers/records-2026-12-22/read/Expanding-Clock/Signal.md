[All studies](../../ORDER.md) · [Original source](../../collection/Expanding-Clock/Signal.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# What time does a gravitating clock report when space triples in size?

[Guide](README.md) · [Writing a bit](Readout.md) · [Two energy responses](Transfer.md) · [Calculation](../../collection/Expanding-Clock/response.py) · [Finite runs](../../collection/Expanding-Clock/finite.py)

**A reduced quantum model.** A larger clock energy gap can make a measurement almost useless just where the mean expansion would predict near certainty. The competition between phase and loss of coherence is determined by the sensitivity of the same expansion history to the field. We derive the dependence without putting a clock error distribution into the evolution.

This model uses the expanding branch of a constrained homogeneous universe. The clock, field and interaction all enter one positive square root. The choice of branch, quantization, sources and symmetry are assumptions. For earlier scale-factor time quantization and the initial-state problem see [Kaya](https://arxiv.org/abs/1901.00199). [Selection](Selection.md) tests the choice of square root separately.

## 1. One constrained system

Take the periodic cell and $N$ groups of six scalar oscillators of [chapter 19](../Quantum-Initial/Model.md). In the same units $\epsilon=\hbar/\mathcal V=1$, $g=N\kappa_N=3/4$, $\eta=1/N$, and energies below are divided by $N\mathcal V$. Each mode has $[q,p]=2i$. Let $a$ be the scale relative to its initial value and $P_a$ its gravitational momentum. Write $E(a)$ for the clock energy and $W(a)$ for any writing interaction. With a degenerate memory, the constraint is
$$
 -\frac{P_a^2}{c(a)}+H_N(a)+E(a)+W(a)=0,\quad
 c(a)=12a/g=16a,\qquad H_N(a)=\frac1{4N}\sum_{i=1}^{6N}(p_i^2/a^3+a q_i^2).
$$
Use $P_a<0$, solve first and quantize the resulting generator by the positive spectral square root,

```math
 i\eta\,\partial_a\Psi=K(a)\Psi,\qquad K(a)=\sqrt{c(a)}\sqrt{H_N(a)+E(a)+W(a)}. \tag{1}
```

Throughout $a$ increases. On the classical constraint surface $da/dt=2K/c$ in proper time. There is no independent dust time momentum. The value $a=A$ labels the comparison and triggers the writing interaction. This is a global volume condition. No local agency is assumed to have direct access to a distant scale factor in a general spacetime.

Before writing, $W=0$. In the simplest clock $E_\pm=1\pm\lambda\sqrt\eta$ with $N>\lambda^2$. It starts in the equal coherent superposition of its two levels. Its mean per-group energy is one and both energies have zero pressure. Its total splitting in the original units is $`2\lambda\sqrt N\,\mathcal V`$. In [Transfer](Transfer.md) we use finitely many branches

```math
 E_i(a)=\bar E(a)+\sqrt\eta\,e_i(a),\quad e_i(a)=d_i+r_i/a,
```

with $\bar E=(1+1/a)/2$. Fixed $d_i,r_i$ allow both components to be positive for large $N$. The second component has radiation pressure by the volume derivative. This spectrum is assumed as a model of a coherent internal register. We do not derive a physical construction of a superposition of different matter and radiation energies.

**Preparation.** The hidden sign $s=\pm1$ is equally likely. At $a=1$ each field oscillator is a centered pure Gaussian with equal variances $\sqrt{1+z^2}$ and symmetrized cross covariance $z=su/\sqrt N$, where $u=1/2$ in the examples. Field and meter are initially independent. The full input overlap squared is $(1+u^2/N)^{-3N}$ by [the earlier calculation](../Quantum-Initial/Limit.md). No sign label is supplied. The best possible success from this input tends to
$$
 P_{\rm in}=\tfrac12(1+\sqrt{1-e^{-3u^2}})=0.8631919077\ldots\quad(u=1/2).
$$

## 2. Exact dynamics for finite N

The field stays in its rotationally invariant sector in the $6N$ oscillator coordinates. This symmetry concerns the equal-frequency truncation. It is independent of rotations of the spatial cell. After the radial measure change in [chapter 19 §2](../Quantum-Initial/Radial.md), $r=|q|/\sqrt{6N}$ and $J=-i\eta\partial_r$. The positive field operator is
$$
 H_N=\frac{J^2}{6a^3}+\frac32 ar^2+
      \frac{3/2-\eta+\eta^2/8}{a^3r^2}
$$
with domain inherited from the full harmonic oscillators. This time the square root in (1) acts on the full radial space with no compact phase-space cutoff.

The instantaneous radial energy levels are $(3+2n\eta)/a$, $n=0,1,\ldots$. Write $v_n$ for the remaining finite vector of amplitudes. The squeezed vacuum expansion and basis derivative in [Readout §6](Readout.md) give

```math
 v'_n=\frac{g_{n-1}v_{n-1}-g_n v_{n+1}}a
 -\frac{i\sqrt c}{\eta}\sqrt{(3+2n\eta)I/a+E+W}\ v_n,\qquad
 g_n=\sqrt{(n+1)(n+3N)}.
```

The negative-index term is absent. The initial amplitudes are proportional to
$`\sqrt{(3N)_n/n!}\,[iz/(1+\sqrt{1+z^2})]^n`$. Each clock phase and its effect on the field are present separately.

**Existence on finite scale intervals.** For fixed $N$, truncate at $`n<m`$ by dropping the last link. This is unitary. For integer $k\ge1$ differentiate $`\sum(1+n)^k\|v_n\|^2`$. The Hermitian diagonal terms drop out and the adjacent terms are bounded by a constant times this sum, since $g_n=O_N(n+1)$ and $(2+n)^k-(1+n)^k=O_k((1+n)^{k-1})$. The estimates are independent of the truncation. For initially finite support, all such weighted moments stay bounded on a compact scale interval by integration. Embed a shorter solution into any longer truncation by zeros. The only missing term is at the new boundary with norm $`g_{m-1}\|v_{m-1}\|/a=O(m^{1-k/2})`$. Duhamel comparison gives uniform strong convergence. Running backwards gives the inverse. Density extends the unitary evolution to all inputs. Higher moment bounds justify termwise derivatives on smooth rapidly decreasing vectors, using the integral equation and arbitrarily high weights. The same argument permits smooth $a$-dependent finite Hermitian pulses preserving positivity. The instantaneous basis transformation recovers (1) on its smooth core. This existence argument does not bound the integration error of a particular discrete computation.

## 3. The central motion and its two derivatives

Use the classical function
$$
 h(a,r,J)=J^2/(6a^3)+3ar^2/2+3/(2a^3r^2),\qquad
 k=\sqrt{c(a)(h+\bar E)},\quad w=\partial_{\bar E} k=\frac{2\sqrt a}{\sqrt{h+\bar E}}.
$$
The central orbit starts at $r=1,J=0$. With prime denoting a scale derivative,

```math
 r'=w\,h_J,\qquad J'=-w\,h_r,\qquad T'=w,\qquad S'=w/a,\qquad T(1)=S(1)=0 .
```

Here $T$ is the accumulated proper time, $S$ the conformal distance. The identity $w=c/(2k)$ follows directly from the same constraint. The trajectory stays in the regular interior on every fixed finite scale interval. Indeed $dh/da=\partial_a h$ along it and $-3h/a\le\partial_a h\le h/a$, which controls $J,r$ and $1/r$. The expression $H_N$ differs from $h$ by the specified lower-order radial potential upon quantization.

For the constant-energy clock at $a=A$ write $B=T_{r_0}$ and $R=3T_{J_0}$. At zero correlation $R$ is exactly $\partial_z T$ since $r_0=(1+z^2)^{1/4}$ and $J_0=3z/r_0$ in the central covariance parametrization. Define
$$
 V=B^2/12+R^2/3 .
$$
These quantities are calculated by the linearized Hamilton equations. [response.py](../../collection/Expanding-Clock/response.py) also checks against separate perturbed solutions.

## 4. From the spectral square root to the measured phase

The limiting radial packet, in deviations $(\xi,\pi)$ divided by $\sqrt\eta$ from the initial classical position and momentum, has
$$
 [\xi,\pi]=i,\quad \langle(\xi,\pi)\rangle_s=(0,3su),\quad
 \Sigma=\mathrm{diag}(1/12,3).
$$
Its amplitude before rescaling is proportional to $r^{(6N-1)/2}\exp[-6Nr^2/(4\sqrt{1+z^2})]$ with phase $6Nzr^2/(4\sqrt{1+z^2})$. Substitution of $`r=1+\sqrt\eta\,\xi`$ gives the limiting normalized wave function proportional to $\exp(-3\xi^2+3isu\xi)$ after removing a sign-dependent scalar phase. Strict negative curvature of the rescaled log amplitude, bounded away from zero, gives Gaussian domination centered at a bounded maximum, hence norm convergence. For coherent superpositions of preparations we fix the initial phases by this convention.

Let $M(a)$ propagate the two initial variations of $(r,J)$ under $k$. Follow the central orbit with a translated and modulated packet. The leading evolution shared by all levels is the quantized quadratic form of the Hessian of $k$ around the orbit. At order $\eta$ in the generator the branch-dependent linear term is

```math
 e_i(a)\,\nabla_{r,J} w(a)\cdot(\xi,\pi).
```

The branch scalar of order $\sqrt\eta$ is $e_i w$. There is also a scalar at order $\eta$ from the second energy derivative and a common potential correction. These terms do not depend on the preparation sign.

**Why the expansion applies to the operator square root.** On a compact scale interval take the trial Gaussian solution of the Taylor equation with quadratic plus linear generator in the moving frame. It stays Gaussian with uniformly bounded rescaled moments and derivatives for each fixed finite set of levels. Use a smooth cutoff in $r$ equal to one near the trajectory and supported away from zero and infinity. For the full positive operator $`Y=H_N+\bar E+\sqrt\eta\,e_i`$, put $`y_*=h_{\rm center}+\bar E>0`$. On this trial vector,

```math
 \|(Y-y_*)^j\psi_{\rm trial}\|=O(\eta^{j/2})\quad (j=1,2,3).
```

In moving coordinates $J$ becomes $`J_{\rm center}-i\sqrt\eta\,\partial_\xi`$. Each application of $`Y-y_*`$ on the cutoff support yields $\sqrt\eta$ times a differential operator with coefficients and fixed-order derivatives bounded by polynomials in $\xi$, uniformly as $\eta$ decreases. Use the mean value estimate on the difference of the potentials. Derivatives of the cutoff act on Gaussian tails. Taylor expand the scalar square root at $`y_*`$ to second order. For every spectral value $y\ge0$ the remainder is bounded by $`C|y-y_*|^3`$, uniformly for $`y_*`$ in a compact positive interval. This follows locally by Taylor's formula and elsewhere by bounding the ratio, including at zero and infinity. Spectral calculus thus gives norm error $O(\eta^{3/2})$. In the square of the first-order linear term the mixed operator product is symmetrized automatically. The resulting quadratic is the Weyl-ordered Hessian of $k$, plus the branch terms above.

The scalar action and translation cancel the constant and common first derivatives by Hamilton's equations. Substitution in (1) now gives norm residual $O(\eta^{3/2})$. Integrating the residual costs $1/\eta$. The initial norm error tends to zero, so the exact packet and this approximation agree up to $o(1)$ in norm on the fixed interval. This proof also gives spectral concentration of $H_N(A)$ at its central value for each branch, using the first moment estimate in norm on the trial state and bounded continuous functions on the exact state. It supplies the hypothesis for [Readout §3](Readout.md).

**Relative evolution.** Removing the shared quadratic motion maps the linear generator to the row $e_i(a)(\nabla w)M(a)$ acting on the initial fluctuation pair. Commutators of linear canonical forms are scalars. Integrating the driven equation therefore gives, up to a known phase for each branch,

```math
 U_i^{\rm rel}=\exp[-i\,l_i\cdot(\xi,\pi)],\qquad
 l_i=\int_1^A e_i(a)(\nabla w)M(a)\,da
     =d_i\nabla_0 T+r_i\nabla_0 S . \tag{2}
```

Here $\nabla_0$ differentiates in $(r_0,J_0)$. The phase can be obtained by time ordering the linear forms. Explicitly, for $b_i=e_i(\nabla w)M$ and $\Omega_{12}=1=-\Omega_{21}$, the exponent includes

```math
 -i\left[\eta^{-1/2}\!\int e_i w\,da
 +\tfrac12\int e_i^2\,\partial_{\bar E} w\,da
 +\tfrac12\int_{a>b} b_i(a)\Omega b_i(b)^T\,da\,db\right]
```

apart from a common scalar. This follows by multiplying short exponentials with central commutators and passing to the integral. Calibration can be included in a known final measurement. A fixed phase error would have to be included in a laboratory test.

## 5. The one-clock prediction

For $e_\pm=\pm\lambda$, the terms quadratic in the label coincide. Remove the relative carrier phase $`2\lambda\sqrt N\,T`$. The remaining clock coherence, meaning twice the off-diagonal density element, tends to the expectation of $\exp[-2i\lambda(B\xi+R\pi/3)]$. Thus
$$
 C_s=\exp(-2\lambda^2 V)\exp(-2i\lambda suR).
$$
The two equiprobable signs have opposite imaginary coherence. A calibrated measurement of the appropriate $Y$ quadrature is optimal on this qubit. The sign success probability tends to
$$
 \boxed{P(\lambda)=\tfrac12[1+e^{-2\lambda^2 V}|\sin(2\lambda uR)|].} \tag{3}
$$
The exponential is the overlap lost to the field because the two different clock energies drive different evolutions. Setting it to one is the independent phase prediction obtained by putting only the clock mean into the gravity equation. That procedure can predict perfect success whenever $R\ne0$, despite a nonzero input overlap.

At $A=3$ the [computed trajectory](../../collection/Expanding-Clock/response.txt) gives $T=2.88341457$, $B=-1.31845946$, $R=-0.60191536$, $V=0.26562865$. The independent rule first crosses the input ceiling around $\lambda=1.35076$. The joint success peaks near $\lambda=0.91831$ at 66.77%. For $b=2u|R|>0$ the first positive solution of $b\cos(b\lambda)=4V\lambda\sin(b\lambda)$ before $\pi/(2b)$ is unique by monotonicity of $b\cot(b\lambda)$ and is globally optimal by the decreasing exponential. If $R=0$ the clock gives chance success in this limit.

| Groups | Gap parameter | Independent phase | Best direct qubit | Fixed calibration | Stored bit |
|---:|---:|---:|---:|---:|---:|
| 4 | 1 | 77.49% | 66.65% | 66.65% | — |
| 16 | 1 | 78.10% | 66.66% | 66.65% | 66.43% |
| 64 | 1 | 78.26% | 66.65% | 66.65% | 66.58% |
| 16 | 2.5 | 99.85% | 51.43% | 51.39% | 51.35% |
| 64 | 2.5 | 99.88% | 51.71% | 51.70% | 51.54% |
| Limit | 1 | 78.31% | 66.64% | 66.64% | 66.64% |
| Limit | 2.5 | 99.89% | 51.80% | 51.80% | 51.80% |

Finite rows use [two truncations](../../collection/Expanding-Clock/finite.txt) and the [memory calculation](../../collection/Expanding-Clock/pulse.txt). The independent phase benchmark uses the two proper times from the mean dynamics and optimal phase for that model. The best direct joint decision has success $1/2+|C_+-C_-|/4$ including the finite branch overlaps. The fixed calibration uses only the central phase and a preset sign orientation. The stored bit uses a positive interaction that enters (1) over a further interval of length $1/(2\sqrt N)$. It is isolated thereafter. Numerical agreement of truncations is a convergence check, without certified decimal enclosures. All rows are theoretical.
