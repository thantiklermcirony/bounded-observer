# Two small tests of what an observer can miss

**Bounded Observer R586 · Prespecified model comparisons and ideal local simulations**  
[Interaction theorem](Distance.md) · [Hidden-state theorem](Hidden.md) · [Link circuit](link.qasm) · [Link check](link.py) · [Link results](link.txt) · [Pointer check](pointer.py) · [Pointer results](pointer.txt)

## 1. A connection that disappears from the ordinary experiment

Use three switches and choose between two Hamiltonians, with $J>0$ calibrated independently.

| Model | Hamiltonian |
|---|---|
| Linked | $J(Z_1Z_2+Z_2Z_3)$ |
| Disconnected | $J(Z_1Z_2+Z_2)$ |

Supply a completely mixed specimen. All protocols restricted to the first site alone, with the drift running and no contact elsewhere, agree for the two devices. Indeed the second sign is conserved and both extra terms commute with the active evolution and the controls. The two devices differ substantially in what happens on the other sites.

Measure $X_1$, wait $t$, then use a Hadamard change of axes on site 2 for a duration $t$, undone at the end of that interval. At the midpoint either measure $X_3$ and forget the result, or do nothing. Repeat the two intervals in reverse order using positive waits. Measure $X_1$ again and record whether the two answers disagree. Run a second control omitting both changes of axes.

Put $u=Jt$. With the change of axes, the disagreement probabilities are

$$
 p_{\rm base}=\tfrac12\sin^2(4u),\qquad
 p_{\rm link,read}=p_{\rm base}+\tfrac12\sin^4(2u),\qquad
 p_{\rm disconnected,read}=p_{\rm base}.
$$

To see this write $c=\cos(2u)$, $s=\sin(2u)$ and let $W=Z_3$ or $I$. At the midpoint the propagated first sign is

$$
 c^2X_1+cs(Y_1X_2+Y_1Z_2)-s^2 Y_1Y_2W .
$$

The sign of the middle two terms reverses in the adjoint half. Their normalized trace pairing gives the uninterrupted correlation $(c^2-s^2)^2$. Only the last component can be lost to the intervention on site 3, and only with the link present. Without the change of axes all four waits combine and the answer is $\sin^2(4u)$ in both devices with or without the intervention.

At $u=\pi/4$ all controls have zero disagreement and the linked interrupted experiment gives one half. This is a causal intervention on a quantum spin. The third outcome can be discarded. There is no dependence on a person seeing it.

### Rule fixed before acquisition

With one of the two stated models and perfect calibration, classify as linked if at least one of seven independent interrupted, rotated specimens disagrees. False positives have probability zero and misses have probability $1/128$. If the absolute error on the **whole trial probability** is bounded by 0.02 under both models, choose linked at three or more disagreements in 14 independent trials. The conservative false-positive and miss bounds are 0.247% and 0.967%, respectively, by the [exact binomial calculation](link.txt). Use the other settings as separate controls. These counts exclude calibration and controls. If cross-talk, timing, initialization or drift are not adequately bounded, report the data without the two-model decision. A third possible Hamiltonian can defeat this interpretation.

The [OpenQASM 3 example](link.qasm) is the linked interrupted setting. Qubits 0–2 represent sites 1–3. Qubits 3–5 purify the maximally mixed input. Qubit 6 stores the initial $X_1$ bit. Qubit 7 carries away the ignored $X_3$ bit. Read the parity of computational outputs **0 and 6** after the final basis change. The file is a unitary circuit without terminal measurements. The script appends a probability readout on the local simulator. It checks the imported file and the other settings after optimization level 2, comparing all four joint probabilities with an independent pre-compilation statevector calculation and the disagreement with the analytic answer. The 40 cases cover five waits and all three binary choices. These are probabilities, not experimental shots.

## 2. A parity contrast that four different preparations can reproduce

Use the [five-mode experiment](Hidden.md). Let $G$ be the thermal preparation at inverse temperature 0.01 and $L=G-(3/128)\Pi$. Also test $L-0.0035\Pi F_I$ for $I=12,34,1234$. All five are positive full-rank stationary states with the same energy expectation. Each alternative agrees with $G$ through four visits. The entries are differences in the probability of sensor zero, reference $G$ minus each alternative. Columns refer to the four settings in [Hidden, section 4](Hidden.md).

| Alternative | Total parity | Two substitutions at 0,1 | Two at 0,2 | Four at 0,1,2,3 |
|---|---:|---:|---:|---:|
| L | 0.375 | 0 | 0 | 0 |
| Extra 12 | 0.375 | 0.010652 | 0.006583 | 0 |
| Extra 34 | 0.375 | 0.006583 | −0.010652 | 0 |
| Extra 1234 | 0.375 | 0 | 0 | −0.009391 |

[Local Aer](pointer.txt) reproduces all 20 setting and state combinations. The calculation builds the five-site Hamiltonian in physical site coordinates, uses five ancillary qubits for purification, and lets the sensor interact with the first site only. It supplies the exact one-tick propagator as an ideal unitary. This bypasses physical gate synthesis. The two-substitution setting reads the negative $Y$ quadrature to compensate the ordered product phase. An error budget sufficient to resolve the large parity contrast could obscure every additional contrast here.

Both demonstrations are predictions of ordinary finite quantum mechanics under specified controls. Neither compares the framework with a distinct physical theory or supplies independent observations of nature.
