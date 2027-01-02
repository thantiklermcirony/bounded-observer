# When does the apparatus need its own record?

**Bounded Observer R588 · Written results for a qubit inside a finite system**  
[Calculation](memory.py) · [Synthetic checks](memory.txt)

A machine receives one of two earlier cues. A switch inside it still carries a trace of the cue. Later the machine has to pass a test to continue operating. Suppose replacing the switch by a blank costs it 30 percentage points. Is the remembered cue necessary?

In an example below, **the entire loss can be avoided while removing every local trace of the cue**. The blank also destroyed a useful correlation with a common source. In a second example, performance drops from 90% to at most 50% under *every* local operation that erases the cue. Restoring the switch's cue-dependent state without restoring its other correlations brings performance back to 90%.

The optimum over all such erasures is one eigenvalue calculation from nine intervention settings per cue. The pair experiment in section 6 shows why observing the untouched performance and trying every fixed replacement can still leave the wrong answer. Section 7 builds a finite reversible relay and computes how much memory and time it needs to transmit a fresh signal. No dimension bound on the rest of the machine is needed. A separate inequality connects the gain to R587's interrupted measurements and the earliest time a physical influence can arrive.

## 1. What the test establishes

An earlier randomized cue $x=0,1$ has known probabilities $p,q=1-p$, both positive. At a later decision time the joint state is $\rho_x$ on a candidate qubit $\mathsf M$ and a remainder $R$, which can include the apparatus, task, environment and other records. Write $\mu_x,\beta_x$ for their marginals. The binary continuation event is fixed before the experiment. Use the same subsequent law on every trial and let $E$ be its success effect at decision time. This allows an arbitrary fixed continuation, including later interactions and a sequence of required successes. Put $V=2E-I$.

Choose an actual continuation criterion independently of the score. For instance require that the same apparatus still accepts a fresh input and produces a valid response at a specified horizon. In the small example a flag grants or denies the next operation. Performance on an arbitrary guessing game alone would establish only performance on that game.

Allow any trace-preserving quantum operation $\mathcal N$ on $\mathsf M$, with independent auxiliary resources and no side output used later. It is the same operation under either cue. It has no access to $R$, the cue log or an external controller with the answer. The score is

```math
 Q(\mathcal N)=\sum_x p_x\mathrm{Tr}\left[E\,(\mathcal N\otimes{\rm id})(\rho_x)\right].
```

Local cue erasure means $\mathcal N(\mu_0)=\mathcal N(\mu_1)$. The output qubit may retain every other correlation the operation can preserve. Let $`Q_*`$ be the largest score under this constraint, $Q_{\rm live}$ the original score, and $Q_{\rm fixed}$ the best score when the qubit is replaced by any one fixed state. A fourth score isolates what the cue-dependent state of the qubit can do,

$$
 Q_{\rm copy}=\sum_x p_x\mathrm{Tr}[E(\mu_x\otimes\beta_x)].
$$

This uses a fresh preparation of the local marginal from the same cue class. It can be evaluated by linearity from separate trials. It involves no copying of an unknown individual quantum state.

At an agreed threshold $\tau$, the test

```math
 Q_{\rm live}\ge\tau>Q_*
```

certifies that every admissible intervention achieving the threshold must leave some local distinguishability of the earlier cue. If $Q_{\rm copy}\ge\tau$ as well, the cue-dependent marginal together with the usual conditional remainder suffices even after removing all within-cue correlations. These are average guarantees about a specified apparatus, horizon and intervention class. They do not exclude redesigning the machine or consulting a different record.

## 2. Nine settings recover the optimisation

Use calibrated local Pauli signs $\sigma_i$ for $i=1,2,3$. R586, *System*, gives one route to identifying a qubit factor given the required algebra and faithfulness. The third axis and the instrument calibration are additional resources. No position coordinates are needed. Assume repeatable trials and negligible time spent on the interventions. In each setting $(i,j)$ perform the following operations at the decision time.

