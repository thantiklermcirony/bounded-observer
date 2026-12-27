[Reading edition](../README.md) · [R305 overview](../R305.md) · [Original source](../../../papers/relay-2026-12-28/Inside-R305/Delay.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R305/index.html)

# A fair choice between two early counts protects more than either one

Daniel John Murray · R305 · 27 December 2026 UTC

[Guide](README.md) · [Eight-site body](Ring.md) · [Calculation](../../../papers/relay-2026-12-28/Inside-R305/delay.py) · [Results](../../../papers/relay-2026-12-28/Inside-R305/delay.txt)

Keep the [eight-tick ring](Ring.md) and its 70-dimensional input. Count one packet in the occupation basis. Record the answer and hold all the other light coherently. This time the task is to **restore an arbitrary quantum input, including its correlations with a reference**. The score is the probability of passing a projection onto the original purification, minimized over the input density matrix. The reference never enters the reader.

**Numerical finding.** If the count must occur within eight beats, the best fixed packet scores about $0.9174$. A fair choice between packets six and seven with a suitable recovery scores between $0.9215$ and $0.9226$. The choice takes one independent random bit, recorded for use in recovery. It must be unknown to the source when the input is committed. The input is chosen against the strategy, and the score averages over the coin before taking the worst input. There is no selection on successful trials.

These are double-precision calculations with analytic bounds. They lack the integer certificates of [Ring](Ring.md). No optimality over all random schedules is claimed.

## Which packet matters

Let $E_t$ be the effect on the input of a click at packet $t$. For the calculation grant the remaining body after the count. The branch maps to this body and all prior uncounted packets have positive polar factors

$$
A_{t1}=\sqrt{E_t},\qquad A_{t0}=\sqrt{I-E_t}.
$$

Undo their isometric parts conditional on the answer. For a fixed packet the minimum score after this read is

$$
f_t=\tfrac12\left(1+\sqrt{l_t h_t}+\sqrt{(1-l_t)(1-h_t)}\right),
\quad l_t=\lambda_{\min}(E_t),\quad h_t=\lambda_{\max}(E_t).
$$

Indeed the polar read scores the squared length of a convex combination of the unit vectors $(\sqrt e,\sqrt{1-e})$ for eigenvalues $e$. The closest point to zero is the midpoint of the two extreme vectors. A half mixture of their eigenstates gives the same upper bound against any recovery by the trace-norm argument below, since it commutes with both factors.

| Count | Mean click | Lowest | Highest | Worst score |
|---|---:|---:|---:|---:|
| 1 | .5000 | 0 | 1 | .5000 |
| 2 | .4366 | 0 | .9994 | .5119 |
| 6 | .2622 | .0106 | .5832 | .8604 |
| 7 | .2277 | .0070 | .5227 | .8744 |
| 8 | .1880 | .0110 | .4034 | .9174 |
| 9 | .1679 | .0082 | .3659 | .9240 |
| 10 | .1734 | .0104 | .5118 | .8840 |
| 16 | .0497 | .0037 | .1036 | .9823 |
| 32 | .0045 | .0003 | .0116 | .9979 |

Mean click uses the maximally mixed input. In particular counting the second packet allows about $`77.1\%`$ correct classical guesses in Ring, yet the most vulnerable quantum input scores only $`51.2\%`$. A direction that almost surely clicks and a direction that cannot click make an especially fragile superposition. Packet ten is worse than nine even though the body has lost another packet. The largest click probability rises sharply.

There is no interesting unlimited-delay optimum. The later the count is allowed to occur, the closer one can get to one simply by counting a nearly empty packet. The fair six/seven policy has mean click $0.24494$, higher than packet eight. It beats that deadline without relying on a quieter packet. It also needs a coherent store for the uncounted light and the extra schedule bit. Without the deadline packet nine already beats this particular fair policy.

## A recovery that uses the choice

Let $j$ range over the four pairs of schedule and answer and $A_j$ denote their factors without the coin weight. After undoing the branch isometry, apply a unitary $W_j$ chosen for that pair. The score at density matrix $\rho$ is

$$
F_W(\rho)=\tfrac12\sum_j|\mathrm{Tr}(W_j A_j\rho)|^2.
$$

Leaving all $W_j=I$ gives a worst score between $0.8918$ and $0.8919$. It helps against the worst input for either individual packet but does not beat packet eight. The extra rotations are important.

For any trial density $\sigma$, even allowing arbitrary recovery channels, the best worst score is bounded above by

```math
u=\tfrac12\sum_j a_j^2,\qquad a_j=\|A_j\sigma\|_1.
```

Here the norm is the sum of singular values. For Kraus operators $R_k$ on one branch, the norm of the vector of traces $\mathrm{Tr}(R_k A_j\sigma)$ is the maximum absolute trace against a unit linear combination of the $R_k$. Each such combination is a contraction by Cauchy and completeness, proving the bound.

If $A_j\sigma=L_j S_j V_j^\dagger$ is a singular value decomposition, take $W_j=V_j L_j^\dagger$. Put $P_j=W_j A_j$. The inequality $`|z|^2\ge2a_j\mathrm{Re}\,z-a_j^2`$ now gives a uniform **lower** bound for this one feasible read,

$$
\min_\rho F_W(\rho)\ \ge\
\lambda_{\min}\left(\tfrac12\sum_j a_j(P_j+P_j^\dagger)\right)-u .
$$

Start with $\sigma=I/70$. At step $k$ starting from zero, mix in weight $2/(k+3)$ of the lowest eigenvector projector of the displayed matrix. Keep the best lower and best upper bounds separately over 480 steps. A realized decoder uses only the four rotations from the best lower step. There is no access to the unknown input in the search. For the comparison restricted to the polar read, use $P_j=A_j$, $a_j=\mathrm{Tr}(A_j\sigma)$ and 256 steps. Each pass supplies its own bounds without a convergence assumption.

## Checks and physical scope

The replay pulls the final occupation projection backwards. Before each earlier unitary form a block matrix on the outgoing site sectors. On the empty sector restrict the next effect at the same weight. On the occupied sector take the effect at one lower weight with the extracted bit removed. The cross blocks vanish because a click probability acts as identity on the earlier packets. This step computes the effect only. Recovery still has those packets coherently. An independent forward enumeration of every amplitude history agrees on each $70\times70$ effect through packet eight within $10^{-10}$ in Frobenius norm. The sum of the effects through packet 128 differs from $4I$ in Frobenius norm by less than $10^{-5}$ numerically, as expected when nearly all four excitations have left.

For all counts through eight, packet 521 suffices for the same comparison up to negligible truncation. In the emptying argument of Ring, start the eight blocks at packet ten. The polar transfer to actual light on the empty-body sector changes a normalized vector by at most $2\cdot10^{-12}$ even with a reference. Including the failure sector changes the acceptance probability by at most $4\cdot10^{-12}$. For counts through 128 use the same argument starting at packet 130 and ending at 641.

As a sensitivity check, if each true effect differs in operator norm by at most $\delta$, its square roots differ by at most $\sqrt\delta$. For $D=\sqrt A-\sqrt B$, evaluate $A-B=\sqrt A D+D\sqrt B$ on an eigenvector of $D$ of maximum absolute eigenvalue. The absolute expectation is at least $`\|D\|^2`$. Each score for fixed rotations therefore moves by at most $2\sqrt{2\delta}$ by comparing the two weighted trace vectors of norm at most one. Even $\delta=10^{-7}$ leaves the separation from every fixed count through eight, assuming the actual branch isometries can be undone. This sensitivity estimate does not certify floating-point errors or cover uncalibrated storage or recovery hardware.
