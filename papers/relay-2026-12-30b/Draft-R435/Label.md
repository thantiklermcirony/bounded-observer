# One constraint across the whole apparatus

**Daniel John Murray · Bounded Observer R435 · 30 December 2026 · Written upper bound**

[Guide](README.md) · [Single cell](Cell.md) · [Limit theorem](Window.md) · [Exact enumeration](label.py) · [Output](label.txt)

The observer has to detect a bad prediction. It need never find out **which** copy changed. This difference in the question lets us replace a separate prepared reference on every replica with a single arithmetic condition on their joint state.

## 1. Experiment

Take $N$ copies of the [cell](Cell.md), cycling equally over all $3n$ axes. Each includes a genuine replica of the same unknown dynamics, its own spectator and its own detector. No unknown state or law is cloned as part of the protocol. These replicas are supplied. The copies evolve in parallel under a sum of separate static generators for one common duration $t$. Let $F_i$ be the local projector. Label its two outcomes 1 for inside and 0 for outside.

Choose integers $`0<a<m`$ and put $q=a/m$. Include $N+1$ idle registers $b,c_1,\ldots,c_N$ of dimension $m$. For a bit string $x$ write
$$
 h(x)=(b+\sum_i c_i x_i)\bmod m .
$$
Call a joint basis string allowed when $`h(x)<a`$. Prepare the uniform state on the allowed subspace. The final red event is **outside** this same subspace. The readout entails local basis measurements and arithmetic on all their outcomes. A single binary result need survive. The physical readout and disposal of its intermediate data are additional resources.

For each string of cell labels and coefficients there are exactly $a$ allowed offsets. Thus the allowed rank is exactly $q$ times total dimension. The preparation has
$$
 J=\log_2 d-S_2(\rho)=-\log_2 q
$$
bits of entropy deficit relative to normalized identity on the whole experiment of dimension $d$. Here $S_2$ denotes von Neumann entropy with base-two logarithms. One may sample independent uniform local basis states and coefficients and set the offset by subtracting their weighted sum from a fresh uniform target in $0,\ldots,a-1$. No postselection or entanglement is needed. The cells alone, jointly, are completely mixed. Observing them while ignoring the idle registers cannot detect anything. The initial order is in the correlation with the offset.

## 2. Why the calculation is exact

In an auxiliary calculation start from normalized identity **before conditioning**. Denote the initial and final local labels by $x,y$. The joint weight for each pair of strings is the normalized trace of the transition between their subspaces. This is also what one obtains by sampling a basis diagonalizing the initial labels. No intermediate measurement is needed.

With independent uniform digits, the initial label passes with probability $q$. If $x=y$, the final label passes whenever the initial label does. If $x\ne y$, pick a changed position $i$. At fixed remaining coefficients, the map from $(b,c_i)$ to $(h(x),h(y))$ is a bijection since $y_i-x_i=\pm 1$. Thus the two tests pass jointly with probability $q^2$, including for composite $m$. Conditioning on the initial test passing leaves the law of the local transitions unchanged.

Under normalized trace, cell $i$ leaves its inside sector with joint probability $\ell_i(t)/4$ and enters with the same weight. The transitions factor over cells. Therefore the exact probability that the observer accepts the candidate is
$$
 \boxed{\quad p_{\rm accept}(t)=q+(1-q)\prod_i(1-\ell_i(t)/2).\quad}
$$
For exact agreement every factor is one. For a bad proposal the uniform axis bound in [Cell](Cell.md) gives $\sum_i\ell_i(t)\ge N\delta$ at **every** allowed common inspection time. Consequently
$$
 p_{\rm accept}(t)\le q+(1-q)e^{-N\delta/2}.
$$
Pick $`0<q<\alpha`$ rational. It suffices to round
$$
 \frac{2}{\delta}\ln\frac{1-q}{\alpha-q}
$$
up to a multiple of $3n$. This obtains miss probability at most $\alpha$. By taking $q$ arbitrarily close to $\alpha$ from below, the infimum deficit is at most $\log_2(1/\alpha)$ for every finite window with a positive uniform readiness guarantee. The cost in replicas grows. A fixed sum with all coefficients equal would allow changes in different directions to cancel. The unbiased stored digits are essential to this proof.

## 3. What this buys at finite size

Take $n=1$, $K=0$, $\epsilon=0.1$, $T_0=1/4$, the single subdivision in the transfer bound and the [nine coefficients](Small.md) with the relaxed $\gamma=1/16$. Then $\delta=1/384000$ throughout $[1,65535]$. At $\alpha=0.05$ the [calculation](label.txt) gives these sufficient counts.

| Allowed fraction | Initial deficit in bits | Physical replicas |
|---|---:|---:|
| 1/21 | 4.392317 | 4,601,445 |
| 499/10,000 | 4.324816 | 7,034,229 |
| 49,999/1,000,000 | 4.321957 | 10,570,920 |

These are conservative mathematical examples, with additional idle digits and a joint decision. The first design alone calls for more than 46 million auxiliary spins in the detectors. It has ten such spins per replica, in addition to the tested system, its hidden degrees of freedom and the digits. There is no claim that a real device can supply these resources or maintain the necessary accuracy. Noise, repeated interactions with the same hidden system or access to only one sample would change the problem. The entropy in the final prepared density counts neither fabrication nor the cost of running a preparation algorithm.