1. Read $\sigma_i$, recording $a=\pm1$.
2. Read two complementary local Pauli signs and discard both answers. This depolarizes the qubit, preserving the conditional remainder.
3. Read $\sigma_j$, recording $b=\pm1$. Its sign is fair for every earlier branch.
4. Run the standard continuation. Record its sign $w=\pm1$, with plus for success.

Keep every outcome. The apparatus cannot consult either recorded answer during continuation. Estimate, conditional on each cue,

$$
 m_{x,i}=\mathbb E[a|x],\quad c_x=\mathbb E[w|x],\quad
 v_{x,j}=\mathbb E[bw|x],\quad G_{x,ji}=\mathbb E[abw|x].
$$

Use a fixed setting for each mean when several settings give it. Let $c,v,G$ be their averages with the stated priors. A qubit channel acts on Bloch vectors by $m\mapsto t+T m$. Then

$$
 2Q(\mathcal N)-1=c+v\cdot t+\mathrm{Tr}(G^\top T).
$$

Indeed expand the state and sign as

$$
 \rho_x=\tfrac12(I\otimes\beta_x+\sum_i\sigma_i\otimes R_{x,i}),\qquad
 V=I\otimes C_0+\sum_j\sigma_j\otimes C_j .
$$

After the first reading the unnormalized remainder is $(\beta_x+aR_{x,i})/2$. After the reset and the fair sign $b$, the local state has Bloch vector $b e_j$. Hence $`c_x=\mathrm{Tr}\, C_0\beta_x`$, $`v_{x,j}=\mathrm{Tr}\, C_j\beta_x`$, $`G_{x,ji}=\mathrm{Tr}\, C_jR_{x,i}`$. Substitution gives the formula, including all initial quantum correlations. In particular

```math
 2Q_{\rm live}-1=c+\mathrm{Tr}\,G,\quad
 2Q_{\rm fixed}-1=c+\|v\|,\quad
 2Q_{\rm copy}-1=c+\sum_x p_x\,v_x\cdot m_x .
```

Measure the intact performance separately as a consistency check. A mismatch outside errors challenges the setup, especially intervention timing or leakage of the external results.

## 3. Exact optimum over all local erasures

Let $`d=\|m_0-m_1\|/2`$ be the trace distance of the local cue states. When $d=0$ the identity itself satisfies the erasure constraint, so necessity cannot be certified. Otherwise put

$$
 n=(m_0-m_1)/(2d),\qquad P=I_3-nn^\top .
$$

The erasure condition is $Tn=0$. Define

```math
 M=\sqrt{\|v\|^2+\lambda_{\max}(GPG^\top-vv^\top)}.
```

**Theorem.** The exact optimum is

```math
 \boxed{Q_*=(1+c+M)/2.}
```

It is attained by one projective measurement perpendicular to the cue direction followed by preparation of a state depending on the outcome. A fixed preparation is included as a degenerate case. The attainment statement allows arbitrary local channels, even if the observer has only the calibrated settings used to estimate the optimum.

### Why a binary measurement is enough

First choose input axes with $n$ along $Y$. The unnormalized Choi matrix with input index first has blocks

```math
 J=\begin{pmatrix} A & B\\ B & C\end{pmatrix}\ge0
```

because $\mathcal N(Y)=0$ makes the off-diagonal block Hermitian. Positivity implies $B$ is supported on the support of $A$ and $C-BA^+B\ge0$, with $A^+$ the inverse there and zero elsewhere. This follows by testing the quadratic form on kernel vectors and then minimizing over its top argument. Diagonalize $A^{-1/2}BA^{-1/2}$ on that support with real eigenvalues $r_k$ and eigenvectors $u_k$. For $D_k=A^{1/2}u_ku_k^\dagger A^{1/2}$,

```math
 J=\sum_k
 \begin{pmatrix}1&r_k\\r_k&r_k^2\end{pmatrix}\otimes D_k
 + |1\rangle\langle1|\otimes(C-BA^+B).
```

