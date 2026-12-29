# Can equilibrium tell a local observer which way energy runs?

**Daniel John Murray · Bounded Observer · R391 · Written proofs and synthetic tests**

[Tracial ambiguity](../Draft-R390/Range.md) · [Oriented contact](../Draft-R390/Permanent.md) · [Calculation](heat.py) · [Output](heat.txt)

Two observers could agree on every recorded exchange sign and disagree about which state has the lowest energy. Can they settle the question without installing a contact whose energy sign they already know?

**Yes, if they can prepare a suitable passive state.** At a qubit with one isotropic bond, compare the chances of seeing plus then minus and minus then plus. For any finite positive temperature in the field-free isotropic tree of R390, the larger chance at short waits determines the sign of the bond. The observer touches just one end, needs no time unit and never sets a spin direction.

A separate spectral test can recover the populations of an entire finite system from one local instrument under explicit visibility conditions. It tests whether a single temperature relates the probabilities to the motion. A passive state can fail this test.

**Stationarity by itself leaves the ambiguity intact.** The extra physical input in the first result is a constraint on which local operations can lower the energy. Nothing here establishes an absolute direction of time.

## 1. One bit twice

Use two independent copies of a finite system in the same state $\rho$. Let $F$ exchange the copies at site $a$. Read the sign with projectors $P_\pm=(I\pm F)/2$, let both copies evolve freely for the same wait $t$, then read it again. With $G=H\otimes I+I\otimes H$ and $R=\rho\otimes\rho$, the **joint** probabilities are
$$
p_{ij}(t)=\mathrm{Tr}(P_j e^{-itG}P_i R P_i e^{itG}).
$$
They are fractions of all trials. Conditioning on the first sign would change the test. This experiment requires fresh preparations, trusted projective updates, an ordered record and a timing protocol. The first reading can disturb equilibrium.

Suppose that, in suitable local frames,
$$
H=gQ_{ab}+I_a\otimes B,\qquad Q=X\otimes X+Y\otimes Y+Z\otimes Z,\qquad g\ne0.
$$
The neighbour $b$ can be hidden, and $B$ may act arbitrarily on the remaining sites including $b$. Apply the following two conditions.

1. The leaf $a$ is unpolarized. This is observable since the first sign has mean $`\mathrm{Tr}\,\rho_a^2`$, which equals $1/2$ precisely then.
2. Every unitary on $a$ alone leaves the mean energy unchanged or raises it. At least one raises it. This local passivity condition is an assumption about the preparation relative to the actual $H$. The observer need not be able to perform these unitaries.

Then

```math
\boxed{\mathrm{sign}\big[p_{+-}(t)-p_{-+}(t)\big]=\mathrm{sign}\,g}
\qquad\text{for all sufficiently small }t>0. \tag{1}
```

Stationarity is optional in this local theorem. The conclusion persists upon averaging over positive waits confined to that interval and sampled independently of the first sign.

For a Gibbs state $\rho=e^{-\beta H}/Z$ with $0<\beta<\infty$, every unitary $U$ has energy cost $D(U\rho U^\dagger\Vert\rho)/\beta$, by inserting $\log\rho=-\beta H-\log Z$ into quantum relative entropy. This is strictly positive when $U$ changes the state. Some local rotation changes the bond and hence the Gibbs state. In the field-free isotropic tree, remove the bond rotations by choosing site frames along the tree. Global spin rotations then enforce the first condition too. Both hypotheses therefore follow in that model. A single such leaf resolves the common reversal in the cases where [R390](../Draft-R390/Range.md) reconstructs everything else. Tracial runs and passive runs must use the same dynamics.

## 2. Proof of the local test

Write $T_{ij}=\langle\sigma_i^a\sigma_j^b\rangle$. An infinitesimal rotation of $a$ in either direction has zero first-order energy cost. Thus $\mathrm{Tr}(AT)=0$ for every real skew matrix $A$, so $T$ is symmetric. A common rotation of $a,b$ diagonalizes it while preserving $Q$ and the readings. The reduced state has the form
$$
\rho_{ab}=D+I\otimes(y\cdot\sigma)/4.
$$
Here $D$ is diagonal in the Bell basis, with entries $r_0,r_1,r_2,r_3$ summing to one. This follows from the simultaneous Bell diagonalization of $X X,Y Y,Z Z$. Write $|s\rangle$ for the singlet, the first basis vector. The others can be taken as $(\sigma_j\otimes I)|s\rangle$. The vector $y$ is the polarization of $b$.

