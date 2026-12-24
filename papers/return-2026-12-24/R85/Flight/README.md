# A spin measurement and an arrival clock separate two scattering models

[R85 overview](../README.md) · [Run the checks](../Checks.md)

Daniel John Murray · Bounded Observer programme · R85 · 24 December 2026 · Working research

[Study guide](../README.md) · [Analytic cost](../Delay/README.md) · [Reference convention](../../R82/Cross/README.md) · [Lean](Flight.lean) · [Proof log](Lean-log.txt) · [Replay](check.py) · [Results](results.txt)

**Proposed experiment.** Prepare two opposite spins. At the output, read a transverse spin correlation on some runs. On others, time the whole outgoing packet against a calibrated reference. A positive value of the statistic below rules out every pair of the specified nonnegative point contacts, even ones with many hidden resonances. One particular relativistic scattering matrix predicts a value above **0.39** throughout the indicated packet class. There is no new measurement here. Both models, their reference planes and the inputs are specified in advance.

## 1 · Readout

Use spin-labelled trajectories, with reflection amplitudes $S,T$ on singlet and triplet sectors and $|S|=|T|=1$. Define phase functions $\theta_S,\theta_T$ and $q=S/T$. Write $k>0$ for momentum magnitude, $y=\log k$, $V=dE/dy>0$ for an independently calibrated dispersion, and $V_{\max}$ for its maximum on the packet support. Use the same energy and clock units throughout, with $\hbar=1$. When using ordinary units divide the time term by $\hbar$.

* Send in $|\uparrow\downarrow\rangle$. In the ordered output basis $|\uparrow\downarrow\rangle,|\downarrow\uparrow\rangle$ the amplitudes are $(T+S)/2,(T-S)/2$. Measuring Pauli $X$ on the first spin and $Y$ on the second gives mean product $`\mathrm{Im}\,q`$ at fixed momentum. Use fixed axes, with $Y|\uparrow\rangle=i|\downarrow\rangle$. Let $\chi$ be the signed mean over all output packets and momenta.
* On other identically prepared runs, collect the entire outgoing signal. Measure the mean time shift $\bar\tau$ relative to a constant-phase reference with the same source and propagation path. Do not condition on any spin outcome. Use a normalized energy envelope with compact support and a continuous first derivative. All incident spectral phases and known travel contributions are shared with the reference or explicitly subtracted.

In the ideal energy-normalized time readout with Fourier kernel $e^{-iEt}$, the first moment uses $-i\partial_E$ on amplitudes. This follows by integration by parts and Parseval. Subtracting the reference cancels the envelope term. Orthogonality of the two sectors and their equal incoming weights give

$$
\bar\tau=\mathbb E\frac{C}{V},\qquad
C=\tfrac12\frac{d}{dy}(\theta_S+\theta_T).
$$

