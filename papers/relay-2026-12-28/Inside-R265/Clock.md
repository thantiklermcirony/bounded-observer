# Two ticks can force a shared internal clock

**Daniel John Murray · The Bounded Observer · R265 · 27 December 2026 UTC**

[Guide](README.md) · [Direct calculations](common.py) · [Numbers](common.txt) · [Lean](Record.lean) · [Traffic alone](Traffic.md)

## What is being forced?

Suppose two carriers arrive at an unknown time, leave their internal quantum state in a register and disappear. The observer inspects the register at a fixed later tick. Could a state read from that register be equally reliable regardless of where or when the meeting happened?

In the stationary model below a two-tick experiment answers the question for **arbitrary future paths and deadlines**. If it succeeds perfectly, the travelling and stored degrees of freedom must advance by the same internal update, up to phases and the fixed change of basis used when writing. Conversely, that common update makes exact correction possible at every later tick. A test that counts arrivals alone cannot make this inference.

Here a clock means a unitary update of an internal state each tick. A clock can be trivial. The theorem does not require that the state tell time uniquely. There is already a discrete step in the premises.

## 1 · Model and operational premises

Each of two distinguishable excitations has a right or left direction and a label of dimension $d_1$ or $d_2$. A motion coin acts on the direction before each shift,

```math
C_a=\begin{pmatrix}a&s\\s&-a\end{pmatrix},\qquad
C_b=\begin{pmatrix}b&u\\u&-b\end{pmatrix},
\qquad s=\sqrt{1-a^2},\quad u=\sqrt{1-b^2},\qquad 0<a,b<1.
```

The first carrier applies $A$ on a right step and $B$ on a left step. The second applies $F$ on a right step and $D$ on a left step. These are homogeneous, time-independent unitaries. This form follows from a one-step bright calibration for a general two-direction unitary with the stipulated output dimensions, proved in [Traffic](Traffic.md). We assume those dimensions and the shift rule.

At the first coincident site transfer both labels unitarily by a fixed $J$ to a $d=d_1d_2$ dimensional memory. Leave a separate, distinguishable record of position and time. The memory applies $V$ on every subsequent tick through the known inspection time $T$. A hit at $T$ has zero storage updates. We assume accessible memory with no extra syndrome space, no return from the record and no other interaction. One finite implementation uses [rotating blank slots](Archive.md) with the update $V$ applied to each occupied slot before the contact operation.

The decoder receives the stored label and the fact that a hit occurred. **All other records are inaccessible**. Routing the label to the decoder must introduce no extra correction depending on the hidden tag. If such a correction is allowed, it is a different resource. The decoder can use arbitrary deterministic quantum channels, including extra blank workspace.

## 2 · One launch, three histories

Start at sites $-1,+1$ with the label pair maximally entangled with a reference of dimension $d$. Prepare the directions so that just after their first coins, before the conditional label updates, their amplitudes in the order $RR,RL,LR,LL$ are

```math
\frac{1}{\sqrt Z}\left(\frac1{au},\,1,\,0,\,-\frac1{sb}\right),
\qquad Z=1+\frac1{a^2u^2}+\frac1{s^2b^2}.
```

This is an ordinary initial preparation by the inverse first coins, with no switch midflight. It may require entangled directions. Read at $T=2$. The $RL$ part meets at once. Of the $RR$ part, a factor $au$ meets on the next tick. Of the $LL$ part, a factor $-sb$ does so. There are exactly three orthogonal positive tags, each with probability $1/Z$. The total hit rate is at most $1/3$, attained at $a=b=1/\sqrt2$, by the arithmetic–geometric mean inequality applied to the reciprocal terms. Product directions with postcoin ratios $\alpha_L/\alpha_R=-1/(sb)$ and $\beta_R/\beta_L=1/(au)$ also balance the tags. The added $LR$ branch cannot meet by tick two. The hit rate for this product preparation at equal balanced coins is $3/25$.

Set

$$
C=A\otimes D,\qquad G=A\otimes F,\qquad H=B\otimes D.
$$

The unitary labels on the branches are

| First meeting | Directions | Memory at inspection |
|---|---|---|
| Tick 1 at 0 | $RL$ | $M_0=VJC$ |
| Tick 2 at 1 | $RR$ then $RL$ | $M_+=JCG$ |
| Tick 2 at −1 | $LL$ then $RL$ | $M_-=JCH$ |

The unobserved record gives an equally weighted mixture of these three actions on a hit.

## 3 · Exact theorem

Write $X\sim Y$ if the two unitaries differ only by a scalar phase. The following conditions are equivalent.

1. A single decoder restores the full maximally entangled test state with conditional probability one in this experiment.
2. $M_0\sim M_+\sim M_-$.
3. $A\sim B$, $F\sim D$ and $VJ\sim J(A\otimes D)$.
4. At any deadline, for any point launch on the line with the labels initially separate from motion, the memory conditional on a hit carries the entire joint input up to the one known operation $JC^T$, for every positive tag separately. Here $C^T$ denotes the **integer power**, never a transpose.

