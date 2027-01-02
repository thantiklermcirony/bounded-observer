# How fast can a passive world carry a message?

**Daniel John Murray · Bounded Observer R582 · Research draft · 2 January 2027**  
[Interactive comparison](../R582-clocks.html) · [Numerics](transfer.py) · [Results](transfer.txt) · [Lean inequalities](Bandwidth.lean) · [Axiom report](Bandwidth-log.txt) · [Independent integer tests](Speed.md) · [Spatial extension](Route.md)

A preparation is passive if no cyclic unitary operation can lower its average energy. One copy can be passive even when several together can supply work. Here the number of copies has a second meaning. **It limits how rapidly the dynamics can carry a record through a specified product preparation.** The proof requires no distance, spatial dimension or presumed path. We give the exact optimum, and a case where a perfect qubit transmission reveals a work opportunity that every one- and two-copy check must miss.

## 1. What the observer needs

There are $n\ge 2$ distinguishable qubits and one time-independent Hermitian $H$ for the whole block. Use $\hbar=1$ and $U(T)=e^{-iTH}$. Denote its energy span by $B=\lambda_{\max}(H)-\lambda_{\min}(H)>0$. During the message there is no externally timed control and no extra memory outside the model. The reference preparation is

```math
 \rho=\frac{e^{-\beta N}}{\mathrm{tr}\,e^{-\beta N}},\qquad
 N=\sum_{i=1}^n |1\rangle_i\langle 1|,\qquad 0<\beta<\infty .
```

Thus $\beta$ is the common log odds of zero versus one. No relation between $H$ and $N$ is postulated. Assume **ordinary $m$-copy passivity** of $\rho^{\otimes m}$ for the sum of $m$ independent copies of $H$, with $m\ge1$. The comparison allows all unitaries in this definition. Limiting the observer's work controls can invalidate the conclusion. Preparing a message is a separate operation with its own cost. The reference need not remain unchanged during that preparation.

Set the sender to one, the receiver to zero and every other cell to an arbitrary computational-basis string. At the same time $T>0$, the receiver must say one with probability at least $p$ for **each** such string. This is an excitation test. By itself it could mistake a spurious excitation for a correct message. Any device transmitting all qubits with minimum fidelity $p$ and a blank receiver passes this requirement. We exhibit one that reaches both optima.

**Theorem.** For $`0<p\le1`$,

```math
 \boxed{ B T\ \ge\ (nm-1)\,2\arcsin \sqrt p .}
```

Restoring units, use $BT/\hbar$. For a budget $BT$ the best guaranteed success attainable by that deadline is $\sin^2(\min(\pi/2, BT/[2(nm-1)]))$. The optimum is over all allowed Hamiltonians. No claim is made about a fixed device at arbitrarily late times. The result is independent of the magnitude of the positive log odds. At exactly zero bias passivity imposes no ordering at all.

## 2. Why the limit follows

An $m$-copy passive state is passive on one copy, since one can act on that copy alone. Differentiating the mean energy after $e^{itA}$ for arbitrary Hermitian $A$ gives $[H,\rho]=0$ at an extremum. Since $\rho$ strictly distinguishes different excitation counts, $H$ preserves each sector $N=j$. Joint eigenvectors with higher probability cannot have higher energy, since swapping two would extract work. Conversely this ordering suffices, by the rearrangement inequality applied to the doubly stochastic matrix of transition probabilities. Equal populations may carry different energies. This is where the interaction can live.

Write $l_j,h_j$ for the minimum and maximum energies in sector $j$, $W_j=h_j-l_j$, and $W=\max W_j$. The endpoint sectors are one-dimensional. Across each neighboring pair of sectors choose the most energetic lower-count state and the least energetic higher-count state. In the other $m-1$ copies choose the same widest sector on each side, using its top on the lower-count side and its bottom on the other. The total counts still differ by exactly one. Hence

```math
 g_j=l_{j+1}-h_j\ \ge\ (m-1)W,\qquad 0\le j<n.
```

