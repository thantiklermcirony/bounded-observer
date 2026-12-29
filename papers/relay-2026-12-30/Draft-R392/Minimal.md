# How much must a commuting imitation of one spin contain?

**Daniel John Murray · Bounded Observer · R392 · Written theorem and synthetic checks**

[The reset example in R391](../Draft-R391/Rigidity.md) · [Calculation](minimal.py) · [Output](minimal.txt)

Imagine a device giving exactly the responses of one freely rotating qubit. Its buttons might actually read three compatible signs and prepare new hidden states after each answer. How small and how slow could such a device be?

**Usually it needs at least eight dimensions and twice the energy range of the qubit. Both minima can be attained together.** There is an exception. If the rotation axis makes equal unsigned angles with the three probes, six dimensions suffice at the same energy range as the qubit.

## 1. Model and statement

The target starts maximally mixed. It has three Pauli measurements, with the usual projective update, and a constant Hamiltonian $`h=\omega\, a\cdot\sigma/2`$ with unit axis $a$ and $\omega>0$. Units have $\hbar=1$. Its first answer is fair. After reading $s=\pm1$ on axis $i$, its three possible next means, measured on separate trials at the same delay $t$, form the vector

$$
r(t)=sR_a(\omega t)e_i .
$$

Here $R_a$ is the rotation with infinitesimal action $x\mapsto a\times x$. Probabilities are determined by these means.

The competing device has arbitrary finite dimension $D$ and a fixed Hamiltonian $H$ throughout each wait. Its three effects for plus are commuting projections, equivalently the signs $S_i$ are commuting Hermitian involutions. Instruments may change hidden memory arbitrarily after each reading. Immediate repetitions must agree. All information affecting later answers passes through the system counted in $D$. No independent choice of future setting is supplied before the wait. In particular an external record cannot be consulted later unless included in the dynamics. The common clock unit is fixed. Write $\Delta$ for the largest eigenvalue of $H$ minus the smallest.

| Target motion | Least $D$ | Least $\Delta$ | Fewest distinct energies |
|---|---:|---:|---:|
| Stationary, $\omega=0$ | 4 | 0 | 1 |
| Moving with $a_1^2=a_2^2=a_3^2$ | 6 | $\omega$ | 2 |
| Every other moving axis | 8 | $2\omega$ | 3 |

The table compares persistent dimensions, spectral spans and numbers of levels. It does not price preparation, dissipation, the timing device or the supply of pure states. No thermal assumption is required. For the moving rows it suffices to match the response functions on any open interval of waits, since finite-dimensional unitary response functions are finite sums of exponentials and hence real analytic. Later we give genuinely finite tests.

## 2. One rotation can count eight dimensions

The commuting signs have joint labels $`v\in\{-1,1\}^3`$. Each label present uses at least one dimension. If $v$ is absent, the vector $r$ of means of the signs in **any** state satisfies

$$
v\cdot r\le1 .
$$

Indeed every other label disagrees with $v$ in at least one coordinate. This works even for a state with coherences between the labels.

Choose a single angle $0<\theta<\arccos(1/3)$, for instance $\pi/4$. The largest score of the target for this corner over the six possible previous readings is

```math
\max_{i,s} v\cdot sR_a(\theta)e_i
=\|R_a(\theta)^\top v\|_\infty .
```

The rotated vector has squared length three. Its largest absolute component strictly exceeds one unless it is itself a corner. The smallest angle between distinct corners is $\arccos(1/3)$, and a rotation moves no vector by a larger angle than its own. Thus equality requires that $v$ be **fixed**, so $v$ is parallel to $a$. There are no such corners except for the equal-magnitude axes, where there are exactly two. This proves the lower bounds eight and six with no use of a calibrated initial state for the rival beyond the availability of both outcomes of each first probe.

For rotation by $\pi/4$ about $Y$ every corner achieves $\sqrt2$. Even if each observed conditional mean differs from its target by at most $1/8$, every score still exceeds one since $\sqrt2-3/8>1$. There is no uniform margin as the axis approaches an exceptional direction.

## 3. Why a spectrum narrower than twice the target gap fails

The target contains a nonconstant term at angular frequency $\omega$. Independence of finitely many distinct exponential functions implies that some pair of actual levels differs by $\omega$, so $\Delta\ge\omega$. Suppose $\Delta<2\omega$.

Fix a first outcome and denote its post-measurement state by $\rho$. Average that state over waits $2\pi k/\omega$ for $k=0,\ldots,N-1$, and take $N$ to infinity. This is a mathematical mixture used for the proof. All three subsequent mean functions are unchanged by periodicity of the target. In the energy basis the geometric averages erase every coherence except those with gap an integer multiple of $\omega$. Even if the original device had many other frequencies, in the mixture every joint-label probability as a function of angle has the form