Each summand describes a positive input effect times a prepared output state after normalizing the output factor. The input transpose in the Choi convention preserves the real matrices above. Trace preservation says the input effects sum to identity. In the original axes their form is $\lambda_k(I+a_k\cdot\sigma)$ with unit $a_k\perp n$, $\lambda_k\ge0$, $\sum_k\lambda_k=1$, $\sum_k\lambda_k a_k=0$. Outcomes of zero weight can be omitted. Thus the best contribution beyond $c$ for these input effects is $\sum_k\lambda_k f(a_k)$, where $`f(a)=\|v+Ga\|`$.

Let $`L=\max_{a\perp n,\|a\|=1}[f(a)+f(-a)]/2`$. Assume $L>0$, the zero case being immediate. For each $a$, $L$ dominates both $`\|v\|`$ and $`\|Ga\|`$. The square of the antipodal mean is the larger root in $z$ of

```math
 z^2-(\|v\|^2+\|Ga\|^2)z+(v\cdot Ga)^2=0 .
```

Substituting $z=L^2$ therefore gives $f(a)\le L+(v\cdot Ga)/L$ after squaring the nonnegative right side. Averaging this affine majorant proves that no collection of outcomes can beat $L$. The two opposite effects attaining $L$ are a projective measurement.

For these two effects let the prepared pure Bloch vectors be $t+u,t-u$. Then $t\perp u$ and $`\|t\|^2+\|u\|^2=1`$. Write $u=s e$ for a unit direction $e$ and $s\ge0$. Maximizing $v\cdot t+u\cdot Ga$ over the input axis and the direction of $t$ gives

```math
 \sqrt{1-s^2}\,\|(I-ee^\top)v\|+s\|PG^\top e\|.
```

Maximizing over $s$ and then $e$ gives exactly $M$. A leading eigenvector supplies $e$, and $a$ can be parallel to $PG^\top e$ whenever that vector is nonzero. This proves the theorem.

## 4. How much distinguishing power must survive?

Allow residual trace distance at most $\eta$, so $`\|Tn\|\le\epsilon=\min(1,\eta/d)`$. Let $Q_\eta$ be the best score. The following upper bound holds with the same measured data,

```math
 2Q_\eta-1\le c+(1+\epsilon)M+\epsilon\|Gn\|.
```

In fact for **any** channel write $`l=\|Tn\|`$. Removing its $n$ column subtracts $(n\cdot\sigma)^\top\otimes((Tn)\cdot\sigma)/2$ from the Choi matrix. This perturbation has operator norm $l/2$. Adding $l$ times the completely depolarizing Choi matrix $I_4/2$ restores positivity. Dividing by $1+l$ gives a trace-preserving exact eraser with affine data $(t,TP)/(1+l)$. Section 3 bounds the retained part of the score, and the omitted column contributes at most $`l\|Gn\|`$.

Consequently if $`\tau>Q_*`$, any admissible operation reaching $\tau$ must preserve trace distance at least

```math
 d\,\frac{2\tau-1-c-M}{M+\|Gn\|}.
```

A zero denominator precludes reaching that threshold. If the inferred lower bound exceeds $d$, the target is also impossible. The bound is attained throughout the partial-erasure range by the example in section 6.

### Exact optimisation at an arbitrary tolerance

The preceding upper bound can be loose. A small dual problem gives the exact answer. Set

$$
 W=I\otimes(v\cdot\sigma)+\sum_i\sigma_i^\top\otimes((Ge_i)\cdot\sigma).
$$

For standard unit vectors $e_i$ and $\epsilon=\min(1,\eta/d)$ one obtains

```math
 2Q_\eta-1-c=
 \inf_{u,z\in\mathbb R^3}\left[
 \lambda_{\max}\!\left(W+(u\cdot\sigma)^\top\otimes I-
 (n\cdot\sigma)^\top\otimes(z\cdot\sigma)\right)
 +\epsilon\|z\|\right].
```

