# How a finite observer can audit the cost of equilibration

[The visible map](Settle.md) · [The reversible cost](Ports.md) · [Protocol code](lab.py) · [Report](lab.txt) · [Finite error calculations](trial.py)

The visible state is a bit. Zero means the selected vertex has reading one and the other vertices do too. One means the selected reading is two. One sweep of the ideal update resets both to zero. Ask whether the reset works when the observer is allowed to change the reading again. The observer needs only one local mark at the end of a trial.

## 1. Two rival devices

Use $T=24$. Prepare a hidden register independently in its zero position. The following ticks are permutations on visible and hidden states.

* **Passive minimum.** Use $T+1$ hidden slots. Cycle $(1,0)$ through $(0,1),\ldots,(0,T)$ and back to $(1,0)$. Fix all other states.
* **Repeatable through the deadline.** Shift a hidden string of $T$ bits, writing the visible bit at one end while moving the outgoing bit to the visible site. This needs $2^T$ slots.

For either initial label and every tested duration up to $T$, either device without further intervention returns the geometry to the same visible equilibrium. The second succeeds under any sequence of visible flips. With an independent fair binary input at the first tick and a fair flip or wait before each later tick, the first device has error $e_j=(1-2^{1-j})/2$ at tick $j\le T$. With probability $2^{1-j}$ no earlier input has yet left the initial hidden slot. Otherwise a hidden slot is occupied, the current visible input is fair, and only the zero input yields zero. The cycle cannot yet have run off the end. The mean error is about 45.83%.

## 2. A bound that tolerates mistakes

For any finite quantum device with hidden dimension $h$ and initial hidden state $\rho$, assume a fixed reversible tick, the above independent choices and no side channel. Let $e_j$ be the probability of reading one immediately after tick $j$ averaged over its random prefixes, without intermediate measurements, and let $\bar e$ be the uniform mean over the $T$ durations. With binary entropy $H_2$ in bits,

$$
\log_2 h-S(\rho)\ \ge\ T[1-H_2(\bar e)] .
$$