$$
p(\theta)=c+u\cos\theta+v\sin\theta .
$$

Nonnegativity for all $\theta$ gives $c\ge\sqrt{u^2+v^2}$, hence

$$
p(0)p(\pi)\ge p'(0)^2 .
$$

Now condition on the first sign $S_i=+1$. Let $j\ne i$, with $k$ the remaining coordinate. In the averaged state let $p_\pm$ be the simultaneous probabilities of $S_i=+1,S_j=\pm1$ during the wait. These joint probabilities exist by commutation. They need not be accessible as sequential observations. At angle zero both equal $1/2$. The complementary two probabilities for $S_i=-1$ vanish at zero and so do their derivatives, by nonnegativity. Therefore $|p_\pm'(0)|=|a_k|/2$ by differentiating the marginal for $S_j$. Each $p_\pm(\pi)$ is at least $a_k^2/2$. Their sum is the probability of $S_i=+1$ at a half turn, exactly $a_i^2$. It follows that

$$
a_i^2\ge a_k^2
$$

for every ordered pair of distinct coordinates. All three squared coordinates must agree. This proves the doubled spectral bound for every other axis, **at any finite dimension**. A two-level spectrum would have its only gap equal to $\omega$, so at least three levels are required there.

## 4. Exact devices attaining the bounds

Use joint labels as an orthonormal basis, with diagonal readings $S_j|v\rangle=v_j|v\rangle$. In all constructions the initial tracial state gives fair first readings at every delay. The operation upon answer $s$ to question $i$ replaces the input by the indicated normalized state. In density matrix notation it is the completely positive branch map $\rho\mapsto\mathrm{Tr}(P_{i,s}\rho)\rho_{i,s}$. The new state lives in the just-read eigenspace. Once the next mean vector agrees, replacing again after every answer gives exactly every finite history probability by multiplication of conditional probabilities. This covers adaptive choices too.

### Eight labels for any axis

Use all eight corners. Define the normalized uniform vector $u$ and the three orthonormal columns $W_j$ by

$$
u_v=1/\sqrt8,\qquad W_{vj}=v_j/\sqrt8 .
$$

They are mutually orthogonal. Let $Kx=a\times x$ and choose

$$
H=i\omega W K W^\dagger,\qquad
\psi_{i,s}=(u+sW e_i)/\sqrt2 .
$$

Since $K$ is real skew, $H$ is Hermitian with energies $-\omega,0,\omega$. At time $t$ the amplitude at corner $v$ is $(1+v\cdot r(t))/4$. Thus

$$
p_v(t)=\frac{(1+v\cdot r(t))^2}{16}.
$$

Summing over all signs gives one and the coordinate means are exactly $r(t)$ by cancellation of odd moments. At zero only labels with $v_i=s$ have nonzero weight. This uses the same dimension as the three-copy construction of R391 and reduces its spectral span from $3\omega$ to $2\omega$. For a family of different rotation axes the same signs and reset states work, changing only the generator. The argument does not infer a spatial dimension from the three Pauli axes.

### Six labels along a body diagonal

First take $a=(1,1,1)/\sqrt3$. Use the three labels with exactly one minus sign and their negatives. Within the first block index a label by the location $j=0,1,2$ of its minus sign. In the other block use the same order for the negatives. Put $\phi_j=2\pi j/3$, $u_j=1/\sqrt3$, $b_j=e^{-i\phi_j}/\sqrt3$.

Use the generator $-\omega |b\rangle\langle b|$ on each block. After $+1$ on axis $i$, prepare $(u-e^{i\phi_i}b)/\sqrt2$ in the first block. After $-1$ use that same vector in the other block. The probability of index $j$ is

$$
p_j=\frac{1-\cos(\theta+\phi_i-\phi_j)}3,\qquad \theta=\omega t .
$$

It vanishes at $j=i$ initially. In the first block the $`j`$th mean is $1-2p_j=1/3+(2/3)\cos(\theta+\phi_i-\phi_j)$, exactly the rotated basis vector by Rodrigues' formula. In the second block all means reverse. The width is $\omega$.

For the other equal-magnitude axes put $`D_a=\mathrm{diag}(\mathrm{sign}\,a_j)`$. Multiply the labels by $D_a$, use $`s(D_a)_{ii}`$ to choose the block, and multiply the generator by $\det D_a$. This implements the identity $R_a(\theta)=D_a R_{(1,1,1)/\sqrt3}(\det(D_a)\theta)D_a$.

### No motion or fewer questions

