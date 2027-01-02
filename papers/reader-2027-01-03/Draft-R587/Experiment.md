# Same records, different interactions

**Bounded Observer R587 · A two-bit experiment and a family of larger examples**  
[Local simulator](bridge.py) · [Circuit](bridge.qasm) · [Replay](bridge.txt) · [Distance check](paths.py) · [Results](paths.txt)

## 1. A single change of measurement

Set $t=\pi/2$ for each wait. Use two bits, a fully mixed reset, and the first and last $Z_0$ readings of [Graph](Graph.md). In each row the first five numbers are the means of the product of the two outcomes with the listed unread measurement between waits. The shared score $E$ uses the first four means with signs $+,-,-,+$. The last column compares the first and fifth means.

| Generator | None | $Z_0$ | $Z_1$ | Both Z | $X_1$ | $E$ | None minus $X_1$ |
|---|---:|---:|---:|---:|---:|---:|---:|
| $(X_0+X_1)/2$ | −1 | 0 | −1 | 0 | −1 | 0 | 0 |
| $(X_0 Z_1+Z_0 X_1)/2$ | −1 | 0 | −1 | 0 | 0 | 0 | −1 |
| $(X_0 Z_1+X_1)/\sqrt{2}$ | 1 | 0 | 0 | 0 | 0 | 1 | 1 |
| $\sqrt{3}(X_0+X_1)/2+Z_0 Z_1$ | −1 | 0 | 0 | 0 | 0 | −1 | −1 |

The first two Hamiltonians are conjugate by a controlled sign on $|11\rangle$. It preserves the reset and commutes with every shared measurement projector. Conjugating an entire sequence, including its conditional branches, preserves **all** shared probabilities at every wait. The $X_1$ intervention breaks that equivalence. Its operator must be calibrated relative to the laboratory axes. Under the same phase transformation it would become $Z_0X_1$.

To verify the entries directly, propagate $Z_0$ through one wait. Up to signs the resulting words are respectively $Y_0,Y_0Z_1,Y_0Y_1,Y_0 X_1$. The backward values have relative signs $-,-,+,-$. For the third row $H^2=I$. For the fourth put $P_\pm=(I\pm X_0 X_1)/2$. On $P_+$ the generator squares to $4I$ restricted to that sector. On $P_-$ it acts as $Z_0Z_1$. Hence the unitary is $-P_+-iZ_0Z_1P_-$. Keeping only the words commuting with each unread measurement gives the table. The third row has an order-four shared signal. The fourth has order six. These special times give strong contrast under the specified alternatives. At a single time an arbitrary generator could alias the signal.

[bridge.py](bridge.py) compares direct traces with a unitary implementation. Two Bell partners purify the mixed input. Separate ancillas hold the initial sign and each unread result. A basis rotation implements the extra axis. The time evolution is synthesized from the specified generators. Local Qiskit compiles the circuits in the u and cx basis at level 2. Aer returns exact statevector marginal probabilities up to numerical error. One case goes through an exported OpenQASM 3 file. The file has coherent records and no final measurement instruction. Read qubits 0 and 4 in Z for the outer signs. This is an independent experiment. It does not test BO-QVC folding.

## 2. A line can look like a surface

Take an even $L\ge4$. Label $L^2$ bits by $(x,y)$ modulo $L$ and cycle through them in row-major order. Put nonzero $Z_i Z_j$ couplings on consecutive labels including the last to first, and a nonzero $X_i$ field at each site. The support graph is a cycle. Now conjugate by a product of controlled signs across the disjoint pairs $(x,y),(x,y+1)$ for $x+y$ even. Every $X_i$ gains one $Z$ on its partner, so all terms still use at most two bits. The support graph acquires a matching. All shared Z records agree by the same argument as above.

In the new graph every edge has square-torus distance at most two. A missing vertical edge costs at most three steps by stepping to an adjacent column inside the row and returning after crossing. A missing horizontal wrap costs at most four via the row seam and a vertical correction. Thus the distances are uniformly comparable to the square torus. On growing scales $1\ll r\ll L$, ball sizes grow as $r$ in the first description and as $r^2$ in the second. The drawing helps present the example. No Euclidean dimension enters the inference.

The intrinsic graph is the cycle in both cases. The extra matching is absent from its short returns. The second description is an example of why the [four-step bound](Four.md) needs an appropriate choice of phases.

## 3. Exact path length with three readings

For the family

```math
 H=\sum_i h_i X_i+\sum_i g_i Z_i+\sum_{i<j} J_{ij}Z_iZ_j,\qquad h_i\ne0,
```

