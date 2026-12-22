# The detector belongs to the experiment

[Main note](README.md) · [Reproduction](Checks.md) · [Machine calculations](store.txt)

The main note used energy conservation to test a law of time. This appendix explains the earlier experiment that failed, an independent timing check, and what it would take to interpret real counts.

## A. Where the coherent comparison fails

Take a system generator $H$ and a battery generator $K$, acting on separate factors with identities suppressed. All spaces are finite. A coherent comparison of the orders of a unitary exchange $X$ and a wait $U_r=e^{-it(H+rK)}$ gives minus probability

$$
A_r=\tfrac14\Vert[U_r,X]\sqrt{\rho}\Vert_{\mathrm{HS}}^2
$$

for input density $\rho$. Suppose the exchange conserves the sum of the bare energies, $[X,H+K]=0$. Factoring out the common wait gives

$$
[U_r,X]=e^{-it(H+K)}[e^{-it(r-1)K},X].
$$

At $r=1$ the comparison is identically zero. More strongly, if the **same** exchange, battery, input and rate are used with two system generators and the exchange conserves both bare totals, the entire minus probability agrees for every $r,t$. The two proposed generators need not commute with each other. The common left factor drops out of the norm. The obstruction concerns this comparison, without implying the models are indistinguishable by every measurement.

For approximate conservation put $\epsilon_j=\Vert[H_j+K,X]\Vert_{\rm op}$. Differentiating the conjugated exchange and integrating gives $\Vert[e^{-it(H_j+K)},X]\Vert_{\rm op}\le |t|\epsilon_j$. The triangle inequality and $\Vert\sqrt\rho\Vert_{\mathrm{HS}}=1$ bound the change in the square root of each probability relative to the same battery-only expression. Hence

$$
|\sqrt{A_r^{(1)}}-\sqrt{A_r^{(0)}}|\le |t|(\epsilon_0+\epsilon_1)/2.
$$

For exact conservation and battery spectral width $B$, if $|(1-r)t|B\le\pi$,

$$
A_r\le\sin^2(|(1-r)t|B/2).
$$

To see this, rotate the battery unitary spectrum into the arc of half-angle $\alpha=|(1-r)t|B/2$ about 1. Subtract $\cos\alpha$ times the identity. The remaining operator norm is at most $\sin\alpha$ by the distance from that point to the arc. Subtracting the scalar leaves the commutator unchanged. Its norm is at most twice the remainder norm. This proof allows any initial state. [StoreTime](StoreTime.lean) checks the diagonal probability version directly.

Thus a fixed width and fixed relative rate make the short-wait criterion automatic for every system generator. The same applies at $t=T/\sqrt N$ if $B_N=o(\sqrt N)$. An extensive battery Hilbert space with a fixed energy range still obeys this bound.

### A different family of gates

The selection proof in *Inside-Pace* compares a pair of words of energies differing by $v$, with squared phase response $\sin^2(tv/2)$. Use a bit initially equally likely to be in either level. Give it the gap $|v|$. Exchange the lower word with the excited bit and the higher word with the ground bit, leaving the other two combinations alone. For repeated blocks choose the first occurrence of either word, with the same rule on going back. This conserves the bare sum for the chosen model. The bit is uniform even when the reference system is thermal. Its preparation is an additional resource.

For distinct words of probabilities $P,Q$ in independent blocks let $w=1-(1-P-Q)^N$ and $x=\log(P/Q)$. The first-hit probability is $w$. Of this weight only half is acted on. The disturbance in trace distance and the signal become

$$
d=\tfrac12 w \tanh(|x|/2),\qquad
A_r=\tfrac12 w \sin^2((1-r)tv/2).
$$

The disturbance is half the sum of the exchanged absolute weight differences. The squared phase comes from comparing the two orders on each exchanged basis state. Ties of energy need no compensation.

[StoreGate](StoreGate.lean) checks that the existence of positive disturbance and time thresholds below which $A_r\le1/4$ for the prescribed family is equivalent to the old $1/2$ threshold when $r\ne1$. Rescale time by $|1-r|$ and disturbance by two. For $r=1$ the test always passes. With a positive nonuniform mark and arbitrary signed repetition counts the old equivalence therefore selects exactly the affine log law. The gate and bit gap depend on the candidate energy difference. This is a characterization using a family of devices. It supplies no fixed blind detector of an unknown spectrum.

## B. A check using two internal clocks

Use three copies with probabilities $(25,20,16)/61$ and energies $(0,1,e)$. Keep the same apparatus for the two choices $e=2,3$. The coupled pairs are

| Left | 011 | 101 | 110 | 111 | 112 | 121 | 211 |
|---|---|---|---|---|---|---|---|
| Right | 002 | 020 | 200 | 012 | 022 | 202 | 220 |

All have equal probabilities within a pair and the same energy difference $e-2$. The combined left probability is $a=57200/226981$. Start the bit in state 1 with gap 1. Use the fixed sum of the seven disjoint interactions of the [main note](README.md), each with strength $g=1/(2\sqrt3)$. This interaction conserves the bare sum only at $e=3$. Both complete time-independent generators conserve their own full energy.

Let $s=\sin^2(gt)$. Each active block has squared frequency $g^2+(e-3)^2/4$. At resonance the bit flips with probability $s$ conditional on the left input. Off resonance this is $\sin^2(2gt)/4=s(1-s)$. Attach two independent qubits, each prepared in 0 and driven by its own $gX$ term in the same time-independent Hamiltonian. Write $C_1,C_2$ for clock outcomes 1 and $D$ for a flipped bit. The three readings are independent given the common elapsed time. Unconditional clock readings can be correlated.

