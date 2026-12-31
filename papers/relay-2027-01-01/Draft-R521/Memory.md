# R521 · What the memory must keep

A memory of Hilbert dimension $d$ can sustain at most $d$ distinct independently repeated laws in an exact mixture. Their long-run records occupy orthogonal subspaces. For an informationally complete probe of a physical channel this statement extends to future experiments with quantum references and feedback. Approximate data require a horizon and an error budget.

[NumPy checks](memory.py) · [Results](memory.txt)

## 1. What counts as a probe

A fixed instrument on a $d$-dimensional memory has completely positive branches $T_z$ on a finite alphabet of size $m$, with $T=\sum_z T_z$ trace preserving. Write $P_n$ for the law of the first $n$ symbols from the specified initial state. The word $w=z_1\dots z_n$ has probability $`\mathrm{Tr}\,T_w(\rho)`$ with $T_w=T_{z_n}\cdots T_{z_1}$. All persistent degrees of freedom influencing the device belong to the memory.

For a physical input and output port assume a fixed completely positive trace-preserving (CPTP) map $\mathcal E$ from input and memory to output and memory. Use private independent choices $x$ of known preparations $\sigma_x$ with probabilities $q_x>0$ and measure output effects $F_y$. Keep the whole symbol $z=(x,y)$. Thus

```math
T_{xy}(\rho)=q_x\mathrm{Tr}_{\rm out}[(F_y\otimes I)\mathcal E(\sigma_x\otimes\rho)] .
```

The table is informationally complete when $H_{xy}=q_x\sigma_x^{\mathsf T}\otimes F_y$ span the Hermitian matrices on one input-output pair. The device receives the state without a second path disclosing its label. The results on symbol laws alone require only the instrument.

## 2. Exact capacity and physical channels

Suppose the observed law is a mixture of independent, identically distributed (iid) sequences,

```math
P_n=\int p^{\otimes n}\,d\mu(p)\qquad(n\ge1).
```

**Every support point has a physical memory representative.** Fix $p$ in the support. Keep the memory after a prefix whose empirical frequency vector is within distance $r$ of $p$, averaging over those prefixes. For a latent law $q$ the mean squared frequency error about $q$ is at most $1/n$. As the prefix length tends to infinity, the selection probability stays bounded below by a positive constant since the ball of radius $r/2$ has positive mass. The joint probability of selection and $`\|q-p\|>2r`$ tends to zero. Choose lengths large enough as $r$ decreases to zero. The selected future laws converge on every fixed word to $p^{\otimes |w|}(w)$. Compactness of the memory state space gives a subsequential limit $\tau_p$ realizing all these probabilities simultaneously.

Two distinct $p,q$ can be distinguished with error tending to zero by empirical frequencies of future probes. Every such test is a measurement on the present memory. By trace-distance contraction the two representative states must have trace distance one, hence orthogonal supports. This applies to **any** representatives of the two laws. Consequently the support has size $s\le d$. The bound is attained by storing $s$ orthogonal labels and repeatedly applying the corresponding channel without changing the label.

In the physical model the component channel is

```math
\Phi_p(X)=\mathrm{Tr}_{\rm mem}\mathcal E(X\otimes\tau_p).
```

It is CPTP by construction and $p(x,y)=q_x\mathrm{Tr}(F_y\Phi_p(\sigma_x))$. Thus each component inherits the private setting probabilities. Positivity of a fitted table alone would be inadequate. A controller given the labels could sample $q_x\mathrm{Tr}(F_y\sigma_x^{\mathsf T})$ with a one-dimensional memory. For a qubit, tomography would infer transposition with a negative Choi eigenvalue.

**All ordinary interventions.** Denote the unnormalized $n$-use Choi matrix by $C_n$, pairing input and output legs by use and tracing out the final memory. Feeding product preparations and measuring each output gives

$$
P_n(w)=\mathrm{Tr}\big[(H_{z_1}\otimes\cdots\otimes H_{z_n})C_n\big].
$$

These operators span. For atoms $p_i$ of weights $\pi_i$, equality of the tables gives $C_n=\sum_i\pi_i J(\Phi_{p_i})^{\otimes n}$. This covers entangled inputs, retained references and adaptive processing at the ports. It gives no access to the internal memory or a chosen dilation.

