# How far must a finite reader reach?

**Daniel John Murray · R394 · Written proof and synthetic checks**

[Inside the dynamics](../Draft-R393/Inside.md) · [Sign layers](../Draft-R393/Layers.md) · [Checks](spread.py) · [Output](spread.txt)

A reader can have enough empty memory to see a difference and still be unable to bring it to the right place in time. We can count that obstruction on any finite graph. Across a thin contact, a whole volume of initially random clocks must be reached before one particular change of law can become visible. On parallel rows of clocks the time scale is sharp. An autonomous exchange chain attains it, and one local measurement per run can test the price of **every** competing source on the specified space.

## 1. The result and its scope

Use thermal units with $\hbar=1$, dimensionless generators, time in units of $\beta$, and natural logarithms. The source has $n$ qubits on sites $P$, starts tracial, and has reference generator $A_0=-GS$, $S=\sum_{i\in P} Z_i$, $G>0$. This relabels the sign axis in [R393](../Draft-R393/Inside.md). The rival $A$ is any Hermitian matrix on these same qubits. There are no hidden sites. Price the source by

```math
 C(A)=D(2^{-n}I\Vert\tau_A)=2^{-n}\mathrm{Tr}\,A+
 \log(2^{-n}\mathrm{Tr}\,e^{-A}),\qquad
 \tau_H=e^{-H}/\mathrm{Tr}\,e^{-H}.
```

The other $n$ qubits, on sites $R$, are the reader. Use an initial product of reader qubits, independent of the source, each with Bloch length at most $p\in[0,1]$. Set

```math
 I(q)=\tfrac12[(1+q)\log(1+q)+(1-q)\log(1-q)],\quad
 b=I(p),\quad
 R_G(b)=\max_{0\le q\le1,\ I(q)\le b}\{Gq-I(q)\}.
```

Take $0\log0=0$. Here $b$ limits the **initial entropy deficit per reader site**. The physical dimension stays $2^n$. At $p=1$ we can even allow any correlated reader state.

Fix a simple graph on $P\cup R$. The total generator is $A+B+K$ with implicit identities, $B=-G\sum_{i\in R} Z_i$. The additions $K$ may include on-site fields and a Hermitian term $h_e$ on each allowed pair. Absorb scalar and single-site parts into the fields so that both partial traces of $h_e$ vanish. Put $`J_e=\|h_e\|\le J`$ for fixed $J>0$. Both installations receive the same additions. The contact model explicitly allows added bonds **inside the source**, as well as inside the reader and across their common boundary. Only the reference and the added interactions have to respect this graph. A rival may couple all sites of $P$ at once.

Allow one constant generator during a run, with no external control or extra entropy outlet. An external experimenter selects a terminal time $t\le T$, $\log(1+T)=o(n)$, and a measurement. A rival sequence passes if the largest total variation distance over allowed runs tends to zero. The impossibility bounds allow any final measurement. For the positive results one can restrict the measurement to a single reader site or a single graph edge, including edges within the source. The test does not promise to store its answer indefinitely.

**Theorem for parallel rows.** Put $n=mL$, with $m$ columns each consisting of $L$ reader sites followed by $L$ source sites. Include successive bonds and allow arbitrary extra edges within each transverse level. At fixed $G,J,p$,

* For $T=o(L/J)$ the minimum asymptotic passing price per source site is zero.
* For $T\ge\pi L/(2J)$ it is exactly $R_G(b)$. In particular $p=\tanh G$ forces the full $\log\cosh G$ with the reader initially in its own Gibbs state.
* If the maximum degree is bounded and all additions together also satisfy $`\|K\|\le\eta`$ for fixed $\eta>0$, the corresponding time scale is $nL/\eta$. Zero holds at smaller order and the exact price holds by $T=\pi nL/\eta$ for sufficiently large $n$. One reader site per run then suffices.
* At bounded degree and strength, detecting the fixed threshold change below with nonvanishing contrast costs at least order $nL^2/T^2$ in the equilibrium mismatch defined in §4. A family attaining this order also enforces the full price at $p=\tanh G$.

The minimum means the infimum over passing sequences of $\liminf C(A)/n$. We give sequences with the claimed limits. The constants in the earliest possible detection time remain open. Geometry here consists of which pairs can meet. Neither a Euclidean embedding nor a spatial dimension enters the bound.

## 2. A finite graph bound

