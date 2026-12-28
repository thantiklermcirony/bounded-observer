# What would it take to get 97.57% right?

**R334 · A proposed test and its limits** · [Try it offline](index.html) · [Protocol](Threshold.md) · [Controls](Room.md) · [Numbers](threshold.txt)

A sender has two independent random bits. After the handoff a reader flips a fair coin to choose which bit to ask for. A device answers with one of three labels. If the label is the one named in the question, guess one. Otherwise guess zero.

## Fifteen commands

Set $g=3$ and $q=8$ in [the protocol](Threshold.md), hence $t=512$. The sender applies nine commands. Their counts on A, B and C are shown below. The reader adds three A and three C commands for question A, or three B and three C commands for question B. Read only at the end. For the tangent case $I=1$ the calculated probabilities of answering one are

| Input | Sender counts | Question A | Question B |
|---|---|---:|---:|
| 00 | 2, 2, 5 | 0.028089 | 0.028089 |
| 01 | 0, 6, 3 | 0.001241 | 0.971883 |
| 10 | 6, 0, 3 | 0.971883 | 0.001241 |
| 11 | 4, 4, 1 | 0.960244 | 0.960244 |

The mean chance of a correct answer is **0.9756992079**. The least favourable setting still gives 0.9602436037. These are conditional predictions of the model. A simulated trial supplies no evidence that a natural system follows it.

## What could carry this much information?

Require the only input-dependent resource accessible to the reader to be the transmitted state. No retained source, pre-shared entanglement, timing signal, extra history or selection of successful trials is allowed. Independent shared classical randomness is allowed. Use a new, independently chosen input and question for each trial. The bounds refer to the message, excluding equipment in independently fixed states.

| Carrier | Sharp maximum mean success | Crossing in $I$ for this protocol |
|---|---:|---:|
| Classical, two symbols | $3/4$ | 0.502454 to 0.502455 |
| Quantum, dimension two | $(2+\sqrt2)/4$ | 0.822068 to 0.822069 |
| Classical, three symbols | $7/8$ | 0.870723 to 0.870724 |
| Quantum, dimension three | $(5+\sqrt5)/8$ | 0.926091 to 0.926092 |
| Four orthogonal states | 1 | No crossing |

For the classical limits and full conditional distributions see [the exact classification](Classical.md). For the quantum limits see [the operator proof](Room.md). In dimension two noncommuting projective binary observables are traceless reflections. Their sum and difference have eigenvalues $\pm a,\pm b$ with $a^2+b^2=4$. The four largest-eigenvalue contributions sum to $2(a+b)\le4\sqrt2$, attained by perpendicular Pauli axes. In dimension three there is also a common line and the optimum changes. [Score.lean](Score.lean) checks the scalar inequalities after the reduction and the robustness bound.

The tangent example needs at least four accessible quantum dimensions. Its gap above dimension three is 0.0711907107 in the mean. Uniform absolute error in each label probability strictly below that gap still forces four dimensions. Sending the two input bits in full suffices to reproduce every distribution by random sampling. This experiment gives no advantage over a four-symbol classical memory. Below a quantum score ceiling, reproducing an entire table may still be impossible.

## Why there is only one crossing per ceiling

Fix $t\ge2$. In the [cosine formula](Threshold.md) for $u$, write $L=t+1/t$. Its derivative with respect to $I$ is $(L(L-1)-2)/(L+2I)^2>0$. Hence $u$ decreases.

For $w$ set $a=1/t,b=t^2,c=1$ and $J=a(b+c)-bc<0$. Its cosine is $(a^2+IJ)/\sqrt{D_0+D_1I+D_2I^2}$ where each $D_i$ is positive by expanding the two adjacent squared lengths. The derivative has sign

$$
JD_0-D_1a^2/2+(JD_1/2-D_2a^2)I<0.
$$

So $w$ increases. Finally

$$
X^2=\sin^2(\pi v/2)=\frac{1+I}{2(t^2+1+2It)},\qquad
z-v=\frac2\pi(\arcsin(tX)-\arcsin X).
$$

The derivative of $X^2$ is $(t-1)^2/[2(t^2+1+2It)^2]>0$. And $t/\sqrt{1-t^2X^2}>1/\sqrt{1-X^2}$ since $t>1$. Therefore $z-v$ increases and $S=(2-u+w+z-v)/4$ increases strictly. [Rational interval bisection](threshold.py) encloses the four crossings. The parameter-free [three-row test](Ratio.md) checks a separate prediction before the other row is used.

## A trial design with stated risks

Before collecting data fix the tangent prediction, independently calibrated multiplier, trial count and analysis. Include every attempt and count a missing answer as incorrect. With independent uniform inputs and late questions, **380 or more correct out of 400** rejects the union of two null hypotheses at one-sided risk below 0.000578.

1. The accessible quantum memory has dimension at most three under the stated boundary.
2. The calibrated angular family holds at $t=512$ with $I\le0.9$.

Both have success probability at most $(5+\sqrt5)/8$, since $S_{0.9}(512)=0.8896845444$. Under the exact tangent alternative the chance of missing the cutoff is below 0.000973. These are binomial tails under independent identical trials. The same bounds hold under the corresponding conditional upper or lower success bound on **each** trial given the past, by coupling to independent uniform draws. An average over uncontrolled drift is insufficient. [The arithmetic](threshold.py) rounds the null up, rounds the alternative down to 0.97569 and sums the tails exactly. A separate calibration sample, controls and multiple testing would need their own plan.

A high score alone could equally indicate an information leak. In [the reversible simulation](Room.md), a reader using the stored record and a reader secretly using a copy of the source give identical baseline distributions. Complement the source after writing and the second reader falls to **2.43%** while the first is unchanged. Negating just the memory reverses the effect. Keep the source and memory interventions separate from the main trials. These two controls discriminate the specified mechanisms. They cannot exclude every possible bypass. To test the physical programme the system must also generate the proposed response without having its answers placed in the readout beforehand.
