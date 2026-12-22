# A blind comparison using a single pair

**Proposed experiment · No registration, submission or hardware run has occurred.**

[Derivation, pp. 18–19](Inside-time-law.pdf) · [Simulated channels](single.py) · [Results](single.txt) · [Calibration calculation](calibrate.py) · [Sensitivity](calibrate.txt)

## Question

Can the observed input-dependent disturbance come from a fixed pair of independent local operations, possibly selected by shared classical randomness? Test the inequality y ≤ 9x/4. Here x and y are the probabilities that a joint projection back onto the prepared state fails for the two input signs. A violation excludes this specified model under the controls below. It cannot identify a particular message path.

## Prepare a trial

Use two qubits A and B. The trusted preparer draws a hidden sign from a randomized balanced schedule. The input is (5|00⟩ ± |11⟩)/√26. Starting in |00⟩, a Y rotation of angle 2 arctan(1/5) on A followed by a controlled X from A to B prepares plus. Apply Z to A for minus. Keep hardware timing and all side information visible to the device independent of sign. No instruction for either laboratory depends on the sign.

The separated model allows any private local workspace. Exclude shared quantum ancillas, transfers during the protected interval and access to previous trials. Preserve a record of when the devices receive their inputs and finish returning their outputs. An independent verifier can act jointly only after the interval.

## Positive control with an intentional link

1. Measure A in the X basis. Record 0 for plus or 1 for minus, then prepare A in |0⟩.
2. Send the recorded bit to B, flipping it independently with probability 1/10 in the specified simulation. On a received 1 apply Z on B.
3. Apply the real unitary with rows (5,1)/√26 and (1,−5)/√26 on B. One implementation applies Z followed by the same Y rotation used by the preparer.
4. Return both systems. The verifier undoes the hidden Z if applicable, the controlled X, and the preparer's Y rotation, in that order. Count any readout other than 00 as a failure.

The two inputs have identical local marginals. The bit sent by A is individually fair. The sign affects how that bit relates to B. Changing which qubit is measured, or measuring in the wrong basis, changes this comparison.

A blocked control replaces the received bit with an independent fair guess. A second control deliberately supplies a spare plus pair, allowing the parties to swap the input out. This can violate the inequality with no link. A third control leaks the sign, which allows a conditional local Z. A real violation would require independent checks ruling out these alternatives.

## Fixed example decision rule

Treat each condition separately. Use 12,000 independent trials of each sign with fixed probabilities, no adaptive stopping, no postselection and no device memory across trials. Include all launched trials. Count missing outputs as failures and include any such effect in the calibration budget. An untrusted missing or lost sign label invalidates the comparison. Run the intentional link and controls in separate schedules. Report counts and raw failure rates for every condition.

For the primary comparison reject the stated separated model only if **both** X ≤ 708 and Y ≥ 1,848, with X and Y the plus and minus failure counts. Only one primary test is specified. Choosing a setting after inspecting the data would require new independent data.

## Sensitivity to calibration

Suppose that the per-arm difference between real and ideal failure probabilities has magnitude at most δ. This can follow from a bound on input trace distance plus a bound on the operator norm error of the effect, for the same trusted isolation and controls. An additional implementation error must be included for a power estimate. No such calibration is assumed to have been achieved.

If the ideal rates meet the separate bound, observed rates satisfy y_obs ≤ 2.25 x_obs + 3.25 δ. A fixed split on x_obs bounds the false rejection probability by the larger of two binomial tails. The power bound uses the sum of the two adverse tails at the specified signal rates. See [calibrate.txt](calibrate.txt).

| Absolute probability budget per arm | Split | False rejection upper bound | Miss upper bound under the specified link |
|---|---:|---:|---:|
| 0 | .065 | .00876 | .00119 |
| .001 | .06384 | .0150 | .00540 |
| .002 | .063 | .0398 | .0197 |

These bounds are conditional on the stated data model. A system with unknown memory, prior entanglement, unbounded calibration errors or a leaked sign cannot be certified by these calculations. Showing that a wire works as designed is a test of the model and apparatus. It does not establish that physical time everywhere follows this construction.
