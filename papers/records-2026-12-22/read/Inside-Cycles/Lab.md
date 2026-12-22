[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Cycles/Lab.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# What the three-spin experiment can already test

[Signed reader](Signed.md) · [Exchange theorem](../../collection/Inside-Cycles/Dual.lean) · [Earlier singlet experiment](../Inside-Matter/Renewal.md) · [Data and calculation](../../collection/Inside-Cycles/lab.py) · [Results](../../collection/Inside-Cycles/lab.txt)

**The first test can run without a quantum pointer.** Prepare a singlet on the right bond, evolve under both exchanges and measure the singlet on the left. One frequency and one peak probability give a consistency check that cancels a static mismatch between the bonds. The full reader needs more. In particular, the sign of both exchanges must follow a coherent probe, and the incoming quantum information must come back intact.

## 1. A check against published data

[Qiao et al., *Coherent Multispin Exchange Coupling in a Quantum-Dot Spin Chain*](https://doi.org/10.1103/PhysRevX.10.031006) measured simultaneous exchange in a four-dot GaAs device. The three active spins in their [Fig. 4(d)](https://arxiv.org/pdf/2001.02277v2#page=5) are dots 2–4. Both nearest-neighbour **targets** were 70 MHz. The authors describe roughly 10 MHz tuning accuracy and hyperfine fluctuations of order 10 MHz. The [erratum](https://doi.org/10.1103/PhysRevX.11.029904) corrects the Heitler–London calibration formula and fits. The coherent exchange traces used exponential control. Treating the nominal couplings as exact measurements would overstate the calibration.

We extracted all 128 successive vertices of the cyan experimental line in panel 4(d), excluding the simulation. The time ticks give 1 ns spacing from 0 through 127 ns. The vertical ticks span 0.2 to 1. The right-pair readout falls from about 0.982 at zero to 0.235 at 7 ns and rebounds to 0.600 at 19 ns. These are digitized plot values. Shot records and calibration uncertainties are unavailable in that trace.

For three spin halves with equal adjacent exchange $J$ in cycles per unit time,

```math
H_{\rm ex}/h=J\,\mathbf s_2\cdot(\mathbf s_1+\mathbf s_3).
```

Coupling the two outer spins first gives energies in frequency units $0,-J,J/2$. Indeed their spin can be zero or one. Subtract the central and outer squared spins from the total squared spin and divide by two. The three possible positive gaps at 70 MHz are 35, 70 and 105 MHz. Matrix elements and preparation decide which gaps appear.

| Frequency band, MHz | Ideal gap | Experimental trace, flat window | Experimental trace, Hann window |
|---|---:|---:|---:|
| 20–50 | 35 | 37.24 | 35.50 |
| 50–90 | 70 | 70.48 | 75.20 |
| 90–125 | 105 | 109.70 | 109.11 |

Each entry maximizes the mean-subtracted Fourier magnitude in the indicated band. Frequencies are sampled on a 0.01 MHz grid by zero padding. **The native bin spacing is 7.8125 MHz.** The printed digits identify the calculation. They do not measure uncertainty. All three full-trace maxima are within one native bin of the nominal gaps. The bands were chosen with the model in hand. A shorter, 64-point Hann window moves the middle maximum to the band edge. A precision fit of the couplings from these peaks alone would be unreliable.

There is an important preparation difference. The paper used a spin product input for the oscillation plot, with charge-based readout on the right pair. Here the right pair starts in a singlet and the left pair is tested. In the ideal model this preparation occupies only the two spin-half sectors. A 105 MHz line is **not** the desired 70 MHz signal. The data establish a relevant scale and an available control operation. They do not test exact restoration or the signed probe. Three dots are three spatial sites, so this is an analogue of three labelled modes at one station.

## 2. What would have to be built

Use the [placement notation](Signed.md). $A=P_{23}$, $B=P_{12}$, $K=A+B-I$, $S$ exchanges 1 and 3, $U$ is the initial placement, $V=SU$, and $a=1/n$. On the reachable subspace $K=aS$. Rotate the probe basis so it starts at zero and its coupling uses Pauli $X$. Write $g=2\pi J$ in angular units. The ideal pointer probability is $\sin^2(2\pi Jt/n)$, so its population frequency is **$2J/n$**. Confusing the amplitude rate with that frequency produces a factor of two.

For $n=2$ the conjugate spin is equivalent to an ordinary spin half after a basis choice. A pair singlet projector is $I/4-\mathbf s_i\cdot\mathbf s_j$, since the scalar product has eigenvalues $-3/4,1/4$. Hence for static bond strengths $J+\delta$ on 23 and $J-\delta$ on 12,

$$
D=JK+\delta(A-B),\qquad H_{\rm ex}/h=-D-JI/2.
$$

The pointer target is $H/h=X\otimes D$. The additive constant in the ordinary exchange Hamiltonian becomes a **physical probe field** when conditioned on $X$. Applying $-X\otimes H_{\rm ex}$ without compensation adds $JX/2$ in frequency units. At $n=2,\delta=0,t=1/(2J)$ this gives pointer-one probability zero instead of one. Check the phase on an independent reference.

| Ingredient | What has been measured | What is still needed |
|---|---|---|
| Simultaneous exchange | [Qiao et al.](https://doi.org/10.1103/PhysRevX.10.031006) measured the oscillations above. | Both bonds operating with an independently known common scale and a verified reference singlet. |
| Exchange of either sign | [Malinowski et al.](https://arxiv.org/abs/1706.01007) report spectroscopic and dynamical evidence of sign reversal in a multielectron dot. | A coherent superposition of the two signs tied to a probe. Changing a voltage between runs does not do this. |
| Three-body coupling | [Menke et al., Fig. 4](https://arxiv.org/pdf/2205.04542#page=4) extracted a tunable three-qubit interaction reaching −6.5 MHz in superconducting hardware. | The spin target has six overlapping three-Pauli terms at balance, each of magnitude $J/4$, and a probe term. A single diagonal coupling does not supply that sum. |
| Conditional exchange | A [photonic controlled SWAP](https://www.nature.com/articles/srep45353) had estimated process fidelity $0.77\pm0.09$. | A compatible gate on the actual carrier modes. For population readout the [binary protocol](Signed.md) instead permits measurement followed by ordinary physical exchange. |

These results concern different devices. Their numbers cannot be multiplied into an end-to-end fidelity. [Zhu, Hafezi and Grover](https://arxiv.org/pdf/1607.00079#page=2) propose the relevant sign control. We found no measurement of the full operation in these sources.

## 3. A correction that uses the missed returns

For constant $J>0,\delta$, let

$$
\lambda^2=J^2a^2+\delta^2(1-a^2),\qquad \nu=2\lambda .
$$

On the reachable subspace $D^2=\lambda^2 I$ since $K$ anticommutes with $A-B$ and $(A-B)^2=I-K^2$. With the signed pulse the probability of pointer one is $\sin^2(2\pi\lambda t)$. On that outcome the unnormalized source direction is $DU$. Following it by $S$ and testing $A$ gives conditional return probability

$$
F=\frac{|\langle V|D|U\rangle|^2}{\lambda^2}
=\frac{J^2 a^2}{\lambda^2},\qquad
\boxed{\frac{\nu\sqrt F}{2J}=\frac1n}.
$$

Here $\langle V|(A-B)|U\rangle=0$. All contractions hold on each incoming column. The formula uses the joint frequencies, including the failed restorations. At fixed $J$ a faster oscillation from imbalance has an exactly compensating drop in return probability. For example $J=70,\delta=10$ MHz gives $\nu=72.111$ MHz and $F=0.94231$ for two levels. The corrected ratio is exactly $1/2$.

**Test with ordinary exchange first.** Prepare $U$ afresh, evolve with $H_{\rm ex}$, then project onto $B$. Up to the common phase the amplitude on $V$ is $a\cos(2\pi\lambda t)+i(Ja/\lambda)\sin(2\pi\lambda t)$. Thus

$$
P_B(t)=a^2\cos^2(\pi\nu t)+F\sin^2(\pi\nu t),\qquad
\nu^2 P_B(1/(2\nu))=4J^2P_B(0).
$$

Calibrate $J$ independently under simultaneous drive. Fit $\nu$ on a training sweep and hold out the zero-time and first-peak samples. Vary the mismatch in both directions while holding the measured mean fixed. The displayed equality must persist within calibration and sampling uncertainty. At balance in the spin example the target is a swing from $1/4$ to 1 in 7.143 ns. This experiment checks the placement algebra and exchange dynamics. It consumes preparations and cannot certify that a coherent pointer has been built. With no visible oscillation the frequency fit is undefined.

## 4. A tolerance budget for the actual decision

The [two probes](Signed.md) admit an adaptive population readout. At target scale $J_0$ apply area $6\pi$ first. A one means four. On zero apply area $3\pi$ with a fresh pointer. Then one means two, zero means three. Use physical feedback after one. At 70 MHz the pulse durations are 42.857 and 21.429 ns, excluding gates and detection. Count failure to restore as an error even if the label is right.

Set $r=\lambda/J_0$. The joint good probabilities in order for 2, 3 and 4 are

$$
\cos^2(6\pi r) F\sin^2(3\pi r),\qquad
\cos^2(6\pi r)\cos^2(3\pi r),\qquad F\sin^2(6\pi r).
$$

| Static stress applied to both pulses | 2 | 3 | 4 |
|---|---:|---:|---:|
| Balanced and calibrated | 1 | 1 | 1 |
| Common scale 80 instead of 70 MHz | .0303 | .3156 | .6113 |
| Bonds 60 and 80 MHz | .8508 | .7293 | .4680 |

The 10 MHz stress is motivated by the reported tuning scale. These are deterministic scenarios, with no assumed error distribution. Columns 3 and 4 are abstract dimensions.

**A sufficient control target.** If $|J/J_0-1|\le u=0.01$ and $|\delta|/J_0\le d=0.03$, then every joint failure probability above is below 2%. Indeed $|nr-1|\le e=u+(n^2-1)d^2/[2(1-u)]$ by rationalizing the square root. The phase loss is bounded by $45(\pi e/n)^2$ using $\sin^2 z\le z^2$, or $36(\pi e/n)^2$ for the single pulse on four. Add $L/(1+L)$ for a required one, with $L=(n^2-1)d^2/(1-u)^2$. The [rational check](../../collection/Inside-Cycles/lab.py) uses $\pi<22/7$. At 70 MHz this requires mean control within 0.7 MHz and half-difference within 2.1 MHz. A total additional channel error below 3% in half diamond distance would suffice to stay below 5%. The cited experiments do not certify that budget.

**A hidden failure.** At the 7.143 ns spin test a static field term $10(s_1^z-s_3^z)$ MHz gives simulated pointer-one probability .9604 and joint pointer-one and singlet return .9467. A common residual field $10\sum_i s_i^z$ MHz instead leaves both readings exactly one, yet the incoming carrier's entanglement fidelity with a passive partner is only $`\cos^2(\pi\,10/140)=.95048`$. A common rotation preserves both projectors while rotating the unknown state. Check an external Bell partner in a calibrated frame before claiming recovery. The imbalance correction does not remove these errors.

## Reproduction

Run **python -B lab.py** with NumPy for the [saved results](../../collection/Inside-Cycles/lab.txt). Add **--source** with pypdf and internet access to compare the embedded ordinates and time grid directly against the versioned PDF. The script checks the analytic control box with fractions, evolves the full three-spin and probe matrices, and checks the crossed-pair formula in four model sizes. Only the first spectral calculation uses experimental observations. The derived curves and error budgets are predictions.

Digitized data adapted from Haifeng Qiao et al., [*Coherent Multispin Exchange Coupling in a Quantum-Dot Spin Chain*, Phys. Rev. X 10, 031006 (2020)](https://doi.org/10.1103/PhysRevX.10.031006), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes include extraction of the plotted coordinates, axis rescaling and Fourier analysis.
