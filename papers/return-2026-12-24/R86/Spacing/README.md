# A finite launch spacing for the autonomous comparator

[R86 overview](../README.md) · [Verification](../Checks.md)

[Device and phase formula](../Reference/README.md) · [Rational arithmetic](check.py) · [Results](results.txt)

**Result.** Use the seven-coordinate Hamiltonian in [Reference](../Reference/README.md), in units where the contact scale $\gamma=1$, radial mass one and $\hbar=1$. Separate consecutive encounter centres by $L=10^6$. An initial state of finite spatial extent and **one inspection anywhere in $[1.5L,2L]$** suffice for the following predictions.

| Archived event | Ideal zero-width limit | Finite device probability |
|---|---:|---:|
| At least one singlet, setting $+$ | 0.06159380 | 0.06096 to 0.06223 |
| At least one singlet, setting $-$ | 0.74041631 | 0.73978 to 0.74105 |

For any binary spin measurement the probability error is below **0.00063**. This bound is uniform over input spin states and unchanged by an untouched auxiliary system. Equivalently, the pulled-back spin effect differs from its ideal central-momentum effect by less than 0.00063 in operator norm. The rates above give errors below 0.0018 in either reconstructed quadrature before statistical noise. The detector may count a failure whenever any radius exceeds $39L$. The probability of this is below $2.5\times10^{-7}$ and those runs are included without conditioning.

These units encode a long wait and a large apparatus. The Hamiltonian remains defined on unbounded half-lines. The finite aperture defines a measurement region. A reflecting box could change the answer. The model supplies the graph, preparation and relative launch times.

## 1 · Input packets

Write $u=L/2$. The encounter centres and central momenta in coordinate order are

```math
c_j=(-2L,-2L,-L,0,0,L,L)_j,\qquad
k_j=(1,1,\sqrt2\pm1,3,1/3,3,3)_j.
```

Use momentum half-width $d=1/50$ for the first five and $d=1/5$ for the last two. Write $\kappa=k_j-d$, $K=k_j+d$. Before spatial truncation use normalized momentum amplitudes

$$
f(k)=\sqrt{\frac{64}{35d}}\cos^4\left(\frac{\pi(k-k_j)}{2d}\right)
\quad (|k-k_j|\le d)
$$

and zero outside. The extension has three continuous derivatives and an integrable fourth weak derivative. For elapsed time $s=t-c_j<0$ use incoming free transforms with kernel $(2\pi)^{-1/2}\exp(-ikr-isk^2/2)$. For $s>0$ change $-ikr$ to $+ikr$ for outgoing waves with their reflection multipliers.

Set $\rho=0.70$, $a=\rho\kappa$, $v=(\kappa-a)/2$, $b=a+v=\kappa-v$. Let $\eta(x)$ increase from zero to one via $3x^2-2x^3$ on $[0,1]$, continued constantly on either side. For $\sigma=|s|$, define

$$
\chi_\sigma(r)=\eta\left(\frac{r-a\sigma}{v\sigma}\right),\qquad
\zeta_\sigma(r)=1-\eta\left(\frac{r-2K\sigma}{K\sigma}\right).
$$

At $t=-5L/2$ multiply the incoming transforms by both factors, normalize their product and tensor with the spin input. The first cutoff avoids the singular face and the second imposes finite spatial support. The resulting wave no longer has exactly compact momentum support. The estimates include this effect. During the run the Hamiltonian is static. Moving cutoffs appear only in comparison states used for the proof.

## 2 · Distant coordinates

Write the free amplitude as $g=f U$, where $U$ is the identity or the single-coordinate reflection matrix. In the ordered product there may be unitaries independent of this $k$ on either side. The estimates are uniform in the other momentum labels. Each $U$ is constant or built from $(k-i)/(k+i)$ on one sector and one on the other. Thus $`\|U\|=1`$ and $`\|U^{(m)}\|\le 2m!`$ for $m=1,\ldots,4$. The cosine fourth power has nonnegative Fourier coefficients summing to one and highest frequency $2\pi/d$. For $i=0,\ldots,4$ put

$$
D_i=3\sqrt d\sum_{j=0}^i {i\choose j}(2\pi/d)^{i-j}b_j,\qquad
b_0=1,\quad b_j=2j!\ (j>0),\qquad J_i=K D_i+iD_{i-1}
$$

with $D_{-1}=0$. These bound the $L^1$ norms of $g^{(i)}$ and $(kg)^{(i)}$. Vector amplitudes can include spectator spaces.

