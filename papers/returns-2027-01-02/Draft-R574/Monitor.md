# Five ticks at a quantum detector

**R574 · A test of which hidden dynamics can reproduce a return record**

[Four circuits](circuits/) · [Exact recurrence and scorer](monitor.py) · [Numerical checks](monitor.txt) · [Independent statevectors](circuits/qverify.txt) · [Lean](Returns.lean) · [Four-tick limit](Sharp.md) · [Long records](Memory.md)

An observer asks just one question after each step. Has the system returned to its starting state? At high coherence three readings can rule out a particular class of classical dynamics. With no independent calibration of the port probability, five suffice for every positive retained coherence at the level of exact probabilities. Four cannot always suffice at weak coherence. An independent stationary calibration lowers the worst-case horizon to four ticks. Even reading every finite word forwards and backwards in a stationary preparation would miss the obstruction if the only test were time reversal.

## 1. Precisely which explanation fails

Consider any finite time-homogeneous Markov chain satisfying detailed balance with a positive stationary law $\pi$. The detector is passive and reports membership in a fixed set $O$. Start at a single return state, or sample the initial state from $\pi$ conditional on $O$. If $O$ has hidden states the latter requirement matters. Count a hold there as a return. Let $T$ denote the first positive return tick and

$$
 S_n=\Pr(T>n+1),\qquad n=0,1,\ldots .
$$

Let $K$ be the transition matrix restricted to the complement of $O$. It is self-adjoint in its stationary weighted scalar product. By reversibility, the stationary outward flow into state $i$ outside $O$ equals $`\pi_i[(I-K)\mathbf1]_i`$. Consequently

$$
 S_n=\langle \mathbf1,(I-K)K^n\mathbf1\rangle_\pi/\pi(O)
     =\sum_j w_j\theta_j^n,
 \quad w_j\ge0,\quad -1\le\theta_j\le1.
$$

Here $`w_j=(1-\theta_j)\|\Pi_j\mathbf1\|_\pi^2/\pi(O)`$ where $\Pi_j$ is the spectral projector. This is the finite reversible spectral argument used in [Returns](Returns.md). Negative eigenvalues are permitted. Thus every square polynomial has a nonnegative weighted average. Two useful choices are $(3\theta-2)^2$ and $(4\theta^2-\theta-1)^2$. They require

$$
 W_3=4S_0-12S_1+9S_2\ge0,\qquad
 W_5=S_0+2S_1-7S_2-8S_3+16S_4\ge0 .
$$

The full three by three matrix with entries $S_{i+j}$, $0\le i,j\le2$, must be positive semidefinite. Arbitrary mixtures of allowed preparations preserve these inequalities. Their violation eliminates the whole stated class without estimating the number of hidden states.

## 2. A system with the same one-step records throughout

Use two qubits in the symmetric subspace with basis $|00\rangle,(|01\rangle+|10\rangle)/\sqrt2,|11\rangle$. Start in the first state. Apply $R_x(\pi/2)$ to each qubit, then measure whether the state is $|00\rangle$. Repeat with the same tick. Following a miss, multiply the coherence between the two remaining basis states by a real number $z\in[0,1]$. Discard the environment. The gate on the three states is

```math
 U=\begin{pmatrix}
 1/2&-i/\sqrt2&-1/2\\
 -i/\sqrt2&0&-i/\sqrt2\\
 -1/2&-i/\sqrt2&1/2
 \end{pmatrix}.
```

The two-outcome measurement preserves the missed subspace. The extra channel is equivalent to resolving the two states on a fraction $1-z$ of misses and ignoring that result. A different protocol that always measures each individual qubit can erase the effect. This $U$ is symmetric under transpose but is **not** a self-adjoint involution. This distinction separates it from the positive operator construction in [Quantum](Quantum.md).

