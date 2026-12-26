# Can a gravitating detector read a wave without changing the geometry it sees?

**Daniel John Murray · The Bounded Observer · R236 · Analytical research draft for review**

[Guide](README.md) · [Classical equations](Exchange.md) · [Reduction](Reduction.md) · [Information lower bound](Cost.md) · [Check scope](Checks.md)

## Main result

We give an example in which a detector gains a binary record while changing the remaining quantum state by an arbitrarily small amount. The detector's source acts during the experiment. Its two internal branches drive **different** evolutions of the material wave. Both the transverse geometric wave and the longitudinal geometric degree of freedom are in the quantum model.

There is a cost. In the specified amplitude channel, at fixed sensitivity and bounded mean energy per reference volume, retaining a fixed discrimination advantage at wave number $N$ requires a reference action in units of $\hbar$ of order at least $N^2$. The family below attains that order, with vanishing decision error and vanishing detected disturbance. The apparatus is different at successive scales. The example is a quantization after symmetry reduction. It assumes two distinguishable incident states, a coherent collective detector, an area clock and a final measurement. It gives no procedure for copying arbitrary nonorthogonal quantum states.

### What is compared

* In input G an initial wave is in the transverse gravitational degree of freedom. In input M the same initial excitation is in an independent material field. Their leading longitudinal geometry and total reduced energies coincide.
* Compare each input with its own evolution when the detector has the same baseline energy but its sensitive coupling is switched off. All claims about **disturbance** refer to this comparison. The two different inputs need not have close transverse quantum states. Indeed the prepared states approach orthogonality.
* If only the detector is measured at the end, a simple fixed binary test discriminates G from M. If only the geometry and incident field are examined, their outcome probabilities change little because of the detector. These bounds hold for every bounded measurement at each stated time. They give no uniform estimate on the expectation of every unbounded operator or on a continuously monitored sequence.

## 1 · One Hamiltonian for source, instrument and geometry

The [classical solution](Exchange.md) motivates the sector. Use $8\pi G=1$ and fixed reference units. In the areal chart $1\le t\le2$ let $x$ be the signed transverse shape amplitude normalized to $\sqrt2$ times the usual radial coordinate, and $y$ its material counterpart with isometric hyperbolic target. The spatial angle in each is $Nz$ with $z$ of period $2\pi$. Use marked axes and phase origin. With positive area momentum magnitude $b$, lapse $e^\sigma/b$ and longitudinal scale $e^\sigma$, the Hamiltonian per reference coordinate volume $V$ in a detector branch $s=0,1$ is

$$
 \mathcal H_s(t)=\frac b{4t}
 +\frac1b\left[\frac{e_0}{t}
    +\sum_{q=x,y}\left(\frac{\pi_q^2}{2t}+tN^2 U(q)\right)
    +\frac{s\kappa y^2}{2t}\right],\qquad
 U(q)=\frac{\cosh(2\sqrt2 q)-1}{8},\quad e_0=\frac12 .
$$

Use the [lapse constraint and canonical convention](Reduction.md). In particular the momentum of $\sigma$ per unit volume is $-b$, so $\dot\sigma=-\partial_b\mathcal H_s$. This gives $-1/(4t)$ from the first term. The material detector energy and the wave both enter this equation. With the field retained, the branch also changes $\dot\pi_y$ by $-s\kappa y/(bt)$.

Here $V$ is normalized by the comoving carrier labels at unit coordinate density. Unlike the fixed examples in the companion notes, allow the transverse torus periods to vary so that $V$ is the integrated carrier charge in those units. The area clock is the transverse area per unit label area, with initial value one. This keeps the local field equations unchanged.

The detector can be represented by two homogeneous internal angles with actions per carrier $I_1,I_2$, and a positive stiff carrier energy density $n^2 e$,

$$
 e=\tfrac14+\tfrac14(I_1^2+I_2^2)+\tfrac\kappa2 I_1^2 y^2 .
$$

