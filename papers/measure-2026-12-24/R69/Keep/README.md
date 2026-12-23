# A record that survives the last encounter

**R69 · Daniel John Murray · Bounded Observer programme**  
[Overview](../README.md) · [Interaction](../Contact/README.md) · [Counter](../Counter/README.md) · [Original return criterion](../../R68/Return/README.md) · [Calculation](check.py) · [Results](results.txt) · [Lean](Keep.lean) · [Compiler](Lean-log.txt)

**Question.** If the same reversible contact can both write and overwrite a memory, can the evolving geometry protect the result without a final instruction to switch the interaction off?

**Conditional theorem.** Consider the two specified homogeneous, expanding models. Use the same one-bit pointer, the same quantum launch, and the same speed-dependent interaction. Only the overall density normalization changes. Let $s$ be time in units of a light crossing of the original box. For any chosen $s\ge64$ the following bounds hold.

| Source parameter $D$ | Total central travel in turns | Complete return pulses on the transported packet | Pointer answer | Probability of a wrong answer |
|---:|---:|---:|---|---:|
| 2 | 1.47407–1.47443 | 1 | Yes | $<4\times10^{-6}$ |
| 8 | 0.73703–0.73738 | 0 | No | $<10^{-6}$ |

The limit of the pointer distribution exists. At a finite time the probability can still be changing. The statement gives the distribution of **a single read at any late time** for the unmeasured evolution. It does not promise infinitely many flawless reads. The event being classified is the return of a central trajectory defined from the evolving metric. The exact quantum wave can have tails at the contact throughout.

This result requires a stable pointer and an interaction that weakens with expansion. Section 7 breaks the result by changing the pointer's own dynamics. The storage mechanism is dynamical isolation. We assume a prepared detector. We do not infer the spontaneous origin of living observers.

## 1. Inputs

Use the [homogeneous wave and Einstein equations](../Stress/README.md) on a periodic relative coordinate. The spatial metric is classical. Its density and pressure are sourced by the expectations of the full Hamiltonian $H$ and $K=-\partial_\alpha H$. Take

```math
 P=2^{54},\quad L=2^{66},\quad D=NP/L^2\in\{2,8\},\quad
 w=1/4096,\quad d=w/2,\quad m_*=7.1833.
```

Thus $N=2^{79}$ or $2^{81}$ in the continuous number normalization. These are large, finite idealizations. The offset $`m_*`$ was chosen to make the clock close to a half flip in the lower-density case. We calibrated it using the central orbit. No fitting of observed data is involved.

Take the [cosine-cubed packet](../Contact/README.md) and replace the five-unit mass offsets by $`\pm m_*`$. Use the symmetric and antisymmetric excitation states as logical zero and one, and exactly the corresponding basis for the degenerate pointer. Both start in logical zero. $S$ swaps the logical code and pointer, so the initial internal state is a swap eigenvector. The potential is $W=v(a)b_w(\xi)\pi S/2$. It acts at every passage, including the departure. Its range is specified in comoving coordinates. The strength follows the same scale-dependent speed law throughout both experiments.

## 2. Bound the source without assuming a last encounter

Define $\nu=a^{-2}$, $f=\sqrt{1+\nu}$, $g=\sqrt{4+\nu}$, $j=1/f+1/g$ and $v=\nu j$. For $a\ge1$, $`1.15<j\le1.5`$. Define $`x=\int_0^s v\,ds`$. Bootstrap positive expansion rates with $x\le3$. The commutator with orbital momentum in this speed-weighted potential gives

```math
 \|(q-P)\psi\|\le M=\|g_{\rm env}'\|+3\pi^2/(4w^2).
```

Here $g_{\rm env}$ denotes the launch envelope. The estimate uses only the integral of $v$ and the maximum spatial gradient of the potential. It holds even if some amplitude is scattered into negative modes.

Put $e=\langle H\rangle/P$, $k=\langle K\rangle/P$. We claim throughout the bootstrap that
$$
 |e-f-g|\le\varepsilon,\qquad |k-\nu j|\le \nu\varepsilon,\qquad
 \varepsilon=10^{-7}.