Consider the explicit rival from [Sign layers](../Draft-R393/Layers.md),

```math
 A_a=-GS+G(|S|-a)_+,\qquad 0\le a\le n .
```

Its correction is even in the signs, preserving the tracial single-sign coefficients. It generally requires many-body terms. If $a/n\to q_0$, its price per site tends to $R_G(I(q_0))$. Indeed the mean correction under uniform signs is at most $G\sqrt n$. The uniform mass at $S=nu$ lies between $e^{-nI(|u|)}/(n+1)$ and $e^{-nI(|u|)}$ by binomial counting. The leading log partition per site therefore maximises $`Gu-G(|u|-q_0)_+-I(|u|)`$ on $[-1,1]$, attained in $[0,q_0]$.

For the actual reference bonds define

$$
 \mathcal F_T=\min_{U\subseteq P\cup R}
 \left[b|U\cap R|+2T\sum_{e\in\partial U}J_e+
             (\log2)|P\setminus U|\right].
$$

Here $\partial U$ consists of edges with one end in $U$. This is a classical cut minimum. Connect an auxiliary supply vertex to every reader with capacity $b$, give each graph bond capacity $2TJ_e$ in either direction, and connect each source site to an auxiliary sink with capacity $\log2$. Take $U$ on the sink side. This interpretation makes the bound computable. It gives no general guarantee that a quantum mechanism routes the corresponding flow.

For $`0<p<1`$ choose $0<\delta<1$ and set

$$
 \chi=\log\frac{1+p}{1-p}\sqrt{\frac n2\log(1/\delta)} .
$$

At $p=0,1$ use $\chi=\delta=0$. For every stated preparation and every time up to $T$, the measurement contrast against $A_a$ satisfies

```math
 \boxed{\displaystyle
 \Delta\le\min\left\{1,\delta+GnT
  \sqrt{2\exp[\chi+\mathcal F_T-nI(a/n)]}\right\}.} \tag{1}
```

**Proof.** Evolve only the reference when estimating arrival at the exceptional signs. For any positive initial matrix of trace at most one let $\rho_U(t)$ be the reduced matrix on a fixed $U$. Then

```math
 \|\rho_U(t)\|\le\|\rho_U(0)\|
     \exp\left(2t\sum_{e\in\partial U}J_e\right). \tag{2}
```

To see the precise weight, expand a bond in its real $3\times3$ matrix of Pauli coefficients. Two proper rotations put it in signed diagonal form $\sum_{j=1}^3 s_j P_j\otimes Q_j$. These local changes of Pauli axes preserve the norm. The three products commute with joint eigenvalue patterns of sign product $-1$ in the Bell basis. Either the signs giving $\sum_j |s_j|$ or all their negatives occur, so $\sum_j|s_j|=J_e$. For each product crossing the cut the reduced derivative contains $-is_j[P_j,M_j]$, $`M_j=\mathrm{Tr}_{U^c}(Q_j\rho)`$. Testing on vectors in $U$ gives $-\rho_U\le M_j\le\rho_U$. Thus the term has norm at most $`2|s_j|\|\rho_U\|`$. Terms in $U$ give a removable unitary conjugation and terms outside vanish under partial trace. Integrating and applying Grönwall gives (2).

Choose a minimising $U$ once. At $`0<p<1`$, sample a reader eigenword on $U\cap R$ with its own eigenvalue distribution. Its log likelihood relative to the uniform word is a sum of independent variables of mean sum at most $b|U\cap R|$, each of range at most $\log((1+p)/(1-p))$. Hoeffding's bound permits deleting initial weight at most $\delta$ so that the remaining subnormalised marginal on $U$ has norm at most

$$
 2^{-|U|}\exp(b|U\cap R|+\chi).
$$

Delete those words in the global initial state before evolving. The omitted positive matrix keeps its trace. At $p=1$ the same inequality follows from the tracial source and reader norm at most one, even for correlated readers. At $p=0$ it follows from the uniform launch.

