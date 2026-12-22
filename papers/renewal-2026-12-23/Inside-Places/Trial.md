# Does a clock identify its wiring?

[Paper, pages 4–8 and 15–20](Inside-places.pdf) · [Interactive model](index.html) · [Predictions](optimal.txt) · [Return](README.md)

**Proposed four-qubit test.** No hardware data have been collected. This tests a specific extension of a known joint history to other inputs. If the laboratory has been programmed to realize that extension, agreement checks the implementation. To test a natural system one would need independent grounds for assigning the controls, time and interaction strength, then freeze that assignment before predicting any response.

## The blinded choice

Use pairs (1,2) and (3,4). A controller selects one qubit from each independently and uniformly for every trial, giving an ordered pair s of choice bits. Write Zₛ for the product of Z operators on the two selected sites. The only hidden operation is

    Uₛ(r) = cos(r) I + i sin(r) Zₛ .

The plus sign is important. A convention exp(−i θ ZZ/2) requires θ = −2r. Do not infer time from the outcome being scored. Use a calibrated independent phase reference and record its uncertainty. In the paper's example r = T log 2. For a common global phase in coherent comparisons specify which phase has been removed.

The decoder sees neither the selection register nor a schedule that reveals the selected qubits. Match delays, auxiliary pulses, detector routing and memory clearing. Commit the answer before revealing s. Use separate randomized calibration runs. Retain time tags for drift analysis, all misses, all blanks and all aborted trials. Specify a replacement or failure rule for missing shots in advance. Prevent carry-over by fresh preparation. The procedure never selects data by the outcome.

## Inputs

1. **Passive.** Prepare amplitudes (2,1,1,2)/√10 on 0000, 0011, 1100, 1111 respectively. In the displayed basis Uₛ multiplies those entries by phases with angles r, −r, −r, r for every s. Compare the states across all masks, including coherences. Marginal populations alone cannot test this. The best blind wiring guess has success 1/4.
2. **Product.** Prepare |+⟩ on all four sites. Measure X on each. A minus on each selected site identifies the mask. All plus is a blank. The ideal blank rate is cos² r. Guess uniformly on blanks. Predefine malformed output handling and report its frequency separately.
3. **Joint.** For w = 01, 10, 11 and h = 0, 1 set the four input bits to (h, h XOR w₁, 0, w₂). Give each of the six configurations amplitude 1/√6 to form v. Project the reply onto the four orthonormal vectors mₛ = v/2 + i√3 Zₛ v/2. Complete the measurement on their orthogonal complement and define a uniform random guess there. Log the off-subspace frequency. [The calculation](optimal.py) builds these vectors with the lowest-index pair in the least significant bits.

The [checked decoding circuit](decoder.py) with [recorded predictions](decoder.txt) maps the six words back to h,w and a clean zero by reversing the bit assignments. Apply a Hadamard to h. In the h=0 branch map the normalized equal superposition of the three nonzero w to 00. This can use the reflection in the hyperplane normal to the normalized difference of that vector and 00. In the h=1 branch apply a phase −i. Clear h reversibly by toggling it for nonzero w. Then apply Hadamards to both w bits and read them as the guess. The other two output bits flag the orthogonal complement. Verify the ordering with all four calibration masks before locking the labels.

## Predictions and controls

| Arm | 0 | π/6 | π/3 | π/2 |
|---|---:|---:|---:|---:|
| Passive correct | 25% | 25% | 25% | 25% |
| Product correct with blank guesses | 25% | 43.75% | 81.25% | 100% |
| Joint correct with fixed input and decoder | 25% | 75% | 100% | 75% |

At π/2 the fixed joint test uses the entire requested pulse. The budget optimum in the interactive display stops at π/3. These are different protocols. Use a secret-label sham arm with the same fixed physical device on all trials. All three identification rates then fall to 25%, even though the passive trajectory is unchanged. A leakage-only control retains controller timing and removes the interaction.

For one prespecified primary statistic use the joint correct fraction at π/6. With 738 independent trials a two-sided Hoeffding bound gives absolute sampling error at most 0.05 at 95% coverage. This is a single statistic. Multiplicity, drift, preparation, gate and readout uncertainty require their own accounting. If the absolute angle error is at most ε radians the ideal fixed joint success moves by at most ε, from the derivative of cos²(π/3 − r). Propagate further certified total variation errors additively. Report per-mask results and the full confusion matrix. A shortfall can result from noise. An excess beyond the upper bound calls for an audit of side information, duration and the device model.

## More restrictive extension

The finite schedules on [page 19](Inside-places.pdf) need two further coherent qubits and repeated calls with the same label within each trial. [exposure.py](exposure.py) verifies the full Gram matrices for those schedules. This establishes the existence of common rotations between calls in the mathematical model. They have not been compiled into a hardware sequence. Testing input fidelity needs separate, randomly interrupted runs. Performing that measurement on a live trial would alter the strategy.
