# How to test the five-tick prediction

**R574 · Proposed protocol · No hardware outcomes have been used**

[Derivation](Monitor.md) · [Source and scorer](monitor.py) · [Predicted bins](monitor.txt) · [Statevector cross-check](circuits/qverify.txt)

## One fixed design

The four files are complete OpenQASM 2.0 circuits. The parameter z is the fraction of coherence preserved between the two missed states after a failed port measurement. The experiment records whether the system is back at the port after each of five steps. There is no third output value for a missed state.

| Setting | z | Qubits | Ideal W3 | Ideal W5 |
|---|---:|---:|---:|---:|
| [Fully resolved missed sector](circuits/full.qasm) | 0 | 11 | 27/64 | 0 |
| [Weak coherence](circuits/weak.qasm) | 1/32 | 11 | 2967/8192 | −62913/2097152 |
| [Partial coherence](circuits/partial.qasm) | 1/2 | 11 | −51/64 | −3/32 |
| [Coherent missed sector](circuits/coherent.qasm) | 1 | 7 | −165/64 | 3/4 |

These are raw expectations. The normalized scores divide by 12 and 16. At full coherence the first three ticks already supply the simpler rejection. The weak setting tests why two more can matter. At that setting the first four return probabilities have a [classical explanation](Sharp.md).

## Realization

Start all qubits at zero. The two data qubits receive simultaneous quarter turns about x every step. A fresh flag registers whether both data qubits are zero. Two X gates on either side of a Toffoli implement the negative controls. None of the flags are used to control later gates. Read them at the end. Orthogonality of the flag states makes these statistics identical to the intended sequential projections.

In the fully resolved setting a fresh additional unobserved qubit records whether the data are both one after each of the first four steps. In the two intermediate settings, a controlled rotation gives the two possible environment states an overlap z. Explicitly the target sees a y rotation of angle arccos(z), a doubly controlled X, the inverse rotation, and the same controlled X. On the 11 branch it receives the rotation by twice arccos(z). Otherwise its net rotation is zero. The coherent setting omits those environment qubits. The last dephasing would have no effect on the recorded distribution.

[The independent script](circuits/qverify.py) loads the four circuits in Qiskit 2.6.3, checks the final bit wiring, removes the terminal measurements and calculates the exact statevector marginal up to floating-point precision. It compares every one of the 32 words per setting with a three-dimensional density-matrix recursion, then compares the six bins with rational arithmetic. All absolute discrepancies were below 10⁻¹² locally. This checks the designed instrument. It does not measure a device.

## A decision rule fixed before looking at data

Use independent fresh shots, exactly the chosen shot count and no filtering or error mitigation. Keep each circuit setting separate. Record the compiler, physical layout, schedule, errors, randomization seed, actual run time and all raw counts. Interleave settings across batches. Calibrate readout and leakage independently. Different implementations of the dephasing channel may change gate noise. A matched-depth control that keeps the environment operations but disables their information gain helps diagnose this.

For each shot count only the first one in chronological order. The scores are

| First click | 1 | 2 | 3 | 4 | 5 | None |
|---|---:|---:|---:|---:|---:|---:|
| W3 | 0 | 4 | −8 | 1 | 1 | 1 |
| W5 | 0 | 1 | 3 | −4 | −12 | 4 |

For a score of range length L and n independent shots, use the upper bound “sample mean + L √(log(800)/(2n))”. Hoeffding's inequality and a union bound give simultaneous one-sided 99% coverage for the eight prespecified means. Indeed the variance of any exponential tilt of a variable in this range is at most L²/4. Integrating this bound twice on the centered log moment generating function and optimizing the tilt gives the one-sided tail exp(−2nε²/L²). The score needs no estimate of z.

* One possible fixed design uses 16,384 shots each for the coherent, partial and fully resolved settings and 4,194,304 for the weak setting. These are planning numbers. No compute time or submission is authorized by this document. Running the cheaper coherent control alone with the same conservative correction is possible.
* A negative upper endpoint rejects the indicated passive reversible class under the measurement assumptions. An unresolved endpoint gives no such decision. If separate calibration establishes a total variation error budget η, add Lη to the endpoint before extending any rejection to the intended input. Include calibration uncertainty in any total confidence statement.
* A negative upper endpoint in the fully resolved control calls the implementation into question. Stop the physical interpretation and inspect the controls. A result on noisy hardware concerns the measured process and is insufficient on its own to assign the difference to quantum coherence. Check agreement with the full predicted histogram separately. Neither optional stopping nor correlated drift is covered by this fixed-sample bound.

Pass one raw JSON object per setting to the scorer. Keys are five-character strings in Qiskit display order c4 c3 c2 c1 c0, with the first tick on the right. Each value is a nonnegative integer count. For example, 00001 means a click on the first tick. Never omit all-zero shots. The default check with no input includes a constructed exact-proportion example, solely to test the analysis.

```sh
python -B monitor.py
python -B monitor.py raw_counts.json
python -B circuits/qverify.py
```

No program in this study connects to a device or submits a job. A finite histogram can always be reproduced by a scheduled classical process. The interpretation depends on time homogeneity, detailed balance, passive observation, and how the initial port state is prepared.