Indeed the normalized Choi state $J/2$ has zero input Bloch vector and its mean of $W$ is $v\cdot t+\mathrm{Tr}(G^\top T)$. Its three means against $(n\cdot\sigma)^\top\otimes\sigma_j$ equal $Tn$. Optimize over arbitrary four-dimensional density matrices and vectors $y$ of length at most $\epsilon$, with constraints of zero input Bloch vector and those three means equal to $y$. Attach multipliers $u$ to the input and $z$ to $y$ minus the means. Taking the supremum gives the displayed expression. There is no dual gap. The attainable set of six constraint residuals and the objective is compact convex. Its projection onto the residuals contains a neighbourhood of zero by perturbing $I_4/4$ in those six orthogonal Pauli directions with $y=0$. Its upper surface therefore has a supporting plane with finite slope at zero, giving the reverse bound. Every candidate $u,z$ gives an upper certificate and every admissible channel gives a lower one.

For a curved example use fair product cues with both qubits pure in the same $Z$ eigenstate. Test the sign $V=a X\otimes I+b Z\otimes Z$, $a=0.6$, $b=0.8$. Here $c=0$, $v=a e_x$, $G=b e_z e_z^\top$ and $d=1$. Put $l=\min(\epsilon,b)$. Then

$$
 2Q_\eta-1=a\sqrt{1-l^2}+bl.
$$

Read $Z$ and prepare the two Bloch vectors $`\sqrt{1-l^2}\,e_x\pm l e_z`$. The matching dual uses $u=0$ and $z=(b-al/\sqrt{1-l^2})e_z$. This example also shows that permitting a small amount of retained information can allow a redesigned local operation to outperform the original device.

### When a local memory alone can help

There is a second sharp restriction, independent of the apparatus's actual continuation. Set $\bar\beta=p\beta_0+q\beta_1$. For fixed local states and fixed conditional remainders,

```math
 \boxed{\max_{0\le E\le I}\big(Q_{\rm copy}-Q_{\rm fixed}\big)
 =d\min_{0\le z\le1}\|p\beta_0-z\bar\beta\|_1.}
```

Here $`\|\cdot\|_1`$ is the unnormalized trace norm. For the upper bound use the fixed state $z\mu_0+(1-z)\mu_1$. The difference of the two averaged inputs is $(\mu_0-\mu_1)\otimes(p\beta_0-z\bar\beta)$, of trace zero. Half its trace norm bounds any success difference.

For the reverse inequality, a minimizing $z$ admits a Hermitian contraction $K$ maximizing $\mathrm{Tr}[K(p\beta_0-z\bar\beta)]$ with $\mathrm{Tr}(K\bar\beta)=0$. To see this, extend the minimization to the real line. Outside $[0,1]$ the matrix has constant sign and the norm grows away from the interval. The norm is a maximum of affine functions over all Hermitian contractions, by diagonalization. At a minimum their active slopes bracket zero. Indeed the one-sided derivatives are the extreme active slopes, as follows by comparing to an active maximizer and taking a convergent subsequence of maximizers at nearby points. A convex combination of active contractions gives the desired zero slope. Take

$$
 E=(I+\mathrm{sign}(\mu_0-\mu_1)\otimes K)/2.
$$

Every fixed preparation now scores exactly $1/2$, and the product copy gains the indicated amount. This is a bound over possible continuations, independent of whether the given apparatus can implement the maximizing effect. It can be attained by comparing two local binary outcomes.

The ceiling is at most $d\min(p,q)$ and at most $`2pq\,d\,D(\beta_0,\beta_1)`$, where $D$ is trace distance. Use $z=0,1,p$ respectively. Orthogonal remainders attain the first ceiling. Identical remainders give zero. In the latter case the comparison has no external cue-dependent context left against which a fresh local state can help.

## 5. A physical constraint from interrupted records

Now let a terminal sign $B$ register success after a closed wait $s$ with $U=e^{-isH}$. Thus $V=U^\dagger B U$. For a Pauli sign $A$ on the memory with direction perpendicular to $n$, write

