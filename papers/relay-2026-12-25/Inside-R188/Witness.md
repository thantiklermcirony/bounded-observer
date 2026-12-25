# Give the clock two probes it cannot drive

**Daniel John Murray · The Bounded Observer · R188 · A test with an unknown apparatus**

[Guide](README.md) · [Self-timed clock](Autonomy.md) · [Including the clock in gravity](Gravity.md) · [Checks](guard.py) · [Transcript](guard.txt)

What if the device we use to test a law can be programmed to give the expected answer? This is a real ambiguity for the [earlier test](Carrier.md). We change which systems the device is permitted to control. We allow an arbitrarily complicated apparatus inside the energy constraint. We supply two fresh probes which have no direct coupling to it or to each other in the **matter energy**. We count every energy outcome. The result concerns this isolation assumption, which requires independent physical checks.

[A second readout](Blind.md) dispenses with the energy reading entirely in two specified clock designs.

## 1. One comparison which ignores the hidden program

Let $H$ be any finite self-adjoint apparatus energy in dimensionless units, including every clock, register and interaction already running. Prepare the apparatus in any state independent of two qubits prepared in $|+\rangle|+\rangle$, where $|+\rangle=(|0\rangle+|1\rangle)/\sqrt2$. Use each number operator $`n_i=|1\rangle\langle1|_i`$. Take $R>0$ and $d=+\sqrt{\pi A/T}$. Assume a calibrated offset and range with

$$
 E=H+d(n_1+n_2),\quad H\ge0,\quad H+2dI\le R I,\qquad
 A\ge64R,\quad T=3/2,\quad d^2=\pi A/T .
$$

In particular $A=64R$ with $R\ge600$ allows a nonempty apparatus range. The upper bound must include the probe energy. Changing an energy zero inside the gravitational source changes the experiment.

Compare the following two prescriptions for one homogeneous density interval of length $T$. [The matter constraint](Gravity.md) gives their normalization.

1. **Shared mean rate.** The trajectory is driven by $E$ times a scalar common rate. This can depend on the total mean energy. In particular it can be $`f'_A(\langle E\rangle)`$.
2. **Reduced spectral rule.** Use $f_A(E)$ with $f_A(e)=\sqrt{A^2+2Ae}-A$.

At the end, read the apparatus energy $h$ excluding the two probe terms. This is a measurement of $H$ alone. It commutes with both evolutions. The internal device can be as complex as desired. Its spectrum or an equivalent energy calibration must be available. Define in advance

```math
 \alpha(h)=T[f_A(h+d)-f_A(h)],\qquad
 X_\alpha=\cos\alpha\,X-\sin\alpha\,Y,\qquad Z=I-2n .
```

The measured score is the mean over **all** outcomes $h$ of

$$
 S_h=\frac12\big\langle X_{\alpha(h)}\otimes Z + Z\otimes X_{\alpha(h)}\big\rangle_h .
$$

The angle uses the spectral candidate even when testing the other model. It is specified before looking at the outcomes. This score is a two-qubit entanglement witness under trusted local measurements. It is not a Bell inequality.

| Hypothesis | Prediction for the mean score |
|---|---:|
| Any separable two-probe state conditional on each $h$ | $|S|\le 1/2$ |
| Shared rate with the additive energy above, ideal preparations | $S=0$ |
| Reduced spectral rule at the stated calibration | $S>0.994$ |

### Proof

For a product state use the two-component vectors $(\langle X_\alpha\rangle_1,\langle Z\rangle_1)$ and $(\langle Z\rangle_2,\langle X_\alpha\rangle_2)$. Their Euclidean norms are at most one by the qubit state constraint. The norm here follows from the supplied Pauli observables. It asserts nothing about the geometry of space. The dot product equals $2S_h$. Cauchy–Schwarz and convexity give the first row, including classical correlations with the energy reading. For the shared-rate rule, each trajectory evolves by separate commuting terms at the same rescaled time. Both $Z$ means remain zero. The initial independence allows the energy reading without correlations between the probes.

For the spectral rule, the conditional probe vector at fixed $h$, up to a global phase, has entries

$$
 (1,e^{-i\alpha},e^{-i\alpha},e^{-2i\alpha+i\vartheta})/2,\quad
 \vartheta=T[2f_A(h+d)-f_A(h)-f_A(h+2d)].
$$

Degeneracy, initial energy coherence and apparatus mixing do not change this vector conditional on the energy. Now

```math
 \vartheta=\frac{T}{A}\int_0^d\!\int_0^d
      (1+2(h+s+t)/A)^{-3/2}\,ds\,dt .
```

By the tangent bound $(1+2v)^{-3/2}\ge 1-3v$ at $v\ge0$,

$$
 \pi(1-3R/A)\le\vartheta\le\pi,\qquad
 0\le\pi-\vartheta\le3\pi/64<0.15 .
$$

The measurement cancels the single-probe phase. Each correlation is $(1-\cos\vartheta)/2$, hence $S_h\ge 1-0.15^2/4>0.994$. The bound is independent of the energy distribution. The interaction responsible for it is the second difference of the spectral rule on an **additive** energy. The same energy accounting occurs in [R185](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/relay-2026-12-25/R185.md). Here the unknown clock and all its active work can contribute a large fraction of the allowed range.

## 2. Requirements for an actual test

**Read quadratures locally.** Choose which probe receives $Z$ with equal probabilities. On the other choose $X$ or $Y$ with equal probabilities independent of the apparatus. Record both signs and the energy. Multiply the product of signs by $2\cos\alpha$ for $X$ and $-2\sin\alpha$ for $Y$. The average is $S$, with individual values in $[-2,2]$. No physical operation conditioned on the measured $h$ is needed. An energy bin with one common assigned angle works by grouping the data.