For an explicit error conversion choose any duals $D_z$ with $X=\sum_z D_z\mathrm{Tr}(H_zX)$ and put $`\kappa=d_{\rm out}\max_z\|D_z\|_{\rm op}`$. If two probe laws differ by total variation $\epsilon_n$, any $n$-use port experiment differs by at most $\min(1,\kappa^n\epsilon_n)$. Indeed the Choi difference has operator norm at most $`2\epsilon_n(\max_z\|D_z\|_{\rm op})^n`$. An event and its complement have positive tester matrices $A,B$. This follows by contracting the network amplitudes with the open port indices and summing squared amplitudes. Normalization on repeated completely depolarizing channels gives $\mathrm{Tr}(A+B)=d_{\rm out}^n$. Pair the difference with $(A-B)/2$. This bound can be expensive even with good calibration.

## 3. What stationarity forces inside

Suppose $T\rho=\rho$. Classify a long prefix by the nearest $p_i$. The error tends to zero. The average conditional memory in each class has a convergent common subsequence over these finitely many classes. Its limit $\tau_i$ realizes the iid law $p_i$. Since forgetting the entire prefix leaves $\rho$ unchanged,

$$
\rho=\sum_i\pi_i\tau_i .
$$

The supports $S_i$ are orthogonal. Also $T\tau_i$ realizes the same law and is orthogonal to every other $S_j$. Applying $T$ to the decomposition and compressing to the sectors gives $T\tau_i=\tau_i$. Each branch preserves $S_i$ since the positive branch outputs on $\tau_i$ sum to $\tau_i$, which is faithful on $S_i$. In the port model $\bar\sigma=\sum_x q_x\sigma_x$ has full rank by spanning. Thus $\mathcal E(\bar\sigma\otimes\tau_i)$ is supported on output times $S_i$. Every physical Kraus operator sends the entire input times $S_i$ into that space, including for inputs entangled with other systems.

For a general initial state, insertion invariance at the start makes $T^r\rho$ predict the same law for every $r$. A limit of their Cesàro averages is stationary and predicts it too. The original state can carry coherences or transient degrees of freedom. For example, coherent control of two different unitaries with a memory qubit initially in $|+\rangle$ gives the product mixture after tracing out that qubit.

**A quantitative constraint on coherence.** For any operator $X$ from $S_j$ to $S_i$, $i\ne j$, write $X=\sqrt{\tau_i}Y\sqrt{\tau_j}$ using inverses on the supports. Then

```math
\|T^n(X)\|_1\le
\|Y\|_{\rm op}\left(\sum_z\sqrt{p_i(z)p_j(z)}\right)^n .
```

For each word expand $T_w$ in Kraus operators $K$. Bound each trace norm by $`\|K\sqrt{\tau_i}\|_{\rm HS}\|Y\|_{\rm op}\|K\sqrt{\tau_j}\|_{\rm HS}`$ and sum using Cauchy–Schwarz. The resulting word probabilities factor, giving the bound. The affinity is strictly below one. The decay concerns discarded probes. It makes no assertion that each selected history destroys coherence at that rate.

**Freedom within a sector.** Set $`\mathcal R_i=\mathrm{span}_{\mathbb R}\{T_w\tau_i\}`$ including the empty word. The exact condition for the iid law there is

```math
\mathrm{Tr}\, T_z(X)=p_i(z)\mathrm{Tr}\,X\qquad (X\in\mathcal R_i).
```

Necessity follows by appending one symbol and sufficiency by induction. This places no such requirement on arbitrary states outside the reachable span. For example, measure the memory in the $X$ basis and write that sign into both output and memory in the $Z$ basis. Ignore the external input. Starting at $I/2$ gives a stationary memory and iid public outputs. Conditioning on an output changes the memory. Starting in an $X$ eigenstate instead makes the first emitted sign certain. If $s=d$, every sector is one-dimensional and the physical Kraus operators are block diagonal with scalar memory labels.

## 4. A finite observation bound without a mixing-time assumption

Take one transcript of length $nL$ in law, with $n\ge2$. Divide it into consecutive blocks of length $L$. Let $F_j$ now denote the empirical symbol vector of block $j$. Write $G$ for the vector of a uniformly chosen later block, independent choice among $2,\dots,n$. Define two observable quantities

```math
u=\mathrm{TV}\left(P_n,\mathbb E[F_1\otimes\cdots\otimes F_n]\right),
\qquad h=\mathbb E\|F_1-G\|_2^2 .
```

The second law in $u$ keeps one uniformly chosen symbol from each block. There exists a mixture $Q_n$ of at most $d$ iid laws, each arising from a physical memory state, with

$$
\boxed{\mathrm{TV}(P_n,Q_n)\le
u+\frac n2\sqrt{m(4d+5)h}.}
$$

The same mixture works on every shorter prefix. This is an existence bound. Its input quantities are population values and require sampling error allowances when estimated.