On $a\sigma\le r\le b\sigma$ the absolute derivative of the free phase in $k$ is at least $v\sigma$. Integrate by parts four times. For phase derivative $p$, iteration of $g\mapsto (g/p)'$ gives absolute coefficients $`C_j=(1,10,45,105,105)_j`$ for $g^{(4-j)}(p')^j/p^{4+j}$. Endpoint terms vanish. Since $|p'|=\sigma$ and $(2\pi)^{-1/2}<2/5$, the free wave and its first spatial derivative on the strip are bounded by $B_0\sigma^{-4}$ and $B_1\sigma^{-4}$, with

$$
B_0=\frac25\sum_{j=0}^4 \frac{C_jD_{4-j}}{v^{4+j}},\qquad
B_1=\frac25\sum_{j=0}^4 \frac{C_jJ_{4-j}}{v^{4+j}}.
$$

Multiply the distant wave by $\chi_\sigma$ only. Its cutoff derivatives in time, space and twice in space have respective bounds $3b/(2v\sigma)$, $3/(2v\sigma)$ and $6/(v^2\sigma^2)$ supported on a strip of length $v\sigma$. In $(i\partial_t-H)$ the product rule supplies those terms with a factor $1/2$ on the last. The omitted potential has norm at most $\lambda/(2a^2\sigma^2)$ on the support, where $\lambda=2$ for one link and $\lambda=12$ for a writer. The free transform restricted to the half-line and multiplied by the cutoff is a contraction.

Consequently the integrated norm of the residual for this coordinate on **either** distant half-window $\sigma\ge u$ is bounded by

```math
R_j=
\frac{\lambda}{2a^2u}
+\frac{3(bB_0+B_1)}{7\sqrt v\,u^{7/2}}
+\frac{2B_0}{3v^{3/2}u^{9/2}} .
```

This uses the integral of $\sigma^{-9/2}$ for first derivatives and $\sigma^{-11/2}$ for the second. Put $R=\sum_j R_j$.

Above $r=2K\sigma$ the same four integrations use $|p|\ge r/2$ and $\sigma/r\le1/(2K)$. The outer cutoff changes the packet by norm at most

```math
O_j=\frac{(2/5)\sum_{i=0}^4 C_iD_{4-i}\,2^{4+i}/(2K)^i}
{\sqrt7\,(2Ku)^{7/2}} .
```

This follows by integrating the square of a constant times $r^{-4}$. Put $O=\sum_j O_j$. Outer tapers occur only at initial and final comparisons, so no outer derivative enters the propagation estimate.

## 3 · From the integrated residual to one finite reading

Use the [single-coordinate asymptotics](../Reference/README.md) in both directions. The exact active solution approaches the free incoming or reflected outgoing wave in norm at the corresponding infinity. The moving inner cutoff preserves this limit. Indeed, on $0\le r\le b\sigma$ the same nonstationary estimate bounds the norm removed by $\sqrt{b\sigma}B_0\sigma^{-4}$. Integrating the residual from infinity back to $\sigma\ge u$ therefore bounds the distance between the exact active solution and the inner-cut free wave by **at most $R_j$**. This step needs no numerical constant in the asymptotic Bessel expansion.

Now use one exact active row at a time, with the other coordinates represented by inner-cut free waves. Switch comparison formulas at the three row midpoints, keeping the final row active through inspection. The underlying dynamics is unchanged. Each exact active packet map is an isometry, as follows by unitary evolution and the incoming normalization. Each spectator transform is a contraction. Within a row the active operators commute. For each distant coordinate its kinetic residual can first be estimated in that momentum variable with the others left in spectral representation, before applying the other isometries and contractions. Its omitted potential can act on the entire spin state, and only its operator norm was used. This avoids commuting overlapping spin matrices. The cutoffs vanish near inactive faces and satisfy the regularity needed for the kinetic product rule. The exact active packets satisfy the remaining boundary conditions.

There are two contributions per coordinate.

* The distant residual integrates to at most $2R_j$ over the disjoint incoming and outgoing pieces outside its active window.
* Exact-to-free comparisons at the start and end of its active window cost at most $2R_j$ by the previous paragraph. At simultaneous changes use a telescoping sum.

Duhamel's inequality and the triangle inequality give $4R$ between the exact evolution of the unnormalized inner-cut input and the inner-cut outgoing comparator with the ordered spectral product of scattering matrices. Applying the outer tapers at initial and final comparisons raises this to $4R+2O$.

