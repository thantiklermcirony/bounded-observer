[R362 review draft](README.md) · [Reading guide](../README.md) · [Archived source](../../../papers/relay-2026-12-29/Draft-R362/Trial.md) · [Lean index](../../../proofs/relay334.md) · [Rebuild](../build.py)

# Same local notebooks, different answers together

**R362 · Prospective 9,600-launch design · No laboratory data**

[Clock and guard](Clock.md) · [Quantum limit](Ceiling.md) · [Derivation in Lean](../../../papers/relay-2026-12-29/Draft-R362/Plan.lean) · [Log](../../../papers/relay-2026-12-29/Draft-R362/Plan-log.txt) · [Numerical model](../../../papers/relay-2026-12-29/Draft-R362/experiment.py) · [Results](../../../papers/relay-2026-12-29/Draft-R362/experiment.txt) · [Scorer](../../../papers/relay-2026-12-29/Draft-R362/score362.py) · [Fixtures](../../../papers/relay-2026-12-29/Draft-R362/score362.txt)

The questions can look perfectly fair to either reader. They can even be independent of each other. A physical correlation between the questions and the equipment that answers them can still determine how often the readers agree.

For the specified circuit, a silent local bit flip changes the joint win rate from **96.23% to 69.04%**. Both full local record distributions stay the same. This is a prediction in ordinary finite quantum mechanics for a deliberately correlated apparatus. The question registers in this design interact with the carriers during preparation. It is **not** a violation of the usual quantum bound for fresh questions.

## 1. Prepare the contrast

Use the [R361 path apparatus](../Draft-R361/Path.md). Each lab has a supplied question qubit $Q$, answer carrier $C$, blank side $B$ initially zero and local blank records. Let $|\pm\rangle$ denote the two $X$ eigenstates. Write $\Phi_\pm=(|00\rangle\pm|11\rangle)/\sqrt2$ on the two carriers. Supply at handoff
$$
\psi=\frac{5|++\rangle\Phi_+-i|--\rangle\Phi_-}{\sqrt{26}} .
$$
An explicit gate $G$ for the clock starts with $|+\rangle|0\rangle$ at each lab. First apply $\exp[-i\pi Y_{C_L}X_{C_R}/4]$, then $(5I-i Z_{Q_L} Z_{C_L} Z_{Q_R})/\sqrt{26}$. Neither operation touches the mode selectors. These formulas specify a joint gate, which the clock implements through its departure links. The two-factor description is not a claim of a universal microscopic interaction.

Each local program uses seven reversible instructions. Unused columns are ordinary unitary extensions. Hold the mode, middle record and endpoint in their designated bases after writing and do not recombine them.

| Position reached | Instruction |
|---|---|
| 385 | Exchange the supplied question with the blank side. The initial side is recorded as the constant zero. |
| 386 | Rotate a fresh three-level register from zero to the mode amplitudes $(4/5,3/(5\sqrt2),3/(5\sqrt2))$. |
| 387 | In play copy the current side to the question record. In unread mode act trivially. In signed mode apply $Z$ to the side. |
| 388 | Apply a Hadamard to the side. |
| 389 | Copy the side to the endpoint record. |
| 390 | Only in play write the sign of the local carrier observable selected by the question. |
| 391 | Copy the public labels into separate inaccessible records. |

For the answer use $X,-Y$ on the left and $(X+Y)/\sqrt2,(X-Y)/\sqrt2$ on the right. For sign observable $M$ a unitary write is $(I+M)\otimes I/2+(I-M)\otimes X/2$ on the carrier and the blank answer. Unavailable fields on audits are encoded distinctly in the output log. Position 391 can use parallel controlled copies. As a clock link it is one specified gate.

The two play questions are jointly uniform. The conditional answer distribution is
$$
P(a,b\mid x,y)=\tfrac14[1+(-1)^{a+b+xy}q],\qquad q=\frac{17}{13\sqrt2}.
$$
Each of the four conditional audit error probabilities equals $1/26$, so $D=1/13$. To see the contrast, in a **separate control design** insert $X$ on the left side in play just before the copy at 387. The relative amplitude $-i(-1)^{x+y}$ in the conditional carrier state changes sign. Thus $q$ changes to $7/(13\sqrt2)$. Both trials keep uniform questions, fair individual answers, a fair play endpoint and the same audit marginals. This is a joint effect revealed only after comparing records. The [matrix simulation](../../../papers/relay-2026-12-29/Draft-R362/experiment.py) propagates all 144 public cells for each design. Do not pool the flipped design into the primary test. [The four-pattern study](Four.md) has its own score and a different sampling plan.

At this $D$ the primary design attains the [exact ceiling](Ceiling.md). An experiment more accurate than the bound, after allowing its measured uncertainty, challenges at least one of the physical or statistical assumptions. The effect size by itself does not certify the early interaction or its history.

## 2. Three competing explanations

Use play with probability $p=16/25$ and the two alternatives with probability $9/50$ each. Fresh modes have these probabilities independently across the two laboratories conditional on the whole incoming state. In the reference experiment there is no later contact in the [operational sense](Clock.md), and the same path preparation is used in every mode. Play means the middle path is recorded. Unread error means the final side differs from the initial one, signed error means it is the same. Count one point for a loss of $a\oplus b=xy$ on double play, otherwise half a point per local audit error. A single play opposite an audit contributes nothing on the playing side. With $q=2\Pr(\text{win}\mid\text{double play})-1$,
$$
0\le X\le1,\qquad \mathbb E X=\frac{128}{625}(1-q)+\frac9{50}D .
$$

