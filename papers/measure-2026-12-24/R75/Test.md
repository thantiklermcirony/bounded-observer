# Which observation would change our minds?

**R75 · Proposed tests · No laboratory data**

[Guide](README.md) · [Verification](Checks.md)

## 1. The strongest-looking success leaves a central assumption undecided

The [final detector](Geometry/README.md) is deliberately placed where two local scale readings commute. This makes it reliable. It also makes it blind to the new phase coefficient.

**Endpoint equivalence.** Keep the generator, initial states, sign pattern, half allocations, calibration and all the gates fixed. In the [signed law](Orientation/README.md) replace $1$ by any real $\lambda$ multiplying the commutator. Define the potential with this modified map. Reversal of both signs still negates the map, so the two incident contributions still cancel in the loop. For $\lambda=0$ information about transitions is lost and the inversion theorem is unavailable. For nonzero $\lambda$ one can invert by undoing its gain and phase. Equal cross-component strength is an extra condition.

On the output subspace both side exchange operators vanish, and the direction operators preserve that subspace. Thus both side corrections vanish there for **every** $\lambda$. Their scale difference has the same restriction, hence so does its bounded detector function. The last gate is unchanged. The generator and input do not depend on $\lambda$, so the probability of reaching that subspace and the distribution of the report agree at every query time. The travelling packets add diagonal shifts and leave this argument intact.

This is a written consequence of the construction. Even perfect agreement in all 17,408 display cases could never identify the commutator coefficient. Measuring the same output more accurately cannot solve this problem.

## 2. Read during a transition

For a two-level check use $Z=\sigma_z$, $P=I+\sigma_x/2$. Keep the diagonal price calibration fixed. Compare the following preparations before looking at any response.

| Input state | Symmetric response | Response for coefficient $\lambda$ |
|---|---:|---:|
| $(1,0)$ | 1 | 1 |
| $(0,1)$ | −1 | −1 |
| $(1,i)/\sqrt 2$ | 0 | $\lambda/2$ |
| $(1,-i)/\sqrt 2$ | 0 | $-\lambda/2$ |

Here the predicted observable is $\sigma_z+\lambda\sigma_y/2$. Subtracting the last two responses cancels a common offset and returns $\lambda$. A dephased equal mixture is a zero control. Test the relative phase and gain by independent calibration. A circuit explicitly programmed to combine the two quadratures only demonstrates that this read can be synthesized.

In the actual clock, subtract the diagonal and idle contributions on independent preparations. The predicted ensemble identity at site $i$ is

```math
\int_0^T\langle Q_i^{\rm active}\rangle_t\,dt
=\frac{\lambda}{4}\big(\langle d_i\rangle_T-\langle d_i\rangle_0\big).
```

It follows by linearity from the [current identity](Geometry/README.md). In the funded design the central rise gives a predicted integrated reading between $4.5(1-17\cdot10^{-6})$ and $4.5$ for $\lambda=1$, versus zero for the symmetric rule. Time and response are in model units. Measuring the height alone and dividing by four would merely compute the proposed law.

The key technical challenge is to couple an independent local meter to the proposed scale during an exchange. Include the cost of the reference, timing and output. Establish a nonzero signal, bound the meter's back reaction, and show whether the coupling follows from the same local rules. Fix the relative sign externally to the two fitted responses. If a free mixing coefficient still survives, retain it as a physical input. If the added meter suppresses the current or requires an external supply, the present argument cannot establish internal measurability.

## A meter that seems to work and why it cannot decide

We can put a qubit at the central site and make it turn with each active hop. It has a degenerate bare Hamiltonian in this example. Prepare the clock at a definite height $d_0$ and the qubit along $+x$. Multiply the hop taking local height $d$ to $d'$ by $\exp[-is(d'-d)\sigma_z/4]$. Reverse hops apply the inverse. Idle hops have no rotation.

Let $D$ be the height operator at that site and $W_s=\exp[-isD\otimes\sigma_z/4]$. The new generator and its derivative are
$
H_s=W_s(H\otimes I)W_s^\dagger,\qquad
\left.\partial_s H_s\right|_0=\tfrac14 i[H,D]\otimes\sigma_z .
$
This realizes precisely the active term as a derivative. Conjugating all the original edge prices and potentials by the same $W_s$ preserves positivity, the total generator and the signed edge identity because $W_s$ commutes with every direction operator. The interaction stays local. Preparing and reading a phase reference are still external inputs to this example.

Exponentiate the first equality. Conditional on any clock configuration of height $d$, the qubit has turned by $\exp[-is(d-d_0)\sigma_z/4]$. Every clock configuration has its old probability, although coherences between different heights can change after the qubit is ignored. The conditional $\sigma_y$ reading is $\sin(s(d-d_0)/2)$. It depends only on the endpoint and the setting we supplied. Changing the rotation gain by hand would reproduce any coefficient in section 2.

This limitation extends to **every reversible unitary tag that depends only on successive values of one height**, provided the allowed heights form a line, an idle step acts as identity and the reverse tag is the inverse. Pick a base height and multiply the consecutive upward tags to define $V(d)$. Every elementary tag from $d$ to $d'$ is then $V(d')V(d)^\dagger$, including downward steps. Along any path the intermediate factors cancel, even for noncommuting tags. Such a meter cannot retain information about the route to a specified height. Additional degrees of freedom, a different coupling or a separate phase reference are needed for a route-sensitive test.

The [small-clock calculation](Geometry/check.py) integrates the response independently at six coefficient choices and constructs the qubit interaction hop by hop. At each flux sign the [calculation](Geometry/results.txt) gives an integrated response of about 0.999517 for unit gain and a conditional qubit reading about 0.581035 at $s=0.31$. This 70-configuration clock rises by four at completion. It is a check of the proposed coupling and its limitation. The preceding height argument is a written proof.

## 3. Try to break the energy account

For the [two source prescriptions](Streams/README.md), compare the probability of a completed clock word before classifying any field. Use the disclosed initial state and one query per fresh run. Count every absence. In the first design the completion probability is at most 0.574742 at every time. In the funded design the joint failure probability is below 0.000017 at the declared later time. Both statements assume the specified generator. A statistically resolved violation after allowing for preparation, timing and measurement errors would challenge that joint description. Changing the available energy or clock invalidates the comparison.

Log the blind, reversed-port and correctly calibrated cases separately. The [seven-bit message](Noise/README.md) names a disturbance shared by all four possible launches. It must be independent of which field was launched. The no-message display count is a diagnostic of one decoder. The separate two-hypothesis lower bound has its own input distribution.

## 4. Withhold one reading

In a separate [homogeneous wave experiment](Resolution/README.md), fit the unrounded parameters on ticks 3, 48 and 123. Reserve tick 248. Under the specified stiffness calibration, positive short branch, parameter ranges and absolute errors of at most $10^{-6}$ per normalized reading, a fourth residual of **$64\cdot10^{-6}$ or more** rejects the joint assumptions. A pass would leave competing models possible.

This test needs background subtraction and precision of about $5.96\cdot10^{-14}$ in the original log scale. The [interval calculation](Resolution/results.txt) checks the inference. No apparatus at that precision has been established here. The four curvature labels describe the internal field space. They do not refer to four measured values of cosmic spatial curvature.