the intrinsic graph has just the nonzero $J_{ij}$ as edges. No spectators need be read to infer the distance $d$ from $x$ to $y$. Use $Z_x$, wait, either do nothing or read only $Z_y$ and forget it, wait, read $Z_x$. Let $R$ be the uninterrupted minus interrupted outer product mean. With $m=2d+1$ and $\gamma$ ranging over shortest paths, one has

$$
 R(t)=-\frac{4^m t^{2m}}{(m!)^2}
 \sum_{\gamma:x\to y}
 \prod_{i\in\gamma}h_i^2\prod_{ij\in\gamma} J_{ij}^2
 +O(t^{2m+2}).
$$

Here the second product uses edges of the path. Disconnected pairs give zero for all times.

Indeed the midpoint difference projects onto words anticommuting with $Z_y$. Starting with $Z_x$, to grow onto a new site one must cross a $ZZ$ edge from an active site carrying $X$ or $Y$. A newly reached site starts at $Z$ and needs an $X$ field to become active. Tracing back the first activation of $y$ requires at least $d$ crossings and $d+1$ field operations. At equality the steps alternate along a shortest path. Local diagonal fields, repeated activations and side branches cannot occur. The result up to sign is $X$ on the earlier path sites and $Y$ on $y$, with a factor two per commutator. Different shortest paths have distinct vertex sets since distance from $x$ fixes the order. Their words are orthogonal. Applying the signed-square argument from [Graph](Graph.md) gives the formula. It remains true after any diagonal phase change. This is a model-specific distance theorem. Dependence on $t^{4d+2}$ makes long paths statistically difficult.

## 4. A small, falsifiable comparison

Call the four specified generators A, B, C, D in table order. Count a plus whenever the outer signs agree. Each fresh trial has two equal waits of $\pi/2$. The plus probabilities, for no midpoint reading, an unread $Z_1$, and an unread $X_1$ respectively, are

| Case | None | $Z_1$ | $X_1$ |
|---|---:|---:|---:|
| A | 0 | 0 | 0 |
| B | 0 | 0 | 1/2 |
| C | 1 | 1/2 | 1/2 |
| D | 0 | 1/2 | 1/2 |

**Ideal adaptive comparison.** Allow at most eleven preliminary trials. Read $X_1$ at midpoint until the first plus. Then switch to $Z_1$ until a plus there too. If the preliminary budget expires with zero or one success, choose A or B respectively. With two successes, make one final uninterrupted trial and choose C on plus, D on minus. With independent resets the worst error probability is the chance of fewer than two successes in eleven fair trials, $12/2048=3/512$ (0.586%). Case A never errs, B errs with probability $1/2048$. This uses at most twelve fresh specimens. No optimality is asserted.

**Comparison with a calibrated tolerance.** Suppose that conditional on all past results and choices, the probability of a plus in each specified setting differs from its tabulated value by at most $\eta$. This promise includes preparation, evolution, timing, mid-read and detection errors together. It requires independent justification. Use an odd number $m$ of uninterrupted trials. A plus majority selects C. Otherwise use $n$ trials with $Z_1$. At least $k$ pluses select D. Otherwise use $n$ with $X_1$. At least $k$ pluses select B, fewer select A.

| $\eta$ | $m$ | $n$ | $k$ | Maximum trials | Upper bound on worst error |
|---:|---:|---:|---:|---:|---:|
| 0 | 1 | 7 | 1 | 15 | 0.782% |
| 0.01 | 3 | 14 | 3 | 31 | 0.856% |
| 0.02 | 3 | 15 | 3 | 33 | 0.993% |
| 0.05 | 7 | 25 | 6 | 57 | 1.000% rounded up |
| 0.10 | 9 | 50 | 12 | 109 | 0.978% |

The [exact calculation](decision.py) uses rational binomial tails. Conditional bounds suffice by coupling each trial to a fresh uniform random number and thresholding at its conditional probability. Define $a$ as the upper tail from $k$ at parameter $\eta$ and $b$ as the probability below $k$ at $1/2-\eta$, each in $n$ trials. Let $c$ be the majority-error tail in $m$ trials at $\eta$. The four success probabilities are bounded below by $(1-c)(1-a)^2$, $(1-c)(1-a)(1-b)$, $1-c$, $(1-c)(1-b)$ respectively. See [full numbers](decision.txt).

**What would fail?** Under exact settings, a plus in a zero-probability entry or a minus in a certain entry rules out that row. A tolerated comparison is a choice among four promises. An unknown fifth device will also receive a label. To check the promises separately, use held-out repetitions at all three settings and compare simultaneous confidence intervals with each row widened by $\eta$. If no row survives, reject this model family. The classifier is neither a general graph estimator nor a device certificate.