```math
 D_A(W)=(W-AWA)/2,\quad
 x=\|D_A(V)\|_{\rm F}/\sqrt{D_{\rm tot}},\quad
 \xi_A=\sqrt{D_{\rm tot}}\|D_A(\bar\rho)\|_{\rm F},
```

where $D_{\rm tot}$ is the total Hilbert dimension, $\bar\rho=p\rho_0+q\rho_1$, and F denotes ordinary Frobenius norm. Then **for each perpendicular sign separately**

```math
 \boxed{[Q_{\rm live}-Q_\eta]_+
 \le (1-\eta/d)_+\,\xi_A x/2.}
```

The unread measurement of $A$ erases the cue because the local difference is perpendicular to $A$. Mix it with the identity, using the latter with probability $\min(1,\eta/d)$. The resulting channel is admissible. The loss for the unread measurement alone is

$$
 \tfrac12\mathrm{Tr}[\bar\rho D_A(V)]
 =\tfrac12\mathrm{Tr}[D_A(\bar\rho)D_A(V)] .
$$

Cauchy–Schwarz proves the bound. One may replace $\xi_A$ by the larger $`\sqrt{D_{\rm tot}\mathrm{Tr}\,\bar\rho^2-1}`$ by projecting out the identity. The state concentration factor requires additional information. A maximally mixed calibration alone cannot establish it.

Here $`x=\|[B,U A U^\dagger]\|_{\rm F}/(2\sqrt{D_{\rm tot}})`$ is exactly the quantity in R587, *Bound*. Under its hypotheses a nearly repeated first reading, a forward interruption and a return comparison can bound $x$. R587's time-window estimate also requires a genuine random-delay law. A measured advantage forces a response in **every complementary direction**, even if the sign carrying the classical bit commutes with the terminal sign at all times.

### A time limit from just one sign

Suppose $[A,B]=0$ at zero lag. Then $A$ lies in the kernel of the orthogonal projection $D_B$. With $C_A(s)=\mathrm{Tr}(A U A U^\dagger)/D_{\rm tot}$,

$$
 x\le\sqrt{1-C_A(s)^2}.
$$

This follows by projecting the normalized vector $UAU^\dagger$ off the unit vector $A$ in the normalized trace inner product. Thus the ordinary two-read autocorrelation of a complementary memory sign alone gives a necessary condition for a useful record. If its normalized angular speed is $`v_A=\|[H,A]\|_{\rm F}/\sqrt{D_{\rm tot}}=\sqrt{-C_A''(0)}`$, the angle $\arccos C_A(s)$ cannot exceed the path length $s v_A$. Hence for a positive measured gap $g=Q_{\rm live}-Q_\eta$,

```math
 s\ge\frac{1}{v_A}\arcsin\!\left(\frac{2g}{(1-\eta/d)\xi_A}\right).
```

A vanishing speed rules out positive gain. A ratio above one contradicts the premises. A numerical time bound needs an upper bound on this speed. Its exact derivative cannot be inferred from a single noisy pair of readings. In the clean example below, $C_A(s)=\cos s$ for every perpendicular sign, $v_A=1$, and the time bound is attained throughout the interval.

If $`D_B\,\mathrm{ad}_H^j(A)=0`$ for $`0\le j<k`$ with $k\ge1$, Taylor's integral remainder gives

```math
 x\le\frac{(2\Lambda s)^k}{k!},\qquad \Lambda\ge\|H-\lambda I\|_{\rm op}
```

for any chosen real scalar $\lambda$. Indeed unitary conjugation preserves Frobenius norm and each commutator multiplies it by at most $2\Lambda$. An observed positive gap $g=Q_{\rm live}-Q_\eta$ therefore requires

```math
 s\ge\frac{1}{2\Lambda}
 \left(\frac{2k!\,g}{(1-\eta/d)\xi_A}\right)^{1/k}.
```

The vanishing orders might follow from a certified interaction path or from the endpoint tests of R587, *Ports*. This time bound needs the stated order and energy information. The local optimization of section 3 does not.

