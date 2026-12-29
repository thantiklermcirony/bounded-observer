# How many clocks are present?

**Daniel John Murray · R393 · Written mathematical results for review**

[Numerical checks](infer.py) · [Output](infer.txt) · [Calibration](../Draft-R392/Network.md) · [Earlier clock test](../Draft-R392/Ticks.md)

Suppose 1,024 labelled clocks have perfect local rotation curves at every delay. Even the correlations between different labels vanish at every delay. An experiment that reads one label, touches another, then returns to the first fails at most **0.03666%** of the time for any chosen pair.

The observer could still be looking at a device with fewer than **669 bits of log dimension**. In the explicit example below, writing across the whole array and returning to a randomly chosen entry reveals an **18.75%** failure rate.

There are four different statements to establish.

1. With exact compatibility across labels, a reading halfway to a quarter turn forces a sharp lower bound on the number of quantum factors. This survives approximate rotation data.
2. With imperfect compatibility, the accuracy required of pair tests depends critically on the number of labels. The critical order for inferring nearly one bit per label is $1/n$.
3. A longer sequence tests whether entries retain separate records. It gives an entropy guarantee with a tolerance independent of the number of labels, under the same calibration assumptions.
4. Section 7 gives the sharp joint price and spectral range for approximate compatibility and approximate rotations. To force an extensive thermal price in this model, **both** error tolerances must shrink exponentially. Even nearly perfect retention of separately readable records can coexist with a sublinear price.

The number of factors, the entropy of a state and the dimension of an apparatus mean different things. We keep them separate throughout.

## 1. What the observer can ask

Use one unknown finite carrier of dimension $d$, with $n$ labelled pairs of binary questions $X_i,Z_i$. Assume immediate repeatability, a common faithful state $\rho$ restored by each unread instrument and a stationary free wait $U_t=e^{-itH}$ with $[H,\rho]=0$. All persistent memory involved in replies belongs to this carrier. Each question is implemented by the same instrument throughout. The apparatus receives no hidden message reporting the previous outcomes or future test choices. An independent observer may record answers. These assumptions on the hidden state are substantive. [R392](../Draft-R392/History.md) gives one route to them under additional conditions.

By the [repeatability argument](../Draft-R391/Rigidity.md), each question $P$ is a Hermitian sign commuting with $\rho$. Its outcome projections are $P_\pm=(I\pm P)/2$, the unnormalized outputs on $\rho$ are $P_\pm\rho$, and each Kraus operator for branch $s$ satisfies $K=P_s K P_s$. The operators within an outcome space may act nontrivially. No tensor assignment is made. We specify explicitly when questions belonging to different labels are required to commute.

Write $\alpha_t(P)=U_t^\dagger P U_t$ and $`K_{PQ}(t)=\mathrm{Tr}\,\rho P\alpha_t(Q)`$ for the mean product of the two answers. For one label suppress $i$ and define its rotation score at prescribed angle $\theta$ and wait $t$ by

$$
 F(t,\theta)=\frac12\big[\cos\theta(K_{XX}+K_{ZZ})
                  +\sin\theta(K_{XZ}-K_{ZX})\big].
$$

