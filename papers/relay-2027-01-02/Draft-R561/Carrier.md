# A traveler that keeps its own sensor errors

**R561 · Constructive upper bound · Written proof with a lossless simulation**

[Executable reader](carried.py) · [Results](carried.txt) · [Fixed-size obstruction](Closed.md) · [The limits of exact localization](limits/Resolution.md)

A weak move leaves a small phase in a probe. It also pushes some amplitude out of the prepared state. Erasing that second part at every step would require an external sink. The reader below carries it along. It can return to the sensing point and interfere again. The bound includes that return.

## 1. The unlabelled input

At each of $R$ events the traveling apparatus is acted on once by the current channel on its $q$-dimensional probe. Use

```math
 U_{ij}=e^{i\epsilon Y_i}e^{-i\epsilon Y_j},\quad
 Y_i=Y_i^\dagger,\quad Y_5=0,\qquad
 h=\epsilon\max_{\rm allowed}\bigl(\|Y_i\|+\|Y_j\|\bigr).
```

The event gives no door labels. A different overall phase at every event has no effect on the output. The interaction happens once per completed return. A signal that marks a completed return and a probe that can be manipulated there are physical assumptions. There is no supplied tally or positional coordinate.

Choose $m$ normalized internal states $\psi_a$ of the probe and fixed unitaries $W_a|0\rangle=\psi_a$. The traveler carries a meter of dimension $m$, a slot index of size $L$ and the probe. Its joint Hilbert dimension is $mqL$. It starts in a uniform superposition of meter states with slot and probe both zero. The term *slot* means a basis state of **one register**. A new probe is never allocated in the loop.

## 2. The same operation every time

For each meter state $a$ do these operations coherently.

1. In slot zero only, apply $W_a$.
2. Pass the probe through the current channel **in every slot and every branch**. No controlled unknown gate or bypass is needed.
3. In slot zero only, apply $W_a^\dagger$.
4. For nonzero probe index rotate all $L$ slots forward cyclically. For probe index zero keep slot zero fixed and rotate the other $L-1$ slots cyclically. If there are zero or one slots to rotate, do nothing on that part.

The shift is a permutation, hence lossless. Step 2 acts on stored errors too. A nonzero probe amplitude leaving slot zero can return as an input there only after at least $L$ steps counted from its injection event. The route can stop anywhere. At readout ignore the probe and slot and measure the meter. The apparatus does not test for successful preparation, discard branches or reset itself.

## 3. What the meter should record

Let $n_i$ be signed counts, formed by the analyst only. Put $H=\epsilon\sum n_iY_i$. The ideal meter state has amplitudes

$$
 c_a=m^{-1/2}\exp(i\langle\psi_a|H|\psi_a\rangle).
$$

This depends only on the signed tally. Write $\rho$ for the actual reduced meter state and $b=\lceil R/L\rceil$. For **every** allowed sequence the trace distance satisfies

```math
 \tfrac12\|\rho-cc^\dagger\|_1
 \le \min\{1,\ 2Rh^2+L h^2 b(b-1)\}.
```

In particular, for $R\epsilon$ bounded and bounded generators, this is $O(1/R+1/L)$. Given any diverging slot allowance, even one much smaller than $R$, the worst-case error goes to zero. Fixed accuracy only requires a sufficiently large fixed $L$ on the same horizon. The register dimension is linear in $L$, so its slot index takes $\lceil\log_2 L\rceil$ qubits in a binary encoding. The cost of implementing the permutation is a separate matter.

## 4. Proof with return of the stored amplitudes

Work in one meter branch, initially normalized to one. The home vector has probe and slot zero. The incoming dark part is the vector in slot zero orthogonal to the home vector. Denote its norm at step $t$ by $d_t$. Write $u_t$ for the home amplitude after step $t$, and $l_t$ for the norm of everything else. Thus $|u_t|^2+l_t^2=1$.

In the scalar phase convention above, $`\|U_{ij}-I\|\le h`$. Both off-diagonal blocks between the home vector and its orthogonal probe states at slot zero therefore have norm at most $h$. Its diagonal entry $\alpha_{a,t}=\langle\psi_a|U_{ij}|\psi_a\rangle$ differs from the desired single-step phase by at most $h^2$. To verify this, interpolate each exponent by a parameter from zero to one. The entry and phase agree at zero to first order, and each second derivative has modulus at most $h^2$.