Since $Q=I-4|s\rangle\langle s|$, a local Pauli rotation interchanging singlet and Bell label $j$ costs $4g(r_0-r_j)$. Thus $r_0$ is a largest entry for $g>0$ and a smallest for $g<0$. Equality of all four would give $T=0$ and zero cost for every rotation, excluded by hypothesis.

Set $A=P_-^a$, $C=P_-^b$ for singlet projectors between replicas, and $M=Q_{ab}+Q_{a'b'}$ with primes denoting the second copy. The first-order transition amplitude comes entirely from $gM$, since the rest commutes with the measured sign. Put
$$
v=|s\rangle_{aa'}|s\rangle_{bb'},\qquad w=Q_{ab}v .
$$
The two transition operators obey

```math
\begin{aligned}
(I-A)M A M(I-A)&=4(I-A)C+4|w\rangle\langle w|,\\
A M(I-A)M A&=4 A+8 A C .
\end{aligned}
```

Indeed the off-diagonal part of $M$ for this reading is $(\sigma_a-\sigma_{a'})\cdot(\sigma_b-\sigma_{b'})/2$. Each single-axis difference maps the singlet to twice the corresponding triplet, and reverses that map while annihilating the other two triplets. The resulting map from $A$ to $I-A$ sends $v$ to $2w$ and the three singlet–triplet vectors to twice the corresponding triplet–singlet vectors. The [integer calculation](heat.py) checks both identities.

To contract the formulas, write $\tilde\rho=(Y\otimes Y)\rho_{ab}^{\mathsf T}(Y\otimes Y)=D-I\otimes(y\cdot\sigma)/4$. Contraction against $v$ gives $\langle v|R|v\rangle=\mathrm{Tr}(\rho_{ab}\tilde\rho)/4$ after tracing out the other sites. Against $w$ it gives $\mathrm{Tr}(Q\rho_{ab}Q\tilde\rho)/4$. Their trace difference uses

```math
\mathrm{Tr}(Q\rho_{ab}Q\tilde\rho)-\mathrm{Tr}(\rho_{ab}\tilde\rho)
=8r_0^2+\|y\|^2/2,
```

by expanding $Q=I-4|s\rangle\langle s|$. Also $\langle A\rangle=1/4$, $`\langle C\rangle=(1-\|y\|^2)/4`$. Hence

```math
\begin{aligned}
\lim_{t\to0}p_{+-}(t)/(gt)^2&=1+8r_0^2-\|y\|^2/2,\\
\lim_{t\to0}p_{-+}(t)/(gt)^2&=1+2\sum_j r_j^2-\|y\|^2/2.
\end{aligned} \tag{2}
```

If $r_0$ is largest, then $r_0>1/4$ and $\sum r_j^2\le r_0<4r_0^2$. If smallest, $r_0<1/4$ and $\sum r_j^2\ge1/4>4r_0^2$. The hidden neighbour's polarization cancels. This proves (1).

**A finite check.** The limiting sign uses no absolute time unit. Certifying a particular finite wait requires an independent short-wait guarantee, for example the following bound. For $`\|G\|\le L`$ after any scalar shift, the amplitude error after the linear term is at most $(Lt)^2/2$. Thus either joint probability differs from its quadratic term by at most $(Lt)^3+(Lt)^4/4$. If the observed difference exceeds twice this bound in magnitude plus a bound on statistical error, its sign certifies the leading sign under the hypotheses. The actual coefficient can approach zero as the temperature rises.

## 3. A dimer with exactly matching static records

For $H=gQ$, put $c=\langle Q\rangle$. Its Gibbs state is $(I+cQ/3)/4$, with $`-3<c<1`$ and $\beta g=\frac14\log[3(1-c)/(3+c)]$. The cases below both have positive temperature. Each site always has first-sign mean $1/2$.

| $c$ | $g$ | Simultaneous mean of $F_a F_b$ | $p_{+-}$ at $\lvert g\rvert t=\pi/8$ | $p_{-+}$ |
|---:|---:|---:|---:|---:|
| $-1/2$ | $+1$ | $13/48$ | $137/768$ | $109/768$ |
| $+1/2$ | $-1$ | $13/48$ | $89/768$ | $109/768$ |