All four correlations refer to the same wait. An ideal clock of angular speed $\omega$ scores one at $\theta=\omega t$. At the designated midpoint take $\theta=\pi/4$ and write $F_i$ for its score and $\delta_i=1-F_i$. This is the temporal CHSH combination in a normalization with maximum one. Related two-time correlation bounds appear in [Fritz](https://arxiv.org/abs/1005.3421). We use a fixed wait and the same two calibrated questions before and after it.

Set $`D_i=\{X_i,Z_i\}/2`$ and $f(x)=(\sqrt{1-x}+\sqrt{1+x})/2$. The Hermitian contraction $D_i$ commutes with both questions of its own label. A useful bound valid with **no compatibility premise across labels** is

```math
 F(t,\theta)\le \mathrm{Tr}\,\rho f(\sin(2\theta)D_i),
 \qquad \mathrm{Tr}\,\rho D_i^2\le 8\delta_i. \tag{1}
```

Indeed put $A=\cos\theta X-\sin\theta Z$ and $B=\sin\theta X+\cos\theta Z$. In the score, $`\mathrm{Tr}\,\rho A\alpha_t(X)\le\mathrm{Tr}\,\rho|A|`$ by diagonalizing $\rho,A$ together. The same applies to $B,\alpha_t(Z)$. Their absolute values are the two square roots in (1). At the midpoint $f(x)^2=(1+\sqrt{1-x^2})/2$ gives $1-f(x)\ge x^2/8$. A perfect quarter turn by itself gives no such control.

Throughout, $`S_{\rm bits}(\rho)=-\mathrm{Tr}\,\rho\log_2\rho`$ denotes **von Neumann entropy in bits**. Write $h$ for binary entropy in bits.

**Using a time window instead of the midpoint.** For the [window in the energy analysis](Layers.md) set $\theta=2gt$ with $g,T>0$. Write $\epsilon_i$ for the average of $1-F(t,2gt)$ over $[0,T]$. In the conclusions (2)–(5) one may replace the midpoint deficit $\delta_i$ by

```math
 \frac{a}{c_T}\epsilon_i,\qquad a=1-1/\sqrt2,\qquad
 c_T=\frac1T\int_0^T [1-\max(|\cos(2gt)|,|\sin(2gt)|)]\,dt>0.
```

To prove this write $b(x)=1-f(x)$. By the binomial series $b$ is a sum of even positive powers with positive coefficients. For $`0<x\le1`$ and $0\le y\le1$, $b(xy)/b(x)$ is a weighted mean of the decreasing sequence $y^{2j}$. Increasing $x$ gives higher powers more relative weight, so the mean decreases. This follows for finite sums by pairing terms in a cross multiplication, and then by continuity and monotone convergence at the endpoint. Hence $b(xy)\ge b(x)b(y)/a$. Apply (1) with $x=|D_i|$, $y=|\sin(4gt)|$ and use $f(\sin(4gt))=\max(|\cos(2gt)|,|\sin(2gt)|)$. It follows that $`\mathrm{Tr}\,\rho b(D_i)\le a\epsilon_i/c_T`$, sufficient throughout the proofs. This conversion need not be sharp for a prescribed window average.

Stationarity of the wait may be dropped for these entropy and factor bounds, including the individual inequality (4). We retain it for telescoping products of time-translated signs. The practical trial numbers in section 2 use the actual midpoint design.

## 2. An experiment robust to accumulated overlap

Use the following sequence without inserted free waits.

* Read $X_1,Z_1,X_2,Z_2,\ldots,X_n,Z_n$. Keep the $Z$ answers as the string $B$.
* After the last answer choose $j$ uniformly and independently. Read $Z_j$ once more and compare with $B_j$.

Write $e$ for the mean probability of a mismatch and $\bar\delta$ for the mean midpoint deficit. Then

$$
 \boxed{\displaystyle
 \log_2 d\ \ge\ S_{\rm bits}(\rho)
 \ge n\left[1-\frac{4}{\ln 2}\bar\delta-h(e)\right].} \tag{2}
$$

This uses one order of the readback test in Fig. 2 of [Chao, Reichardt, Sutherland and Vidick, *Overlapping qubits*](https://arxiv.org/abs/1701.01062). The estimate here uses a common preserved calibration state, permits internal changes within a measured eigenspace and obtains the needed complementarity from the rotation scores. There is no compatibility assumption between different labels in (2).

**Why the string contains fresh information.** Condition on the entire history just after $X_i$ including its sign $x$. The resulting state $\sigma$ is supported on the $x$ space. Consequently $`\mathrm{Tr}\,\sigma Z_i=x\mathrm{Tr}\,\sigma D_i`$. The conditional entropy of the next answer is at least $`\mathrm{Tr}\,\sigma h((1+D_i)/2)`$ by concavity and sign symmetry. Ignoring the history restores $\rho$ at every step. Conditioning only on earlier $Z$ answers can increase entropy. Hence the chain rule gives

```math
 H(B)\ge\sum_i\mathrm{Tr}\,\rho h((1+D_i)/2)
 \ge n-\frac4{\ln 2}\sum_i\delta_i.
```

For the last bound put $|x|=\sin(2u)$ with $0\le u\le\pi/4$, so $f(x)=\cos u$. The derivative of $[1-h((1+\sin(2u))/2)]\ln 2$ with respect to $u$ is $2\cos(2u)\mathrm{arctanh}(\sin(2u))$. It is at most $4\sin u$ since $\mathrm{arctanh}(y)\le y/\sqrt{1-y^2}$ for $0\le y<1$ by differentiation. Integrate from zero and take the endpoint by continuity. This proves the scalar estimate used with (1).

**Why the apparatus must carry it.** Let $C$ be the quantum carrier just before the final choice. Its unconditional state is $\rho$. Denote the mismatch probability for entry $j$ by $e_j$. The ability to retrieve $B_j$ implies $H(B_j|C)\le h(e_j)$ by data processing and the binary error bound. The entropy chain rule and strong subadditivity give $H(B|C)\le\sum_j h(e_j)\le n h(e)$. Finally $I(B:C)\le S_{\rm bits}(\rho)$ since $B$ is classical. This is the random access coding argument of [Nayak](https://arxiv.org/abs/quant-ph/9904093), with the entropy of an internally generated string accounted for. It proves (2). If the last setting can consult the observer's notebook, the inference fails.

**A finite illustration.** Take independent repetitions from the same calibrated state. For each midpoint trial uniformly choose one label and one of $XX,ZZ,XZ,ZX$. Score success for equal answers except on $ZX$, where opposite answers win. Success probability is $(1+\bar F/\sqrt2)/2$. In the readback trials use fresh independent choices of $j$.

Require at least 255,000 successes in 300,000 midpoint trials and all 700 readbacks correct. If $\bar F\ge0.98$ and $e\le0.01$, (2) gives $S_{\rm bits}(\rho)/n\ge0.803791$. Under the null $S_{\rm bits}(\rho)\le0.8n$, at least one of these two conditions fails. For the midpoint failure case the probability of passing is at most $\exp[-600000(0.85-(1+0.98/\sqrt2)/2)^2]$ by the one-sided bounded-variable inequality. For the readback failure case it is at most $0.99^{700}$. The larger bound is below **0.09%**. For independent ideal qubits with projective updates the readback is certain. Their midpoint probability $(1+1/\sqrt2)/2$ gives a miss bound below **0.06%** by the same inequality. This design leaves the calibration, timing, isolated notebook and repeated preparation assumptions to be checked separately. It reports no observations.

## 3. Sharp factor count with exact compatibility

Now assume signs from different labels commute. The $D_i$ commute jointly and with all questions and $\rho$. In a simultaneous sector with values $x_i$, count the $k$ indices with $|x_i|<1$. For each such index the two signs

$$
 V_i=\frac{X_i-Z_i}{\sqrt{2-2x_i}},\qquad
 W_i=\frac{X_i+Z_i}{\sqrt{2+2x_i}}
$$

anticommute. Put $\widehat X_i=(V_i+W_i)/\sqrt2,\ \widehat Z_i=(W_i-V_i)/\sqrt2$. These are anticommuting Pauli axes. The two eigenvalue spaces of one are exchanged by the other, giving a factor $\mathbb C^2$. Iterating on the commutants gives $k$ factors and a spectator. On each sector the normalized state has the form $I/2^k\otimes\eta$. This decomposition is simultaneous for the signs. The free Hamiltonian may couple sectors.

When $|x_i|=1$, $Z_i=x_i X_i$. Call this a missing factor at $i$ and let $p_i$ be its total calibration probability. By (1), with $a=1-1/\sqrt2$,

$$
 p_i\le \delta_i/a,\qquad
 \boxed{\displaystyle\log_2 d\ge S_{\rm bits}(\rho)\ge
 \mathbb E_\rho k=n-\sum_i p_i\ge n-\sum_i\delta_i/a .} \tag{3}
$$

The entropy bound follows by averaging the sector contributions and retaining only the tracial factors. Some sector contains at least $\lceil n-\sum_i\delta_i/a\rceil$ factors. The probability that all labels in a fixed subset $J$ have factors is at least $1-\sum_{i\in J}p_i$. A small average deficit alone does not show that every label has a factor on the same sector.

**Rounding and motion.** With $`\|T\|_\rho^2=\mathrm{Tr}\,\rho T^\dagger T`$, use the above factors in a common isometric embedding $L$ into $n$ qubits and a spectator. In a missing sector refine by the corresponding $X_i$ eigenvalue $x=\pm1$ and insert a qubit in the eigenstate of $(\widehat X_i+x_i\widehat Z_i)/\sqrt2$ of sign $x$. Distinct sectors have orthogonal spectator tags. These inserted qubits serve only to compare operators. They do not count towards (3). For $P=X_i,Z_i$ the construction gives

```math
 \|LP-\widehat P L\|_\rho^2=2\mathrm{Tr}\,\rho(1-f(D_i))\le2\delta_i .
```

Indeed the inner product of each original axis with its rounded version on a regular sector is $f(x_i)$, by the displayed formulas for $V_i,W_i$. On a missing sector it is $1/\sqrt2$ by the inserted state.

For $`\widehat X(\theta)=\cos\theta\,\widehat X-\sin\theta\,\widehat Z`$ and $`\widehat Z(\theta)=\sin\theta\,\widehat X+\cos\theta\,\widehat Z`$ this implies

```math
 \left(\tfrac12\sum_{P=X_i,Z_i}
 \|L\alpha_t(P)-\widehat P(\theta)L\|_\rho^2\right)^{1/2}
 \le \sqrt{2(1-F(t,\theta))}+\sqrt{2\delta_i}. \tag{4}
```

Before rounding, the sum of squared errors divided by two is $2(1-F(t,\theta))$ by expansion, since $A^2+B^2=2I$. Rotation of the two component errors preserves their sum of squares. Apply the triangle inequality. For any product of time-translated signs the errors of the individual entries add by telescoping. The exact signs on the right preserve $\rho$ and the ideal signs on the left preserve norms. This controls observable words in the calibrated norm. It places no operator-norm bound on a small-population sector, and gives no guarantee that arbitrary conditional instruments behave as ideal sequential updates.

## 4. Why the coefficient in (3) survives every intermediate delay

To see sharpness, let $k$ labels be genuine rotating qubits in each sector, with the other $n-k$ labels sharing a finite device with commuting diagonal signs. Cycle the $k$ good positions through $n$ equally weighted sector choices. To remove cross-label correlations multiply both signs of label $i$ by $(-1)^{b\cdot v_i}$ for distinct binary words $v_i$ of length $m=\lceil\log_2 n\rceil$ and a common independent uniform $m$-bit register $b$, using binary inner products. All of this can be realized on a tracial state. The sign mask is constant during a run. Every correlation between distinct labels vanishes at every wait, and signs from distinct labels commute.

Use $N=4L_0$ positions, $L_0$ even, for the shared device. Its two diagonal signs have entries $X_j+\mathrm i Z_j=(1+\mathrm i)\mathrm i^{\lfloor j/L_0\rfloor}$. In the Fourier basis with wave functions $N^{-1/2}e^{2\pi\mathrm i p j/N}$ take energies $\omega p$ for $`0\le p<N`$. For $\theta=\omega t=2\pi r/N$ the state shifts by $r$ positions. At integer shifts $0\le r\le L_0$ the correlation entries are

$$
 K_{XX}=K_{ZZ}=1-r/L_0,\qquad K_{XZ}=-K_{ZX}=r/L_0 .
$$

Thus the quarter turn is exact and the midpoint scores $1/\sqrt2$. The straight line interpolation at $u=2\theta/\pi$ has score $(1-u)\cos\theta+u\sin\theta$ on the first quarter. Its minimum is $1/\sqrt2$ by symmetry and convexity. Its second derivative in $u$ is $\pi(\sin\theta+\cos\theta)$ minus $\pi^2/4$ times the score, which is positive. Other quarters follow by rotation.

For an arbitrary angle, the squared propagator entries give an average over integer shifts with weights $|N^{-1}\sum_{p=0}^{N-1}e^{\mathrm i p(2\pi r/N-\theta)}|^2$. At circular distance $z>0$ from $N\theta/(2\pi)$ the weight is at most $1/(4z^2)$ by the geometric sum and $\sin(\pi z/N)\ge 2z/N$. Hence the mean distance is at most $1+\tfrac12\sum_{j=1}^{N/2}1/j$, using at most two positions per unit shell. Each interpolated entry is $1/L_0$-Lipschitz in the displacement. The uniform score error is at most

$$
 b_{L_0}=\frac{\sqrt2}{L_0}\left(1+\frac12\sum_{j=1}^{N/2}\frac1j\right).
$$

With independent ideal rotations of the genuine qubits, each label therefore scores at least $1-(1-k/n)(a+b_{L_0})$ at every delay. At the midpoint its deficit is exactly $(1-k/n)a$. The complete log dimension is $k+\log_2 n+m+\log_2 N$. Take even $L_0$ increasing polynomially in $n$. Then the overhead is $o(n)$ and $b_{L_0}\to0$. This proves sharpness of the leading coefficient for a uniform score constraint in the large-system limit, including intermediate delays. Finite devices can fall slightly below the interpolation minimum between grid points. The example has energy range $(k+N-1)\omega$ for $\omega>0$ and the commuting part does not reproduce the instantaneous slope of an ideal clock.

## 5. Approximate pair tests without assuming compatibility

Return to arbitrary labels. Write $d(P,Q)$ for the probability of different outer answers in $P,Q,P$ starting from $\rho$, with no inserted free waits. This section takes $n\ge2$. Let $\bar d$ be the average over all ordered choices of $P,Q$ from distinct labels, including both axes at each label. Put

$$
 E_P=8\delta_i+2\sum_{Q\ {\rm outside}\ i}d(P,Q)
 \quad(P=X_i\ {\rm or}\ Z_i),\qquad
 g(u)=1-h(\min(u,1/2)).
$$

A robust bound on entropy is

$$
 \boxed{\displaystyle
 S_{\rm bits}(\rho)\ge\tfrac12\sum_P g(E_P)
 \ge n g(8\bar\delta+4(n-1)\bar d).} \tag{5}
$$

This guarantees $S_{\rm bits}(\rho)\ge n-o(n)$ when $\bar\delta=o(1)$ and $\bar d=o(1/n)$. The conclusion concerns the size of a state. We do not infer a tensor decomposition in this section.

**Outer disagreement bounds the commutator even for unknown updates.** Write $K$ for the Kraus operators of the middle question $Q$, each tagged with its branch $s$ and supported on $Q_s$. In section 1's model

```math
 4d(P,Q)=\sum_K\|[P,K]\|_\rho^2
 \ \ge\ \tfrac12\|[P,Q]\|_\rho^2. \tag{6}
```

For the equality, the two off-diagonal blocks relative to $P$ give precisely the two ways the final result can differ. For the inequality, resolve $[P,K]$ instead into blocks of $Q$. Keep the orthogonal off-diagonal blocks $Q_{-s}P K$ and $-K P Q_{-s}$. The sum of the first squared norms over all branches is $`\sum_s\|Q_{-s}P Q_s\|_\rho^2`$ by $\sum_{K\ {\rm in}\ s}K\rho K^\dagger=Q_s\rho$. The second sum equals the same expression by $\sum_{K\ {\rm in}\ s} K^\dagger K=Q_s$ and relabelling. Each is $`\|[P,Q]\|_\rho^2/4`$. This proves (6).

**A mathematical encoding.** Purify $\rho$ in its eigenbasis. For each of $2n$ independent random bits $b_Q$, apply $Q^{b_Q}$ to the left half in a fixed order, with product $W$. The conditional code states are pure. Their two marginals are $\rho$ and $\rho^\mathsf{T}$ since every sign commutes with $\rho$. Thus the entropy of their average is at most $2S_{\rm bits}(\rho)$. No physical access to a purification is required for this bound.

To decode the bit belonging to the other axis of label $i$, measure $P\otimes P^\mathsf{T}$, where $P$ is the first axis of the decoding pair. Its expected sign is $`\mathrm{Tr}\,\rho P W^\dagger P W`$. Multiply by the desired bit sign and average over all bits. On the Hilbert space with inner product $`\langle A,B\rangle_\rho=\mathrm{Tr}\,\rho A^\dagger B`$, the resulting bias is

```math
 \mathrm{Re}\,\langle P,\Pi_{2n}\cdots\Pi_1 P\rangle_\rho .
```

Indeed averaging each random conjugation gives the orthogonal projection $\Pi_Q(A)=(A\pm QAQ)/2$, with the minus sign for the decoded bit only. Number the projections in the order acting on $P$. The relation $[Q,\rho]=0$ makes the conjugations isometric involutions.

For a unit vector $v$ and successive projections $v_j=\Pi_j v_{j-1}$ starting from $v_0=v$, put $`b=\mathrm{Re}\,\langle v,v_{2n}\rangle`$. Telescoping, then Cauchy–Schwarz, gives

```math
 1-b\le
 \left(\sum_j\|(1-\Pi_j)v\|^2\right)^{1/2}
 \left(1-\|v_{2n}\|^2\right)^{1/2}.
```

Here each discarded vector is orthogonal to the range of its projection, and its squared norm is the drop in squared norm at that step. Since $`1-\|v_{2n}\|^2\le 2(1-b)`$, the bit error $(1-b)/2$ is bounded by the first sum. For $v=P$ the term from the decoded bit is $`\mathrm{Tr}\,\rho D_i^2`$. Its own-axis term is zero. Each remaining term is $`\|[P,Q]\|_\rho^2/4`$. Equations (1) and (6) give the claimed bound $E_P$.

The random access argument from section 2 now bounds the average code entropy below by $\sum_P g(E_P)$. A random guess is available if the error bound exceeds $1/2$. Division by two and convexity of $g$ prove (5).

## 6. How a smaller device fools the pair tests

Each construction uses a maximally mixed carrier, projective instruments, a finite hidden register fixed throughout a run, and $q$ qubits rotating independently under $H=-\omega\sum_{j=1}^q Y_j/2$. The register assigns every label $i$ a qubit $a_i$ and a sign $s_i$. The two questions read $s_i X_{a_i}$ and $s_i Z_{a_i}$, blockwise on the register. The register is included in the dimension count.

Every local curve is exactly ideal at every delay, including the instantaneous slope. For distinct labels assigned the same qubit the two-time correlations pick up $s_i s_j$. We choose the signs so this averages to zero on the collision event $a_i=a_j$. Otherwise the cross-correlations vanish on the tracial qubits. Outer disagreement for different labels testing opposite axes is $\Pr(a_i=a_j)/2$. It vanishes for like axes.

The readback trial is different. For each occupied qubit only the last recorded $Z$ survives. The next $X$ on the same qubit destroys all information about the previous $Z$. If $k$ distinct qubits were used, the conditional mismatch rate is $(n-k)/(2n)$.

**Failure at order $1/n$.** For even $n$, partition the complete graph of label pairs into $n-1$ perfect matchings. Concretely label the vertices $\infty$ and the residues modulo $n-1$. Matching $r$ contains $(\infty,r)$ and $(r-j,r+j)$ for $`1\le j<n/2`$. Every finite pair has a unique midpoint as the modulus is odd.

Choose a uniform matching and a uniform starting point in its cyclic list of $n/2$ edges. Take $l$ consecutive edges with $0\le l\le n/2$. Each selected pair shares one qubit, with all other labels using separate qubits. Take an independent sign mask of $m=\lceil\log_2 n\rceil$ bits as in section 4. Every pair collides with probability $2l/[n(n-1)]$. This gives

```math
 q=n-l,\qquad \log_2 d=n-l+m+\log_2\!\frac{n(n-1)}2,
 \qquad \max_{P,Q\ \text{distinct labels}}d(P,Q)=\frac{l}{n(n-1)},
 \qquad e=\frac{l}{2n}.
```

Taking $l=\lfloor c(n-1)\rfloor$ for any fixed $`0<c\le1/2`$ loses a fraction approaching $c$ of the log dimension while every individual pair error is at most $c/n$. This proves the critical order in (5) for an inference based only on upper tolerances for pair errors and local rotation deficits. In the opening example $n=1024$, $l=384$. The worst error applies to tests of **distinct** labels, as required for compatibility. Within each label the axes anticommute.

**A sublinear carrier.** A second example uses $q=2^r$ qubits. Use distinct $m$-bit words $v_i$ and a uniform hidden register of $m+r$ bits $u_0,\ldots,u_{m+r-1}$. For each label compute the binary sums

$$
 t_{i,j}=\sum_{a=0}^{m-1}u_{j+a}v_{i,a}\pmod 2,\qquad 0\le j\le r.
$$

Use the first $r$ sums as the index of the qubit and the last as the sign bit. For two distinct labels the $r+1$ differences are uniform independent bits. Indeed the first nonzero bit in $v_i-v_j$ gives a different leading pivot in each consecutive row of the binary linear map. Thus the collision probability is $1/q$, and the relative sign is unbiased even on collision. The worst pair error is $1/(2q)$ with $\log_2 d=q+m+r$ and energy range $q\omega$. With $q$ of order $\sqrt n$ the pair errors go to zero but the ratio $\log_2 d/n$ also goes to zero.

These examples concern observed probabilities in a calibrated state. Their commutators can be large in operator norm. The distinction is important when comparing with [earlier work on overlapping qubits](https://arxiv.org/abs/1701.01062).

## 7. How precise must the separation be to certify a physical price?

The entropy in (5) and the thermal price of a Hamiltonian have **different precision thresholds**. This section extends the [time window theorem](Layers.md) to imperfect compatibility. It also gives the sharp asymptotic energy range. Retain that paper's $g,T,\beta,G=\beta g,\epsilon,C,I(q),q_\alpha,R_G(\alpha)$, and write $W$ for the energy range. Drop both free-wait stationarity and cross-label commutation. Keep the repeatability and faithful common unread calibration conditions.

**Theorem.** For fixed positive $g,T,\beta$, suppose

$$
 \liminf -n^{-1}\log\epsilon_n\ge\alpha,\qquad
 \liminf -n^{-1}\log\bar d_n\ge\gamma,\qquad
 b=\min(\alpha,\gamma)\ge0 .
$$

Zero errors have exponent $+\infty$. Then

$$
 \boxed{\displaystyle\liminf C_n/n\ge R_G(b),\qquad
 \liminf W_n/n\ge 2g q_b.} \tag{7}
$$

Both bounds are attained together in the limit. In the examples all initial half-rates are exactly $g$. Turning one of the two tests into an exact equality can leave the other test as the entire limitation. At $\alpha=\gamma=+\infty$ take $q_b=1$.

### 7.1 Replacing the joint sign layers

Use $Y_i=\mathrm i[X_i,Z_i]/2$, $B_i=(X_i+\mathrm i Z_i)/2$ and $P_\pm=(I\pm Y_i)/2$ for the given label. These $P_\pm$ are positive contractions that need not be projections. Here $B^\dagger B=P_+$, $BB^\dagger=P_-$ and $P_+P_-=D_i^2/4$. For each chosen sign define a trace preserving mathematical channel $\Phi_{i,\pm}$ by its three Kraus operators, in corresponding column order,

$$
 K_+=(P_+, B^\dagger,D_i/2),\qquad
 K_-=(B,P_-,D_i/2).
$$

Indeed $P_\pm^2+P_\mp+D_i^2/4=I$. The two outputs on $\rho$ are $2\rho P_\pm$, so their fair average is $\rho$. All Kraus operators commute with $\rho$. Applying the channels successively in order $1,\ldots,n$ to $\rho$ for a uniformly chosen word with $k$ plus signs gives an average state $\rho_k$. These are mathematical comparisons, with no new apparatus required.

For $p_k=2^{-n}\binom nk$ we still have
$$
 [\rho_k,\rho]=0,\qquad \sum_k p_k\rho_k=\rho,\qquad \rho_k\le\rho/p_k.
$$
These properties suffice for the log likelihood argument in [Layers, section 3](Layers.md). For each group take a common eigenbasis with $\rho$ separately. In the mixture all traces involving only a spectral projection of $\rho$ and an energy outcome add to those of $\rho$ since each group commutes with $\rho$.

### 7.2 The new adjacent-group estimate

Set $U=U_t$, $z=e^{-2igt}$, $E_i=U B_i-z B_i U$. Write $\delta(t)=n^{-1}\sum_i(1-F_i(t,2gt))$. Let $R$ be any unitary function of $\rho$, and $`\phi_j=\mathrm{Tr}\,\rho_j R U`$. For $b_j=2^{1-n}\binom{n-1}{j}$ and $`L_*=\sqrt{32n(n-1)\bar d}`$ we claim

```math
 |\phi_j-z\phi_{j+1}|\le
 \frac{96nL_*+5\sqrt{8a\epsilon/c_T}+2\sqrt{\delta(t)}}{\sqrt{b_j}} . \tag{8}
```

Choose a uniform label $i$ and uniform signs on the others conditional on $j$ plus signs. Appending the two options for $i$ at its original position gives uniform endpoint words of weights $j$ and $j+1$. In either comparison move its channel to the end by adjacent swaps. For fixed $i$ and before any one such swap, the input to the two channels is obtained from a prefix excluding $i$. Averaged over the conditional signs its density is bounded by $\rho/b_j$, since without the condition fair independent channels preserve $\rho$. The same holds for the input to the last channel after moving it.

To bound a swap with label $l$, use the two isometries with Kraus products in the two orders and corresponding environments. On an input $\sigma$ the trace norm change of output is bounded by twice the square root of

```math
 \sum_{u,v}\mathrm{Tr}\,\sigma
 [K_{i,u},K_{l,v}]^\dagger [K_{i,u},K_{l,v}],
```

by applying both isometries to a purification and tracing out the environments. Later channels contract trace distance. To remove dependence on the chosen signs, sum inside also over both possible signs for each of the two channels. Every cross-label sign commutator has $\rho$ norm at most $`L_*`$ by (6) and the $4n(n-1)$ ordered tests. Each Kraus operator is a linear combination of words of length at most two with sum of absolute coefficients at most one. Expanding commutators of such words gives at most $`4L_*`$ in $\rho$ norm by the product rule, since sign multiplications preserve that norm. There are 36 terms after including both signs. By averaging and concavity of square root, each swap therefore costs at most $`48L_*/\sqrt{b_j}`$. Both paths together use fewer than $2n$ swaps.

Now compare final outputs $\tau_\pm=\Phi_{i,\pm}(\sigma)$ for the same prefix. The Kraus triples $K_-$ and $B K_+$ differ by $(BP_-,0,(I-B)D_i/2)$. The sum of squares of the differences is bounded above by $2D_i^2$ since $P_-P_+P_-\le D_i^2/4$ and $`\|I-B\|\le2`$. Applying the two contractions to a purification gives

```math
 \|\tau_- - B\tau_+ B^\dagger\|_1\le4\sqrt{\mathrm{Tr}\,\sigma D_i^2}.
```

Also $`\mathrm{Tr}\,\tau_+P_-\le\mathrm{Tr}\,\sigma D_i^2`$ by summing the three positive terms in $`\Phi_{i,+}^*(P_-)`$, each at most $D_i^2/4$. In particular $B P_- B^\dagger=P_+P_-$. Replace $UB$ by $z B U+E_i$ and use $[R,B]=0$ and $B^\dagger B=I-P_-$. Cauchy–Schwarz gives

```math
 |\mathrm{Tr}(\tau_--z\tau_+)RU|
 \le 5\sqrt{\mathrm{Tr}\,\sigma D_i^2}+
 \sqrt{\mathrm{Tr}\,\tau_+ E_i^\dagger E_i}.
```

On averaging, the prefix bound gives $\mathbb E\tau_+\le2\rho/b_j$ for fixed $i$. Equation (1) with its time-window conversion bounds the first term. The sum-of-squares identity of [Layers](Layers.md) gives $`n^{-1}\sum_i\mathrm{Tr}\,\rho E_i^\dagger E_i\le2\delta(t)`$. This proves (8).

### 7.3 Price and width

Take $`0<q<1`$ with $`I(q)<b`$. Between the nearest layers to $(1-q)n/2$ and $(1+q)n/2$, $1/b_j\le\exp(n I(q)+o(n))$. At $t=\beta u/n$ the integral of $\sqrt{\delta(t)}$ over any fixed bounded positive $u$ interval is $O(\sqrt{n\epsilon})$ by Cauchy–Schwarz. Thus (8) telescopes with vanishing integrated error even after multiplication by a polynomial in $n$.

For the price take $R=\rho^{-\mathrm i u/n}\mathcal Z^{-\mathrm i u/n}$ as in [Layers](Layers.md). Compare the central groups $|j-n/2|\le n^{2/3}$ with the upper endpoint group. In the half-Cauchy integration the error over bounded intervals tends to zero by (8). On the remaining tail use the bound two for a difference of characteristic functions, then let the truncation grow. Thus the same proof as equation (2) there yields
$$
 e^{-(C+2)/n}\le o(1)+e^{-Gq+o(1)}p_{\lceil(1+q)n/2\rceil}^{-1/n}.
$$
Optimizing gives the first claim in (7).

For the width take $R=I$, $t=u/n$ and shift each lowest energy to zero. Take a subsequence along which $W/n$ tends to a finite liminf $w$, since an infinite liminf already suffices. The energy distributions of $H/n$ in the two endpoint groups have weakly convergent subsequences supported in the limit on $[0,w]$. Telescoping (8) gives, in the limit,
$$
 \phi_{\rm low}(u)=e^{-2\mathrm i g q u}\phi_{\rm high}(u).
$$
The subscripts count plus signs. Integrated convergence gives equality everywhere by continuity and conjugation for negative $u$. By uniqueness of characteristic functions the lower-plus distribution is the other translated upwards by $2gq$. Both fit in $[0,w]$ only if $w\ge2gq$. Take $q$ up to $q_b$. At $b=0$ both lower bounds follow from nonnegativity.

### 7.4 When the rotation tolerance is limiting

For $b\ge\log 2$ take the independent ideal clocks. Otherwise take a threshold $A$ of the same parity as $n$, with $A/n\to q_b$. Use $A$ near $n^{2/3}$ when $b=0$. In all cases below $\log 2$ we may take $\sqrt n\ll A\le n-2$.

Suppose first that $\alpha\le\gamma$. Use tracial Pauli axes and $S=\sum_i Y_i$. Use the full sign cube with energy $-gS$ on $|S|\le A$, and energy $-g\mathrm{sign}(S)(A+c)$ outside. Here

```math
 c=\frac{\mathbb E |S|(|S|-A)_+}{\mathbb E |S|\mathbf 1_{\{|S|>A\}}}
```

uses uniform independent signs. This choice gives $\mathbb E[-SH]=gn$, so by symmetry every half-rate equals $g$. We have $c=O(n/A)$. Indeed successive positive tail weights $s\Pr(S=s)$ have ratio $(1+2/s)(n-s)/(n+s+2)\le e^{-A/n}$ for $s>A$ and large $n$, by $A^2/n\to\infty$. The conditional excess in steps of two is thus dominated by a geometric variable of mean $1/(1-e^{-A/n})$.

The width is $2g(A+c)$. The mean energy is zero. Binomial counts for the partition function give the limiting price $\max_{0\le x\le q_b}(Gx-I(x))$ since beyond the cut the scaled energy is constant and $I$ increases. For a local flip the rotation is exact unless the sum of the other signs has absolute value exceeding $A$. Hence the uniform deficit is at most twice that tail probability and has exponent at least $b=\alpha$. All cross-label commutators vanish.

### 7.5 When the compatibility tolerance is limiting

Now suppose $\gamma<\alpha$, $\gamma<\log 2$. Keep only the basis words with $|S|\le A$, where $S$ is the sum of the signs in each word. Add two boundary sets, one above and one below, each containing $\binom{n-1}{(n+A)/2}$ basis states. Assign them scores $S=A+2$ and $S=-A-2$ respectively, and put $H=-gS$ everywhere. Take a tracial state.

For each $i$ separately match every retained word to its single-bit flip when the flip is retained. The unmatched upper words have $S=A$ and $y_i=-1$. They are exactly as numerous as the added upper set. Match them bijectively to that set. Do the same at the lower end for $S=-A$, $y_i=+1$. **Use the same added boundary sets for every label.** Define $X_i$ to exchange matched states, $Y_i$ to read $y_i$ on retained words and $\pm1$ on the added upper and lower sets, and $Z_i=-\mathrm i X_i Y_i$.

Each match gives Pauli axes with an energy split $2g$ and lower energy on $Y_i=+1$. Thus every local rotation is **exact for every time**. Cross-label signs commute on every word with $|S|\le A-4$, because two successive flips still act as in the full cube. With projective updates, (6) is equality by direct substitution. The worst pair disagreement is at most half the fraction outside this interior. By binomial counting it tends to zero with exponent at least $I(q_b)=\gamma$. An independent sign mask as in section 4 can erase every cross-label two-time correlation, with no change in price or range.

The width is $2g(A+2)$. The new carrier before any mask has dimension between the count of retained words and $2^n$, since the added upper set is at most the size of the original layer with $S=A+2$, and likewise below. The retained fraction tends to one. By symmetry the mean energy is zero. Counting retained words and the two boundary contributions in the partition function again gives $C/n\to R_G(b)$. This completes sharpness of (7).

**An implication for readback.** One can have exact local rotations, negligible pair error and nearly perfect readback while paying sublinear thermal price and using sublinear width. Choose $A$ near $n^{2/3}$. Compare with the full tracial cube, embedding both spaces in the union of their bases, identifying all retained words. The initial trace distance is at most $\Pr_{\rm full}(|S|>A)$. Extend each instrument arbitrarily off its own space. On words with $|S|\le A-2$ the projective measurement isometries agree, including answer registers. In a fixed sequence of $M$ measurements with no feedback, the full model has unconditional state tracial at each step. For the next isometry the difference on a purification has norm at most $2\sqrt{\Pr_{\rm full}(|S|>A-2)}$ by restricting to the complement of the agreement space. Therefore telescoping and trace distance contraction bound the total variation between record laws by
$$
 \Pr_{\rm full}(|S|>A)+2M\sqrt{\Pr_{\rm full}(|S|>A-2)}.
$$
This vanishes for every polynomial $M$, including the readback test conditional on any final label. Meanwhile $W=O(n^{2/3})$ and $C\le\beta W$. The entropy requirement (2) survives. The energy requirement of perfectly separated clocks can disappear.

### 7.6 Intermediate precision

Suppose $\log n\ll r_n\ll n$ and both errors are required to be at most $e^{-r_n}$. Set $m_n=\sqrt{2nr_n}$. The sharp leading prices are
$$
 C\sim Gm_n,\qquad W\sim 2gm_n
$$
at the joint optimum. In (8) use endpoints with $2j-n$ closest to $\pm(1-\eta)m_n$ for fixed $0<\eta<1$. The inverse $b_j$ on the path is at most $\exp((1-\eta)^2 r_n+o(r_n))$ by the same binomial estimate as [Layers](Layers.md). Thus all polynomial factors are absorbed and the integrated error still vanishes at times $u/m_n$ or $\beta u/m_n$. The previous translated-energy argument with scale $m_n$ gives $\liminf W/m_n\ge 2g(1-\eta)$. The price comparison with central groups $`|j-n/2|\le\sqrt n\,r_n^{1/4}`$ gives $\liminf C/m_n\ge G(1-\eta)$, since $-\log p_k=O(r_n)=o(m_n)$ for the upper endpoint. Let $\eta$ decrease to zero. For joint attainment in section 7.4 round $A$ upwards with the required parity from $\sqrt{2n(r_n+\log 4)}$. The sign tail bound $\Pr(|S'|>A)\le 2e^{-A^2/(2(n-1))}$ on the other signs proves the deficit requirement. The range is $2g(A+c)$ with $c=o(A)$ and zero mean energy gives $C\le G(A+c)$.

## 8. What this establishes

A midpoint reading identifies how much a local pair must behave like complementary quantum questions. Exact separation of labels then gives an actual factor count. A weaker pairwise check is susceptible to rare collisions that collectively erase a large fraction of records. Asking whether the apparatus can retain a string across the whole set tests that failure directly.

Information capacity, initial thermal price and energy span obey different constraints. The estimates leave open the cost of preparing the tests, the origin of the required calibration and the selection of an actual Hamiltonian. They do not imply spatial separation, independently controllable qubits from an entropy bound, or a universal physical dynamics. [The synthetic calculations](infer.txt) audit finite examples of the estimates and constructions. These are written proofs awaiting review.