**Proof.** With a perfect joint Bell test each positive subensemble must give the same pure state after decoding. For each decoder Kraus operator $K_i$, vectorization of the Bell state implies $K_i M_j$ is scalar times identity for every $j$. A nonzero $K_i$ cannot give a zero scalar against any unitary. The three labels must therefore agree projectively. Conversely one inverse corrects them. This is the full-space version of environment-assisted correction with the label of the environment withheld. See [Gregoratti and Werner](https://arxiv.org/abs/quant-ph/0209025).

Cancel $JC$ from the two delayed labels. The equality $A\otimes F\sim B\otimes D$ implies $A\sim B$ and $F\sim D$. Indeed $B^\dagger A\otimes D^\dagger F$ is scalar, so each factor must be scalar. With $G\sim C$, the prompt branch now forces $VJ\sim JC$. The converse follows by substitution.

On any motion history of $t$ ticks the two labels advance projectively by $C^t$. Relative scalar factors on the paths do not depend on the label. The transfer at any tag is therefore a scalar motion amplitude times

$$
V^{T-t}JC^t\sim JC^T.
$$

At fixed point launch, location and time even the numbers of right and left steps of each species are fixed on the line. The link phases give the same scalar on every path to that tag. Thus the ordinary first-contact probabilities of the reference walk also survive. Inverting $JC^T$ proves sufficiency. Taking the specific two-tick experiment proves necessity. This completes the argument.

A one-tick experiment of this kind cannot constrain storage, which has had no time to act, or unused directions. Two ticks are minimal for this hidden-tag protocol.

## 4 · An imperfect test over a longer journey

Let the achieved conditional Bell probability be at least $1-\eta$. For equal-size unitaries define the projective metric

$$
d_p(X,Y)^2=1-|\mathrm{Tr}(X^\dagger Y)/d|^2.
$$

This is the trace distance squared between the normalized pure Choi vectors. Use the appropriate dimension for each factor. Denote the three pairwise distances of the tested unitaries by $d_{0+},d_{0-},d_{+-}$.

The normalized Choi state $\Omega$ of the mixture has purity $`1-(2/9)\sum_{i<j} d_{ij}^2`$. Any trace-preserving decoder can achieve Bell probability at most $\lambda_{\max}(\Omega)$. Pull the Bell test back through its adjoint. The result is positive with trace one since the input and output dimensions agree. Hence $`\mathrm{Tr}\,\Omega^2\ge(1-\eta)^2`$ and

$$
d_{0+}^2+d_{0-}^2+d_{+-}^2\le9\eta .
$$

We have $d_{+-}=d_p(G,H)$. The squared normalized trace modulus of a tensor product is the product of the two individual values. Each direction mismatch is at most $d_{+-}$. Also

$$
d_p(V,JCJ^\dagger)
\le \min(d_{0+},d_{0-})+d_{+-}\le\sqrt{27\eta/2}.
$$

For the first estimate, right-multiplying $VJC$ and $JCG$ by $C^\dagger J^\dagger$ compares $V$ with $JCGC^\dagger J^\dagger$. Its distance to $JCJ^\dagger$ is $d_p(G,C)\le d_{+-}$. The same reasoning works with $H$. For the second estimate, replace the minimum by the mean and use Cauchy–Schwarz with weights $1/2,1/2,1$.

**Consequence for later trials.** Keep the same joint maximally entangled input, now with arbitrary independent direction preparation. Let $H_T$ be the actual probability of a hit by tick $T$ and $F_T$ the conditional Bell score after applying the inverse common update. Then

```math
H_T(1-F_T)\le\min\{H_T,27T^2\eta\}.
```

To see this, choose the phases of the ideal left step of carrier one and the ideal right step of carrier two so each individual overlap with the actual step is real and nonnegative. On the direction using both changed steps the normalized trace overlap is the product of these moduli. Its distance is $d_{+-}$, and the other directions have distances no larger. Choose a phase of the ideal storage step separately. The normalized Hilbert–Schmidt distance for the chosen phases is at most $\sqrt2$ times the projective metric, hence at most $\sqrt{27\eta}$ for every active or stored step.

Telescope the output state over ticks, using the ideal evolution up to the perturbed step and the actual evolution afterwards. Immediately before that step each orthogonal path endpoint or tag has a maximally mixed joint label marginal within its branch. This follows from the ideal common clock. Thus the root-mean-square vector error per tick is bounded by the normalized matrix distance, with no factor of $d$. The controlled directions and tag slots are orthogonal, and the remaining evolution preserves norm. The total vector error is at most $T\sqrt{27\eta}$. Projection on the simultaneous hit and failed Bell test annihilates the ideal output. Squaring proves the bound. For arbitrary inputs the corresponding operator-norm estimate can cost a further $\sqrt d$ in amplitude.

The correction just used is an existence result unless $J,C$ and the deadline are known. The test need not identify their values. The bound applies to unnormalized failure. Conditioning on a rare hit can amplify errors. It assumes exact directional calibration and the specified homogeneous architecture. It is conservative and eventually vacuous at fixed nonzero error.

## 5 · Controls and interpretation

[Direct two-body propagation](common.py) tests memory dimensions 2, 4 and 6 with joint changes of basis, arbitrary carrier unitaries and nonzero scalar link phases. The checks use the actual coin and shift dynamics. They recover the matched clock through eight ticks. Stopping the stored clock can fail despite identical arrival statistics.

For one qubit with the same flight rotation $\mathrm{diag}(1,e^{i\gamma})$ each tick and frozen storage, the three-branch conditional Bell optimum is

$$
F_2=\tfrac12+\tfrac16|1+2e^{i\gamma}|.
$$

At $\gamma=0.08$ this is about 0.999645. At long distance a fixed nonresonant increment can still give a limiting conditional score of 0.5 with the tags hidden. [The group calculation](Phase.md) explains the order of limits.

The physical demand responsible for the equality is reliable recovery of *all* internal states without knowing either endpoint coordinate. A clock shared between motion and storage follows under these conditions. A universal clock for all species, a common propagation speed and a particular energy spectrum do not follow. The theorem allows arbitrary $A,D$ and arbitrary interior coin speeds.
