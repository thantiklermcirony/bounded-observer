# What can a closed laboratory force a quantum device to remember?

**Daniel John Murray · Bounded Observer R445 · 30 December 2026 · Written theorem for review**

[Guide](README.md) · [Lower bound](Lower.md) · [Failed approach](Limit.md) · [Laboratory bound](Laboratory.md) · [Entropy bound](Sampling.md) · [Circuit checks](Circuit.md)

A quantum system can leave a record without giving away its entire state. Does the cost of imitating this process still obey the two-budget law for fully distinguishable records? There is a trap. Giving every possible input a predetermined stopping time can destroy interference, even when it gets all the basis survival probabilities right. We prove a result for qubits by putting a stopping rule only on records the interaction actually makes.

## 1 · A precise resource question

Use the closed experiment of [R443](../Draft-R443/Main.md) with the mixed launch of [R444](../Draft-R444/Main.md). At horizon $N$, one port qubit on a quiet visit undergoes
$$
 |i\rangle\longmapsto\sqrt{p_i}|i\rangle|e_{i,N}\rangle,\qquad
 p_i=2^{-d_i/N},\qquad i=0,1 .
$$
The reference discards this new environment. The finite constants $d_i\ge0$ can differ. The unit vectors have overlap magnitude $c_N\to c\in[0,1]$. Write $e^{i\theta_N}c_N$ for the inner product multiplying the $01$ entry apart from the survival factors. The phase can be removed by a known rotation. A first warning of effect $\mathrm{diag}(1-p_i)$ returns a zero port and permanently flags its time. The examiner freezes. The visible time flag is initially quiet.

A laboratory design supplies a fixed unitary before every active visit. Its working dimension includes port, program, clock and records. At each $N$ the simulator receives a catalogue of $J_N$ designs, with $\ln J_N$ polynomially bounded, whose maximum working dimension obeys $\limsup N^{-1}\log_2 D_N\le b$. The uniform error is the largest absolute discrepancy in any event probability, over these designs, all initial working states, terminal times through $N$ and final binary effects on the working laboratory and flag.

One unitary acting on port, flag and private registers must work at every visit. The independent private state $\sigma_N$ of dimension $m_N$ is the same in all tests. No purifier is supplied, no intermediate measurement or reset occurs, and all additional device clocks and storage count. The gate and launch can depend on the horizon and catalogue. Preparation cost, description length, energy and physical duration are separate questions.

Let $a,s\ge0$ bound the upper limits of $(\log_2 m_N)/N$ and $S(\sigma_N)/N$, respectively. All entropies are in bits. Fix $0<\epsilon<1$ as an upper limit on the uniform error. Put
$$
 H_c(z)=h_2\left(\frac{1-\sqrt{1-4z(1-z)(1-c^2)}}{2}\right),\qquad
 d(z)=(1-z)d_0+zd_1 ,
$$
where $h_2$ is binary entropy. The expression for $H_c$ follows from trace one and determinant $z(1-z)(1-c^2)$ of a mixture of two pure records. Define

```math
 R_u=\max_{\substack{0\le x,z\le1\\xd(z)\le-\log_2 u}}xH_c(z),
 \qquad g(u)=\min(b,R_u).
```

**Theorem.** The budgets suffice for every such catalogue sequence exactly when

```math
 \boxed{\displaystyle
 2a\ge g(\epsilon),\qquad
 s\ge\int_\epsilon^1 [g(u)-a]_+\,du .}
```

One sequence of single laboratories is enough for necessity. The statement concerns limiting rates, including equality, and worst-case examinations. It does not give a short circuit or the minimum dimension at an individual horizon.

## 2 · Necessity and the obstacle to a converse

A programmable examiner superposes finite lists of input words and sees the laboratory half of a joint state with the specified environment. For a fixed program and any proposed simulator, launch on its leading $K$ eigenvectors covers at most $m_N K$ laboratory directions in the quiet block. Test the complement. The [spectral proof](Lower.md) chooses lists which force the weight outside these directions to approach the survival probability whenever the rate of $m_N K$ is strictly below the smaller of the examiner rate and the record entropy at that prefix. Taking $K$ equal to the launch rank gives the dimension bound. Taking it to count launch eigenvalues above each threshold and integrating gives the entropy bound. All tests constrain one and the same spectrum.

In the [fully dephased case](../Draft-R444/Encoding.md) an initial uniform variable can decide survival using the cost of every input word. This extension fails. In [a two-visit example](Limit.md), even the most favorable admissible choice of interference within that hard cutoff model changes one event by at least 1.1959 percentage points. This excludes that particular exact implementation. It gives no asymptotic impossibility for general simulators.

## 3 · Charge only the records that exist

Suppose $c<1$. Mark each visit independently with probability $f=N^{-1/4}$. At a mark store the basis outcome $i$ and survive conditionally with probability $q_i$. Without a mark, always survive and apply a dephaser of overlap $`c'_N`$ with the original phase. Set

