# A three-setting test of a coherent clock

**Daniel John Murray · Bounded Observer · R315 · Proposed experiment using synthetic targets**

[Guide](README.md) · [Gate proof](Gate.md) · [Statistical calculation](trine.py) · [Output](trine.txt) · [Arithmetic](Trine.lean)

The precise 146-setting bound in [Gate](Gate.md) uses probabilities extremely close to their ideal values. A different question can be tested with wider margins. Can a message of dimension two carry enough information to apply three distinct clock phases coherently?

**Under the communication conditions below, a two-level message can pass at most five trials in six on average.** A three-label message can pass every trial ideally. A test with 57 fresh trials and at least 54 successes has false-pass probability below 1% under the dimension-two bound. This is a proposed mathematical test. No equipment has been run.

## 1. Fixed protocol

Take $R=4864/3375$, $q=\sqrt R$ and $r=(\sqrt R-1)/(\sqrt R+1)$. Choose one of three weights $w=1,\sqrt R,R$ uniformly, privately and independently on every trial. Use the same neighbour $q$ throughout. Choose a common duration

$$
 \tau=\frac{2\pi}{3r}\simeq22.98677 .
$$

The target gate is $\exp[-i\tau(1+q/(w+q))G]$. After removing a known common phase from the relative spin phase, the three target angles are $t_j=2\pi/3,0,-2\pi/3$. This uses a longer duration than the 146-setting problem. It cannot certify a dimension of 146.

The sender has access to the chosen weight and transmits one message. A fixed reader receives the message and acts on an independently supplied spin. The reader has no further access to the weight. In particular no clock, software flag, arrival time, success herald or signal amplitude outside the charged message may carry it. The sender and reader can share classical randomness independent of the current choice. They have no prior entanglement. The tested upper bound must hold conditional on previous trials. Correlated quantum memories across the boundary, including entanglement carried forward from earlier trials, would be an extra resource.

A trusted verifier prepares $(|+\rangle|0\rangle+|-\rangle|1\rangle)/\sqrt2$, with the first component the spin eigenstates of $G$ and the second a retained reference. Only the spin reaches the reader. The verifier keeps the chosen setting secret from the processor until the output has been received. A trusted test on output and reference projects onto the ideal phase-rotated pair for that setting. A failure to return the output counts as a failure. An equivalent two-outcome measurement of the appropriate coherence, assigning a fair coin on the orthogonal subspace, also obeys the bound. Commit to one test before collecting data.

Using just a known pure spin input and examining the final spin would leave a loophole. A sender could prepare the desired output state and the reader could substitute it without implementing the gate on an unknown input.

## 2. The average bound, with shared classical randomness

Condition on the classical history and shared seed. For any fixed reader, the block argument of [Gate §3](Gate.md) gives a contraction $C$ on the message, with the common phase already removed. Write $z_j=\mathrm{tr}(C\rho_j)$ for each possibly mixed preparation. The selected off-diagonal entry of the joint output is $z_j/2$ in this convention. The sum of its two selected diagonal entries is at most one. Thus

$$
 \Pr(\mathrm{pass}\mid j)\le
 \tfrac12[1+\mathrm{Re}(e^{-it_j}z_j)].
$$

A two-dimensional message has a Bloch representation $\rho_j=(I+s_j\cdot\sigma)/2$ with $|s_j|\le1$. Use the three complex numbers $\omega_j=e^{-it_j}$ with sum zero. Put

$$
 Z=\sum_j\omega_j\rho_j=\tfrac12 v\cdot\sigma,\qquad
 v=\sum_j\omega_j s_j .
$$

The two singular values of $Z$ give

```math
 \|Z\|_1^2=\mathrm{tr}(Z^\dagger Z)+2|\det Z|
 =\frac{|v|^2+|v\cdot v|}{2}
 =\max_\phi |\mathrm{Re}(e^{i\phi}v)|^2 .
```

The dot in $v\cdot v$ is bilinear. The last identity follows by expanding the real part and choosing the phase of $e^{2i\phi}v\cdot v$. But for every phase the real coefficients $a_j=\mathrm{Re}(e^{i\phi}\omega_j)$ lie in $[-1,1]$ and sum to zero. With three of them their absolute values sum to at most two. Indeed one sign occurs at most once among the nonzero terms on one side of the cancellation. Hence $`\|Z\|_1\le2`$.

By trace duality $|\mathrm{tr}(CZ)|\le2$. Averaging the three scores gives at most $1/2+2/6=5/6$. This remains true on averaging over the shared seed. Two classical labels attain it. Send a label indicating whether the target is zero or one of the two other phases. Apply zero or $\pi$, respectively, after the common rotation. The pass probabilities are $1,3/4,3/4$ in the corresponding order. Three classical labels suffice for perfect performance.

## 3. A predeclared decision rule

Use 57 fresh, privately randomized challenges with replacement. Count a pass only if the trusted test accepts. Make no interim decisions. The proposed threshold is **at least 54 successes in 57 trials**.

* Under the low-dimension hypothesis the conditional probability of success before each new choice is at most $5/6$. Using fresh uniform numbers to generate those binary events couples the total below a binomial with parameters $57,5/6$, even for classical adaptation. The upper-tail probability is at most 0.009517.
* If the implemented channel at every setting and after every permitted history is within half diamond distance 0.01 of the target, the ideal-pair test has conditional success probability at least 0.99. The same comparison bounds a miss by 0.002591.

[The integer check](trine.py) evaluates both bounds. These are error guarantees under the two stated hypotheses. Other devices can fall between them. Losing trials, changing the threshold after seeing data or providing a hidden copy of the program invalidates this interpretation.

There is a distinct test under the stricter independent-device assumptions of [Gate](Gate.md). At dimension two the polygon has two free vertices and the anchor $-1$. All three radial projections cannot exceed $1/2$ strictly, since the three open arcs of radius $\pi/3$ are disjoint and none contains the anchor. Hence at least one setting has success at most $3/4$. With 37 independent trials per setting from one fixed implementation, requiring at least 34 passes on **each** has false-pass probability at most 0.008942. This comparison is recorded in [gate.txt](gate.txt). The 57-trial average test avoids reliance on that stronger independence assumption.

## 4. What would a pass show?

A successful test would put pressure on an account with only two transmitted levels under the specified controls. It could also flag an uncounted route for information. Even a perfect result is compatible with a simple three-label lookup table. The test cannot distinguish that table from an underlying law of gravity or establish why the proposed clock weights occur.
