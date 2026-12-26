# The price of checking the next hidden interaction

**Daniel John Murray · The Bounded Observer · R219 · Analytical draft for review**

[Guide](README.md) · [Passive recorder](Apparatus.md) · [Clock](Clock.md) · [Numerical experiment](Experiment.md)

Can a more clever decoding algorithm remove the severe short-time penalty in the mechanical recorder? We can put a sharp limit on the information reaching the **entire memory**, before a reader chooses how to summarize it.

## 1 · The distance from a hidden mode to the memory

Use [Apparatus §2](Apparatus.md), allowing the string speed $c$ in [Clock](Clock.md). Call the recorder coordinate zero. Consider a chain of $n$ wave fields with one reciprocal, value-only coupling between each pair of neighbours, including the connection to the recorder. The signed off-diagonal mass entries are $-k_1,\ldots,-k_n$. Assume the full mass matrix is positive definite and each propagation region contains the lab. Drifts and spatial forms may differ. The positive energy identity holds for each subchain as well. All couplings are nonzero. The two systems have identical initial recorder velocity $f_0\in L^2$ with compact support, no other excitation and no drive afterwards.

Compare the full chain to the chain with the last wave disconnected. Both instruments start with energy $`E=\|f_0\|_2^2/2`$. Use the same gain $b>0$, string speed $c>0$ and duration $T$, short enough that no front at the end of a string or edge of the array affects the measurement. Let $Z_n$ and $Z_{n-1}$ denote the two entire stored displacement records, including gain. Put $K=\prod_{j=1}^n k_j^2$.

**Theorem.** In the spatial and string-coordinate $L^2$ norm,

```math
 \boxed{\quad
 \|Z_n-Z_{n-1}\|\le
 \frac{b\sqrt{2c E}\ K}{(4n+1)!\sqrt{8n+3}}\; T^{\,4n+3/2}.
 \quad} \tag{1}
```

For any fixed nonzero launch and chain the ratio of the two sides tends to one as $T$ tends to zero. In particular a test of two proposed waves against a third coupled only via the second has $n=3$. The leading record difference has power $27/2$. Even access to all the stored displacements cannot improve that power in this pair.

## 2 · A return journey through the equations

For each $j$ let $S_j$ be the impulse response on the first coordinate of the full subchain starting at $j$. Let $\widetilde S_j$ be its version with the end disconnected for $`0\le j<n`$. These include every internal return, and at the recorder they include the damping. They act on spatial $L^2$. A unit impulse in the force sets the initial velocity at that coordinate. With the string accounted for by outgoing damping, energy controls the velocity norm at all later times by the initial norm. Therefore

```math
 \|S_j(t)\|_{\rm op},\,\|\widetilde S_j(t)\|_{\rm op}\le t .
```

One can continue the damped, uniform equations for purposes of the calculation. They coincide with the device before any boundary effects. In time Laplace and spatial Fourier coordinates the scalar resolvents satisfy

$$
 S_j^{-1}=A_j-k_{j+1}^2 S_{j+1},\qquad
 \widetilde S_j^{-1}=A_j-k_{j+1}^2\widetilde S_{j+1},
$$

with the same isolated inverse $A_j$ and $\widetilde S_n=0$ in the last recurrence. Subtraction gives

$$
 S_j-\widetilde S_j
 = k_{j+1}^2 S_j \widetilde S_j(S_{j+1}-\widetilde S_{j+1}).
$$

Thus the recorder difference is $K$ times the causal convolution of $2n+1$ impulse responses applied to $f_0$, with both the full and shortened response at each earlier site and the full last response. Integrating the product of the time lags over the convolution simplex gives $t^{4n+1}/(4n+1)!$. This follows by iterating $`\int_0^t (t-s)s^m\,ds=t^{m+2}/((m+1)(m+2))`$. Finally the memory stores $bq(T-s/c)$ up to $s=cT$. Squaring and integrating the time power proves (1).

For each fixed spatial input, $S_j(t)/t$ and $\widetilde S_j(t)/t$ converge strongly to the identity at zero by the initial velocity condition. The same holds for a product along any simplex ray with all time fractions positive, by the uniform norm bounds. Dominated convergence on the rescaled simplex gives

$$
 \lim_{t\downarrow0}t^{-(4n+1)}(q_n(t)-q_{n-1}(t))
 =\frac{K}{(4n+1)!}f_0\quad\text{in spatial }L^2 .
$$

Dominated convergence again in the storage integral proves sharpness. No approximation by a single transit was made.

## 3 · Energy, resolution and a testable scaling

If the final readout error can be any record of norm at most $r>0$, no decoder can guarantee a correct decision when the two records are at distance at most $2r$. Their midpoint is then an allowed report in either world. For a guaranteed distinction (1) requires

$$
 E>\frac{2r^2 ((4n+1)!)^2(8n+3)}
 {b^2 c K^2 T^{8n+3}}. \tag{2}
$$

For two known templates a single projection on their normalized difference and a midpoint threshold suffice when their distance exceeds $2r$. Even the leading template proportional to $f_0(x)(T-s/c)^{4n+1}$ on the written part attains the small-time power by the strong limit. For $n=3$, halving the duration raises the necessary energy bound by $2^{27}=134217728$ at fixed absolute displacement error and the same apparatus. In equivalent terms, fixed launch energy and half the time make the leading signature about $11585$ times smaller.

There is a separate depth consequence. If $|k_j|\le k_{\max}$ and $T,E,b,c$ are fixed, the right side of (1) tends to zero with depth. This holds uniformly over this chain family, without an assumption about spatial frequency content or the detector's computation. A distant added field can remain causally coupled even when no error-tolerant observer using this record can distinguish the addition.

**How to challenge the prediction.** Fix the recorder, the initial kinetic energy and the spatial launch profile. Compare a connected chain with the identical chain having only the last link open. Use the same calibrated gain. Subtract the full displacement records and integrate their squared difference over the common array and string coordinates. At progressively shorter durations the ratio of norms at $T/2$ and $T$ should tend to $2^{-(4n+3/2)}$. At fixed duration the absolute bound (1) is stronger than a power-law fit. A measured excess beyond the propagated uncertainties in coupling, time, gain, recording norm and launch energy rules out these equations or the claimed isolation of the last link for that device. Exchanging the displacement readout for a velocity readout changes the test.

This is a prediction for a specific passive experiment. The cost excludes constructing the memory and assumes no external force after launch. A second port, a hidden initial excitation, a stronger drive during the trial or a detector with a different noise law changes the constraint. No physical execution of the test is reported here.
