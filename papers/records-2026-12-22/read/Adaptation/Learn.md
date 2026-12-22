[All studies](../../ORDER.md) · [Original source](../../collection/Adaptation/Learn.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Can a physical record change what a later cue means?

**Daniel John Murray’s Bounded Observer programme · 22 December 2026 · Research draft**

[Guide](README.md) · [The field](Geometry.md) · [Finite-wave proof](Transfer.md) · [Resource bound](Cost.md) · [Checks](Checks.md)

## 1. Start at the desired behaviour

If the earlier data taught a system a relation, a new cue should evoke a different answer depending on the relation in the data. Merely adding a stored offset to a fresh signal does not pass this test. If a response has the form $A(\text{history})+B(\text{cue})$, the contrast between two cues is independent of history.

We ask for a change in that contrast. The earlier and later examples use binary signs $`x,y\in\{-1,1\}`$. Present the cue $x$, ask for a numerical estimate of $y$, and **only then** present $y$. The later cue can have either sign. The following orderings have the same counts of positive and negative cues and answers.

| Cues | Answers | Pairing | Predicted response to the next cue $z$ |
|---|---|---|---|
| + − + − | + − + − | Same | $z$ |
| + − + − | + + − − | Balanced | 0 |
| + − + − | − + − + | Opposite | $-z$ |

The right column is the ideal limit, with an absolute error below 0.005 for both finite physical constructions below. The difference of the cue contrasts between the outer histories is within 0.02 of four. Changing which answer follows which cue changes the response to the next cue. No input contains the product of a cue and its answer.

## 2. Use the earlier law without changing its interaction

In the [preceding test](../Correction/Experiment.md) the two spatial currents shared a commuting subspace. Their sum could cancel an error, but there was no mechanism changing the linear response to a new pulse. Stay in the same determinant-one sector, keep the Einstein equation, the original matrix kinetic term and potential, and allow motions about different internal axes in a two-dimensional complex block. Use two identical blocks and the orthogonal clock with $c=1/2$.

The [reduction](Geometry.md) gives right and left currents $P,Q$ in a common Pauli frame. In null coordinates $u=x-(t-T)$, $v=x+(t-T)$, the exact equations are
$$
 P_v=Q\times P+(Q-P)/(4t),\qquad
 -Q_u=Q\times P+(P-Q)/(4t),\qquad t=T+(v-u)/2.
$$
Here $x$ in the coordinates denotes position, distinct from the cue sign. The cross product is the matrix commutator written in components. It rotates a travelling record. The second current also responds. In the ideal rotation calculation we temporarily take the incoming pulses as given and neglect the $1/t$ terms. The [finite-width calculation](Transfer.md) bounds both simplifications in solutions of the actual equations.

The memory is one incoming packet. A sequence of packets moving the other way supplies the examples. This is distributed processing along light rays. There is no person travelling with a light ray and no information sent outside a light cone. Collisions and clock readings are local events. A single observer collecting their records must allow time for communication.

## 3. A fixed format for every example

A pulse along a unit axis $e$ with signed area $\alpha$ rotates the ideal memory by angle $\alpha$ about $e$. This follows by solving $p'=q\times p$ with $q$ parallel to $e$. We use fixed orthogonal axes $X,Y,Z$ of the internal algebra. No spatial orientation of the measuring laboratory enters the rotation table.

| Arrival order | Rotation | Input it requires |
|---:|---|---|
| 1 | $R_X(x\pi/2)$ | The cue |
| 2 | $R_Z(\beta)$ | Fixed positive reference. Read during this pulse. |
| 3 | $R_Z(-\beta)$ | Fixed return of the reference |
| 4 | $R_Y(-y\delta)$ | The answer, supplied after the read |
| 5 | $R_X(-x\pi/2)$ | The cue repeated with opposite orientation |

Use $\delta=\pi/8$ and $\beta=\pi/16$. The design choice $\delta$ lets four perfectly aligned examples rotate a blank memory to maximum response. All signs, including negative examples, have identical incoming intensity schedules. The two reference rotations cancel at the end of the pair in the ideal calculation. During them the projection on $Z$ is unchanged. The repeated cue is charged as an input, and is not a free piece of memory produced inside the device.

The decoder is the local angle
$$
 D=\frac{P\cdot Q}{|P||Q|}.
$$
At the peak of the positive reference this is the signed prediction. It can also be expressed using the curvature, two null contractions of the Ricci tensor and the clock contribution as shown in [Geometry](Geometry.md). This is a scalar under common changes of internal calibration. It does not require a separate observer to know the three internal coordinates. Extracting it still requires measurement precision and the identification of the symmetry planes.

## 4. The update and its limit

Initialize the memory to $M(\theta_0)=(\cos\theta_0,\sin\theta_0,0)$, with $\theta_0=0$ for a blank start. At the probe it has third component $x\sin\theta$. After the answer and the return of the cue the state is
$$
 R_X(-x\pi/2)R_Y(-y\delta)R_X(x\pi/2)M(\theta)
 = M(\theta+\delta xy).
$$
The multiplication is generated by the order of the rotations. Induction gives
$$
 \boxed{\widehat y(z)=z\sin\left(\theta_0+\delta\sum_{j=1}^n x_jy_j\right).}
$$
[Learn.lean](../../collection/Adaptation/Learn.lean) checks the rotations, iteration, sign, paired controls, loss and a counterexample beyond the usable range. It does not assume that every physical observer must use this code.

There is an operational sense in which the measured mistake is corrected. For the same cue let $b=x\sin\theta$ be the pre-answer prediction. While $|\theta|\le\pi/2$ the updated estimate is
$$
 b'=b\cos\delta+y\sqrt{1-b^2}\sin\delta .
$$
If both $\theta$ and the updated angle are within this interval, $y b'$ strictly exceeds $yb$ for a nonzero step because sine is strictly increasing there. Thus the squared error for this example decreases. The update also changes the response to the opposite cue. The size of the change depends on the current state. The plane of the rotations and the orientation of the answers encode the rule. The field need not separately measure a numerical loss to enact it.

For a fresh relation that stays the same on a fraction $p$ of examples, the expected squared loss at gain $g$ is $1+g^2-2g(2p-1)$. The optimal bounded gain is $2p-1$. The empirical four-example gain $S/4$ is a natural rival, where $S=\sum xy$. For $S=2$ the proposed sine gain is about 0.707 while the empirical gain is 0.5. The field can be overconfident. A result against a blank forecast alone cannot establish optimality.

**A change of rule.** Begin with four examples in agreement. Now switch to the opposite relation. Without restarting the memory, the gain falls from $+1$ to zero after four contradictions, then reaches $-1$ after four more. In particular, during the decline there is a time when trust in the original record vanishes. This is a finite response to contrary evidence. The sum is insensitive to order at fixed counts of agreement and disagreement. No priority is given to recent data.

**A failure under perfect evidence.** Continue giving agreement indefinitely from a blank start. The gain peaks after four, falls to zero after eight, and has the wrong sign after nine. Nothing changed in the examples. A bounded angle has wrapped. More generally, for any constant nonzero increment modulo $2\pi$, the sine sequence from zero cannot stay strictly positive forever. For a rational fraction of a turn it returns to zero. For an irrational fraction the multiples are dense on the circle.

**Why a pure rotation has no general reset.** For a common sequence of rotations, the distance between any two memory vectors is exactly preserved. No sequence of this type can force two distinct full states to converge to the same state. A single projection can hide their difference. The finite coupled system can also transfer information into outgoing waves. We have not established an irreversible reset or a stable, indefinitely learning observer.

## 5. What is and is not supplied

The inputs include the spacetime sector, clock, bandwidth, signalling format, axes, blank state, update angle, repeated cue and timing of the reference. The same sequence format is used for every example. The answer sign is supplied separately, never combined with the cue by the encoder. The dynamical part establishes the history-dependent response and its physical consequences. It does not explain who builds the encoder, how an observer chooses its objective, or how it learns to retune the angle itself.

The [geometric cost](Cost.md) applies to more than these examples. If the strength $4t|P|$ stays above $`r_*>0`$ and the direction turns through total length $\mathcal L$, then

```math
 \log(\zeta_{\rm start}/\zeta_{\rm end})=H+\Sigma
 \ge \frac{2\mathcal L}{\sqrt{1+r_*^{-2}}}
```

by the angular bound and the arithmetic-geometric mean inequality. The ratio compares rates of the area clocks at different events on a ray. It is not the elapsed proper time of the packet. A permanently readable channel of this type cannot make unboundedly many resolved turns while keeping a finite total log rate budget. A weaker reference, additional degrees of freedom or a different architecture changes the question.

The mechanism is a finite association memory with an externally chosen supervised code. It strengthens the earlier passive prediction test. A self-calibrating, localized observer, a quantum implementation of these gravitating packets and physical selection of the action remain open.