## 6. Examples that separate the claims

**A necessary local clue.** Put the fair cue sign $a=\pm1$ into a reference qubit of $R$ in the state $(I+aZ)/2$. Give $\mathsf M$ the independent conditional state $(I+arZ)/2$, $`0<r\le1`$. The reference becomes the output flag. Use

```math
 H=Z\otimes Y/2,\quad B=I\otimes X,\quad
 V=\cos s\, I\otimes X+\sin s\, Z\otimes Z .
```

For $0\le s\le\pi/2$, the success probability for a channel with Bloch matrix $T$ is $`(1+r\sin s\, T_{zz})/2`$. Here $d=r$, $c=0$, $v=0$ and the only nonzero entry allowed in $G$ is $G_{zz}=r\sin s$. Thus

$$
 Q_{\rm live}=Q_{\rm copy}=(1+r\sin s)/2,\qquad
 Q_\eta=(1+\min(\eta,r)\sin s)/2.
$$

The optimum follows also by keeping only a noisy $Z$ reading with the indicated residual contrast. For every perpendicular $A$ one has $x=\sin s$ and $\xi_A=r$. The upper bound on performance with partial erasure, the upper bound on loss, and the retained-distance lower bound are all sharp here. At $r=0.8$ and $s=\pi/2$, reaching 75% requires a residual trace distance of at least 0.5. Under the specified uninterrupted law the earliest time to reach 75% is $\arcsin(0.5/0.8)$. Whether the flag actually governs continued operation must be established for the physical apparatus.

**A common cause fools fixed replacement.** Draw an independent fair hidden sign $b$. Conditional on $a,b$, give $\mathsf M$ Bloch vector $`0.8a\,e_z+0.6b\,e_x`$, and $R$ Bloch vector $b e_x$. Use $V=X\otimes X$. Then $Q_{\rm live}=0.8$ and $Q_{\rm fixed}=0.5$. Reading $X$ and forgetting its result destroys local cue information but leaves the full performance intact. Section 3 gives $`Q_*=0.8`$. The product copy scores 0.5. The stored cue was irrelevant to the useful correlation.

**A vanishing cue fools exact erasure alone.** Conditional on $a$, put the same classical sign $b$ into both qubits in $Z$, with $\Pr(b|a)=(1+0.02ab)/2$. Score $V=Z\otimes Z$. Then $Q_{\rm live}=1$ and $`Q_*=0.5`$, yet $Q_{\rm copy}=0.5002$. Erasing a tiny difference along $Z$ removes a large common correlation on the same axis. A residual tolerance of 0.02 already permits the identity. This explains why an exact binary erasure result needs a quantitative tolerance and a restoration test before attributing performance to the specific cue.

**Even perfect replacement data can leave the verdict undecided.** Let the fair cue sign be $a$, put $\mu_a=(I+aZ/2)/2$ and test the symmetric pair subspace, so $V=\mathrm{SWAP}=(I+XX+YY+ZZ)/2$ with tensor products suppressed. Compare

$$
 \rho_a^{(1)}=\mu_a\otimes\mu_a,\qquad
 \rho_a^{(2)}=\mu_a\otimes\mu_a+\tfrac{3}{32}(XX-YY).
$$

The change adds only a pair of off-diagonal elements $3/16$ between 00 and 11, exactly the geometric mean of those two populations. Positivity holds. The marginal distribution of each local reading, the intact success probability, and the success following **every fixed replacement** agree even when tabulated separately for each cue. The marginals and the swap mean are unchanged. Both have $Q_{\rm live}=Q_{\rm copy}=13/16$ and $Q_{\rm fixed}=3/4$. Yet $`Q_*`$ is $3/4$ in the first and $27/32$ in the second. At a threshold of 80%, keeping a locally distinguishable cue is necessary only in the first. In the second, a measurement of $X$ with its answer discarded can even improve the score.

