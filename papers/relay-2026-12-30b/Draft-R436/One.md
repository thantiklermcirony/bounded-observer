# One system, many visits

**Daniel John Murray · Bounded Observer R436 · 30 December 2026 · Written theorem for review**

[Guide](README.md) · [General bound](Chain.md) · [Initial order](Label.md) · [Prior work](Context.md) · [Checks](reuse.py) · [Values](reuse.txt)

A laboratory can repeat its preparation. Can it also repeat the hidden part of the world that the preparation never reached? Here we solve a version of that question. Even unlimited work on the visible part can leave the same mistake invisible forever. A quantitative condition on how the unobserved part changes restores a sharp reliability guarantee.

## 1. Access and question

Fix a nonzero **known** elapsed time $T>0$. This changes the timing question asked in [R435](../Draft-R435/Window.md). A device acts on $n\ge1$ identified spins of dimension $d=2^n$, together with an inaccessible finite system of dimension $h$. Write $\tau$ for normalized trace with dimension indicated by its argument, $`\|A\|_2^2=\tau(A^\dagger A)`$, and $K$ for the known candidate acting on the identified spins alone. Every visit applies the same joint unitary $e^{-iTH}$. There are $N\ge1$ visits. The observer may prepare, measure, save and process the accessible registers, add an isolated reference and run the known inverse $e^{iTK}$. There is no control on the hidden system, no access inside a visit and no independent chance to refresh it by waiting longer.

The hidden state starts maximally mixed, independent of the observer. Between each two visits the hidden system passes once through a channel $\Phi_i$, acting on it alone. The channels are unital, trace preserving, completely positive and have no further memory. For every traceless hidden matrix $X$ require

```math
 \|\Phi_i(X)\|_2\le\lambda\|X\|_2,\qquad 0\le\lambda\le1 .
```

This parameter limits how much of a distinction the hidden system can retain. Its value is supplied. Identity evolution is allowed at $\lambda=1$. At $\lambda=0$ the hidden state is replaced by normalized identity with all correlations erased.

Use the free prediction error

```math
 \mathcal E(T)=\sup_{\|X\|_{\rm op}\le1}
 \|e^{iTH}Xe^{-iTH}-e^{iTK}Xe^{-iTK}\|_2
```

over active matrices. Agreement means $\mathcal E(T)=0$. A bad law has $\mathcal E(T)>\epsilon$ for fixed $0<\epsilon<2$. This criterion measures operator error in normalized Hilbert–Schmidt norm. It differs from the largest difference of scalar trace responses between active observables. The criteria refer to the unprobed dynamics at $T$ only. They leave the interval between zero and the tolerance unclassified.

## 2. Exact worst case

Among all tests that never flag exact agreement, the smallest possible **supremum** of the miss probability over bad laws, arbitrary finite hidden dimensions and the stated channels is
$$
 \boxed{R_N=(1-a)[1-(1-\lambda)a]^{N-1},
 \qquad a=\epsilon^2/4 .}
$$
The observer can use arbitrary adaptive processing on accessible registers between visits. Neither coherent strategies nor a record of every outcome can improve the worst case. This statement counts visits and allows unlimited ancillary resources. For a positive allowed false alarm probability $\beta<1$ replace $R_N$ by $(1-\beta) R_N$ if an independent final randomized decision is allowed.

| Retention bound $\lambda$ | Visits needed for $\epsilon=0.1$ and miss at most 5%, no false alarms |
|---:|---:|
| 0 | 1,197 |
| 0.5 | 2,395 |
| 0.9 | 11,973 |
| 0.99 | 119,729 |
| 0.999 | 1,197,292 |
| 1 | No finite count suffices |

The [calculation](reuse.txt) tests both sides of each threshold. For a requested miss ceiling $\alpha\in(0,1)$ take one visit if $1-a\le\alpha$. Otherwise for $\lambda<1$ use
$$
 N=1+\left\lceil
 \frac{\ln(\alpha/(1-a))}{\ln(1-(1-\lambda)a)}
 \right\rceil .