Group events into intervals of length at most $L$. If $l$ is the leakage norm at the start of an interval, then

$$
 \sum_{\rm interval} d_t^2\le l^2 .
$$

Indeed, an amplitude leaving the active slot at one event cannot come back as an input within this interval. In computing the incoming parts one may absorb each arrival and omit all new injections. The residual evolution is unitary propagation followed by orthogonal removal, so its squared norm decreases by exactly the squared norm removed. The first incoming part is included. This proof allows arbitrary mixing of probe levels on the way.

At an active visit the outgoing dark norm is at most $d_t+h$. Only that port exchanges norm with home. Thus leakage squared increases by at most $2h d_t+h^2$ at that visit. Cauchy–Schwarz over the interval gives final leakage at most $l+\sqrt L h$. Starting from zero, the leakage at interval $k$ is at most $k\sqrt L h$ with $k$ starting at zero.

The home amplitude follows $u_t=\alpha_{a,t}u_{t-1}+\xi_t$ with $|\xi_t|\le h d_t$. The difference from the ideal phase product increases by at most $h^2+h d_t$ per event. Over interval $k$ the second contribution is at most $k L h^2$. Therefore the error in every final home amplitude is at most

$$
 e=R h^2+\tfrac12 L h^2 b(b-1).
$$

Restoring the meter superposition, its home component $v$ differs from $c$ in vector norm by at most $e$. Tracing out the other components adds a positive operator with trace $`1-\|v\|^2\le2e`$. Also $`\|vv^\dagger-cc^\dagger\|_1\le2e`$. This proves the claim. For $L>R$ the second term vanishes. For $L\le R$, use $`b-1<R/L`$ to see the stated scale.

The [Lean file](Circulation.lean) checks the scalar energy and accumulated error estimates, conditional on interval arrival and local interaction bounds. The unitary implementation and reduced-state argument above are on paper.

## 5. What is actually accessible

Take the $q$ basis vectors and the equal superpositions of each unordered pair with relative phase $1$ or $i$. These $q^2$ expectations determine a Hermitian matrix by polarization. Their differences determine it up to a scalar. The ideal relative phases therefore determine the traceless part of $H$ on a range without phase wraps, for instance $`2\|H\|<\pi`$. Four calibrated independent generators then determine the four scaled components $\epsilon n_i$ from the meter state. Conditioning depends on the generator Gram matrix. State estimation needs repeated preparations. One copy cannot reliably report all four numbers at arbitrary precision.

A simpler one-shot question has a definite answer. In [the test](carried.py) let $Y_1=Z$ and $Y_2=X$ on the first two states of a three-state probe. The meter uses just those two basis vectors as probe settings. Half the moves are all forward or all backward along the first generator. The rest are equally many forward and backward along the second. Choose $\epsilon R=\pi/2$. In any order the ideal states are

$$
 2^{-1/2}(e^{i\pi/4},e^{-i\pi/4})\quad\text{or}\quad
 2^{-1/2}(e^{-i\pi/4},e^{i\pi/4}).
$$

They are orthogonal. One fixed measurement suffices. At $R=1024,L=32$ the bound on error for **all** arrangements is about 0.07952. The lowest simulated success probability across six arrangements per sign is 0.9948454. These are state-vector probabilities. No experimental shots are claimed.

| Returns | Slots | Total Hilbert dimension in the binary test | Lowest success across the twelve examples |
|---:|---:|---:|---:|
| 16 | 4 | 24 | 0.951928 |
| 64 | 8 | 48 | 0.978760 |
| 256 | 16 | 96 | 0.989662 |
| 1,024 | 32 | 192 | 0.994845 |

The nine-branch test uses all four generators. At 4,096 steps the distance between the two outputs of opposing orders is 0.079421 with one slot and 0.001103 with 64. The program also changes overall phases, exercises partial cycles and checks cancellation. These are constructed worlds.

The [calibration study](symmetry/Calibration.md) gives a way to infer an unlabelled dictionary when the returns can be replayed. The cyclic device can use a fixed internal probe basis. Reading the output as named coordinates requires calibration. Neither approach derives the hardware or its supply of coherent starting states from the equilibrium law.