For any common waiting distribution chosen independently of outcomes,

$$
M=\Pr(C_1)=\mathbb E s,\qquad Q=\Pr(C_1,C_2)=\mathbb E s^2,\qquad
P_3(D)=aM,\quad P_2(D)=a(M-Q).
$$

One clock already suffices at the level of exact expectations. For a given $M>0$ the off-resonant probability is at most $aM(1-M)$ by nonnegative variance. The resonant value is higher by at least $aM^2$. This also separates different timing distributions with the same measured $M$. Two clocks give the exact correction. On each trial form

$$
Z=\mathbf1_D-\tfrac a2\mathbf1_{C_1\lor C_2}.
$$

The two means are $+aQ/2$ at $e=3$ and $-aQ/2$ at $e=2$. If no clock ever ticks, the distinction disappears. For a uniform phase $gt$ on $[0,\pi]$, $M=1/2,Q=3/8$, giving 12.6002% and 3.1500% respectively.

**Stationary mixture.** The initial density has no inter-block coherences. In each block, subtracting the scalar energy leaves a frequency $g$ or $2g$. The clock densities have period $\pi/g$ and the block densities share that period. For either total generator $G$ the average of $\rho(t)$ over this period therefore commutes with $G$ by integrating $\dot\rho=-i[G,\rho]$. The two stationary states differ. They came from the same initial preparation evolved under different laws. The program checks the full 216-dimensional density by both averaging and removing coherences between unequal total energies. A 17-point uniform phase sum integrates this finite Fourier series exactly in ideal arithmetic. The largest density frequency is $8g$.

The bare readings are generally not conserved observables. If every allowed effect commutes with both total generators, its expectation stays equal to the common initial value in both models. A physical reading arrangement is still needed. The calculation removes the need for a time stamp and leaves the cost of access open.

**Counterexample to generalising the clock formula.** At $e=2+\sqrt5g$ in the two-copy, zero-splitting example, the frequency is $3g/2$. At $gt\approx2.636232143$ its transfer probability agrees with $e=2$ to numerical precision and the internal clock statistics agree as well. Existence of a crossing follows from opposite signs of $\sin^2(3x/2)/(3/2)^2-\sin^2 x$ at $\pi/2$ and $\pi$. The correlation gives about $-0.05634$ versus zero. The special two-clock formula is specific to the tested frequencies.

## C. A trial that can fail

Freeze the preparation, basis, probes, tolerances and sample sizes before examining the comparison. Randomise settings on fresh trials. Keep failed preparations and clock inactivity visible. Validate the isolated pair, phase convention and stability under reversal independently. Also run a mixed-memory control. A nonzero reading in that control would question the apparatus model.

For the two-clock comparison the range width of $Z$ is $1+a/2$. For $n$ independent trials with a fixed schedule or independent waits and a prespecified lower bound on mean $Q$ of $3/8$, a sign error has probability at most

```math
\exp\!\left[-2n(3a/16)^2/(1+a/2)^2\right].
```

This is at most 0.01 for $n=1308$ by [Hoeffding's bounded-sum inequality, Theorem 2](https://userpages.cs.umbc.edu/lomonaco/f08/643/hwk643/Hoeffding.pdf). Without a lower bound use a three-way decision. Declare a sign only beyond $\pm(1+a/2)\sqrt{\log(1/\alpha)/(2n)}$, otherwise report inconclusive. At fixed $n$ the unconditional probability of a wrong declaration under either ideal model is at most $\alpha$. These guarantees concern neither uncontrolled errors nor conditional error given a declaration.

In the two-copy uniform example, a local product outcome in $[-1,1]$ has two-sided radius $\sqrt{2\log(2/\alpha)/n}$. At 1% error, 19,563 correlation trials put this conservative radius below half the predicted magnitude for $e=3$. This is a design illustration. Transfer and calibration checks require additional trials. Finite confidence intervals cannot verify exact zero.

For general gap reconstruction suppose $\hat d,\hat y$ are estimated with simultaneous bounds $\eta_d,\eta_y$, and unaccounted energy has magnitude at most $r$. With known $k,g$, $d_{\min}=\hat d-\eta_d>0$, the reading implies

```math
|v-(k-g\hat y/\hat d)|\le
\frac{r+|g|\eta_y}{d_{\min}}
+\frac{|g\hat y|\eta_d}{\hat d\,d_{\min}}.
```

This follows by dividing the balance residual by $d$ and bounding the two ratio errors. Apply the two orientations separately and include gain, splitting and basis errors where relevant. Use simultaneous bounds across all comparisons. Intervals including zero in a denominator require an inconclusive result or a different test. A persistent deviation after controls rejects the joint model of reference, dynamics and apparatus. It cannot by itself tell which assumption failed.

## D. Context and limits

Related work treats [energy requirements for reversible operations](https://arxiv.org/abs/1908.10884), [coherence supplied by a reservoir](https://arxiv.org/abs/1304.1060) and [internal clocks in autonomous thermal machines](https://arxiv.org/abs/1412.1338). We make no claim of priority for energy accounting, two-state oscillations, averaging or spectroscopy. The question pursued here is how to test the specific conditional criterion of the Bounded Observer project when the observer has to provide a memory and a comparison.