With input $I/3$ on the symmetric subspace the monitored process is stationary. Each binary observation has port probability $1/3$. Its joint law with the next binary observation is independent of $z$, because the state conditional on one stationary outcome is maximally mixed within the reported sector. All finite stationary words have exactly the same probability as their reversals. To see this, insert the optional fine projectors explicitly, including square roots of the mixing probabilities. They are diagonal real matrices. Each resolved word has probability one third the squared Frobenius norm of the product of those matrices alternating with $U$. The first unitary on the stationary input drops out. Transposition reverses the remaining product and preserves its norm. Sum over unreported choices. This reversibility of words does not guarantee an underlying passive detailed-balance Markov chain.

## 3. An exact separation

Rephase by $\mathrm{diag}(1,i,1)$ on the left of $U$ and its inverse on the right. In that representation all entries are real. Following a first miss write the unnormalized two-state density as

```math
 \begin{pmatrix}u&w/\sqrt2\\ w/\sqrt2&v\end{pmatrix},\qquad
 (u_0,v_0,w_0)=(1/2,1/4,-z/2).
```

The lower block acting before the next miss is $`\left(\begin{smallmatrix}0&1/\sqrt2\\-1/\sqrt2&1/2\end{smallmatrix}\right)`$. Multiplication, projection and the dephasing give

$$
 (u',v',w')=(v/2,\ u/2+v/4-w/2,\ z(v-w)/2),\qquad S_n=u_n+v_n .
$$

In particular

```math
\begin{aligned}
 \det (S_{i+j})_{i,j=0}^2&=-z(1+z)^3/512,\\
 W_3&=27/64-15z/8-9z^2/8,\\
 W_5&=z(-1+5z/4+z^2-z^3/2).
\end{aligned}
```

For $`0<z\le1/4`$, $W_5\le-5z/8$. For $z\ge1/4$, $W_3\le-15z/32$. Thus

$$
 \boxed{\min(W_3/12,W_5/16)\le-5z/128.}
$$

The [formal proof](Returns.lean) in namespace `Monitor` checks both reversible inequalities for arbitrary finite positive moment weights and the recurrence through the five-tick obstruction, including the determinant and uniform bound. The identification of the physical operations with the recurrence and of the classical models with positive spectral weights is a written proof.

Each normalized score has range of length one. Total variation distance between two laws bounds the expectation difference of any such score. The five-tick first-return law is therefore at least $5z/128$ away from every allowed classical alternative. [Sharp](Sharp.md) constructs alternatives with identical first four ticks at weak coherence and obtains an exact distance there. At full coherence $W_3=-165/64$, giving the stronger distance bound $55/256$ from three ticks. The leading two by two determinant equals $(1-5z)(1+z)/32$ and is negative for $z>1/5$.

## 4. Controls and what this does not certify

At $z=0$ the three-state chain with transitions $|U_{ij}|^2$ is symmetric and has the same records. With $z>0$ one can instead randomize the time direction at every step by choosing $U$ or $U^\dagger$ independently with equal probabilities. That is a different instrument and the [operator argument](Quantum.md) then gives positive survival moments. Both choices of monitoring are part of the dynamics being tested.

A hidden port prepared selectively can mislead the test. On the undirected path $o_1,A,B,o_2$ with successive conductances $1,1,3$, report both ends as the port but always start at $o_1$. Then $(S_0,S_1,S_2)=(1,1/2,1/8)$, which violates the first two by two determinant even though the network is reversible. The initial law is wrong for that claim.

A device with a countdown can sample any finite first-return histogram and play it back. A reversible stationary word process may also have memory beyond its current visible symbol. The theorem does not certify quantumness, consciousness or a breakdown of classical probability. [Memory](Memory.md) separates unrestricted finite hidden Markov realizations at imperfect coherence from the exact infinite record at the coherent endpoint. A finite experiment cannot exclude a simulator with arbitrarily many states on the strength of that endpoint argument.

The quantum protocol is an application of monitored first detection. See [Grünbaum and colleagues](https://arxiv.org/abs/1202.3903), [Friedman, Kessler and Barkai](https://doi.org/10.1103/PhysRevE.95.032141) and [the comparison of tracking and local monitoring on IBM processors](https://arxiv.org/abs/2402.15843). The latter uses a different three-site system. Its results do not measure the scores above. See [Run](Run.md) for the exact gate implementation, a proposed sampling plan and the independently simulated outputs. No priority claim is made.