$$
For the energy, each free dispersion has momentum and mass derivatives of magnitude at most one. The total deviation before division by $P$ is at most $2M+16+3\pi/(4w)+2$, allowing two units for the control in Section 7. For the pressure of one particle use $k_m=\nu q^2/\sqrt{m^2+\nu q^2}$. Its derivative in $q^2$ is bounded in magnitude by $\nu/m$ and $\langle|q^2-P^2|\rangle\le2PM+M^2$. At momentum $P$ the mass derivative has magnitude at most $\nu P^2/m^2$. The interaction pressure has norm at most $3\pi\nu/(2w)$. A bound on the total pressure deviation divided by $\nu$ is therefore
$$
 (2PM+M^2)\left(\frac1{P-8}+\frac1{2P-8}\right)+24+\frac{3\pi}{2w}.
$$
[The interval calculation](results.txt) puts both normalized bounds below $\varepsilon$. Retaining the factor $\nu$ is essential near infinite time.

## 3. Close the bootstrap and cover the whole future

Let $`r=\sqrt D\,s`$, $V=ab^2$, $z=\log(a/b)$ and $`\Sigma=V\,dz/dr`$. To avoid confusion, the script calls this last scalar S. Define $u=V^{-1/6}$, $X=1-u$ and $`B_*=\exp(-4z/3)`$. Then $`\nu=u^4 B_*`$. The constraint and the difference of the directional equations give
$$
 \frac{dV}{dr}=\sqrt{3eV+\Sigma^2},\qquad \frac{d\Sigma}{dr}=k .
$$
The positive root is selected at launch. The source bounds imply $\rho>p>0$, so both expansion rates stay positive by the integrating factor $V$. In particular $\Sigma,z\ge0$. Set $U=\sqrt{3e+\Sigma^2u^6}$. Compactifying as in the earlier cold-stream problem gives

```math
 \frac{dz}{dX}=\frac{6\Sigma u^2}{U},\quad
 \frac{d\Sigma}{dX}=\frac{6B_*}{U}(j+\eta),\quad
 \frac{dx}{dX}=\frac{6B_* j}{\sqrt D\,U},\quad |\eta|\le\varepsilon.
```

The drift angle $\theta$ satisfies

```math
 \frac{d\theta}{dX}=\frac{3m_*}{(2f+g)(f+g)}\,\frac{dx}{dX}.
```

Its coefficient per unit travel is bounded by $`m_*/4<1.8`$. All four equations apply to the actual coupled metric. They enclose the wave's backreaction through the two source intervals. Setting both residuals to zero would give the cold approximation.

Since $U\ge\sqrt{3(3-\varepsilon)}$ and $`B_*\le1`$, the three derivatives of $z,\Sigma,x$ are nonnegative and bounded by $6.03,3.01,2.13$ respectively, using the second bound to obtain $\Sigma<3.01$. Thus $x<2.13<3$. This closes the bootstrap. The [local continuation argument](../Stress/README.md) applies on every finite time interval. The positive lower bound on $dV/dr$ in units of $\sqrt V$ implies $X\to1$. Bounded $U$ also implies $dr/dX=6/(u^4 U)$ is not integrable at one, so $X=1$ represents infinite elapsed time.

### Interval proof of the two alternatives

Partition $[0,1]$ in $X$. At each step of width $h$ the derivative bounds enclose the entire intermediate $z,\Sigma$ in the entry boxes plus $[0,6.03h]$ and $[0,3.01h]$. Evaluate the slope intervals over those boxes and the full step, including independent residuals in the energy and pressure. Add $h$ times those slopes to the entry boxes. This is interval inclusion of the integral, with no reliance on a guessed integration error. The same $z,\Sigma$ enclosures work for both choices of $D$ because their differential inclusions are identical. For $D=8$ divide the **enclosure** of $x$ for $D=2$ by two. The two exact quantum evolutions need not be identical.

For $D=2$, enclose the angle throughout every step that could intersect $x\in[1-d,1+d]$. With 65,536 cells we obtain $1.57018<\theta<1.57145$ at all the possible centres of the first return pulse. The unrounded [enclosure](results.txt) gives $|\theta-\pi/2|<0.000644$.

Moreover

```math
 u(s)\le(1+\sqrt{3D(3-\varepsilon)}\,s/2)^{-1/3},\qquad
 x_\infty-x(s)\le2.13u(s).
```

At $s=64$ this tail is below 0.414. Therefore $`1+w+d<x(s)<2-w-d`$ in the first case and $`w+d<x(s)<1-w-d`$ in the second, for all $s\ge64$.

## 4. Keep dispersion finite even at infinite time

A uniform semiclassical error per unit time would diverge here. Instead exploit the mass-shell identity. For $h=h(m,q)$, $h_0=h(n,P)$,
$$
 h-\frac{mn+\nu qP}{h_0}=
 \frac{\nu(nq-mP)^2}{h_0(hh_0+mn+\nu qP)} .