$$
This can be much smaller than the examples in R435. Those examples allow an unknown time and test a whole prediction interval. The costs are for different tasks.

## 3. A detector attaining the upper bound

Write $U=(e^{iTK}\otimes I)e^{-iTH}$ and $`M=\mathrm{Tr}_{\rm active}(U)/d`$. The orthogonal projection of $U$ onto spectator-only matrices is $I\otimes M$. Thus $q=\tau(M^\dagger M)\le1$ and the squared distance to the projection is $1-q$. Conjugating the active test set by $e^{iTK}$ maps it onto itself. Consequently

```math
 \mathcal E(T)=\sup_{\|X\|_{\rm op}\le1}\|[U,X]\|_2
 \le 2\|U-I\otimes M\|_2=2\sqrt{1-q}.
```

If the error is zero, $U$ commutes with every active matrix unit. Comparing its blocks makes it spectator only, so $q=1$.

Prepare the active system and an isolated reference in a maximally entangled state, for example $d^{-1/2}\sum_i|i,i\rangle$. After the visit and the known inverse, test whether the pair returned to that state. A changed label raises red. Projecting back onto the initial state compresses $U$ to $M$ on the hidden system, since the active marginal is $I/d$. In particular $`\|M\|_{\rm op}\le1`$ and the unnormalized hidden update on a quiet trial is
$$
 \mathcal B(X)=M X M^\dagger.
$$
Use fresh active pairs at each visit. A single quiet outcome has probability $q$ from the initial hidden state, but later ones can be biased by that outcome. The probability of all visits being quiet is
$$
 s_N=\tau\big(\mathcal B\Phi_{N-1}\mathcal B\cdots\Phi_1\mathcal B(I)\big)
 \le q[\lambda+(1-\lambda)q]^{N-1}.
$$
The [proof](Chain.md) does not assume independence of outcomes. A bad prediction forces $q<1-a$, giving the stated bound. Exact agreement always stays quiet. With false alarm allowance $\beta$, raise an additional independent red with that probability on an otherwise quiet run.

## 4. Why no accessible strategy can improve it

Mark a rational fraction $w>a$ of hidden basis states. On the unmarked states let the visit act exactly as $e^{-iTK}$. On the marked states let it act as $e^{-iTK}Z_1$ with a balanced sign flip of the first spin. A static block diagonal Hamiltonian realizes this at the chosen time by taking a Hermitian logarithm of each block. The label itself never changes within a visit. Then $M$ is the unmarked projector. An active Pauli $X_1$ after the change of test coordinates gives commutator norm $2\sqrt{w}$. The preceding inequality proves that this is the exact error.

Choose the permitted channel
$$
 \Phi(X)=\lambda X+(1-\lambda)\tau(X)I .
$$
This model has an ordinary classical description. Keep the label with probability $\lambda$ or draw it uniformly again. The probability of seeing **no marked label in the entire schedule** is
$$
 (1-w)[1-(1-\lambda)w]^{N-1}.
$$
Conditional on this event, every accessible operation has exactly the law it has under agreement. The event is independent of the observer's actions. This argument covers adaptive tests, entangled inputs and early stopping by extending an unused schedule with dummy visits. The observer who allows false red at most $\beta$ must miss with conditional probability at least $1-\beta$. Taking the supremum as rational $w$ decreases to $a$ proves the matching lower bound. No assumption that an arbitrary quantum hidden system follows a classical path was used for the upper bound.

With a permanent hidden label, repeating a perfect test eight times can miss with probability $1/2$ where a fresh-draw calculation says $1/256$. This occurs at $w=1/2$. The observer may have performed every visible operation correctly. What failed is the belief that each repeat exposed an independent part of the hidden world.

The contraction assumption is sufficient to control the worst case. A particular nonmixing device might still be easy to diagnose. Neither the value of $\lambda$ nor the physical supply of fresh active preparations follows from the framework's starting law.