There are at most $r=2^{n+1}e^{-nI(a/n)}$ full sign words with $|S|>a$ by the binomial tail bound. Their restrictions to $P\cap U$ occupy at most $r$ words. The corresponding projector on $U$ has rank at most $r2^{|R\cap U|}$. Multiply by the norm in (2). The retained reference weight of $|S|>a$ throughout the run is bounded by the expression under the square root in (1). Finally purify the common retained input to a vector of norm at most one and use the unitary variation-of-constants formula. The difference generator annihilates the complement of these signs and has norm at most $Gn$. Acting on the reference vector, its norm is at most $Gn$ times the square root of that weight. Integrate up to $T$. Trace distance after discarding the purifier and measuring is at most the resulting vector distance. The omitted part contributes at most its initial trace $\delta$ to the final contrast. This proves (1) without a locality assumption on the difference generator.

**Consequences.** If $\mathcal F_T/n$ falls short of $I(q_0)$ by a fixed positive amount, choose $\delta=e^{-cn}$ with sufficiently small fixed $c>0$ in the interior case. The contrast then vanishes exponentially. Hence nonvanishing contrast requires

$$
 \mathcal F_T\ge nI(q_0)-o(n). \tag{3}
$$

If uniformly over the allowed designs $\limsup \mathcal F_T/n\le b'\le\log2$, passing rivals exist with price per site tending to $R_G(b')$. For $b'<\log2$ take $I(q_0)>b'$ approaching $b'$ slowly. For each successive fixed choice take a size cutoff beyond which both the contrast and the price error are below the reciprocal of its index. At $b'=\log2$ take the reference. In particular $U=P\cup R$ gives the universal upper price $R_G(b)$.

## 3. Turning visibility into distances

In a graph with the reader vertices marked, let $V_j$ count source vertices at graph distance at most $j$ from the reader. Write $E_j$ for the edges from distance $j$ to distance $j+1$, $c_j=|E_j|$. Choosing $U$ beyond that layer in (3) gives, for some common $d_n=nI(q_0)-o(n)$,

```math
 2T\sum_{e\in E_j}J_e\ge[d_n-V_j\log2]_+,\qquad
 4T^2\sum_eJ_e^2\ge\sum_{j:c_j>0}
       \frac{[d_n-V_j\log2]_+^2}{c_j}. \tag{4}
```

An empty cut with positive demand rules out detection. The second inequality uses Cauchy–Schwarz and disjoint layer boundaries. Slow volume growth and thin edges can both be visible in the cost. This bound concerns access to a rare family of input configurations. A single excitation could cross the first edge much earlier.

In the parallel rows of §1, $\mathcal F_T\le m\min(Lb,2TJ)$ by choosing all sites or just the source. Equality holds for uniform successive bonds of strength $J$. On each column any cut either crosses a successive bond or puts the entire column on one side, costing at least the indicated minimum per column. Thus for $T=o(L/J)$ the uniform upper price is $R_G(0)=0$.

For any fixed $`0<q_0<1`$ and nonvanishing contrast, take $j=0,\ldots,\lfloor LI(q_0)/(4\log2)\rfloor$. Then $V_j=mj$, $c_j=m$. Each cut requires total strength at least $nI(q_0)/(4T)$ for sufficiently large $n$. Summing gives

$$
 \sum_e J_e=\Omega(nL/T),\qquad \sum_eJ_e^2=\Omega(nL^2/T^2). \tag{5}
$$

To include a cap on the operator norm of all additions, suppose the maximum degree is $D\ge1$. Greedy edge colouring partitions the edges into at most $2D-1$ matchings. On one matching take the product of top Bell eigenvectors of each bond, and another product of bottom eigenvectors, with unmatched qubits tracial in both. Every single-site marginal is tracial. All other bonds see the same product marginals in both tests. The difference of the two means of $K$ is therefore the sum of the spectral widths of the matched bonds. A traceless matrix in dimension four has width at least $4/3$ times its norm. Summing the matching inequalities gives

```math
 \sum_e J_e\le\tfrac32(2D-1)\|K\|.
```

At bounded degree and $`\|K\|\le\eta`$, (5) requires $T=\Omega(nL/\eta)$. The same disjoint cuts show uniformly $\sup\mathcal F_T/n\to0$ at smaller order. Otherwise along a subsequence $\mathcal F_T\ge \epsilon n$ and the proof of (5) applies with $\epsilon$ in place of $I(q_0)$. This proves the second zero-price regime.

## 4. The price of maintaining the interaction

Use the reference bare generator $H_0=A_0+B$ and define the equilibrium mismatch

$$
 \Xi=D(\tau_{H_0}\Vert\tau_{H_0+K}),\qquad
 \mu=(1+e^{2G})^{-2}.
