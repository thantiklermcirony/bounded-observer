# Which state leaves the apparatus?

**Daniel John Murray · Bounded Observer R417 · 30 December 2026 · Written calculation for review**

[Guide](README.md) · [Simulation and precedents](Context.md) · [Calculation](bare.py) · [Output](bare.txt)

A device can repeat its first answer perfectly while the qubit it hands to a second laboratory has lost every trace of the measured phase. Three tests separate these possibilities.

1. Keep the record and discard the first device. Can the qubit alone pass the corresponding state test?
2. Demand the correct conditional states and challenge the device with coherent inputs. What accuracy remains available for the answers?
3. Collect outputs from genuinely separate runs. Can their relative phases be tested without importing a clock?

The second question gives a finite resource law. For $n$ qubits kept together, preparing the exact conditional states leaves the discrimination power of a battery shorter by **$n$ energy levels**. This counts retained systems. Repeated questions on one retained qubit have a different cost.

## 1. What a stationary apparatus cannot supply

Use $H_S=\Delta|1\rangle\langle1|$ with $\Delta>0$. The $X$ outcomes have states $|s\rangle=(|0\rangle+s|1\rangle)/\sqrt2$ for $s=\pm1$. The ideal measurement records $s$ and leaves the corresponding state. We call the reduced state available after releasing the apparatus the *bare state*. All operations commute with total energy. Readable flags are energy invariant. Inputs and the apparatus start independent.

If both start stationary, the joint state stays stationary even after conditioning on any positive-probability sequence of invariant records. Partial trace leaves a stationary system. In this qubit example every such bare state is diagonal. For excited population $q$ its trace distance to either target is

```math
 f(q)=\tfrac12\|\mathrm{diag}(1-q,q)-|s\rangle\langle s|\|_1
     =\sqrt{1/4+(q-1/2)^2}.
```

This follows from the two opposite eigenvalues of the difference. The sharp minimum is $1/2$. A laboratory with the appropriate phase standard can check the announced sign by an $X$ test. The diagonal state passes with probability $1/2$ and the ideal state with probability one. The extra phase standard matters.

For example, the energy-sector construction on ground input leaves
$$
 (|0,E_0\rangle+s|1,E_0-\Delta\rangle)/\sqrt2
$$
on that branch, assuming both levels are available. It attains the distance $1/2$ on the released qubit. Repeating the **joint** encoded test gives the same sign with certainty. Averaging over the correct fair record gives the correct bare marginal $I/2$ even though each conditional state fails. This is why the record must be retained.

**Returning the battery.** Suppose the only other registers have zero Hamiltonian. A ground input and a battery returned with unchanged mean energy force $q=0$ on every occupied branch by conservation and positivity. The distance is $1/\sqrt2$, even if the battery was initially coherent. More generally start with a battery energy eigenstate and allow trace distance $r$ from it in the final battery marginal. The probability of a battery energy drop by $\Delta$ equals the mean excited population $\bar q$, so $\bar q\le r$. Convexity bounds the mean conditional distance below by
$$
 f(\min(r,1/2)).
$$
This is attained. Use a fair neutral flag and a rotation in the two-dimensional sector above, replacing the equal amplitudes by $\sqrt{1-q},s\sqrt q$ with $q=\min(r,1/2)$. The battery marginal changes by exactly $q$. The bound assumes the indicated lower rung exists.

