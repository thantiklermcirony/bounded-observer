[All studies](../../ORDER.md) · [Original source](../../collection/Material-Signal/Resolution.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# What does a finite receiver actually learn from a frozen field?

[Guide](README.md) · [Classical record](Memory.md) · [Analytic bounds and mode sums](../../collection/Material-Signal/resolution.py) · [Results](../../collection/Material-Signal/resolution.txt)

A stable record in the classical equations can be practically unreadable in a particular quantum state. There is also a distinction between averaging a fixed region of the coordinate map and building a detector of fixed physical size. Here the first procedure removes the late short-wavelength fluctuations. The second leaves an explicit noise term. Both retain the same fluctuating uniform component.

## 1. Quantize the two linear signal fields

Use exactly the linearized equations of [Memory](Memory.md) for $A_1,B_1$ on the specified expanding background. Here write $A,B$ for these two perturbation fields, with initial coherent mean velocity $\lambda f$ in $A$. The label fields and metric are classical at their unperturbed values. The result treats the full spatially varying **quadratic** gate, including the term which reacts on the incident signal. It makes no assertion of quantum stability for the nonlinear Einstein evolution or of a renormalized stress solution.

For $r=a(A,B)$ the canonical pair after a time boundary term is $(r,r')$. In the orthonormal Fourier basis on the torus take the positive multiplier $D$ with $D_0=1$ and $D_k=\sqrt{|k|^2-h^2}$ for $k\ne0$. Use real fields, or conjugate Fourier coefficients without counting independent copies. In the real coordinates
$$
 Z=(D^{1/2} r,D^{-1/2}r')
$$
take a centered covariance $\Sigma=(\hbar/2)I+K$ on the real sum of $L^2$ spaces. Assume a regular Gaussian state obeying the canonical uncertainty condition, with $K$ compact and the covariance bounded and strictly positive with a bounded inverse. Both messages have this same covariance. The explicit example below takes $K=0$ at launch. This is a specified Gaussian initial state, not a claim of a unique vacuum or of sufficient ultraviolet regularity to calculate a renormalized gravitational source.

The estimates concern the algebra of smeared linear fields. Operators can be defined by their real test vectors with the canonical commutator. All evolutions below are symplectic transformations of these test vectors. It is unnecessary to assume unitary implementation on one preferred time-independent particle space. More restrictive constructions of regular states, for example [Gérard, Oulghazi and Wrochna](https://arxiv.org/abs/1602.00930), address additional ultraviolet conditions. No appeal to that analysis is needed for the leading covariance calculation here.

## 2. Why a smooth local detector leaves the short-wave coefficient unchanged

On every fixed interval the evolution on $Z$ is the free rotation with frequencies $D$ plus a bounded compact perturbation of its generator. Indeed add and subtract $D^2$ in $r''+D^2r$. The remaining coefficient is a bounded real symmetric multiplication matrix formed from $W$, $h^2$, $a^2 b\chi_0$ and a finite-rank zero-mode correction. It occurs between two $D^{-1/2}$ factors, which are compact on this torus. The integral equation with the free rotation has a unique bounded propagator with bounded inverse. It differs from the free rotation by a compact operator. One may approximate each compact insertion uniformly in time by finite-rank operators, using strong continuity on both sides. Thus at any fixed post-gate time $\eta_s$ the covariance still equals $(\hbar/2)I$ plus a compact operator. This covers mixing and squeezing caused by the local gate.

After the gate the zero and nonzero spatial modes do not mix. On the nonzero modes the perturbation is proportional to $h^2-W=h^2 a^{-4}$, integrable in conformal time. Factoring out the free rotation, the evolution in that frame has a norm limit $I+C$ with $C$ compact. This follows by Gronwall and the integrable norm of the perturbation. For any family of bounded test vectors whose weight in each fixed finite set of modes tends to zero, rotating independently within each mode preserves weak convergence to zero. All compact contributions to their variances vanish. Their covariances with any fixed test vector also tend to zero.

The spatial average of the field $B$ after switching obeys an exact operator identity. With $V_0=16^3$,

```math
 Q=\int a^2 B'\,d^3x,\qquad
 M=\bar B(\eta_s)+(T_*-T_0(\eta_s))Q/V_0,\qquad
 \bar B(\eta)=M-(T_*-T_0(\eta))Q/V_0 .
```

Consequently $[M,Q]=i\hbar$, $\langle M\rangle=\lambda C_B$, and $`V_M=\mathrm{Var}\,M`$ is positive and finite. In particular $`V_M\mathrm{Var}\,Q\ge\hbar^2/4`$. Reducing the uncertainty of this coordinate by squeezing requires increased uncertainty in its conjugate. The free kinetic energy of this mode just after the gate is $Q^2/(2V_0 a_s^3)$ in proper time. These are mode energies. A subtraction prescription for the entire field is a separate question.

## 3. Which size is held fixed?

Read an equal-time normalized average $Y$ of $B$ about one point. Use a uniform ball of comoving radius $r_c$, small enough to fit in the coordinate chart. Its Fourier multiplier is $F(u)=3(\sin u-u\cos u)/u^3$ with $F(0)=1$. A fixed **proper** radius $R$ means $r_c=R/a$. The average describes a field statistic. It requires local sampling and later causal comparison. No device instantaneously knows an extended region.

The squared test-vector norm of its nonzero-mode part is
$$
 N_a=\frac{1}{a^2 V_0}\sum_{k\ne0}\frac{|F(|k|r_c)|^2}{\sqrt{|k|^2-h^2}},\qquad k=2\pi n/16 .
$$
For fixed $r_c>0$, $N_a\to0$. With fixed $R$ each individual coefficient tends to zero, while the full sum has a nonzero limit. Rescale $p=kR/a$ and take Riemann sums to obtain

```math
 N_a\longrightarrow\frac1{R^2(2\pi)^3}\int_{\mathbb R^3}\frac{|F(|p|)|^2}{|p|}\,d^3p.
```

Indeed $\sqrt{|k|^2-h^2}$ is comparable to $|k|$ for nonzero modes. Use $|F|\le1$ near the origin and $|F(u)|\le6/u^2$ for $u\ge1$. Cubic shells bound the total near radius $\rho$ by $O(\rho^2)$ and beyond radius $L$ by $O(L^{-2})$ uniformly as the spacing goes to zero. On a remaining compact annulus ordinary Riemann convergence applies. The integral with its factor $1/[2(2\pi)^3]$ equals $9/(16\pi^2)$ by [Silence §4](../Clock-Network/Silence.md). Section 2 deals with the compact covariance correction and the cross term with $M$. Thus

```math
 \boxed{\lim\mathrm{Var}\,Y=V_M+\frac{9\hbar}{16\pi^2R^2}\quad\text{at fixed proper radius }R.}
```

The variance tends to $V_M$ at fixed comoving radius. More generally for shrinking comoving balls the nonzero-mode variance is asymptotic to $9\hbar/[16\pi^2(a r_c)^2]$. To see it when $a r_c\to0$ or $\infty$, apply the same weak-limit argument to the nonzero-mode vector multiplied by $a r_c$. Its norm has a positive finite limit. When proper size tends to zero the readout noise therefore diverges.

For a fixed finite number $n$ of distinct comoving centres with fixed equal proper radii, the nonzero-mode covariances between different balls tend to zero. On a compact annulus in rescaled momentum the cross sum acquires a lattice phase $e^{ik\cdot(x_i-x_j)}$ with a nonconstant ratio in at least one direction. Smoothly cut off the annulus. Summation by parts along that direction gives a vanishing bound proportional to the mesh spacing. The same inner and outer estimates remove the cutoff. The shared zero-mode covariance stays. The equal-time readings commute. Their average has limiting variance
$$
 V_M+\frac{9\hbar}{16\pi^2 n R^2}.
$$
One takes the late limit at fixed $n$ before increasing $n$. Collecting the readings costs increasing travel time. With Gaussian noise and equal prior signs the best decision on this average uses a zero threshold. Its success probability tends to

```math
 \Phi\!\left(\frac{|\lambda|C_B}{\sqrt{V_M+9\hbar/(16\pi^2 n R^2)}}\right),
```

where $\Phi$ is the standard normal distribution function. The common uncertainty remains even when independent short-scale errors have averaged away. This formula is for one preparation. Independent new launches can accumulate evidence.

## 4. A bound for the actual small gate

For the freely propagated initial signal in the switching region the radial formula gives at most $1/(4|x|)\le1/15$. On the whole torus the positive correction in $v$ is bounded by the equation with coefficient $h^2=1/50$. The first extra term is at most $h^2/6$ since $`G_0*G_0`$ is bounded by $1/(8\pi)$ on the original support, $\int f\le4\pi/3$, and no second image can contribute there for $\eta\le17/4$. The same bound on the first term holds globally since distinct copies of the source ball are separated by 14. Summing further convolutions gives
$$
 v\le1/15+(h^2/6)\cosh(17h/4)<0.071
$$
on the gate. Using $a<2$, $a^2<4$, gate duration at most $1/2$, remaining clock range below $1.02$ and the outer volume in [Memory §4](Memory.md) gives $C_B<13277/1433600000000<10^{-8}$. We use the sharper rational bound in the probability estimate.

At launch take the example $K=0$ above. The common field $S=(A+B)/\sqrt2$ never couples to $A-B$. The two sectors have independent initial noise. The homogeneous piece of $S$ alone contributes

```math
 V_M\ge\frac{\hbar}{4V_0}\left[(1-H T_*)^2+T_*^2\right]>(0.024)^2\hbar .
```

Indeed $a(0)=1$, $`r'_S(0)=S'(0)+H S(0)`$ and the final homogeneous coordinate is $`\bar S(0)+T_*\,\bar S'(0)`$. The extra half comes from projecting back to $B$. Using $\Phi(x)-1/2\le x/\sqrt{2\pi}$ for $x\ge0$ yields

```math
 P_{\rm success}-1/2 < 1.7\cdot10^{-7}\,|\lambda|/\sqrt{\hbar}
```

for a nonzero signal in the stated single-preparation late tests. In the normalization $|\lambda|/\sqrt{\hbar}\le1$, even an arbitrarily large collection of such readings remains below 50.000017% in the stated order of limits. Reaching 75% would require the ratio to exceed 1.4 million in this design. This necessary condition lies outside the tested small-amplitude regime at $\hbar=1$. It gives no bound on every possible receiver, early-time quadratures, joint access to the incident field or squeezed inputs.

The [script](../../collection/Material-Signal/resolution.py) checks the inequalities with rationals, then illustrates the high-frequency coefficient by truncated lattice sums at three physical cutoffs. These sums isolate the identity contribution to the covariance. They do not simulate the entire state. The final table uses a **different normalized illustration** in which the mean equals the shared standard deviation and $\hbar=V_M=1$. The weak-gate result is the bound above.