$$

For the actual reference launch $\rho$, adding $K$ changes the price relative to the sum of the two bare prices by $\Xi+\mathrm{Tr}[(\rho-\tau_{H_0})K]$. In the exchange design below the second term vanishes. For general interactions the two quantities can differ. Neither quantity measures the full cost of manufacturing or resetting a reader.

For any additions of the specified form,

$$
 \boxed{\displaystyle
 \Xi\ \ge\ \frac{\mu}{4(1+J)(2D-1)}\sum_eJ_e^2 .} \tag{6}
$$

**Proof.** Write $\tau=\tau_{H_0}$. On one matching replace each two-site marginal $\tau_e$ by $\sigma_e=\tau_e-c h_e$, $c=\mu/[2(1+J)]$, taking a product across pairs and remaining single sites. These matrices are positive because $\tau_e\ge\mu I$. Their one-site marginals are unchanged. Hence only matched pairs contribute to $\mathrm{Tr}[(\tau-\sigma)K]$, each contributing $`c\mathrm{Tr}\,h_e^2`$. In the two eigenbases the scalar inequality $\log x\le x-1$ gives

```math
 D(\sigma_e\Vert\tau_e)
 \le \mathrm{Tr}(\sigma_e^2\tau_e^{-1})-1
 \le c^2\mu^{-1}\mathrm{Tr}\, h_e^2 .
```

Indeed each log eigenvalue ratio is weighted by the eigenvalue of $\sigma_e$ times the squared overlap. Expanding the square under the trace cancels the linear term. Positivity of $D(\sigma\Vert\tau_{H_0+K})$ now gives $\Xi\ge\mathrm{Tr}[(\tau-\sigma)K]-D(\sigma\Vert\tau)$. Add the pair bounds and take a matching of greatest squared strength. Since $c-c^2/\mu\ge c/2$ and $`\mathrm{Tr}\,h_e^2\ge J_e^2`$, (6) follows. With (5), $\Xi T^2=\Omega(nL^2)$ at fixed bounded degree and strength.

## 5. An autonomous construction reaching the scales

