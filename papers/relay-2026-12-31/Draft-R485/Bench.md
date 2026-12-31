# A five-qubit test of the third call

**R485 · Proposed calibration experiment · Ideal circuit calculations only**

[Model](Main.md) · [Generator and exact check](bench.py) · [Predictions](bench.txt) · [Interactive version](Return.html)

Two devices have identical responses to every experiment using one or two calls. Here is a concrete way to tell them apart on the third. Both devices use a hidden bit to decide whether to reverse the phase of a travelling quantum bit. In the first device, the middle button leaves the hidden bit alone. In the other, that button toggles it. The observer sees only the two comparison bits.

## Recipe

Run `python -B bench.py --emit NEW_DIRECTORY` from this directory to write 24 [OpenQASM 2](https://arxiv.org/abs/1707.03429) circuits, each using qelib1.inc. Omit the option to run the checks in memory. The local simulator handles the emitted gates with integer amplitudes and an exact overall normalization. It checks every row against a separate prediction. No account, third-party Python package or hardware job is involved.

* Qubits 0 and 1 are the travelling pair. Qubit 2 is the persistent bit. Average equally over their eight initial basis states, listed as 210 in each filename. Qubits 3 and 4 start at zero.
* Compare the pair by applying a Hadamard, a controlled swap and another Hadamard with qubit 3 as control. Two controlled NOT gates and a Toffoli implement the controlled swap.
* Apply a controlled phase between 2 and 0, toggle 2 zero, one or two times, then apply a controlled phase between 2 and 1. This particular middle operation acts trivially on any extra carrier, so it requires no sixth qubit.
* Repeat the comparison with qubit 4. Read 3 into classical bit 0 and 4 into classical bit 1. The first control is never used again, so its readout can wait until the end. Count a change when exactly one bit is set.

For equal initial travelling bits the signs are both positive. For unequal bits the first sign is fair. A single toggle interchanges the two signs in the sense that the second is then the opposite of the first. An even number preserves the first sign.

| Sequence in the toggling box | 00 | 01 | 10 | 11 | Probability of change |
|---|---:|---:|---:|---:|---:|
| AA | 3/4 | 0 | 0 | 1/4 | 0 |
| ABA | 1/2 | 1/4 | 1/4 | 0 | 1/2 |
| ABBA | 3/4 | 0 | 0 | 1/4 | 0 |

The idle device predicts the first row throughout. The four-call sequence tests the predicted return to baseline. A sign change alone can also come from fresh noise.

## Proposed analysis before any run

Choose 128 independent shots per input row, giving $N=1024$ per sequence. Mix trial order across the 24 rows. Keep all outcomes. Let $\hat p_i$ be the fraction of changes with $i$ toggles. Report the three proportions and the primary contrast
$$
 C=\hat p_1-(\hat p_0+\hat p_2)/2.
$$
Its ideal mean is $1/2$ in the toggling device and zero in the idle device. With independent bit readout reversals of equal probability $e$ on each sign, the two baseline rates become $2e(1-e)$ and the middle rate stays at $1/2$ for the toggling device. The contrast is then $(1-2e)^2/2$.

For independent bounded shots the squared ranges of the weighted terms sum to $3/(2N)$. Hoeffding's inequality gives a two-sided 99% radius $\sqrt{3\log(200)/(4N)}=0.06229$ for the mean contrast, allowing for rounding. Use the formula for numerical decisions. A lower endpoint above zero rejects the zero-contrast prediction under these sampling assumptions.

For hardware, preserve both toggles and compare compiled gates, durations and readout calibrations. Add matched idle controls and check drift across blocks. Schedule-dependent errors can imitate a change. If trials are correlated the stated radius need not apply. This is a benchmark of a deliberately constructed device. It tests the measurement and control assumptions and does not distinguish the wider programme from standard quantum mechanics.