Even two orthogonal probes force four joint labels because after either answer the other probe is fair at zero delay. At rest use the four labels with $v_1v_2v_3=1$, preparing a uniform mixture of the two labels having the answer just obtained. This proves the stationary row. For two probes alone four dimensions suffice also for arbitrary motion, using two copies of the qubit and replacing both after every answer. The next section shows an instance where this four-dimensional construction also has minimum spectral span.

## 5. A finite test of the doubled range

For rotation about $+Y$ use $A=Z$, $B=X$ and a quarter-period $T=\pi/(2\omega)$. The following four probabilities involve only one immediate repeatable preparation and one subsequent sign each. Start by reading $A$. Multiply the next answer by the first, so either first answer can be used. Prepare afresh for each trial.

| Symbol | Second probe | Delay | Product counted | Target probability |
|---|---|---:|---:|---:|
| $p$ | $B$ | $0$ | $+1$ | $1/2$ |
| $q$ | $A$ | $T$ | $+1$ | $1/2$ |
| $u$ | $B$ | $T$ | $-1$ | $0$ |
| $v$ | $A$ | $2T$ | $+1$ | $0$ |

**Finite bound.** Put $b=\sqrt{pq}+\sqrt{(1-p)u}$ and $r=\sqrt v$. If $b<1$ and $\Delta T<\pi$, then

$$
\cos(\Delta T/2)\le\frac{2b+r-1}{2(1-b)} .
$$

For the ideal table the right side is zero, forcing $\Delta T\ge\pi$, or $\Delta\ge2\omega$. No infinite time average is needed in this example.

**Proof.** Include a passive reference holding the first sign and multiply both observables by that sign. Write the adjusted ones again as $A,B$. They commute, and the resulting post-measurement state lies entirely in $A=+1$. Purify this state by another passive reference. Both references have zero generator, leaving $\Delta$ unchanged. Let $\psi_j$ be the vector after $j$ periods of length $T$, and $c_j=\langle\psi_0,\psi_j\rangle$.

Split the overlap $c_1$ in the two joint sectors $A=+1,B=\pm1$. The initial sector weights are $p,1-p$. Their corresponding weights at time $T$ are at most $q,u$ respectively. Cauchy–Schwarz gives $|c_1|\le b$. Projection onto $A=+1$ gives $|c_2|\le r$.

Shift the middle of the generator spectrum to zero, changing only overlap phases. For the energy distribution of $\psi_0$, let $x=\cos(ET)$, with $E$ the centered energy. Now $x\in[c,1]$ with $c=\cos(\Delta T/2)>0$. Then $`\mathbb E x=\mathrm{Re}\, c_1\le b`$, and $`\mathbb E x^2=(1+\mathrm{Re}\, c_2)/2\ge(1-r)/2`$. The pointwise inequality $(x-c)(1-x)\ge0$ gives $(1-r)/2\le(1+c)b-c$, proving the bound.

**A finite decision rule.** Suppose $p,q\le0.55$ and $u,v\le0.002$. Then $b\le0.58$ since $\sqrt{0.55p}+\sqrt{0.002(1-p)}$ is increasing up to $p=0.55$ and has value $0.58$ there. Also $r<0.05$. Hence $\Delta>5\omega/3$ since the right side of the bound is at most $1/4<\cos(5\pi/12)$, or $\Delta T\ge\pi$ already.

For 5,000 independent identical preparations per schedule, flag conflict with **commuting probes and $\Delta\le5\omega/3$ together** if both first counts are at most 2,625 and the last two counts are zero. One-sided Hoeffding bounds for the first two, and the probability of observing no events for the others, bound the false flag probability by

$$
2e^{-2(5000)(0.025)^2}+2e^{-5000(0.002)}<0.004 .
$$

For the ideal response the probability of missing the flag is at most the first term, below $0.00387$. The actual waits must be $0,T,2T$ and the future schedule must have no effect on the first preparation. The conclusion does not distinguish high bandwidth from incompatibility without a separate upper limit on the bandwidth. Nor does it exclude arbitrary time-dependent controllers, uncounted side information or nonrepeatable first readings.

## 6. Scope of the result

The dimension and spectral thresholds are necessary for this particular commuting explanation. They are attained without constraining the energy or information cost of resetting after a measurement. The model permits that reset to consume resources. The result imposes an additional cost on imitating the motion even between the resets. For the exceptional axes the dimension gap survives while the spectral gap between the two models disappears.

The [script](minimal.py) checks the label identities and a finite grid of integer axes, evolves both exact constructions directly as complex matrices, and checks numerical margins for the finite test. General optimality and agreement for unbounded history lengths follow from the written arguments. No physical data, independent peer review or machine proof are claimed.