**Proof.** Given $F_1=f$ of positive probability set $p_f=\mathbb E[G\mid f]$ and $`v_f=\mathbb E[\|G-p_f\|_2^2\mid f]`$. The vector $p_f$ is a possible one-step law. Average the conditioned memory over the ignored steps before a uniformly selected later symbol. The future histogram $G$ itself comes from one common POVM on the memory after block one. Therefore for any disjoint events $B_j$ of $G$ and any separate choices of prefix values $f_j$,

```math
\sum_j\Pr(G\in B_j\mid f_j)\le\sum_j\mathrm{Tr}\,E(B_j)\le d .
```

Form closed balls around $p_f$ of radius $\sqrt{(d+1)v_f}$. Each has conditional mass strictly greater than $d/(d+1)$ by Markov's inequality on its open exterior, including the point-mass case separately. Visit the balls in increasing radius, keeping a ball if disjoint from those kept. There are at most $d$ kept balls. Assign each other $f$ to a kept center $c_f$ whose ball met its own. Then $`\|c_f-p_f\|\le2\sqrt{(d+1)v_f}`$.

Both $`\|f-c_f\|^2`$ and $`\mathbb E[\|G-c_f\|^2\mid f]`$ are at most $`(4d+5)(\|f-p_f\|^2+v_f)`$ by Cauchy–Schwarz and the variance identity. Thus the mean squared discrepancy of a uniformly chosen block from $c_{F_1}$ is at most $(4d+5)h$. Compare the product of the empirical laws to $c_{F_1}^{\otimes n}$ one coordinate at a time. Use $`\|x\|_1\le\sqrt m\|x\|_2`$ and average. This proves the claim for $Q_n=\mathbb E[c_{F_1}^{\otimes n}]$.

If each single ignored insertion changes the entire remaining law by at most $\epsilon$ in total variation through length $nL$, telescoping gives $u\le n(L-1)\epsilon$. Each pair of distinct positions has agreement probability within $(nL-2)\epsilon$ of the first two. Expanding the squared discrepancy by pair agreements gives $h\le2/L+4(nL-2)\epsilon$. At fixed $n,m,d$ taking $L$ of order $\epsilon^{-1/2}$ yields an $O(\epsilon^{1/4})$ bound provided the tests reach that length.

There is no uniform conclusion for all future lengths. A stationary two-state memory can emit the current bit and flip it with probability $p$ after each use. One extra ignored step changes any transcript law by at most $p$ by coupling. Agreement at lag $r$ has probability $(1+(1-2p)^r)/2$, while any iid mixture has the same agreement probability at every lag. For $p=10^{-5}$ the discrepancy forces total variation above $0.24998$ by length $500001$. This example concerns the raw bit instrument.

## 5. A converse from two decoded records

Suppose the observed law on $2L$ uses is within total variation $\epsilon$ of a proposed finite iid mixture with weights $\pi_i$. Suppose a decoder on $L$ symbols identifies the component under that model with average error at most $\eta$. Then

$$
1-\sum_{\text{largest }d}\pi_i\le 2\epsilon+3\eta .
$$

Indeed apply the same decoder separately to both halves, with no external memory carried between decoders. For the observed law their disagreement is at most $2\eta+\epsilon$, and the first decoded distribution is within $\eta+\epsilon$ of the weights. Write $s_i$ for the conditional probability that the second decoder agrees given first label $i$, assigning zero to absent labels. Since the second decoder is one POVM on the intermediate memory, $\sum_i s_i\le d$ by the trace argument above. Hence $\sum_i\pi_i s_i$ is bounded by the largest $d$ weights combined and is at least $1-3\eta-2\epsilon$. For component laws separated by at least $\gamma$ in maximum coordinate difference, nearest empirical decoding in that norm gives $\eta\le2m\exp(-L\gamma^2/2)$ by the bounded-variable inequality.

## Literature and scope

Fuchs, Schack and Scudo derive a representation of exchangeable quantum operations by mixtures of repeated channels. [Process tomography theorem](https://arxiv.org/abs/quant-ph/0307198). Pollock and colleagues develop reconstruction of multi-time processes from a spanning family of controls. [Figure 5 and accompanying argument](https://arxiv.org/pdf/1512.00589#page=5). Benoist, Greggio and Pellegrini study selection of invariant sectors for general quantum trajectories and convergence rates. [Theorems 3.1 and 3.3](https://arxiv.org/pdf/2407.18864#page=6). The arguments here specialize to finite memory with an iid-mixture law or the specified finite transcript data. No experimental validation or priority claim is implied.