Now each sector $1\le j\le n-1$ contains a tested input. A positive receiver outcome is orthogonal to this input. If $TW_j\le\pi$, remove the midpoint phase. All spectral phases then have real part at least $\cos(TW_j/2)$. The survival probability is at least its square, so success cannot exceed $\sin^2(TW_j/2)$. If $TW_j>\pi$ the following lower bound already holds. In either case $TW_j\ge\theta=2\arcsin\sqrt p$.

There are $n$ gaps and $n-1$ occupied interior widths. Thus

$$
 BT=T\sum_{j=0}^n W_j+T\sum_{j=0}^{n-1} g_j
 \ge (n-1)\theta+n(m-1)\theta .
$$

[PassiveClock.bound](Bandwidth.lean) checks the telescope and inequalities for arbitrary sector endpoints, with energies multiplied by $T$. The spectral, passivity and physical arguments are written proofs.

## 3. An interaction achieving equality

For any $w>0$ use a projector acting only on the two endpoints and identity on spectators. In sender,receiver order let

$$
 |\psi_\phi\rangle=(|10\rangle+e^{i\phi}|01\rangle)/\sqrt2,\quad
 P=|\psi_\phi\rangle\langle\psi_\phi|+|11\rangle\langle11|,\quad
 H=w(mN-P).
$$

It commutes with $N$. The vacuum energy is zero, the top is $(nm-1)w$, and the interior extrema are $(mj-1)w,mjw$. In $m$ copies with total count $s$ every energy in units of $w$ lies in $[ms-m,ms]$. Consecutive intervals can touch but cannot overlap in their interiors. This proves passivity. With $m+1$ copies choose all low-count preparations in the one-excitation state orthogonal to $\psi_\phi$ on the endpoints. Compare with $m$ copies in $\psi_\phi$ and one in $|11\rangle$, keeping other cells empty. The first configuration is more probable and its energy exceeds the second by $w$. Swapping them extracts positive work.

Set $wT=\theta$ and $\phi=(m-\tfrac12)\theta-\pi/2$. The amplitude from $|10\rangle$ to $|01\rangle$ is

$$
 e^{-im\theta+i\phi}(e^{i\theta}-1)/2=\sqrt p .
$$

The vacuum stays fixed. All spectator systems undergo the same independent phase evolution, regardless of input. Tracing out the sender gives an amplitude damping channel with survival $p$. For a pure input entangled with an arbitrary reference, the no-loss Kraus operator $\mathrm{diag}(1,\sqrt p)$ alone guarantees squared fidelity at least $p$ with the transferred target, and $|1\rangle$ realizes $p$. This is why the same deadline applies to a complete unknown qubit with a blank receiver. The calculation checks [192 parameter choices](transfer.txt).

The optimal worst-spectator Bell entanglement fidelity is $(1+\sqrt p)^2/4$ when $p$ denotes the optimal worst-case excitation probability at the deadline. For any channel, the vector of diagonal Kraus entries on input zero has norm at most one and that on input one has norm equal to the square root of correct excitation probability. The squared norm of their sum divided by four is the Bell fidelity. Apply the triangle inequality to the worst spectator and use the channel above for equality. A basis test alone does not prove such coherence. [Speed](Speed.md) includes a failure case.

## 4. Neither receiver initialization nor spectator disturbance is free

Consider perfect transfer to an **arbitrary** receiver with all inputs permitted. For $n\ge3$ choose any one spectator with occupation $X$, let $S$ exchange the two endpoints, and put

$$
 R=(-1)^{m(n_1+n_n)+X}S,\qquad P=(I-R)/2,\qquad H=w(mN-P),
$$

where $n_i$ is site $i$'s occupation. The involution $R$ is Hermitian, commutes with $N$, is positive on the vacuum and negative on full occupancy. The same interval argument proves $m$-copy passivity and $B=(nm-1)w$. At $wT=\pi$ the endpoints exchange exactly. A spectator-only phase remains. This design uses a three-site interaction.

For two qubits the minimum in this stronger task is $2m\pi$. A unitary transmitting the sender's entire matrix algebra to the receiver for every input is $(V\otimes I)S$, by removing the swap and using the commutant. Conservation makes $V$ diagonal. In the one-excitation block the determinant then equals minus the product of the vacuum and full-occupation phases. Consequently $T(g_1-g_0)$ is an odd multiple of $\pi$. Both gaps already cost $(m-1)\pi$ each and the middle width costs $\pi$, so the extra difference costs at least another $\pi$. Take $R=(-1)^{mN} S$ and the preceding construction without a spectator for equality.