For either incoming or outgoing comparator the norm lost to both cutoffs is at most $R+O$. For a single coordinate this follows by comparison with the unit-norm exact packet. For the joint bound, the seven coordinate transforms with cutoffs act on independent spatial variables. Their squared effects commute and are positive contractions. For the inner cutoffs, a single loss of norm at most $R_j$ means loss of squared norm at most $2R_j-R_j^2$. To avoid converting their sum of squares back to a norm, use the following direct telescoping argument. In the outgoing comparator the ordered spectral product is a sequence of isometries taking the fixed incident packets into a superposition. Replace each single-coordinate inner-cut transform, together with its reflection, by the exact active packet map **in reverse encounter order**. For the last encounter, the untouched input on its coordinate is independent of all earlier collisions. The error is at most $R_j$ uniformly on the other variables. The exact map then sits on the outside as an isometry when the preceding encounter is replaced. Continue to the first. This is a comparison of state norms, without interpreting the resulting list of exact maps as simultaneous evolution. The incoming norm estimate uses the same single-coordinate argument on each independent free input. Outer tapers cost at most $O$ by the far-tail estimate and telescoping.

Thus normalizing the initial cut product gives final state $\Psi$ at distance at most $5R+3O$ from the outer- and inner-cut outgoing comparator $\Phi$. Every outgoing comparator radius is bounded by $3K\sigma\le 3(3.2)(4L)<39L$ during the stated inspection window. Any component of $\Psi$ outside the aperture therefore has squared norm at most $(5R+3O)^2$.

Let $P$ be any spin effect, $0\le P\le I$. Use $P$ inside the aperture and, for example, zero outside. Twice this effect less the identity is a self-adjoint contraction. Its expectation on $\Psi$ and the unnormalized $\Phi$ differs by at most $2(5R+3O)$. Comparing $\Phi$ to the uncut spectral output changes that signed expectation by at most $`1-\|\Phi\|^2\le 2(R+O)`$ because the spatial contractions commute with the spin effect and $\Phi$ lies inside the aperture. Divide by two to compare the two normalized probabilities. The propagation cost is at most **$6R+4O$**. The argument also holds with an untouched ancillary system.

## 4 · Momentum width and numerical margins

In the ideal spectral output the seven incident densities are independent and the writers have no momentum dependence. Averaging a pair encounter multiplies the off-diagonal singlet–triplet block by the mean of $q(k)=(k-i)/(k+i)$ in place of $q(k_j)$. For a pure input the probability change of any effect is at most half the modulus of this multiplier difference. Indeed the two off-diagonal blocks of the density difference give opposite eigenvalues with magnitude equal to the modulus difference times the product of the two sector norms, which is at most $1/2$. Mixtures and spectator systems preserve this bound.

Symmetry of $|f|^2$ cancels the first Taylor term and $|q''|\le 4/(1+\kappa^2)^{3/2}$. The dimensionless variance of the cosine-eighth density, by integrating its four cosine harmonics, is

$$
\frac13+\frac{2}{35\pi^2}\left(-56+\frac{28}4-\frac89+\frac1{16}\right)<0.046 .
$$

Telescope through the five pair encounters. The total probability error against the central-momentum rule is at most

```math
6R+4O+W,\qquad
W=\sum_{j=1}^5\frac{0.046\,d_j^2}{(1+\kappa_j^2)^{3/2}} .
```

For $L=10^6$, both settings obey $R<0.000097$, $O<10^{-9}$ and $W<0.000046$. These give the initial claims. The [replay](check.py) uses fractions, outward square-root rounding and rational bounds on $\pi$ in every comparison. The inequalities are conservative. They are not a discretization of the seven-dimensional wave equation.

| Spacing $L$ | Half-width of first five | $\rho$ | Error below, either setting |
|---:|---:|---:|---:|
| 100,000 | 0.06 | 0.54 | 0.014 |
| 200,000 | 0.05 | 0.61 | 0.005 |
| 500,000 | 0.03 | 0.67 | 0.0015 |
| 1,000,000 | 0.02 | 0.70 | 0.00063 |
| 2,000,000 | 0.02 | 0.76 | 0.00029 |
| 10,000,000 | 0.01 | 0.83 | 0.000049 |

A finite guarantee in this specific common-law comparator leaves intact its blindness to shared phase. Neither this propagation bound nor the shape of the packet transfers automatically to an unknown scatterer, an arbitrarily narrow resonance, an uncertain dispersion, or an uncalibrated source.