Consider these alternatives conditional on arbitrary previous history.

* **Ordinary shared preparation.** At commitment the laboratories are separable, with arbitrary local memory and the protected paths. [The path inequality](../Draft-R361/Path.md) at $m=1/2$, $r=\sqrt3/2$, gives $L+rD/2\ge1/16+r(1-r)/2$, where $L=(1-q)/2$. Here $225/256>r$. Consequently the mean charge is at least $(256/625)[1/16+r(1-r)/2]$.
* **Independent quantum questions.** In play, uniform independent questions are independent of the whole response resource, and the answers use just those classical inputs and local measurements on the shared state. The ordinary CHSH bound gives $q\le1/\sqrt2$. This remains true for arbitrary entanglement and local memories supplied independently of the questions. No bound stronger than $D\ge0$ is needed in this case.
* **General joint quantum preparation.** The two copied questions and the response resource may be correlated before the read, under the protected path protocol. [The ceiling](Ceiling.md) at $\kappa=225/256$ gives $[256q+225(1-D)]^2\le116161+57600\sqrt2$ by the squared-operator bound. Its sharp mean floor is $(481-\sqrt{116161+57600\sqrt2})/1250$, about **0.02916450**. The chosen simple 5-to-1 preparation gives **0.02927208**.

The first two classes may mix. Permit up to five percent arbitrary contamination of the conditional experiment at each history as a mixture, preserving the reference component. Nonnegative charges imply a lower mean of $0.04689$ for this union and $0.02770$ for the general protected quantum class after the same allowance. The fault allowance is a conditional model assumption. A complete log does not prove it. The target power calculation instead assumes mean at most $0.02930$ at every history. The target cannot spend the entire five percent allowance and still claim that power.

## 3. Decision rule

Precommit to **9,600** launches of the primary program, one complete log, no early stops or choosing a favourable subset. A missing record, failed guard or incomplete launch makes the full protocol inconclusive. Keep every failure. The statistical calculation requires the conditional score premises for the scored trial process. In the clock implementation all completion filters can be moved ahead of the programs; the premises must hold for the resulting input. For a general apparatus with outcome-dependent missing data there is no such inference from completed cases alone.

| Sum of charges | Interpretation, conditional on the protocol |
|---|---|
| At most 192 | Too low even for the general protected quantum class at the stated risk. Investigate the apparatus, correlations, scoring and assumptions. Do not report this as support for the proposed mechanism. |
| Above 192 and at most 360 | Reject the first two explanations at the stated risk. The proposed joint preparation is compatible with this range. It is not uniquely identified. |
| Above 360 | The test did not exclude the first two explanations. |

This is a different test from the [48,000-launch design](../Draft-R361/Trial.md). The variates, intervention probabilities and target preparation are specified here. A standard clean Bell pair with independent questions is itself among the alternatives being tested.

For $z>0$, $z^X\le1+(z-1)X$ by convexity. Repeated conditional expectation bounds a lower tail at threshold $t$ for $z<1$ and an upper tail for $z>1$ by $[1+(z-1)\mu]^{9600}/z^t$, with the appropriate conditional mean bound $\mu$. No independence between launches is needed given those conditional bounds.

| Event | Mean premise | $z$ | Bound per million |
|---|---|---|---:|
| Sum at most 360 under either of the first two explanations or their mixtures | At least 0.04689 | $4/5$ | <41 |
| Sum at most 192 under general protected quantum preparation | At least 0.02770 | $7/10$ | <9 |
| Sum above 360 under the specified target | At most 0.02930 | $13/10$ | <31 |

Under the specified target both outer tails together have risk below 40 per million on a valid run. For the ideal independent clock bank the additional probability of an inconclusive guard result in the stated windows is below $4.37\times10^{-19}$. None of these numbers is a posterior probability that an explanation is true.

The [Lean file](../../../papers/relay-2026-12-29/Draft-R362/Plan.lean) imports the R361 path and trial reductions. It checks the scalar premises from the mixed path inequality and supplied quantum constraints, the upper and lower event flags and the numerical adaptive bounds. Its tree counts half-points. [Envelope](../../../papers/relay-2026-12-29/Draft-R362/Envelope.lean) proves the joint score inequality for the four-vector representation and Plan362.protected_quantum applies it to this trial. The reduction from the physical instruments to vectors, the equality analysis and the clock construction are written arguments. [A separate calculation](../../../papers/relay-2026-12-29/Draft-R362/experiment.py) checks the inequalities by rational powers.

## 4. Log format

Use the [scorer](../../../papers/relay-2026-12-29/Draft-R362/score362.py) with one CSV argument, or no arguments for the [synthetic fixtures](../../../papers/relay-2026-12-29/Draft-R362/score362.txt). Use P, U or S for each mode. The two questions and answers are bits in play and $-1$ for the corresponding lab on an audit. Use binary endpoints and a one for each successful handoff and completion. Keep all attempts in order.

~~~csv
trial,left,right,x,y,a,b,initial_L,end_L,initial_R,end_R,handoff_L,handoff_R,complete_L,complete_R
~~~

The scorer does not decide whether the apparatus met its commitments. The threshold alone cannot distinguish advance programming from a real experiment. The [programmed replica](../Draft-R361/ContactClock.md) is a concrete warning.
