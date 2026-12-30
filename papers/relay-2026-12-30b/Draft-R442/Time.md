# Faster visits require a physical interaction

**Daniel John Murray · Bounded Observer R442 · Written checks**

[Study guide](README.md) · [Rate theorem](Main.md) · [Finite examples](time_scale.py) · [Output](time_scale.txt)

The [rate theorem](Main.md) varies the warning effect with the horizon. A decreasing probability of warning says little by itself about the strength of the quiet interaction. Here are explicit ways to check the distinction.

## 1 · One dominant quiet alternative

Suppose the target has a quiet Kraus operator $K_0:S\to A_{\rm out}$ with
$$
 I-K_0^\dagger K_0\preceq \eta I,\qquad 0\le\eta<1.
$$
This bounds the combined weight of all other quiet labels and the warning. By singular value decomposition the isometric polar factor $J$ satisfies

```math
 \|K_0-J\|_\infty\le1-\sqrt{1-\eta}.
```

For any entangled input the dominant output differs from the output of $J$ in trace norm by at most twice this amount, expanding the two factors on either side of the density matrix. Other branches are positive of total trace at most $\eta$. Thus a device using just $J$ each time has complete flagged state error at most

```math
 \min\{1,N(1-\sqrt{1-\eta}+\eta/2)\}.
```

Replace one call at a time. User operations, including those controlled by earlier results, contract trace distance. Extend $J$ from $S$ to a unitary of the output port. If desired add one permanently red but unreachable level. No private growing memory is needed when $N\eta\to0$.

For a physical sufficient condition, take the target to use a pure fresh ancillary input on each visit. In the absence of coupling it stays in a known quiet ancillary state, and the port undergoes a unitary. Assume the true one-step joint unitary differs from this decoupled one by operator norm at most $g$. Projecting onto the orthogonal ancillary complement bounds lost probability by $g^2$, including warnings. Thus $\eta=g^2$ works for $g<1$. For a Hamiltonian coupling of norm at most $b$ during time $T/N$ with $\hbar=1$, $g\le bT/N$ by integrating the interaction-picture derivative. For fixed $b,T$ the total error bound tends to zero. The target's fresh ancillary states and repeated controls are extra resources. This reasoning requires the stated coupling and flag model.

## 2 · At the square-root scale

Suppose instead $\eta\le c/N$ and the number $q$ of quiet alternatives is bounded. For the unobserved Kraus word call every quiet letter other than the dominant one exceptional. The chance that any specified $k$ positions are all exceptional before stopping is at most $(c/N)^k$ by successive conditional bounds, even with feedback. The chance of ever reaching $k$ such letters is at most
$$
 \binom Nk(c/N)^k\le c^k/k! .
$$
Choose $k$ fixed so this falls below the allowed positive error. Send the first discarded quiet children to red as in [R441](../Draft-R441/Main.md). At each depth at most $`\sum_{i<k}\binom Ni(q-1)^i`$ labels survive, giving total dimension $O(N^{k+1})$ with exact warning retention. This proves a polynomial upper bound. It need not give the optimal degree.

## 3 · Identical warning probabilities, opposite memory conclusions

Take $p_N=2^{-1/N}$ and a qubit port. Both instruments have $D_N=(1-p_N)I$, giving the same warning distribution under **every** input strategy. Both survive all $N$ visits with probability $1/2$.

* The first has one quiet operator $\sqrt{p_N}I$. Exact simulation costs $2+2N$ dimensions by [the single-contraction calculation](../Draft-R438/Main.md). Its asymptotic rate is zero.
* The second has quiet operators $\sqrt{p_N/2}I,\sqrt{p_N/2}Z$. The limiting quiet environment can have one full bit of entropy. The [rate theorem](Main.md) gives one qubit of memory per visit at any fixed tolerance at most $1/2$. In fact at tolerance $\epsilon<1/2$ a Bell storage test at $N$ forces at least $(1-2\epsilon)2^N$ dimensions. The target's quiet branch is uniform over $2^N$ orthogonal histories and carries probability $1/2$.

Already the first call distinguishes them on input $|+\rangle$. The probability of quiet and an $X$-minus result is zero for the first and $p_N/2$ for the second. Recording only warning times throws away the very observation that separates these devices.

The second model performs a full dephasing at arbitrarily short intervals. Keeping that strength while shrinking the visit duration requires physical justification beyond the bounded coupling model in §1. This is why the frequency of observations alone cannot determine the memory of a physical world.