The coincidence extends to any number of copies and any sequence of separate local exchange signs with zero intervening motion. Transpose every copy at $b$ and conjugate there by $Y$. This sends $c$ to $-c$. For a fixed outcome branch, the effect factors into local effects, each a real symmetric matrix because the local projectors are real. Each also commutes with a common basis change across its copies. The partial transpose and conjugation therefore preserve every branch probability. Free motion between readings breaks that argument.

For an isotropic reduced pair even on a larger network, (2) gives
$$
\lim_{t\to0}\frac{p_{+-}(t)}{p_{-+}(t)}
=\frac{9-6c+3c^2}{9+c^2}.
$$
Its derivative is $6(c^2+6c-9)/(9+c^2)^2<0$ throughout $[-3,1]$. Thus the joint counts alone recover the local correlation. The dimer formula for $\beta g$ need not hold after coupling to other sites.

## 4. A local test of a common thermal time

Now take **any** finite $H$ known up to reversal, an additive constant and a choice of rate unit. In one representative write its distinct levels as $E_i$ with projectors $\Pi_i$. Suppose the stationary state is scalar on each eigenspace,

```math
\rho=\sum_i h_i\Pi_i,\qquad \sum_i h_i\mathrm{rank}\,\Pi_i=1.
```

This is stronger than stationarity in the presence of degeneracies. The $h_i$ are populations per eigenvector. Use the same exchange instrument and waits on the unknown state and on a tracial calibration with single-copy dimension $d$. This fit needs the dimensionless products of candidate gaps and wait durations to be calibrated. Relative durations alone can leave an unknown overall rate and frequency aliases.

Call a pair $i,j$ with $`E_i<E_j`$ **visible** here if

* the only representation of $2(E_j-E_i)$ as $E_m+E_n-E_r-E_s$ has $m=n=j$ and $r=s=i$,
* the tracial cosine coefficient at that frequency in the mean product of the two signs is nonzero.

Let $A_{ij}$ and $A^0_{ij}$ denote the two cosine coefficients, with superscript zero for the calibration. Then
$$
\boxed{b_{ij}:=\frac{2}{d^2}\frac{A_{ij}}{A^0_{ij}}=h_i^2+h_j^2.} \tag{3}
$$
Indeed the mean product is $`\mathrm{Re}\,\mathrm{Tr}(R e^{itG}F e^{-itG}F)`$ by summing the four projective branches. Insert the spectral projectors. The isolated coefficient is $`(h_i^2+h_j^2)\|(\Pi_i\otimes\Pi_i)F(\Pi_j\otimes\Pi_j)\|_{\rm HS}^2`$. The calibration replaces the parenthesis by $2/d^2$. Reversing the representative preserves the cosine and the pair. Distinct known cosine frequencies are linearly independent, for example by their even derivatives at zero, so sufficiently many suitable finite waits determine their coefficients in exact data.

Two consequences give different levels of inference.

**With a Gibbs premise**, two visible pairs $ij,jk$ in increasing energy order suffice. Write $h_i=e^{-\theta E_i}/Z$ in the chosen rate unit. Then
$$
\frac{b_{ij}}{b_{jk}}
=\frac{1+e^{2\theta(E_j-E_i)}}{1+e^{-2\theta(E_k-E_j)}}.
$$
This ranges strictly increasingly from zero to infinity. It recovers the signed inverse temperature $\theta$ in this convention. The comparison to one fixes its sign. A positive physical temperature selects which Hamiltonian orientation is consistent.

**Without a Gibbs premise**, form a graph on energy levels with the visible pairs as edges. If every component contains an odd cycle, (3) uniquely recovers every $h_i$. Indeed differences of two solutions for $h_i^2$ change sign on every edge, hence vanish around any odd cycle and then throughout the component. Take nonnegative roots and check normalization. This is sufficient. A bipartite component leaves a free alternating direction in the linear equations, which additional data might remove.

For a full-rank recovered state, compute all adjacent slopes $-(\log h_j-\log h_i)/(E_j-E_i)$. Equality to one common number $\theta$ is necessary and sufficient for

```math
K=-\log\rho=\theta H+\log Z\, I .
```

