# One weak contact can read the shared action

**Daniel John Murray · Bounded Observer R397 · Static measurement theorem · 30 December 2026**

[Required records](Pair.md) · [Classification](Classes.md) · [Numerical tests](meter.py) · [Log](meter.txt) · [A three-state meter](Three.md)

The physical aim is to read a property of the dynamics from a single continuing system. To do that here we can dispense with the three scheduled contacts, an internal program and repeated state preparation. Attach one initially prepared register through the sum of the two questions. Leave the unknown generator running. Read the register once. Its dimension, duration and coupling can be specified before learning the unknown parameter.

This theorem assumes that the identities in [Pair](Pair.md) hold. It does not certify them from the same reading. It requires access to the question signs as interaction terms, one launch, a choice of inspection window, and a final measurement on the register. The coupling is constant throughout.

## 1. The invariant in the average motion

Write $V=Q_1+Q_2$. In the absence of the register put $V(t)=e^{itH}Ve^{-itH}$ and

```math
 \bar V=\frac1{2\tau}\int_0^{2\tau}V(t)\,dt
       =V-\tfrac18[H,[H,V]] .
```

The second equality uses only the support at frequencies $0,\pm2\sqrt2$ established in Pair. The average commutes with $H$. Our main identity is
$$
 \boxed{P=I-(\bar V^2-I)^2.} \tag{1}
$$
Thus measuring an eigenvalue $x$ of the average determines the central value $p=1-(x^2-1)^2$. Every possible outcome within one sector gives the same answer. There is no need to know which energy eigenstate was occupied, to prepare such an eigenstate or to determine a trace by repeated sampling.

**Proof.** On an endpoint block $p=0$ the two time averages are commuting signs divided by $\sqrt2$. On the block $p=1$ they are anticommuting signs divided by $\sqrt2$. This follows by substituting the endpoint generators from [Classes](Classes.md). Consequently $\bar V^2-I$ squares to $I$ or zero respectively.

In the interior row write $v=\pm1$, $c^2=1-p$, $s^2=p$. Use $XZ$ for $X_1 Z_2$ and similarly for the first two coordinates. Substitution in the double commutator and multiplication give
$$
 \bar V^2-I=\tfrac c2(c A+B X_3+s C Y_3),\qquad
 A=ZZ+vXX,\quad B=XZ+vZX,\quad C=vXZ-ZX.
$$
For example twice the individual average for question 1 is $Z_1+X_1(cX_3+s Y_2 Z_3)$. For question 2 it is $Z_2+R X_2(cX_3 v-sY_1 Z_3)R^\dagger$ with the rotation $R$ of Classes. Now $A$ anticommutes with both $B,C$ and $B$ commutes with $C$. Also $A^2=C^2=2(I-vYY)$ and $B^2=2(I+vYY)$. Squaring the display proves (1). [Meter.lean](Meter.lean) checks the Pauli square and scalar decoding given the stated expression for the averaged square. The calculation applies separately on every block and arbitrary multiplicities. In particular $`\|\bar V\|\le\sqrt2`$.

## 2. A finite error bound without a hidden energy scale

Choose a Hermitian register operator $D$ and nominal duration $T$. Install
$$
 \mathcal H=H\otimes I+ V\otimes D/T.
$$
The entries of $D$ are chosen by the observer and do not depend on the entries of $H$. Put $`b=\|D\|`$. Uniformly over all source states and dimensions, including arbitrary spectator entanglement, the interaction-picture evolution at $T$ differs in operator norm from $e^{-i\bar V\otimes D}$ by at most
$$
 e(T)=\frac{b+(2+\sqrt2)b^2}{T}. \tag{2}
$$
It is safe to bound the difference in every event probability by this quantity. For pure states the trace distance is bounded by the norm of the vector difference, and one may purify mixed states. At inspection time $T+\Delta$ the bound increases by at most $2b|\Delta|/T$ since the interaction-picture generator has norm at most $2b/T$. Free evolution of the source at the end cannot affect a register-only statistic.

**Proof.** In the frame of $H$, each eigenvalue $d$ of $D$ gives a source propagator $U'(t)=-i\lambda V(t)U(t)$ with $\lambda=d/T$. The primitive

```math
 A(t)=\int_0^t(V(r)-\bar V)\,dr
```

has norm at most one. Indeed for each question the oscillating part is the sum of cosine and sine times anticommuting signs divided by $\sqrt2$, by (3) of Pair. Integration gives norm at most $`2/(\sqrt2\,\omega)=1/2`$ per question. The constant part is removed exactly. In the Duhamel integral

```math
 -i\lambda\int_0^T e^{-i\lambda(T-t)\bar V} A'(t) U(t)\,dt
```

integrate by parts. The endpoint costs $|\lambda|$ and differentiating the two unitaries costs at most $\lambda^2 T(\sqrt2+2)$. Take the maximum over the register spectrum. If $T$ is a whole number of periods the endpoint term vanishes.

The lack of a bound on all energies is specific to the measured harmonic support. A large term commuting with everything in the interface has no effect here. The [clock construction](Clock.md) gives an obstruction for general uncontrolled drifts. There is no contradiction.

## 3. A single read to any specified resolution

Choose an odd register dimension $M=2m+1$. Its basis labels are $j=-m,\ldots,m$. Prepare the uniform coherent superposition, take $D|j\rangle=(\pi j/2)|j\rangle$, and measure with bras
$$
 \langle f_k|=M^{-1/2}\sum_j e^{2\pi i j k/M}\langle j|,\qquad -m\le k\le m.
