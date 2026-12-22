[All studies](../../ORDER.md) · [Original source](../../collection/Local-Clock/Curvature.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Can a local clock inherit entanglement from a pulse of curvature?

[Chapter guide](README.md) · [Three-level criterion](../Expanding-Clock/Three.md) · [Exact calculation](../../collection/Local-Clock/curvature.py) · [Certified intervals](../../collection/Local-Clock/curvature.txt)

**Yes in free quantized Einstein radiation, subject to a sharp timing restriction.** A sender can prepare a pulse from vacuum. A three-level receiver can transfer part of its entanglement with the sender to a pair of finite registers. The two receiver switchings can occupy disjoint time intervals. Their extended supports must still contain pairs of events joined by light rays. Once every pair is strictly timelike the transfer channel in this example becomes equivalent to measuring and preparing. The same happens for spacelike separation.

There is a second trap. A scalar field can give the same centered measurement, including the quantum witness and its full delay curve. Moving just one of the receiver couplings by a known distance gives opposite signs for the two models. The calculations below separate evidence for quantum transfer from evidence for the field carrying it.

This branch uses three spatial directions and a prescribed laboratory time. [The area clock](Geometry.md) addresses a different question about internal time in a symmetry-reduced spacetime. Here the receiver clock is a phase register with externally timed couplings. We assume the linearized Einstein action, its canonical quantization, a common inertial frame for the apparatus, and coherent control of prescribed quadrupoles. The result is an existence proof for a local interaction model. The sources have finite support and admit positive total classical stresses. A material clock that realizes these controls, its power supply and a treatment beyond linear theory remain open. All numbers below are predictions for this model.

## 1. A gauge-invariant coupling

Use $c=\hbar=1$, signature $(-+++)$ and Newton constant $G$. Work about four-dimensional Minkowski spacetime. The electric tidal tensor in the apparatus frame on the free gravitational radiation sector is

```math
E_{ij}=R^{(1)}_{0i0j}=C^{(1)}_{0i0j}=-\tfrac12\ddot h^{\rm TT}_{ij}.
```

The first expression is invariant under linearized coordinate changes because the background curvature vanishes. Equality with the electric Weyl tensor uses the vacuum field equations. In the presence of matter we use the Riemann coupling for the stress calculation in §6. Ricci contributions then require separate treatment. For context see [Fröb, Hack and Higuchi on compact curvature observables](https://arxiv.org/abs/1703.01158) and [the quadrupole interaction in gravitational vacuum harvesting](https://arxiv.org/abs/2210.14921). Here the sender emits a signal that can reach the receiver.

With action $`(64\pi G)^{-1}\int d^4x\,[(\dot h^{\rm TT}_{ij})^2-(\nabla h^{\rm TT}_{ij})^2]`$, choose two transverse traceless polarization tensors of unit Frobenius norm at each direction, orthogonal to each other. The field expansion is

```math
 h^{\rm TT}_{ij}=\sqrt{32\pi G}\sum_\sigma
 \int\frac{d^3k}{(2\pi)^{3/2}\sqrt{2k}}
 \left(e^\sigma_{ij} b_\sigma(\mathbf k)e^{-ikt+i\mathbf k\cdot\mathbf x}
 +{\rm h.c.}\right),\qquad k=|\mathbf k|.
```

The mode operators obey the canonical delta commutators. For a real symmetric compact profile $F^{ij}$ take the interaction picture evolution

```math
U_F=\mathcal T\exp\left(i\int F^{ij}E_{ij}\,d^4x\right)
=e^{i\phi_F}D(c_F),\qquad D(a)=\exp[b^\dagger(a)-b(a)] .
```

The inner product is linear in the second slot, so $`D(a)D(b)=e^{-i\,{\rm Im}\langle a,b\rangle}D(a+b)`$. The transform has exponential $e^{ikt-i\mathbf k\cdot\mathbf x}$. Then

```math
c_F^\sigma(\mathbf k)=
\frac{i\sqrt{32\pi G}\,k^2}{2(2\pi)^{3/2}\sqrt{2k}}\,
 e^{\sigma *}_{ij}\widehat F^{ij}(k,\mathbf k),\qquad
\phi_F=-\int_{t>t'}{\rm Im}\langle\dot c_F(t),\dot c_F(t')\rangle\,dt\,dt'.
```

Here $\dot c_F(t)$ is the time integrand contributing to $c_F$. Multiplying the time slices proves the formula exactly since every commutator is scalar. We specify the interaction in Hamiltonian form. Alternative source actions can add local scalar contact phases. All individual receiver phases must be known or calibrated and removed.

Write $P_{ij}=\delta_{ij}-\hat k_i\hat k_j$. The polarization sum is $\Lambda_{ij,kl}=(P_{ik}P_{jl}+P_{il}P_{jk}-P_{ij}P_{kl})/2$. Although the transverse projector alone is spatially nonlocal, $k^4\Lambda$ is polynomial in the spatial momenta. Thus the commutator of two electric tensors is a finite derivative of the massless Pauli–Jordan distribution. In three space dimensions the latter is proportional to $[\delta(t-r)-\delta(t+r)]/r$. Derivatives preserve its support. This proves the light-cone restriction in the opening result. It need not hold for massive fields or on backgrounds with propagation inside the cone.

## 2. Two compact receiver arms

Choose length $\ell>0$, dimensionless time $s=t/\ell$ and position $\mathbf X=\mathbf x/\ell$. Define $e_0=\mathrm{diag}(1,-1,0)/\sqrt2$ and let $e_\alpha$ be its rotation through angle $\alpha$ around $z$.

* Let $w$ be the probability density of the vector sum of eight independent uniformly distributed unit directions in three dimensions. It is radial with support $|\mathbf X|\le8$ and transform $\mathrm{sinc}^8 u$, where $`\mathrm{sinc}\,u=\sin(u)/u`$.
* Let $\chi$ be the convolution of four normalized uniform densities on $[-1/8,1/8]$. It has support $[-1/2,1/2]$ and transform $\mathrm{sinc}^4(u/8)$.

The clock starts in an equal superposition of three orthogonal labels 0, 1, 2. These labels switch on no coupling, an early quadrupole, or a late quadrupole. Write

$$
A=\frac{10\ell^3}{\sqrt G},\qquad F_i=\frac A{\ell^4}f_i,\qquad
f_1=e_\alpha w(\mathbf X)\chi(s-3/2+d),\qquad
f_2=e_0 w(\mathbf X)\chi(s-3/2).
$$

Take $d=3/2$ and $\alpha=0$ unless varied. The time intervals are $[-1/2,1/2]$ and $[1,2]$. No interleaved clock gates are used. In particular the two pulses are alternatives in superposition. Removing the diagonal phases gives field unitaries $I,D(a),D(b)$ with $a=c_{F_1}$ and $b=c_{F_2}$. These are finite wave packets.

The angular mean of $\Lambda$ is $2/5$ times identity on traceless symmetric tensors by rotational invariance and rank. The contraction of $e_\alpha$ with $e_0$ is $\cos(2\alpha)$. With $u=k\ell$ and $S(u)=\mathrm{sinc}^{16}(u)\mathrm{sinc}^{8}(u/8)$ one obtains

```math
\nu=\|a\|^2=\|b\|^2=\frac{80}{\pi}\int_0^\infty u^5 S(u)\,du,\qquad
\theta={\rm Im}\langle a,b\rangle=\frac{80}{\pi}\cos(2\alpha)
\int_0^\infty u^5 S(u)\sin(ud)\,du .
```

In particular the coefficient before the norm integral is $4GA^2/(5\pi\ell^6)$. The two relative unitaries satisfy $D(a)D(b)=e^{-2i\theta}D(b)D(a)$. By the [three-level criterion](../Expanding-Clock/Three.md) the channel can transfer entanglement precisely when $\theta\notin\pi\mathbb Z$. Two occupied levels cannot transfer it in this class of controlled evolutions.

For exact values let $B_{m,n}$ be the density of a sum of $m$ independent uniform draws on $[-1,1]$ and $n$ further draws on $[-1/8,1/8]$. Then $B=B_{16,8}$ has transform $S$. Fourier inversion and the positive-time autocorrelation of $\chi$ give

```math
\theta=-80\cos(2\alpha)B^{(5)}(d),\qquad
\phi_{F_1}=\phi_{F_2}=-80\int_0^1 B_{0,8}(x)B_{16,0}^{(5)}(x)\,dx.
```

At the stated setting $\nu\simeq1.130768808$, $\theta\simeq1.031639055$ and $\phi_{F_i}\simeq0.090458692$. The exact delay curve has both signs.

| Delay $d$ | $\theta$ at $\alpha=0$ |
|---:|---:|
| 0 | 0 |
| 1.5 | 1.031639055 |
| 3 | 0.206315995 |
| 4 | −0.387601149 |
| 8 | 0.076379889 |
| 14 | 0.000000529 |
| 17 and above | 0 |

The cutoff follows also from the support of $B$. For $d>17$ even the nearest two times differ by more than the entire receiver diameter. At 17 the fifth derivative vanishes at the endpoint. There is a zero strictly between 3 and 4 while the extended supports still admit light rays joining them. A rotation to $\alpha=\pi/4$ cancels the response for every delay. Thus causal contact permits transfer but does not by itself ensure it.

## 3. Preparing the sender from vacuum before the clock operates

The useful input consists of two opposite coherent pulses controlled by a reference qubit. A causality objection would arise if their preparation needed the receiver's own late coupling. The following construction puts the entire source in an earlier shell, outside the receiver.

Set $L=\partial_s^2-\Delta_{\mathbf X}$ and compute an auxiliary advanced solution componentwise,

```math
U(s,\mathbf X)=\int_0^\infty r\,dr\int_{S^2}
 f_2(s+r,\mathbf X+r\hat n)\frac{d\Omega}{4\pi},\qquad LU=f_2 .
```

Choose $\zeta$ rising from 0 to 1, with derivative the convolution of eight normalized boxes on $[-1/2,1/2]$ translated to centre $-26$. Define the source shape

$$
f_{\rm pre}=f_2-L(\zeta U)=-\zeta'' U-2\zeta'\partial_s U.
$$

The product $\zeta U$ is compact. Its wave operator vanishes in Fourier space on the massless shell, so $f_{\rm pre}$ and $f_2$ have identical on-shell transforms. In the transition interval $-30\le s\le-22$, the integral for $U$ uses $23\le r\le32$. Since $f_2$ has spatial radius 8, the source lies in $15\le|\mathbf X|\le40$. It is disjoint in space from the receiver, and finished before any receiver pulse in the table through $d=18$.

The advanced solution is a way to design a fixed pattern of local drives in advance. The experiment starts in vacuum and propagates forward. The receiver can be turned off or its first pulse moved after the source has operated. No information from that choice enters the drive. The two sender labels $+,-$ apply $\pm A f_{\rm pre}/(2\ell^4)$. Their time-order phases are equal, being quadratic in the profile. An equal superposition therefore gives

$$
\frac{|+\rangle|\beta\rangle+|-\rangle|-\beta\rangle}{\sqrt2},
\qquad \beta=b/2,\qquad |\beta\rangle=D(\beta)|0_{\rm vac}\rangle .
$$

The sender keeps its label as the reference. The receiver starts independent of both systems. This is entanglement transmission using an emitted field. It requires no initial shared entanglement between the two laboratories.

The shell and receiver are extended coherent devices. A local implementation at the level of the prescribed interactions can partition either profile into finitely many overlapping patches with a smooth partition of unity. Distribute the basis label coherently by the isometry $|i\rangle\mapsto\bigotimes_j|i\rangle_j$ in the past of the patches. Each patch uses a diagonal control on its own factor. On the code subspace the sum of interaction densities is the stipulated density. Spacelike separated couplings commute. Recombine the factors in their common future before readout. This mapping entangles a superposition across the patches and does not create copies of an unknown quantum state. It requires time and apparatus within each laboratory. No control or recombination signal has to pass between the laboratories. This idealization leaves the material realization of each local coupling and coherent memory unspecified.

## 4. A witness measurable with separate local settings

Write $`D_i=(I,D(a),D(b))_i`$. After the receiver interaction the joint state, with the known phases removed, is

$$
|\Psi\rangle=\frac1{\sqrt6}\sum_{\sigma=\pm,\ i=0,1,2}
|\sigma,i\rangle D_i|\sigma\beta\rangle .
$$

Trace out the radiation, obtaining $\rho$. Transpose only the sender in its label basis. The principal block of $\rho^\Gamma$ in positions $(+,2),(-,0),(-,1)$ is

```math
\frac16\begin{pmatrix}
1&1&r e^{i\theta}\\
1&1&r e^{-i\theta}\\
r e^{-i\theta}&r e^{i\theta}&1
\end{pmatrix},\qquad r=e^{-\nu/2}.
```

For example $D(b)|-\beta\rangle=|\beta\rangle$ and $\langle\beta|D(-a)|\beta\rangle=r e^{i\theta}$. The determinant is $-4r^2\sin^2(\theta)/216$. Thus this particular sender works for every noncommuting pair in the family. The [partial transpose condition](https://arxiv.org/abs/quant-ph/9604005) rules out separability. For $v_\eta=(1,-1,i\eta)/\sqrt{2+\eta^2}$ in this block, the witness is

$$
q_\eta=\langle v_\eta|\rho^\Gamma|v_\eta\rangle
=\frac{\eta^2-4\eta r\sin\theta}{6(2+\eta^2)}.
$$

At the nominal setting $q=q_1\simeq-0.052788015$. We can read it without a joint quantum operation between laboratories. Set $|w_c\rangle=(-|0\rangle+i|1\rangle)/\sqrt2$. Use Pauli $X,Y$ in the ordered bases $(+,-)$ and $(2,w_c)$, extended by zero on the clock complement. For joint product projectors $\Pi_{\sigma,i}$ the observable is

$$
(|v_1\rangle\langle v_1|)^\Gamma
=Z_0+\frac{\sqrt2}{6}(X\otimes X+Y\otimes Y),
\qquad Z_0=\frac{\Pi_{+,2}+2\Pi_{-,w_c}}{3}.
$$

Let $W=(2+2\sqrt2)/3$. Randomly choose one of three common settings independently of the prepared state. The settings have probabilities $p_0=2/(3W)$ and $p_x=p_y=\sqrt2/(3W)$. Measure each side locally and compare the records in their common future.

1. In the label and $(2,w_c)$ setting, obtain the value of $Z_0$ from both labels and set $z=(Z_0-1/3)/p_0$.
2. In the $X$ or $Y$ setting take $z$ equal to the product of local outcomes times $\sqrt2/(6p_x)$ or $\sqrt2/(6p_y)$.

The score lies in $[-W/2,W/2]$ and has mean $q-1/3$. A randomized bit with conditional probability $1/2-z/W$ therefore has

$$
P=\tfrac12+(1/3-q)/W\simeq0.739905049,\qquad
P_{\rm separable}\le1/\sqrt2\simeq0.707106781.
$$

With absolute probability errors certified below 0.004 under either hypothesis, 20,000 independent preparations and a frequency threshold of 0.723 suffice for each one-sided Hoeffding error to be below $1/200$. Both margins exceed 0.0118. This is a trusted measurement design. The total error allowance has not been demonstrated in hardware. Classical communication alone cannot generate entanglement between initially independent laboratories. A physical interpretation requires excluding hidden shared entanglement, other quantum channels and direct interactions during readout.

**Two stability checks.** For a free centered thermal radiation state with temperature $T$, the same block follows by cyclicity of the field expectation with $r$ replaced by $e^{-\nu_T/2}$. The norm integral for $\nu_T$ includes $\coth(u/(2T\ell))$. It is finite at every finite temperature, and $\nu_T\le\nu+160T\ell B^{(4)}(0)$ by $\coth x\le1+1/x$. At $T\ell\le1/2$ the fixed nominal witness remains below $-0.001499$. There is no claim here of a self-consistent infinite gravitating thermal bath.

For vacuum input, independently shifting each entire switching by at most $\epsilon\ell$ leaves its individual phase unchanged. The changes in $a,b$ have norm bounded by $(11/4)\epsilon$ since

```math
\frac{80}{\pi}\int_0^\infty u^7 S(u)\,du\le\frac{20}{\pi}
```

by splitting at 1 and using $S(u)\le u^{-16}$ above 1. The sender change has half this norm bound. For each branch, with $a$ denoting either receiver displacement or zero, changing the receiver first and the sender second changes the state in norm by at most

```math
(1+\|a\|+2\|\beta\|)\|\delta a\|
+(1+\|\beta\|)\|\delta\beta\|.
```

This follows by Weyl multiplication and $`\|(D(z)-I)|0_{\rm vac}\rangle\|\le\|z\|`$. Orthogonal labels give the same bound on the full state. Since $`\|a\|<1.1`$ and $`\|\beta\|<0.55`$, any bit probability shifts by less than $11\epsilon$ for positive $\epsilon$. A whole-profile timing tolerance of $\ell/4000$ thus costs at most 0.00275. Synchronization errors internal to a patch, phase drift and other dynamics need their own budgets.

## 5. A competing matter field and a test that separates it

Replace the graviton by a canonically normalized free massless scalar $\varphi$ in vacuum with coupling $`\sqrt{24\pi G}\int F^{ij}\partial_i\partial_j\varphi\,d^4x`$. This is a deliberately chosen rival. For each direction $\hat n$ the scalar response contains $(e_0^{ij}n_i n_j)^2$. Its angular mean is $2/15$, compared with $2/5$ for the tensor. The squared coefficient $24\pi G$ exactly compensates for this factor of three relative to the tidal coefficient $8\pi G$. By isotropy the centered pulses of §2 have identical inner products and time-order phases for both fields at all rotations and delays. The precursor construction uses the same wave operator. Consequently the entire calibrated two-register experiment of §§3–4 at zero offset is degenerate between these models.

Now move only the first receiver profile to $\mathbf X=\lambda\hat z$, keeping $\alpha=0$, $d=3/2$. With $x=\hat k\cdot\hat z$ the azimuthal means of the polarization contractions are

$$
w_{\rm tensor}(x)=\frac{1+6x^2+x^4}{8},\qquad
w_{\rm scalar}(x)=\frac{(1-x^2)^2}{4}.
$$

Indeed the tensor contraction equals $1-2|e_0\hat k|^2+(e_0^{ij}\hat k_i\hat k_j)^2/2$. The phase from the offset is $e^{iu\lambda x}$ in the inner product. With $`\bar w=\frac12\int_{-1}^1 w(x)\,dx`$ the exact answer becomes

```math
\theta_w(\lambda)=-\frac{40}{\bar w}
\int_{-1}^{1}w(x)B^{(5)}(3/2+\lambda x)\,dx .
```

For $\lambda=3$ the displaced profile remains inside radius 11, still clear of the sender. The norm, sender, and individual pulse phases stay fixed. A particularly simple readout uses the product of the sender sign observable $\Pi_- - \Pi_+$ and the receiver Pauli $Y$ on levels $(0,1)$, zero on 2. Its expectation is $2r\sin\theta_w/3$, since the $(0,1)$ matrix elements on the two sender labels have opposite imaginary parts. Count a positive outcome as one and break a zero outcome with a fair coin.

| Prediction at offset $3\ell$ | Einstein tensor radiation | Matched scalar |
|---|---:|---:|
| Half-angle $\theta_w$ | −0.259810624 | +0.533448903 |
| Positive bit probability $1/2+r\sin\theta_w/3$ | **0.451348598** | **0.596301169** |
| Adapted entanglement witness $q_\eta$ | −0.006591671 at $\eta=-1/3$ | −0.021638966 at $\eta=1/3$ |

The sign measurement alone is a response test and can also be performed with a classical mixture of sender labels. The partial transpose measurement tests coherence. With absolute probability errors below 0.01 on either side, classify frequencies above 0.52 as scalar and lower frequencies as tensor in a two-model comparison. For 1,000 independent trials the smaller margin exceeds 0.058, giving a one-sided Hoeffding bound below $1/200$ on either error. Actual data could also reject both models. Other choices of matter interactions could give different angular responses. This test neither selects a unique field theory nor supplies a deviation from linearized Einstein gravity.

## 6. Stress, energy and scale

A direct check of the source is possible. Twice integrating the linear Riemann coupling by parts gives $`\int F^{ij}R^{(1)}_{0i0j}=\frac12\int\delta T^{\mu\nu}h_{\mu\nu}`$, with

$$
\delta T^{00}=-\partial_i\partial_j F^{ij},\qquad
\delta T^{0j}=\delta T^{j0}=\partial_t\partial_i F^{ij},\qquad
\delta T^{ij}=-\partial_t^2 F^{ij}.
$$

This symmetric source has $\partial_\mu\delta T^{\mu\nu}=0$ identically, zero total four-momentum at each time, and mass quadrupole $\int x^i x^j\delta T^{00}d^3x=-2\int F^{ij}d^3x$. It is a signed perturbation. One can give every classical branch a common finite positive background, as the following conservative bounds show.

For each spatial derivative of order $j\le3$, the Fourier integral for $w$ gives an absolute bound

$$
\frac{1}{2\pi^2}\left(\frac{1}{3+j}+\frac{1}{5-j}\right)<1/20.
$$

Differentiating up to three of the box factors gives $|\chi^{(j)}|\le4\cdot8^j$. Thus each dimensionless derivative through order three of either receiver shape is bounded by 128. The third derivative can be taken weakly. On the transition of $\zeta$, each corresponding derivative of $U$ is bounded by $32\cdot1\cdot128=4096$ from the radial integral. For $1\le j\le4$, $|\zeta^{(j)}|\le2^{j-1}$. The product rule bounds every second derivative of $f_{\rm pre}$ by $36\cdot4096<2^{18}$. These regularities suffice for the mode integrals and weak stress identities. Convolution with a smooth compact mollifier also preserves conservation and the strict signs for sufficiently small width, with slightly enlarged supports.

Let $`H=10\cdot2^{18}/(\sqrt G\,\ell^3)`$. Every component of the spacetime Hessian of the active $F$ is bounded by $H$. The absolute bounds for $\delta T^{00},\delta T^{0j},\delta T^{ij}$ are respectively $9H,3H,H$. Add a common static dust density $36H$ on the support of all profiles, tapered smoothly to zero outside radius $41\ell$. It can be confined to the separate devices by taking its value $36H$ on $|\mathbf X|\le11$ and $15\le|\mathbf X|\le40$, with independent tapers into the gap. Contract the total tensor with any two future causal vectors normalized to unit time component. The absolute perturbation is at most $(9+18+9)H=36H$, so the dominant energy condition holds branch by branch. The dust is separately conserved in the flat background.

The common mass is below $3\cdot10^{13}/\sqrt G$ by the enclosing volume. The retarded Lorenz gauge solution for the trace-reversed metric has the component bound

```math
4G(45H)\,2\pi(82\ell)^2<2.1\cdot10^{13}\sqrt G/\ell ,
```

using the integral of inverse distance over an enclosing ball about the field point when inside the source ball, or radial monotonicity of that uniform ball's potential when outside it. This is a loose sufficient weak-field estimate at large $\ell$. It permits a very large material cost even when metric perturbations are small.

The excess energy in either completed receiver displacement is

```math
\mathcal E=\int k\,|c_{F_i}(\mathbf k)|^2 d^3k
=-80 B^{(6)}(0)/\ell\simeq1.094351726/\ell ,
```

summing polarizations. The sender alone contributes $\mathcal E/4$. Every completed combined branch has at most $9\mathcal E/4$ by the triangle inequality. Averaging the equal opposite signs cancels cross terms, giving $11\mathcal E/12$ after the receiver. Even a partially completed pulse has finite radiation energy bounded by $`4\pi G(\int\|\Delta F(t,\cdot)\|_{L^2}\,dt)^2`$, from Parseval, the triangle inequality and the orthogonal TT projection.

These are branchwise classical source bounds and free quantum radiation energies. A common prescribed classical field produces removable deterministic phases. The calculation neglects gravitational fluctuations of the supports and other environments. Linear conservation does not supply the external work, recoil or higher-order stress that emission requires. A bound on metric amplitude alone also does not control accumulated phase errors. An autonomous matter implementation must address these effects before the probability tolerances in §4 can be used as a laboratory forecast.

## 7. Reproducing the numbers

Run `python curvature.py` with standard Python 3.10 or newer and compare the output with [curvature.txt](../../collection/Local-Clock/curvature.txt). The script uses integer and rational arithmetic. The box densities have the exact truncated-power form, with $N=m+n$,

```math
B_{m,n}(x)=
\frac{4^n}{2^m(N-1)!}\sum_{i=0}^{m}\sum_{j=0}^{n}
(-1)^{i+j}\binom mi\binom nj
[x+m+n/8-2i-j/4]_+^{N-1}.
```

Differentiating and integrating the polynomials between knots gives the phases, energy and angular averages. For the norm the remaining identity is

```math
\int_0^\infty u^5 S(u)\,du=-2\int_0^{17}\frac{B^{(5)}(x)}{x}\,dx.
```

Insert $e^{-\epsilon x}$ in the integral on the right extended to infinity. Fourier inversion gives the inner integral $`\int_0^\infty e^{-\epsilon x}\sin(ux)\,dx/x=\arctan(u/\epsilon)`$. Dominated convergence yields the identity since $u^5 S(u)$ is integrable and $B^{(5)}(0)=0$. Integrating each polynomial divided by $x$ needs only rational terms and logarithms of endpoint ratios. The script bounds these with the positive series for twice the inverse hyperbolic tangent and a geometric remainder. Machin's formula, alternating series and integer square roots give outward intervals for the other functions. The intervals certify this model's arithmetic. Experimental accuracy is a separate question.