If the task is **exact swap on both ends and identity everywhere else**, up to a common phase, the optimum for all $n$ is $2\pi\lceil(nm-1)/2\rceil$. Both extreme states must acquire the same phase. Therefore $BT$ is an even multiple of $\pi$. Use $R=(-1)^{mN}S$ to attain it. This choice can involve all cells.

## 5. An experiment that distinguishes two explanations

Take $n=3,m=2,w=1$ and log odds $\log 2$. Use $T=\pi$, so $\phi=\pi$. The interacting generator $2N-P$ and the independent generator $5N/3$ have the same span 5, the same stationary product preparation and the same outcome for every one- and two-copy passivity question asked as a yes/no test of possible work extraction. The independent model is passive for every number of copies and never sends the record. Its generator is proportional to $\log\rho$ up to sign and scalar. The interacting one transfers a complete qubit into a blank receiver at $T$. A three-copy swap of the preceding two configurations extracts $32/19683$ energy units on average. The probabilities are $64/19683$ and $32/19683$.

A third explanation, that the transmitting system is **also three-copy passive**, would require at least one spectator setting to have success at most $\sin^2(5\pi/16)=0.6913417162\ldots$. Under the assumptions above and independent trials on a fixed device:

* 13 successes out of 13 in **both** spectator settings have null probability at most 0.008242. Only one bad setting is needed for this bound.
* For imperfect transmission, at least 41 successes in each of two blocks of 48 have null probability at most 0.008027 and power at least 0.9951 if both hit probabilities are at least 0.95. These are separate prespecified designs.

The observer needs independent control of the preparation, receiver error and an upper bound on the actual $BT$. A record of one gate at one time cannot supply this last fact. Higher generator frequencies can give identical gates. [Common](Common.md) explains how an identified joint frequency table fixes $H$ up to units and origin. The product $BT$ is invariant under the remaining change of time unit. An unobserved ancillary system, a drive or selective discarding could invalidate the inference. A failure rules out the conjunction of assumptions. Under the other assumptions rejection of three-copy passivity witnesses extractable work within three copies without implementing a work cycle.

[QASM control](still.qasm) · [QASM transfer](moving.qasm) · [Test runner](message.py) · [24,576 ideal simulated shots](message.txt). The examples use direct endpoint coupling. The runner imports both QASM files, compares their full unitary matrices before and after compilation with the analytical exponential, and simulates the compiled gates on the six axial states and two spectator values. All transmitted answers agreed. This checks the two implementations at $T$. It cannot certify the generator, passivity, energy scale or noise in physical equipment.

## 6. Why it matters, and what it cannot settle

A given passive product record can hide an interaction at every **finite** passivity depth, but the available speed falls inversely with that depth at fixed span. A finite passage time through this model therefore upper-bounds that depth. Infinite passivity at fixed finite span forces every within-sector width to vanish, precluding this communication. This gives one reason observers who actually exchange records cannot generally identify the physical generator with a sum of independent local log weights.

The statement is about a particular state and a particular operational capacity. It supplies no bound on spatial velocity in the absence of a geometry, and no reason to expect our universe to prepare this product state. [Adding a route](Route.md) changes the price. The [overlapping-state test](Window.md) and [signal bound](Signal.md) address correlated preparations.

For related work see [Pusz and Woronowicz on complete passivity](https://doi.org/10.1007/BF01614224), [Salvia and Giovannetti on finite passivity](https://arxiv.org/abs/1912.02099), [Christandl and collaborators on perfect state transfer](https://arxiv.org/abs/quant-ph/0309131) and [Yung on a one-dimensional coupling constraint](https://arxiv.org/abs/quant-ph/0603179). Here the resource is the **whole energy span** and ordinary passivity allows ties. The equality examples can have coincident energies across unequal total populations in a multi-copy experiment. No robustness to breaking such ties, priority claim or experimental confirmation is implied.