The current is that of the comoving labels and $n=e^{-\sigma}/t$. The labels also mark the coordinate normalization. The internal kinetic terms in the action are the carrier-current contraction with $I_1 d\chi_1+I_2 d\chi_2$. The bare rotor coefficient here is half the one used for the classical phase example in [Exchange](Exchange.md), to give the same baseline energy with the new actions. The choices $(0,1),(1,0)$ give $s=0,1$. Both have the same baseline energy, half of it in the rotors. The scalar invariant $y^2$ is the squared target distance to the origin. Its homogeneity keeps the carrier equations consistent in each classical branch. There is no dependence on the strain of the carrier labels. This realization fixes a coupling to a particular matter field.

Put $\epsilon=\hbar/V$ in the normalized action units. Constant actions in each sector are conserved. For an angle of period $2\pi$ the eigenvalues of its homogeneous action density are integer multiples of $\epsilon$. At $\epsilon=N^{-2}$ the two detector states are $|0,N^2\rangle$ and $|N^2,0\rangle$ in angular momentum units, written $|0\rangle,|1\rangle$ below. They have the same sum. We assume their relative phase can be prepared and measured. The free dynamics conserves each action separately. An apparatus restricted to operators diagonal in those actions would see no signal.

Keep the canonical pair for longitudinal geometry. Use the direct integral over $b>0$ with measure $db$, with fibers $`L^2(\mathbb R^2,dx\,dy)`$ and the two-dimensional detector. Take $\pi_q=-i\epsilon\partial_q$ and solve $i\epsilon\partial_t\Psi=\mathcal H_s\Psi$. We use ordinary Cartesian quantization of the two signed reduced amplitudes. The reduction has fixed the angular phases. This differs from quantizing unrestricted hyperbolic fields and then imposing rotational symmetry. The self-adjoint dilation observable

$$
 D=-i\epsilon(b\partial_b+1/2)
$$

represents the symmetrized $b\sigma$. It is translation momentum in $\log b$ after the unitary change of measure. The use of $D$ avoids asserting a self-adjoint translation generator for $b$ on a half-line.