The first signed reading in section 2 is decisive. In the second example $G_{xx}=3/16$ and $G_{yy}=-3/16$, while both are zero in the first. The difference cancels on an untouched run. This is a concrete ambiguity for an experiment that can insert an arbitrary blank but never probes the memory before that insertion.

**Initial entanglement.** Start with the clean preparation at $r=0.8$. Assign 90% weight to the same Bell pair $(|00\rangle+|11\rangle)/\sqrt2$ and retain 10% on the original state. Score the projection onto that pair. The intact, best erasing, best fixed and product-copy scores are respectively 0.945, 0.475, 0.25 and 0.252. None of the derivation requires the original state to be separable.

## 7. A reversible process whose continued operation needs the records

One can give the flag a physical consequence. Prepare the clean example by starting $R$ in the plus $Z$ eigenstate and $\mathsf M$ in $(I+rZ)/2$. An earlier fair classical bit controls a simultaneous flip of $\mathsf M,R$ on one of its two values. The writing is reversible. Remove access to the source bit and allow the same local interventions as above. After the wait, let the flag control a gate on a signal wire $L$ and a blank output wire $O$,

```math
 F=\Pi_{B,-}\otimes I+\Pi_{B,+}\otimes{\rm CNOT}_{L\to O}.
```

This is unitary. A zero input gives a zero output. A one input gives a one with probability $Q$. The output distributions for the two inputs have total variation distance exactly $Q$. The apparatus's ability to pass on a fresh distinction is now an observable property of its dynamics.

Build a finite relay by feeding each output into the next stage. Use independent fresh record pairs and cues. An intervention at each stage is selected in advance and acts on that stage's memory alone. No intervention can consult the input signal or retain a private system between stages. An ordinary unitary swap with a reserved pair permits reuse of the same active positions. Keep spent systems out of subsequent contact. Each controlled gate leaves orthogonal flag sectors, so on a classical probe the reduced signal remains a mixture of the two bit values. A dropped signal cannot restart. After $N$ stages the end contrast is exactly

$$
 \mathcal V_N=\prod_{j=1}^N Q_j .
$$

No intermediate inspection is required. If the residual trace distances are bounded by $\eta_j\le r$ and the waits are $s_j\in[0,\pi/2]$, the sharp maximum is

$$
 \boxed{\mathcal V_N^{\max}=\prod_{j=1}^N (1+\eta_j\sin s_j)/2.}
$$

Section 6 proves the upper bound and gives independent attaining channels. This yields three exact requirements for a reachable target $\tau>2^{-N}$. Write $q_{\max}=(1+r)/2$.

* Each stage must retain at least $\max(0,2\tau/q_{\max}^{N-1}-1)$ of trace distance. Set all other stages at their maximum to attain the individual limit.
* The mean residual trace distance must be at least $2\tau^{1/N}-1$ by the arithmetic-geometric mean inequality. Identical noisy records with waits $\pi/2$ attain it.
* The sum of the waiting times must be at least $N\arcsin((2\tau^{1/N}-1)/r)$ by concavity of $\log(1+r\sin s)$ on the given interval. Equal waits with intact records attain it.

These are separate optima. For $r=0.8$ and $\tau=0.55$, five stages transmit a contrast of 0.59049 and six can reach only 0.531441. One complete erasure among five caps the contrast at 0.32805. At five stages each local trace distance must reach approximately 0.67657, the mean must reach 0.77461, and the minimum total wait is 6.59087 in the chosen units. The transmission experiment tests continued function over a finite horizon. The fresh cues, available storage, wire access, timing and prescribed gates are supplied. A bypass wire would invalidate the conclusion.

For a closed stroboscopic realization of the unmodified relay, list every scheduled unitary, including the writes and interactions, as $U_j$. Add a finite clock and use the one-step unitary $\sum_j|j+1\bmod m\rangle\langle j|\otimes U_j$ for a list of length $m$. A Hermitian logarithm generates this step at unit intervals. Retain the whole tape through the observation window. This existence construction does not establish locality of that logarithm or count the clock, gate and preparation costs in the wait optimum.