$$
The left side is the remainder after linearizing in both momentum and mass. Cauchy–Schwarz gives $hh_0\ge|mn-\nu qP|$, so the denominator is at least $2mn h_0$. Write $nq-mP=n(q-P)-(m-n)P$. Summing over $n=P,2P$ with $|m-n|<8$ gives a pointwise upper bound $2\nu((q-P)^2+64)/P$ on the total remainder for all Fourier modes.

As $`\int_0^\infty \nu\,ds\le x_\infty/1.15<1.6`$, the residual is integrable. The [smooth transport estimate](../Contact/README.md) with at most two pulse passages gives

```math
 T_1=2\pi/w,\qquad T_2=2\pi^2/w^2,\qquad
 E_{\rm kin}\le \frac{3.2}{P}
 \left[\|g_{\rm env}''\|+2T_1\|g_{\rm env}'\|+T_1^2+T_2+64\right]
 <6.0\times10^{-7}.
```

This bound is uniform in the chosen late time. The exact wave remains a quantum state on the circle with its entire spectrum. It is the translated envelope used for comparison that has compact support throughout.

## 5. One retained bit

Use the [smooth versus impulse estimate](../Counter/README.md) with $m_1=w(1/2-2/\pi^2)$. The departure error is bounded by $1.8\pi(d+m_1/2)$ and one full contact by $1.8\pi m_1$. The initial partial gate acts by a scalar on the two zeros. At the return a drift angle $\pi/2$ would take the clock to logical one up to phase and the swap would put it into the pointer. The small angle error adds at most its magnitude to the state error. With no return the departed pointer remains zero in the ideal comparison.

For $D=2$ the total error in norm is below 0.001951. For $D=8$ only departure and kinetic errors contribute. Squaring the norm bounds for the components orthogonal to the respective ideal answers gives the errors in the opening table. This retains the entire quantum wave, including parts of it far from the centre.

## 6. A limit of the state, without an irreversible law

For any pointer effect of norm at most one, the free generator commutes with that effect. The absolute change of its expectation between two times after $s$ is bounded by $(\pi/w)(x_\infty-x(s))$. Hence the pointer distribution converges.

There is a stronger statement. In the free interaction picture the potential is bounded on the periodic Sobolev space $H^2$ by a constant depending on $w$ times $v(a)$. Conjugation by the diagonal free propagator preserves the Sobolev norm. Since the integral of $v$ is finite, Gronwall bounds the second momentum norm uniformly. The two rest masses sum to $3P$ in every code state and

```math
 \|(H_f-3P)\psi\|
 \le\tfrac12 \nu \left[(P-8)^{-1}+(2P-8)^{-1}\right]\|q^2\psi\|.
```

After removing the common rest phase, the time derivative of the state is integrable in norm. The entire rotating state therefore has a strong limit. Information can remain in a particular subsystem while the joint evolution is unitary. No entropy production or destruction of alternative histories follows.

## 7. Break the record while keeping expansion

Give the pointer a free Hamiltonian $I+X_p$, with $X_p$ exchanging its logical states. Its norm is two, already allowed in the energy estimate, and it has no direct pressure. It commutes with orbital momentum. Thus the travel classification survives. It does change the readout dynamics.

Over the interval from $s$ to $s+\pi/2$, free pointer evolution interchanges the two outcomes. The full evolution differs from this free evolution by at most the integrated interaction norm, tending to zero at late times. For the probability $p(s)$ of either fixed outcome,
$$
 p(s)+p(s+\pi/2)\longrightarrow1 .
$$
No fixed readout in this basis can stay strictly above a chosen success threshold greater than one half at all sufficiently late times. This counterexample uses the same bounded pointer size, contact range and expanding family. A rotating measurement basis with a separate phase reference would ask a different question.

**Scope.** The geometry helps isolate a deliberately engineered memory. Its coupling weakens as a specified function of the scale factor, and the pointer used in the positive example is degenerate. The model treats the metric as a homogeneous expectation-sourced field and interaction as an instantaneous finite-range potential on its preferred slices. It contains no thermal bath, microscopic mediator, model of life or proof of the emergence of an observer. [Lean](Keep.lean) checks the mass-shell algebra, tail implications, probability arithmetic and failure of a permanently reliable rotating pointer under the stated limiting relation. The differential estimates and the computer-assisted inclusion argument are separate.