For each fixed $b$ the positive forms have the common domain of functions with square-integrable first derivatives and finite $\int(U(x)+U(y))|\Psi|^2$. Their form norms are equivalent throughout the time interval and smooth in time. The small scalar offset can be included in the norm. The [common form-domain propagator theorem of Kisyński, reviewed in theorem 3.10](https://arxiv.org/pdf/2112.11063#page=13) gives unitary evolution. Fiberwise propagation suffices here. On compact $b$ intervals it is measurable, for instance by continuous form dependence or time-sliced strong limits of the smooth family. The estimates below use a smooth Gaussian comparison path in the operator domain. Its residual is norm integrable, so variation of constants bounds the exact error. No expansion of the exact evolving state in a truncated number basis is required.

## 2 · A binary experiment with explicit error bounds

Choose integer $N\ge256$,

$$
 \epsilon=N^{-2},\qquad A=1/\sqrt2,\qquad
 \kappa=16\pi,\qquad w=N^{-1}.
$$

The volume, or equivalently total reference charge in our normalization, must scale so that $V/\hbar=N^2$. This is a family of devices. Varying the physical torus periods at fixed local metric and label densities changes this charge. A mere coordinate relabelling does not. The lower bound in [Cost](Cost.md) refers to the same fixed normalization.

The initial geometry wave packet in $b$ is real,

```math
 \phi_N(b)=w^{-1/2}\cos(\pi(b-1)/(2w))\,{\bf 1}_{|b-1|\le w}.
```

Use independent minimum-uncertainty Gaussian packets for $x,y$, centered at zero with momentum means $(A,0)$ for G and $(0,A)$ for M. Each has position variance $\epsilon/(2N)$ and momentum variance $\epsilon N/2$. Thus both have the same incident energy scale. At the classical center the wave contribution per reference volume is $A^2/2=1/4$. The detector starts in $|+\rangle=(|0\rangle+|1\rangle)/\sqrt2$. The scalar and gravitational preparations are distinct. Their overlap is $\exp[-A^2/(2\epsilon N)]$.

Write $\psi_s^J(t)$ for the normalized joint state of geometry and matter in branch $s$ for input $J$. Its evolution includes the branch's full potential. Put $r_G=0$, $r_M=1$ and

$$
 \Phi_J(t)=2\pi r_J(1-1/t).
$$

**Conditional theorem.** For every $t\in[1,2]$,

```math
 \|\psi_1^J(t)-e^{-i\Phi_J(t)}\psi_0^J(t)\|
 \le \delta_N,\qquad \delta_N=\frac{53}{\sqrt N}.
```

The bound is useful for large $N$. The two branches can separate by a large observable **phase** while approaching the same ray in the rest of the system.

* At $t=2$ measure the detector in the plus and minus basis. Return G for plus and M for minus. For **each** input the error probability is at most $\delta_N^2/4$. This follows by projecting the total state onto the wrong detector sign.
* If the time belongs to $[1.9,2]$, the wrong amplitude is at most $\delta_N/2+\pi/38$. This follows from the largest phase error $\pi/19$ across the window.
* At every time, discarding the detector gives the equal mixture of the two branch projectors. Its trace distance to the state for a detector with sensitivity off is at most $\delta_N/2$, since the distance between two pure states is bounded by the norm difference after a phase choice. This controls probabilities for **any** measurement on the remaining system, including geometry alone. The bound is unconditional on the detector's final outcome.

For $N=2^{20}$ the decision error is below $0.000670$ at the target time, the broad-window error is below $0.012$, and the maximal change in any single remaining-system outcome probability is below $0.026$. These conservative inequalities require $2^{40}$ reference action units in the adopted scaling. This is a mathematical example. It is not an estimate of resources available in a laboratory.

## 3 · Linear reference propagation

Replace $U(q)$ by $q^2/2$ and set the detector shift to zero. Write $\psi_{\rm lin}^J$ for this reference, retaining all baseline terms and the $b$ packet. It is a device for proving the error estimate. The dynamics being tested is the full nonlinear one.

In each $b$ fiber the Heisenberg evolution of a mode is linear. Define scaled operators $`X=N\sqrt t\,q`$ and $Z=\pi_q/\sqrt t$, using one pair for each mode. Their commutator is $i\epsilon N=i/N$. The reference equations are $q'=\pi_q/(bt)$ and $\pi_q'=-tN^2q/b$. With $\widehat Z=Z+bX/(2Nt)$ and $\lambda=N/b$,

$$
 X'=\lambda\widehat Z,\qquad
 \widehat Z'=-\lambda X-\frac{b}{4Nt^2}X .
$$

Let $S$ be the map from the initial $(X,Z)$ to the current pair. Write $R$ for the rotation taking $(0,A)$ to $(A\sin(\lambda(t-1)),A\cos(\lambda(t-1)))$. The map in the hatted coordinates differs from rotation in norm by at most $\exp(b/(8N))-1$ by rotating out the first two terms, integrating the perturbation from 1 to 2 and applying Grönwall. Each change of coordinates at the ends is a shear within $b/(2N)$ of identity. Consequently

```math
 \|S-R\|\le (1+b/(2N))^2 e^{b/(8N)}-1\le2/N .
```

The last bound follows already from $e^v\le1/(1-v)$ for $0\le v<1$. All estimates are uniform for $|b-1|\le1/N$.

Let $`X_*,Z_*`$ be the rotated means. For the excited mode these are $A\sin(\lambda(t-1)), A\cos(\lambda(t-1))$, and for the silent mode they vanish. In the reference state each individual quadrature is Gaussian. Its mean differs from the rotated one by at most $2A/N$ and its standard deviation is at most $(1+2/N)/\sqrt{2N}$. We only need individual quadrature moments. No simultaneous joint probability for noncommuting variables is assumed.

For $j=4,8,24$, the resulting scalar $L^j$ norm in the spectral distribution satisfies

```math
 \|X-X_*\|_j\le\sqrt{j/N}
```

and likewise for $Z$, using the Gaussian even moment $(j-1)!!\le j^{j/2}$. Products of powers of the same quadrature therefore obey

```math
 \|X^2-X_*^2\|_2\le3.2/\sqrt N,\qquad
 \|X^4-X_*^4\|_2\le9/\sqrt N .
```

For the first use $2(2A+2/\sqrt N)$. For the second use $4\sqrt8(A+\sqrt{8/N})^3$. These are bounds on the coefficients after extracting $1/\sqrt N$.

## 4 · Controlling the nonlinear evolution by its residual

For each fiber divide the difference from the reference Hamiltonian by $\epsilon$. Its leading scalar value on the rotated centers is

```math
 F_{s,J}(t,b)=\sum_{q=x,y}\frac{X_{q,*}^4}{3bt}
                  +\frac{s\kappa X_{y,*}^2}{2bt^2}.
```

The quartic term is essential. Its integrated phase does **not** vanish in this scaling.

Here are explicit controls of the remaining terms. By Taylor's formula

$$
 0\le U(q)-q^2/2-q^4/3
 \le \tfrac4{45}|q|^6\cosh(2\sqrt2 q).
$$

After multiplying by $tN^4$ and using $`X=N\sqrt t\,q`$, the remainder has $L^2$ norm at most $1/N^2$ in the reference state. Indeed $`\|X\|_{24}<1.03`$ and $`\|\cosh(2\sqrt2 X/(N\sqrt t))\|_4<2`$. For the latter use convexity of the fourth power and the Gaussian moment generating function at both signs of $8\sqrt2/(N\sqrt t)$. Hölder gives an upper coefficient $`(4/45)(1.03)^6\,2<1`$.

Use the reference solution times $\exp(-i\int_1^t F_{s,J}(u,b)du)$ as a comparison vector. The norm of its Schrödinger residual, divided by $\epsilon$ and integrated through any $t\le2$, is at most

$$
 \frac1b\left[
 \frac{6\log2}{\sqrt N}+\frac{2}{N^2}
 +\frac{0.8s\kappa}{\sqrt N}
 \right].
$$

Each of the two fourth-power errors gives $9/(3bt\sqrt N)$. The detector term uses the bound for $X_y^2$ and $\int_1^2 t^{-2}dt=1/2$. Since $\kappa=16\pi$, the total is below $46/\sqrt N$ for the sensitive branch and $5/\sqrt N$ for the insensitive branch. Unitarity makes the integrated residual an upper bound on the vector error. All constants are uniform over the support of the $b$ packet, so the estimates pass to the direct integral.

### Removing the momentum-dependent phase

For $m=1,2$ and $k=2,4$,

```math
 \left|\int_1^t u^{-m}\cos(k\lambda(u-1))\,du\right|
 \le1/(k\lambda).
```

Integrate once by parts. The boundary term at 1 vanishes, and the other boundary and total variation of the decreasing weight add to one. Use $\sin^4 v=(3-4\cos(2v)+\cos(4v))/8$ and $\sin^2v=(1-\cos(2v))/2$. Since $|1/b-1|\le2/N$, the integrated phase is within $(0.1+9.5s)/N$ of

$$
 \Gamma_{s,J}(t)=\frac{A^4}{8}\log t+
     \frac{s\kappa r_J A^2}{4}(1-1/t).
$$

For the two coefficients one may use $(A^4/3)(3\log2/4+1/4+1/32)$ and $(\kappa A^2/2)(1/2+1/4)$ respectively. The common quartic phase cancels between branches. The remaining difference is precisely $\Phi_J(t)$.

The norm changes by at most the scalar phase error. Thus the branch errors relative to $e^{-i\Gamma_{s,J}}\psi_{\rm lin}^J$ are at most $47/\sqrt N$ and $6/\sqrt N$. The triangle inequality proves the advertised result. This comparison controls the exact nonlinear Schrödinger solution in the stated reduced system, even when the two branch generators do not commute with the reference dynamics.

## 5 · Is a longitudinal geometry actually present?

Small disturbance could be a trivial consequence of a very broad geometry distribution. Here the longitudinal observable itself concentrates. In both inputs define

```math
 d_*(t)=(e_0-1/4)\log t+(A^2/2)(t-1).
```

In the linear reference evolution, writing $U_{\rm lin}$ for its unitary, differentiation in $b$ gives on the initial packet

```math
 U_{\rm lin}^\dagger D U_{\rm lin}
 =D+\int_1^t U_{\rm lin}^\dagger
 \left[-\frac b{4u}+\frac{e_0}{bu}+\frac{H_{\rm osc}(u)}b\right]U_{\rm lin}\,du,
 \qquad H_{\rm osc}=\sum_{q=x,y}(X_q^2+Z_q^2)/2 .
```

One may differentiate the quadratic evolution on Gaussian states on the compact momentum interval, or use the linear Heisenberg equations. The initial profile is in the dilation domain, with $`\|D\Psi(1)\|\le\epsilon[(1+w)\pi/(2w)+1/2]\le2/N`$. The moment bounds for the four squares give $`\|(H_{\rm osc}-A^2/2)\psi_{\rm lin}^J\|\le6.4/\sqrt N`$. Replacing $b$ by 1 in the scalar part costs at most $2/N$ after integration. Hence

```math
 \|(D-d_*(t))\psi_{\rm lin}^J(t)\|\le 8/\sqrt N .
```

For either actual branch and any $\eta>0$, apply the spectral projection onto the complement of the interval of radius $\eta$ about $`d_*`$ to the comparison vectors of section 4. The phases $\Gamma_{s,J}$ are independent of $b$. We obtain

```math
 \Pr_s(|D-d_*|>\eta)\le\min\{1,(8/\eta+47)^2/N\}.
```

The same estimate holds after discarding the detector. For $N=2^{20}$ and $\eta=0.1$ the bound is below 0.016. Choosing $\eta=N^{-1/4}$ gives shrinking width and probability tending to zero. The momentum magnitude remains in $[1-1/N,1+1/N]$ exactly. The transverse amplitude $x$ also tends to zero in probability by the Gaussian bound on $X$ and the same norm comparison. Its scaled derivative and wave energy can still be significant.

This statement is about the dilation observable at a specified time. It does not claim a projective joint distribution of $b$ and its conjugate. At the classical center $b=1$ it tracks the logarithmic longitudinal scale. It is weaker than proving control of local tidal forces, curvature fluctuations or moments of unbounded detector stress. The separate log-size measurement in [Reduction](Reduction.md) has infinite exponential moments even for sharply localized log readings. Neither concentration result implies finite mean volume for that readout.

## 6 · What the bit means and how it can fail

For the same Gaussian preparation with mean momenta $(A\sqrt{1-r},A\sqrt r)$ the same estimates work with $r\in[0,1]$. The fourth-power phase uses $A^4((1-r)^2+r^2)$ instead of $A^4$. This common term still cancels. At $t=2$ the ideal minus-port probability is

$$
 P_-(r)=\sin^2(\pi r/2).
$$

The actual probability differs by at most $\delta_N/2$ since the off-diagonal overlap differs by at most $\delta_N$. A continuous estimate would require repeated preparations. A single shot gives a binary outcome. This is a prediction for the specified model and state preparations.

If the initial two-sector density matrix has equal populations and real visibility $v$ between 0 and 1, the ports interpolate linearly between random guessing and the coherent prediction. Complete dephasing makes this detector useless. For the chosen rotor encoding a relative angular origin error $\Delta\chi$ adds phase $N^2\Delta\chi$. A fixed allowable phase error therefore requires preparation and readout control of order $N^{-2}$ in that angle. At $N=2^{20}$ even one tenth of a radian in the encoded phase corresponds to roughly $9.1\times10^{-14}$ radians in the relative rotor origin.

The model treats the two homogeneous actions coherently over the whole reference charge. Reference volumes must grow or the effective action unit must shrink along the sequence. A single laboratory with fixed charge does not enjoy the asymptotic limit. A local mechanism for preparing, synchronizing and reading the collective register has yet to be supplied. The prescribed area clock is also a relational coordinate rather than a completed local timing apparatus.

The construction does not require a vanishing source operator in every branch. Indeed the material restoring force is changed by the detector. In these units its action on the reference wave is small at fixed $\kappa$, while the relative phase also contains $1/\epsilon$. The resulting cost is consistent with the earlier fixed-action force estimates. Whether the advantage survives loss of a common angular reference, local relativistic preparation, interactions with omitted modes or a different quantization is an open problem. The inverse-square cost is specific to the bounded quadratic channel. A detector directly sensing rates or copying a supplied answer uses different inputs.