Only then does the state-defined evolution $e^{isK}X e^{-isK}$ coincide with the specified Heisenberg evolution at $t=\theta s$ for every observable, up to the choice of representative. This uses the displayed convention for the sign of the generator. It gives a relative calibration. An independent energy or time unit remains free. The test can reject a common thermal time within this apparatus class even when the populations are ordered passively.

**Example.** For $H=Q_{12}+2Q_{23}$ the three levels are $-3-2\sqrt3,-3+2\sqrt3,3$ with multiplicities $2,2,4$. Read site 1 alone. The [calculation](heat.py) propagates the four projective probabilities at 64 waits and fits their mean products. All three pairs pass the visibility test in the calculation. The smallest tracial coefficient is about $0.0003324$, a warning for experiments.

The calibration coefficients can also be found exactly. In the sector with one down spin the Hamiltonian has rows $(1,2,0),(2,-3,4),(0,4,-1)$. The squared first coordinates of its three normalized eigenvectors are $q=((2-\sqrt3)/6,(2+\sqrt3)/6,1/3)$, using the symmetric eigenvector, normalization and the first diagonal entry. Here $Z_1=I-2|1\rangle\langle1|$. Including the opposite magnetization sector gives $\mathrm{Tr}(\Pi_i Z_1\Pi_j Z_1)=8q_i q_j$ for distinct levels. Rotational invariance makes the corresponding three-axis tensor a scalar times the identity. Expanding $F=(I+\sum_a\sigma_a\otimes\sigma_a)/2$ gives $A^0_{ij}=3(q_i q_j)^2/2$. Thus the three coefficients in order 12, 13, 23 are
$$
\frac1{864},\qquad \frac{7-4\sqrt3}{216},\qquad \frac{7+4\sqrt3}{216}.
$$
All are positive. The adjacent gaps $4\sqrt3$ and $6-2\sqrt3$ are rationally independent, so every doubled gap here is isolated in the required sense.

| Synthetic input | Inferred $h_1,h_2,h_3$ | Two adjacent slopes |
|---|---|---|
| Gibbs in the chosen orientation | $0.322278,\ 0.080622,\ 0.048550$ | $0.200000,\ 0.200000$ |
| Gibbs in the reverse orientation | $0.027362,\ 0.109377,\ 0.181631$ | $-0.200000,\ -0.200000$ |
| Passive, unequal slopes | $0.23,\ 0.17,\ 0.05$ | $0.043630,\ 0.482581$ |

The last state is passive since the highest populations already occupy the lowest energies. A unitary mixes the populations by a doubly stochastic matrix, which cannot lower this ordered mean. The disagreement is visible in exact probabilities. Near-collisions of lines, low populations and weak coefficients could make the inverse unusable in finite data.

## 5. What supplies the direction?

For any stationary pair $(H,\rho)$ the pair $(-\overline H,\overline\rho)$ is stationary too. With real exchange projectors every branch of every forward experiment is complex conjugated and all probabilities agree. Even the dimer above has this ambiguity if one keeps the same state on reversing $g$. That alternative is then population-inverted. Allowing signed temperatures freely preserves it. Passivity excludes the inverted explanation when the local test is strict.

Stationarity of the source also differs from stationarity of an entire experiment. If the first sign commutes with $R$ and $R$ commutes with $G$, its nonselective measurement leaves $R$ unchanged. Both sign marginals agree and $p_{+-}=p_{-+}$ at every wait. The signal in (1) depends on actual disturbance. Its interpretation concerns the ordering of energy levels, with no deduction of entropy production or a cosmological arrow. The origin of reliable copies, records and the passive supply remains open.

Related work includes [Pusz and Woronowicz on passivity](https://doi.org/10.1007/BF01614224), [Connes and Rovelli on the thermal time hypothesis](https://arxiv.org/abs/gr-qc/9406019) and [Islam and collaborators on two-copy purity measurements](https://arxiv.org/abs/1509.01160). Within the programme compare [R373 on a returning controller](../Draft-R373/Heat.md), [R376 on compatible signs](../Draft-R376/Stationary.md), [R377 on reversal conventions](../Draft-R377/Thermo.md) and [R378 on memory disturbance](../Draft-R378/Quantum.md). No priority, physical confirmation or formal verification is claimed here.