Use independent columns with no transverse couplings. Launch each reader site in $\omega_q=(I+qZ)/2$, $0\le q\le p$. Use the engineered spin chain of [Christandl and collaborators](https://arxiv.org/abs/quant-ph/0309131) and [Albanese and collaborators](https://arxiv.org/abs/quant-ph/0405029). On each column, length $2L$, add

```math
 K_{\rm col}=\sum_{j=1}^{2L-1} J_j O_j,\qquad
 O_j=(X_jX_{j+1}+Y_jY_{j+1})/2,\qquad
 J_j=\frac{j_*}{L}\sqrt{j(2L-j)},\qquad
 t_*=\frac{\pi L}{2j_*}.
```

Here $`0<j_*\le J`$. A single excitation sees the matrix of $`(j_*/L)\sum X`$ on the symmetric subspace of $2L-1$ binary sites, in the basis of normalised sums at each weight. Counting the single flips between adjacent weights gives $J_j$. At $`t_*`$ every binary site flips up to phase, reversing the weight list. The eigenvalues are

```math
 \lambda=(j_*/L)(1-2L,3-2L,\ldots,2L-1).
```

For several excitations the hopping generator is the sum of the single excitation operators on the antisymmetric tensor space. In ordered position basis a hop onto an occupied site vanishes and a legal adjacent hop preserves order, giving exactly the spin matrix. Its evolution is the corresponding exterior power. The reversal therefore maps each occupied set onto its reflection up to phase. The common field only adds phases. All diagonal configurations are mirrored **in the full spin space**.

At $`t_*`$ the reference source is $\omega_q^{\otimes n}$ and the reader is tracial. The reader receives energy $Gnq$ and entropy $nI(q)$. Also $\langle K\rangle=0$ initially and throughout the reference run since $[H_0,K]=0$. The single excitation spectrum gives independent occupation costs $2G+\lambda$ in the partition sum. Hence

$$
 \frac{\Xi}{n}=\frac1L\sum_\lambda
       [\log\cosh(G+\lambda/2)-\log\cosh G].
$$

The linear term sums to zero, and the second derivative lies between $`\mathrm{sech}^2(G+j_*)`$ and one. Summing $\lambda^2$ yields

```math
 \mathrm{sech}^2(G+j_*)\,c_L\le\Xi/n\le c_L,\qquad
 c_L=\frac{j_*^2(4L^2-1)}{12L^2}.
```

Choosing $`j_*=\pi L/(2T)`$ when admissible saturates the order in (6) combined with (5). For the norm cap take $`j_*=\min(J,\eta/(2n))`$ since there are fewer than $2n$ bonds. At fixed $\eta$ the total mismatch is then $O(1/n)$. At $q=\tanh G$ the bare reader has zero preparation price. At other $q$ its price per site is $D(\omega_q\Vert\omega_{\tanh G})$.

## 6. One local read and a converse against every rival

Let $\langle\cdot\rangle$ denote the final rival expectation. Conservation gives the source energy drop $Gnq+\langle B+K\rangle$. Unitary entropy conservation and subadditivity imply the source loses at most $nI(q)$ entropy, the maximum the reader can gain. Subtract the nonnegative final source relative entropy to $\tau_A$ from the initial one to get

$$
 C(A)\ge n[Gq-I(q)]+\langle B+K\rangle . \tag{7}
$$

No commutation, locality or approximation of $A$ was used. Write

$$
 M=nG+\sum_eJ_e,\qquad W=(B+K)/M .
$$

Choose one reader site with weight $G/M$ per site or one bond with weight $J_e/M$ per bond. For the selected observable $O=-Z_i$ or $O=O_e$ return success with effect $(I+O)/2$. The overall probability is $(1+\langle W\rangle)/2$. This random setting is supplied externally at inspection. Equivalently, some fixed local setting has at least the difference in the averaged probabilities.

At $`t_*`$ the reference has success probability $1/2$. Passing forces $\langle B+K\rangle=o(n)$ since $M\le n(G+2J)$. Taking $q=\min(p,\tanh G)$ in (7) gives the promised lower price. Together with (1) this proves the exact result of §1. With $`\|K\|\le\eta=O(1)`$, $\langle K\rangle=o(n)$ automatically and the average of single reader sites alone suffices.

The same measurement detects $A_a$ even beyond the saturation of the price curve. Its initial mean is at most $G\sqrt n$ and its least energy is at least $-Ga$. Thus at all times under this rival,

$$
 M\langle W\rangle\le G(a+\sqrt n-nq).
$$

For $q>q_0$ this gives a positive limiting contrast at the mirror time. At $`p<q_0`$ even unbounded contact strengths cannot help in subexponential time by the all-sites cut in (1). Section 7 addresses equality for a more powerful terminal measurement.

**Timing.** In the reference only the $m$ central bonds change total reader energy. The commutator norm gives $`|\langle B\rangle_t|\le 2Gmj_*|t-t_*|`$. The expectation of $K$ stays zero. At relative timing error at most $\theta$ the reference probability therefore differs from $1/2$ by at most $\pi Gn\theta/(2M)$. The exact rate follows for $\theta=o(1)$ and a fixed price gap tolerates some fixed timing error. A clock capable of scheduling that inspection is still an input.

**Why an average entropy bound alone changes the answer.** Suppose one instead allows any reader state with entropy deficit at most $nb$ for fixed $b>0$. Put $q=\tanh G$ and $f=\min(1,b/I(q))$. The state

```math
 f\,\omega_q^{\otimes n}+(1-f)I/2^n
```

satisfies this budget by concavity of entropy. On the second branch the joint input is tracial and stays so in both installations. The probability difference is exactly $f$ times that of the first branch, even with no label revealing which branch occurred. Passing forces the full $\log\cosh G$ at the mirror time for every fixed positive $b$. At $b=0$ the reader is tracial and every rival passes. The product restriction in the intermediate rate theorem carries real information about available memory.

## 7. What happens at the threshold?

Allow a global terminal measurement, $`0<p<1`$, $a/n\to p$, and $\log(1+T)=o(\sqrt n)$ with a mirror time available. Then maximal contrast against $A_a$ tends to zero **if and only if**

$$
 z_n=(a-np)/\sqrt n\longrightarrow+\infty .
$$

In particular at exact equality $a=np$ there is a nonvanishing distinction. Equation (1) proves the forward invisibility estimate when $z_n\to+\infty$. For every fixed $\delta>0$ the all-sites cut leaves an exponent at most $\chi-I'(p)z_n\sqrt n$ by convexity. Here $\chi=O_\delta(\sqrt n)$. Take the limit and then send $\delta$ to zero.

For the converse use the mirror with $q=p$, and put $`V=G(|S|-a)_+`$. Measure the spectral distribution of $Q=K+V$. The rival conserves $Q$ exactly since its generator is $H_0+Q$ and $[H_0,Q]=0$. Its distribution is therefore the launch distribution. In the reference at the mirror time the reader and source have exchanged their biases. Both the launch and the reference output are diagonal. For either one,

$$
 \langle Q\rangle=\langle V\rangle,\qquad
 \langle Q^2\rangle=\langle V^2\rangle+\langle K^2\rangle,\qquad
 \langle K^2\rangle\le\sum_eJ_e^2\le2nJ^2 .
$$

Distinct exchange bonds cannot return a word to itself in two allowed hops. The launch moments of $V$ are exponentially small by the tracial sign tail. In the reference output, for $z_n\to z$ finite, the central limit theorem gives

```math
 \frac{\langle V\rangle}{G\sqrt n}\longrightarrow
 \mathbb E[(\sqrt{1-p^2}\,N-z)_+]>0,\qquad N\sim \mathcal N(0,1).
```

The negative sign tail is exponentially small. Bounded second moments of the centred, scaled sign sum ensure convergence of the means. The second moment of $V$ is $O(n)$ here by $`V/G\le |S-np|+(np-a)_+`$. For the two distributions $u,v$ of $Q$, Cauchy–Schwarz gives

$$
 {\rm TV}(u,v)\ge
 \frac{(\mathbb E_u Q-\mathbb E_v Q)^2}{2(\mathbb E_u Q^2+\mathbb E_v Q^2)} .
$$

This stays bounded away from zero. Along $z_n\to-\infty$ use $\langle V\rangle\ge G(np-a)$ in the reference output and the same second moment inequality to reach the same conclusion. Any sequence failing $z_n\to+\infty$ has a subsequence of one of these two types. This proves the criterion. The measurement of $Q$ can require collective access across the system. Whether a single local read attains this fluctuation scale is open here.

## 8. A finite falsification test of the stated model

Take one column with $32$ source and $32$ reader qubits, $G=1$, $`j_*=0.15`$, $q=\tanh1$. Use the weighted local measurement at $`t_*=335.1032164`$ in thermal time units. Allow relative timing error $0.02$ and a further absolute probability error at most $0.01$ per trial, covering all other deviations from the stipulated ideal model. Then $M=39.524245815$. The reference succeeds with probability at least $0.46456$. By (7) every rival with $C(A)/n\le0.1$ succeeds with probability at most $0.37489$.

In $2,048$ independent launches take at least $860$ successes to reject that low-price class. Using unrounded probabilities, Hoeffding bounds the probability of false rejection by $0.000247$ and of missing the reference by $0.000285$. Intermediate rivals are unconstrained by this decision. The error budget, independent launches, initial states and implemented operators must be justified separately before applying the test. A measured violation might invalidate one of those assumptions. This is a proposed spin-system comparison, with **no experimental data**.

[The script](spread.py) uses Python, NumPy and SciPy. Run it with Python 3 from this directory. [The recorded output](spread.txt) checks 80 cut and time combinations for noncommuting pairs, full spin matrices through eight qubits, exhaustive small graph cuts, one-excitation mirrors through 512 sites, partition costs and the trial design. At $p=0.5$, $G=1$, $J=0.15$ and exact threshold, the global contrast lower bound is $0.12869$ for $8,192$ source qubits by binomial moments. Large systems use the spectral or moment reduction, with no claim of a full matrix simulation there. The small systems need not satisfy the asymptotic separation sharply.

The mechanism draws on known spin transfer. Related bounds on propagation of quantum resources include [Bravyi on entangling rates](https://arxiv.org/abs/0704.0964) and [Devulapalli and collaborators on routing through bottlenecks](https://arxiv.org/abs/2505.16948). The question here is when a local observer can force the calibration price of an unknown source through a rare-sign test and an energy balance. No general priority claim is made.

The result connects the thermal price of a law to graph volume, contact strength and inspection time. A thin contact can postpone a distinction even if all possible terminal measurements are granted. A designed local dynamics can remove that limitation on the proved time scale. The construction assumes the sites, their couplings, the ability to add bonds inside the source and the ability to select a time. Deriving any of these structures from observer requirements remains a separate problem.