**Proof.** The joint entropy after the first tick is $1+S(\rho)$ by independence and unitarity. Before each subsequent tick, mixing the state with its visible bit flip raises the joint entropy by the Holevo information of the two equally likely alternatives. Reading the visible label guesses that coin with error $e_j$. Hence the increase is at least $1-H_2(e_j)$ by data processing and the binary error bound. At the last tick the joint entropy is at most $\log_2 h+H_2(e_T)$ by subadditivity and dephasing. Sum and use concavity. This is the entropy method of [Nayak](https://arxiv.org/abs/quant-ph/9904093) applied to a reset challenge. At 1% error over 24 steps the bound requires at least 22.06 bits of initial order.

### A stronger finite bound with an additional control

Independently choose one of $I,X,Z,XZ$ with equal probability on the visible qubit before every tick, including the first. This adds phase randomization. The averaged operation makes the visible input maximally mixed and independent of the hidden state. Averaging only over $I,X$ need not do that to a coherent input.

For the averaged marginals one may equivalently feed in $T$ independent maximally mixed qubits in order, letting each old output depart and keeping all those outputs for the mathematical analysis. This replacement gives the same error at each time by induction on the hidden marginal. The whole collision circuit is unitary. No eigenvalue of its final density matrix exceeds $2^{-T}$, even for a mixed initial hidden state. The total number of output ones has eigenvalue $j$ with multiplicity $h\binom Tj$. To minimize its mean subject to that eigenvalue cap, fill the lowest counts first. In particular

```math
\bar e\ \ge\ \frac{1}{T2^T}
\sum_{j=0}^T j\,\min\left(h\binom Tj,\left[2^T-h\sum_{i<j}\binom Ti\right]_+\right).
```

The argument only needs the diagonal entries to obey the cap. This is a lower bound. Sorting the whole final distribution need not be achievable by one causal device. For $h\le4096$ and $T=24$ the exact bound is $3433/24576$, or about 13.97%. For a direct label measurement on 500 independent uniform-duration trials, 35 or fewer errors would exclude this size at a one-sided level below 1% by Hoeffding's inequality. The next section replaces that direct access by a local wave.

## 3. A readout made of the web

Use the regular nine-site torus in [the geometry experiment](Settle.md), with eighteen faces and twenty-seven edges. For each possible visible label $b$ compute its conductances $C_b$ from the calibrated angle responses. Use unit inertia per original site and half per face. With incidence matrices $B,D$ use

```math
Q_b=[C_b^{1/2}B,\sqrt2\,C_b^{-1/2}D],\qquad
H_b=\begin{pmatrix}0&Q_b^t\\Q_b&0\end{pmatrix}.
```

The conserved label controls the actual bonds during the probe. The observer launches a single excitation at the selected vertex in this 54-dimensional Hilbert space. Evolve for $\tau$ and flip a blank memory bit conditional only on occupation of the launch vertex. The mark probability is

```math
a_b=|\langle 0|e^{-iH_b\tau}|0\rangle|^2
=\left|[\cos(\tau\sqrt{B^t C_b B})]_{00}\right|^2.
```

Here $|0\rangle$ in the amplitude labels the launch vertex. The identity uses $B^tD=0$. A vertex launch tests the original field. It cannot by itself validate the independent assumptions on the dual field. The two configurations have squared acoustic ratios 1 and about 0.968263 under those assumptions.

We searched a time grid from 0 through 30 in increments of 0.01 to maximize the modeled probability difference. At the selected **13.58** the computed values are 0.9411381072 for the equilibrium and 0.0003619715 for the defect. Timing is in the units of the stated generator. This is an engineered detector setting selected using both models.

Even if the label is in a superposition entangled with memory, the mark probability is $a_0-(a_0-a_1)\bar e$ after averaging over durations. The controlled evolution preserves the orthogonal label sectors. For the two rivals the predicted mark rates under random challenges are **50.99%** and **94.11%**. The [numerical report](lab.txt) checks the full generator against the reduced matrix, an equal coherent input, and the two reversible constructions at small sizes. The long shift is evaluated by its exact rule.

### Predeclared decision for a future run

Take 500 independent launches. In each, choose a duration uniformly from 1 to 24, use fresh independent four-way controls through that duration, then freeze and probe once. Include every trial. Verify independently that all preparation, timing, wave coupling and readout error combined change the mean mark probability by at most 0.01. Confirm that alternate hidden degrees of freedom cannot influence the wave except through the two specified configurations.

Under $h\le4096$ the ideal mark probability is at most 0.809722. Allowing the stated error, **444 or more marks** would reject that device model at a one-sided level below 1%. The conservative Hoeffding threshold and independent binomial tails are in [the trial report](trial.txt). The modeled power against the shift register with the opposite allowance is about 99.98%. No laboratory run or independent calibration has occurred. A positive result could reveal uncounted memory, a side channel or a mistaken model of control or readout.

## 4. Include the experimenter in the bookkeeping

A finite closed realization is possible at fixed horizon. Store the duration $j$ and a length-$`T`$ four-symbol program in orthogonal sectors. A single clock cycles through $T+2$ positions. On the first $T$ transitions, conditioned on the stored duration and index, apply the specified visible control followed by the device tick if the index is below $j$, and identity otherwise. The next transition applies the controlled wave evolution and the last applies the center-controlled mark. Advance the clock on each transition. These blocks are unitary on the full space and make a single fixed tick. A finite Hermitian logarithm of that tick supplies a time-independent generator at the sample times. No locality or small interaction strength for this logarithm is asserted.

One explicit total dimension, with no attempt at compression, is

```math
(2h)\ T\,4^T\,(T+2)\,54\cdot2.
```

This counts the label, hidden register, chosen duration, program, clock, probe and output bit. The probe and mark start blank in specified states. Independent classical mixtures of the program and duration implement the random trials. The mark is stable at the sampled position until the next mark operation. A separate reader that copies it needs a further blank. Repeating independent launches requires restoring or supplying all those resources.

The small-memory exclusion concerns the device isolated during the challenge. Its tick is the same for every index and program. The program, wave and clock do not store the discarded inputs for that device. If a controller can accept history or choose a different device law on each trial, the exclusion no longer applies. Counting an internal source makes the resource assumptions visible. It does not explain why nature prepares the device or that source.