**Control the errors.** The spectral prediction at angle error $\delta$ becomes $(\cos\delta-\cos(\delta+\vartheta))/2$ up to the convention for the sign of $\delta$. If $|\delta|\le0.05$ and $|\vartheta-\pi|\le0.15$, it exceeds 0.989. For errors in $h$ alone, $|\alpha'(h)|\le Td/A$ suffices. Other errors must share the budget. In particular a detuning of $T$ or $d$ can change a large single-probe rotation. Computing that phase from approximate differences of large square roots should use
$\alpha=2Td/(\sqrt{1+2(h+d)/A}+\sqrt{1+2h/A})$.

Allow an additional total bias at most 0.03 per model in the mean of the score. For example, a perturbing generator on the **joint** system with integrated operator norm at most 0.015 changes a unitary output vector by at most 0.015 and the expectation of a fixed norm-one witness by at most 0.03. For a nonlinear mean rule this argument applies along the realized common trajectory when compared to the product dynamics at that same rate. Readout errors need separate calibration. This is a sufficient budget, not a measured error bar.

**Decision design.** At the threshold 0.75 the margins against the allowed separable and spectral classes are at least 0.20. For 1,600 independent runs, the one-sided Hoeffding bound on either directional error is at most $\exp[-1600(0.20)^2/8]=e^{-8}<0.00034$. This concerns decision errors under each class. The design assumes every run contributes one calibrated bounded score, including failed reads through a fixed prespecified rule within the bias budget. Neither the four-energy phase calculation nor the pilot in [Autonomy](Autonomy.md) provides such data.

## 3. Why these assumptions are decisive

- A nonselective energy reading with a classical assignment cannot create entanglement from the stated product null. Other initial correlations, setting-dependent selection or a joint measurement disguised as a local one change the null.
- For any particular certified energy range, the same conclusion holds with a calibrated measurement of an equivalent energy label. A detector that returns an unrelated control bit is insufficient. If no such reading is available, an unknown single-probe phase can wash out the signal.
- A direct term $-(\pi/T)n_1 n_2$ in a linear generator, together with matched local phases, produces the maximal score. More generally, include conditional single-probe terms $\alpha(H)n_i/T$ to copy the local angles. Both alternatives violate the additive and isolated-probe requirement. One must bound such terms independently. Choosing the probes to be far apart would also require a local theory of propagation. The homogeneous argument cannot justify their interaction before causal contact.
- Two laboratory qubits with a purposely programmed nonlinear Hamiltonian can demonstrate this witness. That would establish the behavior of the program. To test a gravitational interpretation one must identify the actual scale degree of freedom, source, preparation, readout, range and competing non-gravitational couplings. The [alternative mechanisms](Carrier.md) show why this extra work matters.

**The conclusion is conditional.** We can hide the earlier three-register comparison inside the same autonomous apparatus and regain a distinction by asking how it affects fresh matter outside its program. This is a derivation inside a specified quantum and gravitational model. A proof that the universe provides this isolation or uses this prescription remains open.

## 4. How large must a hidden interaction be?

The 0.03 bias budget above is a design choice. There is a separate necessary cost for **explaining the entire high score** from a nominally separable model. Keep the score definition and measurement fixed. Compare a unitary dynamics with any reference unitary which would leave the probes separable conditional on each measured energy bin. Include the same apparatus and any purifying systems in both. Let the difference of the generators be $V(t)$, after dropping any global scalar, and put

```math
 J=\int \|V(t)\|_{\rm op}\,dt/\hbar.
```

For each bin the two commuting Pauli products in the witness have a unique simultaneous positive eigenvector, a maximally entangled state. To see this, rotate $X_\alpha$ to $X$ around $Z$ and conjugate by a Hadamard on the second qubit. The two products become $X\otimes X$ and $Z\otimes Z$. Their common positive state is $(|00\rangle+|11\rangle)/\sqrt2$. If $P$ is the sum of these rank-one projectors controlled by the energy projectors, the score observable is at most $P$. Every separable conditional state has overlap probability at most $1/2$ by Cauchy–Schwarz. This holds after averaging, with all bins retained.

In the reference interaction picture the two terminal rays differ by angle at most $J$. Indeed the speed after removing the component of the derivative parallel to the state is the energy standard deviation of the difference generator divided by $\hbar$, bounded by its operator norm divided by $\hbar$. One can also use ordinary spherical length after this phase choice. The largest absolute overlap with a unit vector in the range of $P$ is $`\|P\psi\|`$. The angle to this subspace for the reference is at least $\pi/4$. Its decrease cannot exceed the length of the path. Apply the triangle inequality after the same terminal reference rotation of the projector. For $J\le\pi/4$,

$$
 S\le\langle P\rangle\le \cos^2(\pi/4-J).
$$

Thus a true score of at least 0.989 requires **$J>0.68$**. This is an integrated joint generator bound. It is not a bound on a field amplitude at one point or on energy consumed. It applies to a fixed choice of reference, same initial state and trusted measurement. A score estimate with uncertainty must use its lower confidence bound. Unknown state preparation, a biased measurement, or an uncontrolled change in the clock scale cannot be charged to $V$ without additional analysis.

The curve is attainable in the larger class allowing any separable reference state and an arbitrary extra joint Hamiltonian. In the transformed axes use $B=(|00\rangle+|11\rangle)/\sqrt2$, $C=(|00\rangle-|11\rangle)/\sqrt2$. They have witness eigenvalues one and zero. Starting in $|00\rangle=(B+C)/\sqrt2$, rotate in this plane toward $B$ through $J$ using a two-dimensional Hermitian generator of integrated norm $J$. This saturates the inequality at one fixed energy label. This construction deliberately allows a direct interaction.