```math
 q_i=1-(1-p_i)/f,\qquad c'_N=c_N\sqrt{p_0p_1}/(1-f).
```

For $`0<f<1`$ this decomposition exists precisely when
$$
 \max_i(1-p_i)\le f\le 1-c_N\sqrt{p_0p_1}.
$$
Indeed the diagonal, warning and off-diagonal weights must be $1-f+fq_i$, $f(1-q_i)$ and $`(1-f)c'_N`$ in the real phase convention. These equations force the parameters and are sufficient on all matrix units, including in the presence of a reference. [Marker.lean](Marker.lean) proves the scalar equivalence and uniqueness for nonnegative coefficients in range. Our $f$ satisfies the inequalities with strict positive survival for large enough $N$.

A single uniform $u$ now controls survival only through products of the $q_i$ over the outcomes **at marks**. Different marker records are privately orthogonal. Their threshold intervals therefore give the correct probabilities with no requirement to distinguish the inputs between marks. [Laboratory.md](Laboratory.md) proves this identity for coherent controls. It also accounts for the finite table of thresholds and the retained mark plans. The mark density vanishes while the expected number of marks diverges. This allows the costs to be estimated without recording a positive fraction of all input letters.

Fix a lower endpoint $`0<u_0<1`$ and approximate any finite collection of threshold cells with $u\ge u_0$. Put $g_0=g(u_0)$. For any $0\le v\le g_0/2$, a launch flat on $2^{N(v+o(1))}$ occupied directions suffices with private dimension at most $2^{N(g_0-v+o(1))}$ and vanishing uniform error.

* When $b\le R_{u_0}$, [the laboratory construction](Laboratory.md) applies a finite Pauli simulation to the unmarked steps, parking the port on the other steps. It includes every controller and tag in the dimension.
* Otherwise [the entropy construction](Sampling.md) uses a supporting slope at this particular cost budget. A clock and marked outcomes tell the device when to switch between two lists of phase instructions. The proof bounds the unobserved alternatives by a martingale estimate averaged over the plans, then chooses finite lists by matrix concentration. One mixed register can carry both lists in succession. The switch consults no unobserved alternative.

## 4 · Put the thresholds together

Choose a fixed partition $`\epsilon=u_0<u_1<\cdots<u_L=1`$. For each interval use its left endpoint $u_j$ and set $`v_j=[g(u_j)-a]_+`$. By monotonicity $g(u_j)\le g(\epsilon)\le2a$, so $v_j\le g(u_j)/2$ and $g(u_j)-v_j\le a$. The [allocation lemma](Marker.lean) checks this arithmetic. Split intervals further at the actual product values without changing their assigned rate. There are polynomially many cells. Use one device per cell and take a private direct sum with starting weights equal to cell lengths. For $u<\epsilon$ use immediate warning, saving the port privately. This contributes at most $\epsilon$ to the event error. Each kept interval has vanishing error.

The log dimension rate is at most $a+o(1)$ since the number of summands is polynomial. Selector entropy adds $O(\log N)$ bits. Thus the initial entropy per visit is at most

```math
 \sum_{j=0}^{L-1}(u_{j+1}-u_j)[g(u_j)-a]_++o(1).
```

For each fixed partition the construction holds eventually at every horizon. Take successively finer partitions and let the horizon pass the point at which all the overheads and errors for partition $k$ are below $1/k$. Choose these points strictly increasing. The upper sums converge to the asserted integral since the integrand is bounded and nonincreasing. This diagonal choice avoids a uniformity assumption on supporting slopes near $u=1$.

If $c=1$, $H_c$ vanishes identically. Remove the known phases and choose environment representatives $(1,0)$ and $(c_N,\sqrt{1-c_N^2})$. Their limits agree, so the pure-start upper bound of [R443](../Draft-R443/Main.md) gives arbitrarily small positive rates. Taking a diagonal sequence gives rate zero and a pure launch. The phase rotation can be included at every quiet visit. This completes the proof.

## 5 · Scope

At $c=0$ the limiting curve agrees with [R444](../Draft-R444/Main.md), even when the finite records have a small nonzero overlap. At equal costs and no warning the pure rate is $\min(b,h_2((1-c)/2))$. Counting an additional purifier changes the cost by at least the log launch rank. [Boes et al.](https://arxiv.org/abs/1804.03027) study quantum randomness for dephasing. [Douglas](https://arxiv.org/abs/2609.18267) treats repeated use of a fixed channel by arbitrary adaptive users at vanishing error. Here the examiner, loss, tolerance, testing time and initial state all enter. No priority claim is made.

The interaction law and the ability to build a particular gate table are still assumed. Recording only a sparse selection of visits is a construction giving the correct observations. The proof does not establish that nature implements it, that these are the only possible dynamics or that a physical record is a conscious experience.