$$
Clip $4k/M$ to $[-\sqrt2,\sqrt2]$ to obtain $\hat x$. Report
$$
 \hat p=1-(\hat x^2-1)^2.
$$
This list of answers can be precomputed. The register measurement returns one of $M$ labels. The calculation does not supply the work needed to construct the register or read the labels.

For $0<\epsilon<1$ put $a=M\epsilon/24$. When $a>1$,
$$
 \boxed{\Pr(|\hat p-p|>\epsilon)
 \ \le\ \frac{1}{2(a-1)}+e(T)+\frac{2b|\Delta|}{T}.} \tag{3}
$$
Indeed for each eigenvalue $x$ the ideal output distribution is
$$
 \frac1{M^2}\left|\sum_{j=-m}^m
 e^{2\pi i j(k/M-x/4)}\right|^2.
$$
If the circular distance $r$ from $k$ to $Mx/4$ in grid steps is positive, the geometric sum bounds this by $1/(4r^2)$ since $\sin(\pi r/M)\ge2r/M$ up to the half circle. Summing both tails beyond $a$ costs at most $\tfrac12\sum_{l\ge0}(a+l)^{-2}\le1/[2(a-1)]$. On the complement no wrap is possible since $\sqrt2/4+1/24<1/2$. Clipping cannot increase the distance from $x$. The derivative of $1-(x^2-1)^2$ has magnitude at most $4\sqrt2<6$ on the interval, so the remaining parameter error is at most $\epsilon$. The source may be coherent across eigenvalues. Tracing it out gives the same register probabilities as a mixture of their distributions. Finally apply (2).

For example to obtain failure probability at most $\delta\in(0,1)$ choose $a\ge1+3/(2\delta)$, $T\ge3[b+(2+\sqrt2)b^2]/\delta$ and $|\Delta|\le\delta T/(6b)$. The contact norm is at most $2b/T$. It can be made arbitrarily small at fixed accuracy by increasing the duration. Its integrated strength does not then vanish. A clock error proportional to the required precision and an initially coherent, uncorrelated meter remain real costs.

**What the one read refers to.** If $P=pI$ on the occupied space the bound concerns that one parameter for every source state. In a direct sum it concerns the spectral sector sampled with its initial Born weight. The exact interaction commutes with $P\otimes I$, and the same bound holds within each sector. One reading cannot recover an unknown distribution over sectors. The meter may change other aspects of the state, including coherences. This is not arbitrary quantum-state reconstruction.

## 4. Necessary resources

For fixed failure tolerance below one half, the number of meter dimensions needed to read a continuous value has order at least $1/\epsilon$. Pick $\lfloor1/(3\epsilon)\rfloor+1$ parameters separated by $3\epsilon$ using the family in [Family](Family.md). Their success events are disjoint. On a meter of dimension $M$, each success probability is at most the trace of its associated measurement effect. The sum of the effects is at most identity. Thus $M$ is at least the number of chosen parameters times $1-\delta$, regardless of the interaction used. This counts the whole retained register, including any side information used to decode. Equation (3) attains this dimension order at fixed confidence.

There is also a time lower bound when only $H(p)$ in the joint generator changes between models and the preparations and readout are common. Use $p_\pm=1/2\pm2\epsilon$ for $0<\epsilon\le1/8$. Throughout this interval of parameters the two square-root coefficients in Family have derivative magnitude at most one. Each multiplies a sum of two signs. Thus $`\|H(p_+)-H(p_-)\|\le16\epsilon`$. Duhamel's inequality bounds the output trace distance by $16T\epsilon$. Disjoint success events require it to be at least $1-2\delta$, hence $T\ge(1-2\delta)/(16\epsilon)$. The sufficient time in (3) has order $\epsilon^{-2}$ at fixed confidence. The optimal duration for this interface is unresolved.

For the **ideal averaged phase interaction** itself the action $b$ must also grow at least as $1/\epsilon$ in a uniform unknown-state guarantee. At $p_\pm$ choose inputs with $x(p)=+\sqrt{1+\sqrt{1-p}}$. These eigenvalues occur in the interior family. Indeed $\bar V^2-I$ is traceless there with eigenvalues $\pm c$, and both $`\mathrm{Tr}\,\bar V`$ and $`\mathrm{Tr}\,\bar V^3`$ vanish, by the displayed Pauli expansions for $\bar V$ and $\bar V^2-I$. Thus the two distinct absolute values each have balanced signs. Since $|x'|\le1$ on this range, the distance of the two ideal output register states is at most $4b\epsilon$ by the same unitary perturbation estimate. Uniform successful decoding implies $4b\epsilon\ge1-2\delta$. This argument is restricted to that averaged interaction and register-only decoding.

## 5. Scope

Weak coupling to a quantum pointer has a long history. See, for example, [Aharonov and Vaidman on protective measurements](https://arxiv.org/abs/hep-th/9304147). Here the measured value is a function of a time-averaged operator that is constant on each classified block. We assume no protection or knowledge of a particular input vector. The key physical restriction is access to both question signs through the same linear coupling. [Family](Family.md) proves that either one alone, together with its allowed drives, is insufficient for the full family.

The [simulation](meter.txt) compares exact constant generators with the average approximation and tests the worst source-state error within example blocks. The estimates are written mathematics. There has been no experimental validation. The recorded digits concern this finite model and its clock convention.

**Finite settings can hide bad parameters.** At $M=401$ and $T=20000\pi$, the largest computed probability of error greater than 0.10 over eleven selected blocks was 0.020394. At the omitted value $p=0.36$ it reached 0.100901. The separate continuum calculation for the ideal Fourier response excludes the finite coupling error. These examples should not replace the uniform proof (3).