Here the expectation is with respect to the incident spectral intensity. This is the packet version of the [Smith phase-derivative convention](https://doi.org/10.1103/PhysRev.118.349). It assumes complete elastic collection and an ideal arrival-time readout in the stated representation. It concerns a mean over all times, including any long tail. A peak time can differ. The statistic is dimensionless.

$$
\boxed{Z=\tfrac12|\chi|-V_{\max}\bar\tau.}
$$

The two settings do not require simultaneous spin and time measurement of one particle. Reversing a transverse axis changes only the sign of $\chi$.

## 2 · All nonnegative point contacts in this test satisfy $Z\le0$

Allow two independent contacts of the form [derived here](../Contact/README.md), with arbitrary finite internal levels and a common reference at the interaction origin. Each phase obeys

$$
\frac{d\theta}{dy}\ge|\sin\theta|.
$$

The inequality includes the constant unit triplet of the R84 pair rule. By the sine subtraction formula,

```math
|\mathrm{Im}\,q|\le|\sin\theta_S|+|\sin\theta_T|\le 2 C.
```

Since $C\ge0$ and $V_{\max}/V\ge1$, averaging and taking the absolute value after averaging proves the claim for any packet. No narrow-band expansion or hidden-sign measurement enters.

## 3 · A calibrated relativistic example satisfies $Z>0.39$

Use **the specific bare SU(2) scattering matrix** given by [Nakayashiki and Takeyama, section 2.1](https://arxiv.org/pdf/math-ph/0105040#page=2). Keep its scalar phase and the [R82 rapidity-line convention](../../R82/Cross/README.md). With $z=u/(2\pi i)$,

$$
k=\mu\sinh(u/2),\quad
T=\frac{\Gamma(1/2+z)\Gamma(-z)}{\Gamma(1/2-z)\Gamma(z)},\qquad
S=T\frac{u+i\pi}{u-i\pi}.
$$

Use any packet supported on $3\le u\le\pi$ and require the measured dispersion to obey $V_{\max}/V_{\min}\le5/4$. For example $E=2\mu\cosh(u/2)$ gives a ratio about 1.0951. The comparison dispersion $E=k^2$ gives about 1.1681. Use the actual calibrated $V$ for the system under test. Different dispersion relations can already be distinguished by other means.

First, $`\mathrm{Im}\,q=2\pi u/(u^2+\pi^2)>0.998`$, since its distance from one is $(\pi-u)^2/(u^2+\pi^2)$. Second, put $t=u/(2\pi)$, $s=t^2$. Taking the logarithmic derivative and using the gamma recurrence gives

$$
D_T=\frac{d\theta_T}{du}
=\frac1\pi\mathrm{Re}\big[\psi(1+it)-\psi(1/2+it)\big],
\qquad D_S=D_T-\frac{2\pi}{u^2+\pi^2}.
$$

The [digamma series](https://dlmf.nist.gov/5.7.E6) expresses the real difference as a sum over $n\ge0$ of the real parts of $1/(n+1/2+it)-1/(n+1+it)$. At zero this sums to $2\log 2$ by the alternating harmonic series. For $t>0$ each term decreases relative to its value at zero because $s/[a(a^2+s)]$ decreases in $a>0$. Retaining just the decrease in the first term gives

$$
\pi D_T\le2\log2-s\left(\frac{2}{1/4+s}-\frac1{1+s}\right).
$$

On $9/40\le s\le1/4$ the subtracted expression is increasing by differentiation and is at least $711/931$. Also $\pi D_S\le\pi D_T-1$. Using $\log 2<0.694$ and $3.14<\pi<22/7$ gives $D_S+D_T<0.08$. Thus $C=\tanh(u/2)(D_S+D_T)<0.08$ even if the sum is negative. It follows that $V_{\max}\bar\tau\le0.10$, so

$$
Z>0.499-0.10>0.39 .
$$

The [numerical replay](results.txt) also computes the original gamma amplitudes and differentiates them independently. For an illustrative density with respect to $du$ proportional to $\sin^4(\pi(u-3)/(\pi-3))$ inside the band, numerical integration gives $\chi\simeq0.99972$, scaled shift $0.02751$ and $Z\simeq0.47235$. These are model values. The bound holds for the full specified class of envelopes.

## 4 · What could invalidate an inference?

A threshold of 0.195 separates the two ideal predictions if the total estimation and calibration error in $Z$ is below 0.195. One sufficient error budget adds half the absolute error in the spin mean to the absolute error in the scaled time term. A finite sample guarantee for the latter requires additional knowledge of the tails. Very narrow resonances can produce rare long delays. Missing them biases $Z$ upward. No universal number of trials follows.

A shifted timing origin, a frequency-dependent phase in the reference, a finite spatial range measured from a different plane, hidden channels, source correlations with the measurement setting or selection by arrival window can defeat the comparison. A physical experiment needs a justified identification of the trajectory basis, free-flight subtraction and the measurement response across the entire support. The bare example is a particular theoretical matrix. Multiplying both channels by a common phase leaves all relative spin probabilities unchanged and shifts $Z$. [R82](../../R82/Cross/README.md) constructs such alternatives. Crossing alone does not choose the bare scalar. There is no general exclusion of ordinary quantum mechanics or a measurement of a new fundamental constant here.

The [six Lean results](Flight.lean) verify the pointwise spin and time inequalities, the arithmetic of the target slope budget, the averaged gap from its input bounds, and the error threshold. The scattering model, Fourier argument, integration and digamma estimate are written derivations.
