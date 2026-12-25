[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R138/Evidence/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# Can one law account for the orbit and the clock?

**Daniel John Murray · Bounded Observer R138 · Published measurements and a conditional inference**

[Offline replay](../../../../papers/signal-2026-12-25/Inside-R138/Evidence/check.py) · [Results and counterexample](../../../../papers/signal-2026-12-25/Inside-R138/Evidence/check.txt)

At CERN, the magnetic response of circulating positive muons and their lifetime give a product **1.000184** where a common relativistic dynamics predicts one. The two measurements probe different features of the same beam. The interesting inference is how this constrains the **slope** of an energy law even without an independent speed measurement. It requires an explicit assumption about what makes a decay clock tick.

## 1. Two measurements on the same moving particle species

The experimenters fitted a decay time and separately extracted a revolution frequency from the early bunch structure. Correcting the two positive runs for losses, proton background and detector gain gives 64.442 and 64.363 microseconds. The inverse-variance replay gives 64.4191, matching their combined 64.419 ± 0.058 microseconds. [Bailey et al., Nature 268 (1977), Tables 1–2 and Fig. 2](https://www.nature.com/articles/268301a0). The [authors' account of the ring calibration](https://cds.cern.ch/record/2103303/files/9789814644150_0015.pdf#page=24) discusses the loss correction and radius distribution.

For the stopped positive muon lifetime we use the independent MuLan measurement, 2.1969803 ± 0.0000022 microseconds. Using the CERN rest lifetime obtained by dividing the moving lifetime by the orbit factor would force agreement. [Webber et al., Physical Review Letters 106 (2011)](https://arxiv.org/abs/1010.0991).

Define an orbital response $A$ and a decay rate relative to rest $C$ by

$$
A=\frac{2\lambda f_p}{g_\mu f_{\rm rot}}=29.327\pm0.004,\qquad
C=\frac{\tau_{\rm rest}}{\tau_{\rm ring}},\qquad Q=AC .
$$

Here $\lambda$ is the muon-to-proton magnetic moment ratio, $g_\mu$ the muon g-factor and $f_p$ the vacuum-corrected proton resonance frequency in the ring field. The numerator divided by $g_\mu$ equals $eB/(2\pi m)$. In a transverse magnetic field, $p\omega=e v B$ for a circular orbit under the ordinary magnetic force law. Thus $A=p/(mv)$ without choosing the energy function. This interpretation retains the ring's field and orbit calibration, the corrections for focusing and the approximation of the beam by one effective orbit. We take the published orbital ratio as input. We do not reconstruct raw revolution frequencies.

With MuLan's value, $A\tau_{\rm rest}=64.43084$ microseconds. The product $Q=1.000184$ has propagated width 0.000911 if inputs are uncorrelated. Allowing each input two reported widths independently gives **0.998112 to 1.002263**. This is a sensitivity box. The early bunch analysis and later decay fit share the apparatus and we have no full covariance matrix.

## 2. What one physical generator would imply

Suppose a freely moving narrow packet has $E=M h(z)$ where $M=mc^2$, $z=pc/M$, $h(0)=1$ and the same shape applies to neighbouring internal energies. Use $p>0$. Hamiltonian motion gives $u=v/c=h'(z)$. Impose one further physical identification,

```math
C=\left.\frac{\partial E}{\partial M}\right|_p=h-zu.
```

This describes the relative rate of an infinitesimal internal energy gap at fixed momentum. Extending it to an unstable particle assumes the small imaginary rest-energy width transforms by this same derivative, with no additional change in decay rate from motion or the ring environment. A muon lifetime is a statistical clock. It supplies no direct phase measurement. Without that identification the orbit and lifetime comparison still stands, but the following slope inference does not.

Using $A=z/u$ gives $Q=zh/h'-z^2$. Consequently

$$
\frac{d}{d\log z}\log\frac{h(z)}{\sqrt{1+z^2}}
=\frac{z^2(1-Q)}{(z^2+Q)(z^2+1)},\qquad
\left|\frac{d}{d\log z}\log\frac{h(z)}{\sqrt{1+z^2}}\right|
\le\frac{|1-\sqrt Q|}{1+\sqrt Q}.
$$

The bound is sharp over unknown momentum since $(z^2-\sqrt Q)^2\ge0$. With the two-width box the absolute slope difference is **below 0.000566 at the sampled state**.

If $Q=1$ throughout a connected range reaching rest, integration fixes $h=\sqrt{1+z^2}$. More generally, if $`0<L\le Q(z)\le U`$ throughout such a range, integrating $d\log h/dz=z/(z^2+Q)$ gives

$$
\sqrt{1+z^2/U}\le h(z)\le\sqrt{1+z^2/L}.
$$

The ring supplies one high-speed comparison. It cannot furnish the premise throughout that interval.

**Energy flow.** If the packet transports its energy at speed $v$, its current relative to $pc^2$ is

$$
\frac{Ev}{pc^2}=\frac{h}{A}=u^2+\frac CA .
$$

The measured term $C/A$ is 0.001162906. Unit current ratio would require $u=0.999418378$, spanning 0.999417168 to 0.999419583 over the same box. This is a prediction for a separate speed measurement. Computing speed from $A$ by calling it a Lorentz factor would already assume part of the law under test.

## 3. A coherent clock at low speeds

Chou and colleagues drove one trapped aluminium ion into harmonic motion and compared its optical transition to another clock. The mean longitudinal motion cancels over cycles. [Chou et al., Science 329 (2010), Fig. 2](https://tf.nist.gov/general/pdf/2447.pdf#page=2). We use the seven speed and shift pairs from [Cornelio et al., Table 6](https://arxiv.org/pdf/2109.01634#page=15), a secondary transcription of that experiment.

Against $-v_{\rm rms}^2/(2c^2)$, the measured shifts have unweighted slope **0.989** with a free offset. Dropping any one row gives slopes from 0.981 to 0.999. The largest absolute discrepancy with the unadjusted prediction occurs at 14.84 m/s. This is a descriptive check. The transcription lacks uncertainty bars, and we have not independently recalibrated trap motion or field-induced shifts. Any smooth even $h=1+z^2/2+O(z^4)$ gives this leading clock effect under the derivative assumption. The aluminium and muon observations cannot be pooled as measurements of a single dispersion without a universality assumption.

For harmonic motion the next relativistic term has magnitude $3(v_{\rm rms}/c)^4/16$. At the fastest tabulated setting, 36.22 m/s, this is **$4.0\times10^{-29}$**. Even a 36,000-fold multiple would be only $1.44\times10^{-24}$, far below the residual scale of these seven points. This illustrates why the fourth-order disagreement in the [local Hamiltonian example](../Model/README.md) matters. We have not assigned its lattice dynamics to aluminium.

## 4. A specific remaining ambiguity

Add $0.003\max(0,1-(2z-3)^2)^3$ to the square-root law for positive $z$, reflecting to negative momenta. This twice differentiable change vanishes outside $1<|z|<2$. Within its support the added curvature has magnitude at most 0.072, below the original minimum $5^{-3/2}$. The speed stays below $c$ because the added slope has magnitude at most 0.036. The modified law preserves both the low-speed prediction and the conventional solution of the ring comparison. Yet at $z=1.25$ it gives **$Q=0.9692$ and $Ev/(pc^2)=1.0138$**. This counterexample concerns these measurements alone.

**A targeted test.** For a straight beam with mean decay length $\ell=v\tau_{\rm lab}$, the same product is $Q=p\tau_{\rm rest}/(m\ell)$. Select momentum by calibrated magnetic rigidity and measure survival versus distance, with losses and momentum spread controlled. An intermediate momentum near $p=1.25mc$ separates these two laws by about 3% in $Q$. Momentum inferred from flight time using a relativistic dispersion would compromise this test. Add independent travel timing to check the current relation too.

Run `python check.py` with Python 3. The script uses the standard library and the published summaries above.