There is a second restriction even when energy could be supplied elsewhere. If the **only** initially asymmetric object is a finite coherent reference and its marginal is restored exactly, a covariant operation cannot create time asymmetry in the rest, even allowing final correlations. This is the finite no-broadcasting theorem of [Lostaglio and Müller, Theorem 1](https://arxiv.org/pdf/1812.08214#page=3) and [Marvian and Spekkens](https://arxiv.org/abs/1812.08766). Apply it to the system **together with the recorded flag**, after dephasing the flag in its neutral readout basis. Each diagonal record block must then commute with $H_S$. Restoring the reference only after averaging the signs does not evade the obstruction. A consumed reference can help. For instance, swap a resonant $|+\rangle$ qubit into the system, draw a fair sign and apply $Z$ on the minus branch. This reproduces the ideal instrument on every diagonal input. Its record ignores the input entirely.

## 2. Exact price of keeping the conditional states

Let the system now consist of $n\ge1$ equal-gap qubits. Their computational strings $x$ have energy $h(x)\Delta$, where $h$ counts ones. Supply a battery on $d$ rungs $0,\ldots,d-1$ in units of $\Delta$, arbitrary initial battery state, and arbitrary finite zero-energy memory. No other charged resource is available. A unitary preserves total energy. An invariant pointer reports one sign word $`s\in\{-1,1\}^n`$ with no discarded trials. One may copy its outcome to a neutral register by a sector-preserving isometry and defer the reading. Any mixed apparatus can be purified with a neutral extra register for upper bounds.

For the **challenge** supply each product $X$ eigenstate $|s\rangle$ with probability $2^{-n}$ and score the probability of reporting the entire word correctly. Such inputs are a diagnostic resource beyond the stationary launch. Compare two tasks.

* **Records only.** No constraint on the released qubits.
* **Exact conditional outputs.** On every computational input, each occupied branch reporting $s$ must release the pure product $|s\rangle$. The probabilities may be imperfect. Requiring the individual pure marginals already forces this product.

Write

```math
 T_{n,L}[j,k]=4^{-n}\binom{2n}{n+j-k},\qquad
 0\le j,k<L,\qquad \lambda(n,L)=\lambda_{\max}(T_{n,L}),
```

with out-of-range binomial coefficients zero.

**Result.** The optimal whole-word success probabilities are

| Requirement | Feasibility | Optimal score |
|---|---|---|
| Records only | $d\ge1$ | $\lambda(n,d)$ |
| Exact conditional outputs | $d\ge n+1$ | $\lambda(n,d-n)$ |

The second optimum also gives the exact joint record and bare outputs of the ideal measurement on **all stationary inputs**, including coherence within a degenerate energy subspace. The apparatus need not be returned. These are gate-model optima with real attaining constructions. No autonomous clock or finite-time accuracy is assumed.

### Why $n$ rungs disappear

Use units of one gap. In the second task, coherently correct the recorded signs with controlled Pauli $Z$ gates. Conditional on any recorded word the system now has the same pure state $|+\rangle^{\otimes n}$. Before reading the pointer the entire output on computational input $x$ therefore factors as
$$
 |+\rangle^{\otimes n}|A_x\rangle .
$$
Indeed the reduced state is a convex sum of identical pure states. This also explains why the requirement on basis inputs suffices for superpositions. Undo the correction after reading the pointer.

Let $W(z)$ be the initial battery energy probability polynomial, and $P_x(z)$ the corresponding polynomial for $A_x$, including the neutral memory. Conservation of the entire energy distribution gives
$$
 z^{h(x)}W(z)=\left(\frac{1+z}{2}\right)^n P_x(z).
$$
Taking $x=0^n$ then cancelling the binomial factor gives
$$
 W(z)=\left(\frac{1+z}{2}\right)^n P(z),\qquad
 P_x(z)=z^{h(x)}P(z),\qquad P=P_{0^n}.
$$
Thus $P$ has nonnegative coefficients $p_j$ summing to one and degree at most $d-1-n$. This forces $d\ge n+1$. It also forces initial battery variance at least $n\Delta^2/4$. The distribution condition alone is insufficient for a specified mixed battery. The required phases must be available too.

For the records-only task, use the original joint input vectors before any processing, absorbing the unitary into the effects. Their sector probabilities are the same shifted form with $P=W$. In both tasks we now have vectors $A_x$ whose component $A_{x,e}$ in energy $e$ has norm $u_{e-h(x)}$, where $u_j=\sqrt{p_j}$ vanishes outside $0,\ldots,L-1$. For the second task the pointer acts on the residual apparatus, since it has already been copied into a neutral register.

### Upper bound and attainment

Let $\chi_s(x)=\prod_i s_i^{x_i}$ and $H_{sx}=2^{-n/2}\chi_s(x)$. This real matrix is orthogonal. Let $F_{s,e}$ be the positive pointer effects in sector $e$, summing to identity there. Uniform whole-word success is

```math
 4^{-n}\sum_e\sum_s
 \left\|\sqrt{F_{s,e}}\sum_x\chi_s(x) A_{x,e}\right\|^2
 \ \le\ 4^{-n}\sum_e\left(\sum_x u_{e-h(x)}\right)^2
 =u^\top T_{n,L}u .
```

For the inequality use the triangle inequality in the direct sum over $s$. Each $x$ contributes a vector of norm $`\|A_{x,e}\|`$. The final equality follows by grouping by Hamming weight and convolving two binomial rows. A maximizing real unit vector $u$ can be chosen nonnegative since the matrix entries are nonnegative.

**Records only.** Start the battery in $\sum_j u_j|j\rangle$. In sector $e$ use the rows of $H$ restricted to the valid columns $x$ with $`0\le e-h(x)<d`$. Their outer products sum to identity on that sector in the basis $|x,e-h(x)\rangle$. Applying these rows aligns all contributions for each correct label and saturates the inequality. The associated isometry to a neutral outcome register can retain an arbitrary fixed vector in each original energy sector.

**Exact conditional outputs.** Use the coherent battery amplitudes $\sqrt{[z^j]W(z)}$. For a blank neutral register implement the map on the specified initial battery $|w\rangle$,

```math
 |x\rangle|w\rangle|\mathrm{blank}\rangle\ \longmapsto\
 |+\rangle^{\otimes n}\sum_{j=0}^{L-1}u_j\,|j+h(x)\rangle|x\rangle_M .
```

At each total energy the input vectors are mutually orthogonal as $x$ varies. The output vectors share that property because of $M$. Their norms match sector by sector by the polynomial identity. Mapping normalized vectors and completing real orthonormal bases in each sector proves that the map extends to an energy-conserving unitary. Read $M$ in the $H$ basis, then apply $Z$ wherever the reported sign is negative. This gives the desired product state and equality in the score bound.

In the effective record effect for $s$, the ideal matrix element $H_{sx}H_{sy}$ is multiplied by
$$
 \sum_e u_{e-h(x)}u_{e-h(y)} .
$$
The factor equals one whenever $h(x)=h(y)$. This proves equality on every stationary input, including entangled ones. For the minimum $d=n+1$, $P(z)=1$ and the factor vanishes between different energies. Perfect agreement throughout that stationary test set can coexist with substantial loss on coherent challenges.

### Numbers and scale

For one qubit the matrix has diagonal $1/2$ and neighboring entries $1/4$. Its top eigenvector has components proportional to $\sin((j+1)\pi/(L+1))$, as is verified by the addition formula with zero endpoints. The optimal bias, twice the accuracy minus one, is therefore $\cos(\pi/(d+1))$ for records alone and $\cos(\pi/d)$ with exact retained states. The former is the established finite-ladder result of [Navascués and Popescu, Eqs. 33–34](https://arxiv.org/pdf/1211.2101#page=16). The absence of a perfect sharp measurement on unrestricted inputs agrees with the [Wigner–Araki–Yanase theorem under the Yanase condition](https://arxiv.org/abs/2208.13494). No priority claim is made.

| Retained qubits $n$ | Rungs $d$ | Best word score, records only | Best word score, exact conditional states |
|---:|---:|---:|---:|
| 1 | 2 | 0.750000 | 0.500000 |
| 1 | 3 | 0.853553 | 0.750000 |
| 2 | 3 | 0.761182 | 0.375000 |
| 2 | 6 | 0.910794 | 0.836573 |
| 4 | 5 | 0.803771 | 0.273438 |

**A size estimate.** For either task with the indicated $L$,
$$
 \tfrac12\left(1-e^{-\pi^2 n/(16L^2)}\right)
 \ \le\ 1-\lambda(n,L)\ \le\ \frac{n\pi^2}{4(L+1)^2}.
$$
For the right inequality regard $T_{n,L}$ as the restriction of the $n$-step walk with probabilities $1/4,1/2,1/4$ at increments $-1,0,1$. It includes every path counted by $T_{1,L}^n$, hence testing the positive sine vector gives success at least $\cos^{2n}(\pi/(2(L+1)))$. Apply Bernoulli's inequality. For the left inequality the quadratic form is the average over $[-\pi,\pi]$ of
$$
 \left|\sum_j u_j e^{ij\theta}\right|^2\cos^{2n}(\theta/2).
$$
This follows by binomial expansion. The first factor has average one and is at most $L$ by Cauchy–Schwarz. At most half its mass lies in $|\theta|<\pi/(2L)$. Outside this interval use $\cos t\le e^{-t^2/2}$ for $0\le t\le\pi/2$, by integrating $\tan t\ge t$. Thus at small allowed whole-word error $\epsilon$, the usable length $L$ scales as $\sqrt{n/\epsilon}$ within constant factors. Exact retained states require the additional $n$ rungs.

## 3. A test without an external phase standard, and its failure mode

Collect $n$ equal-gap outputs, keep the records and align the reported signs by local $Z$ gates. The ideal target is $|+\rangle^{\otimes n}$ up to a common phase rotation. Relative phases must be preserved in transport. A common unknown delay is harmless. Independent random delays could destroy the effect.

Let $m_k=\binom nk$ and let $D_k$ be the normalized equal superposition of all computational strings of weight $k$. Test against the entire class of states diagonal in the product energy basis, allowing arbitrary populations and classical correlations. At false-positive ceiling $\alpha\in[0,1]$, the most powerful energy-invariant pass effect and its ideal pass probability are
$$
 F=\sum_{k=0}^n\min(1,\alpha m_k)|D_k\rangle\langle D_k|,
 \qquad
 P_{\rm pass}=2^{-n}\sum_{k=0}^n m_k\min(1,\alpha m_k).
$$
Indeed every computational diagonal entry of an allowed pass effect must be at most $\alpha$. Its expectation in $D_k$ is bounded by both one and its sector trace $\le\alpha m_k$. Energy invariance removes all cross-sector terms, and the displayed effect attains every bound together. At $n=14$ and $\alpha=0.01$ ideal acceptance exceeds **99.74%**. The claimed error control requires the diagonal null hypothesis.

For independently prepared lifted outputs with bare state $I/2$ the narrower null is $I/2^n$. Projecting onto the span of all $D_k$ gives ideal acceptance one and null acceptance $(n+1)/2^n$. It is optimal for equal priors because the pinched ideal density minus the null is nonnegative on that span and negative on its complement.

**A shared battery can reproduce every ideal pass rate.** Start all qubits in the ground state and use one sufficiently high energy eigenstate $E_0$ across all the lifted readings. After sign correction the conditioned joint state is
$$
 2^{-n/2}\sum_x |x\rangle |E_0-h(x)\Delta\rangle .
$$
This follows one qubit at a time by appending the two equal-amplitude alternatives and their compensating shifts. Tracing out the common store leaves exactly $\sum_k m_k2^{-n}|D_k\rangle\langle D_k|$. Each separate qubit is maximally mixed. Yet every energy-invariant test on the collected qubits has **the same distribution as on the ideal product**. The pooled test detects relative coherence. Inferring coherent single-qubit preparation also requires a justified separation of the apparatuses or another calibrated reference.

The [matrix checks](bare.py) compare every sector Gram matrix for the construction, test conditional states and stationary inputs, and verify both pooled effects against the shared-store example. The probability at fourteen qubits uses an exact rational sum. These are synthetic checks under stated assumptions.