## 8. Finite data with uncertain cue direction

For a concrete plan take the nine settings plus one intact setting under each cue. Choose one fixed source of each of the 17 sign means per cue, namely the three entries of $m_x$, three of $v_x$, nine of $G_x$, $c_x$ and the intact success sign. With $N$ independent specimens in each group, simultaneous absolute accuracy $e$ at confidence at least $1-\delta$ follows from Hoeffding and a union bound provided

$$
 N\ge2\log(68/\delta)/e^2.
$$

Means within a setting may share trials. This is a sampling statement. Unknown preparation, axis, cross-talk or timing biases need their own bounds.

Use hats for estimates and $`\hat d=\|\hat m_0-\hat m_1\|/2`$. If $\hat d\le\sqrt3 e$, report insufficient evidence of a local cue. Otherwise use the estimated unit direction $\hat n$ and compute $\hat M$ by the same eigenvalue formula. Since trace distance contracts under a channel, $`\|T\|_{\rm op}\le1`$ on real Bloch vectors. Any channel with true residual distance at most $\eta$ has

```math
 \|T\hat n\|\le l_0=\min(1,(\eta+\sqrt3 e)/\hat d).
```

Apply the Choi argument of section 4 along this **estimated** direction. At a fixed direction the antipodal expression changes by at most $`\|\Delta v\|+\|\Delta G\|_{\rm op}\le(\sqrt3+3)e`$. Thus a valid upper bound is

```math
 Q_\eta\le\tfrac12\left[1+\hat c+e+
 (1+l_0)(\hat M+(\sqrt3+3)e)+
 l_0(\|\hat G\hat n\|+3e)\right].
```

Cap it at one. Subtract $e/2$ from the observed intact success proportion. For a lower bound on $Q_{\rm copy}$ project each estimated $m_x,v_x$ onto the closed unit ball, use the product-copy formula and subtract $(1+2\sqrt3)e/2$. The exact vectors lie in that ball by positivity of the input and of all fixed-state success probabilities. Projection cannot increase their Euclidean errors.

For **hypothetical** empirical means equal to the clean example at $r=0.8$, $s=\pi/2$, take $N=7200$ in each of the twenty groups, $e=0.05$, $\delta=0.01$, $\eta=0.02$. The [calculation](memory.txt) gives the conservative outward-rounded bounds

| Question | Probability |
|---|---:|
| Lower limit for intact operation | 0.8750 |
| Lower limit after restoring conditional marginals | 0.7883 |
| Upper limit after any allowed local erasure to tolerance 0.02 | 0.7224 |

The threshold 0.75 therefore separates all three in this specified dataset. The 144,000 specimens are an illustrative sufficient budget. No experimental samples were collected.

## 9. Scope and context

The earlier *When the Tide Turns* packet compared decisions made with and without an additional observation. This result fixes the physical device, allows a general quantum intervention at one time, and distinguishes the local cue from other correlations carried by the same qubit. It does not show that the universe must produce such a device. The definitions leave subjective experience entirely open.

[Kolchinsky and Wolpert](https://arxiv.org/abs/1806.08053) study viability under interventions on correlations. [Pollock and colleagues](https://arxiv.org/abs/1801.09811) use causal interventions to test quantum memory. [Ruskai](https://arxiv.org/abs/quant-ph/0302032) characterizes entanglement-breaking qubit channels. [Aaronson and colleagues](https://arxiv.org/abs/1307.3953) discuss optimizing trace-distance correlations rather than fixing a product of marginals. These are relevant precedents. No priority claim is made.

The proofs above are written arguments. [memory.py](memory.py) checks the successive measurement model against direct operator calculations, compares the eigenvalue optimum with directional searches and a three-outcome control, and tests partial erasure, saturation and the counterexamples. It simulates the reversible relay through three stages using pure states with retained ancillary systems. The five-stage numbers use the proved product formula. It uses only NumPy and the Python standard library. The numerical tests supplement the proofs and do not establish them on their own.
