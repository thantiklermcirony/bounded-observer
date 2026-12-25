# The missing pairing

**Daniel John Murray · Bounded Observer · R179 · Research in progress**

[Open the experiment](index.html) · [Main proof](Exchange.md) · [Independent measurement](Pairing.md) · [Formal results](ReturnLaw.lean) · [Replay](Checks.md)

Imagine two sets of three strings. You know all their pitches, every force with which the strings are connected to a clock, and even the list of pitch times force. You still have to find out **which connection belongs to which string**. Two different arrangements can pass all three checks. The analogy is about identifying a relationship. The actual model uses quantum oscillators with a clock-dependent inertia.

The previous classical construction, R177, allowed entire sectors of a world to stay quiet. In R178 changing a clock's rate could make those sectors visible, but a separate device was programmed to set their inertia. R179 asks what happens when the clock's own conserved energy does this job. The interaction now changes the relation between the clock's momentum and speed as well as the propagation of the extra modes.

## One pair of competing worlds

In units of $k_0=3\sqrt2/4$ the three wave numbers are $1/2,1,2$. The couplings assigned to them in order are

| World | At $k_0/2$ | At $k_0$ | At $2k_0$ |
|---|---:|---:|---:|
| A | $1/16$ | $1/8$ | $1/32$ |
| B | $1/8$ | $1/32$ | $1/16$ |

The products $b_i k_i/k_0$ are the same three numbers in different orders. The classical quiet histories, the entire rest spectrum, all power sums of couplings, and the inverse vacuum mass at **every** bare clock inertia agree. A measurement of the joint response can still distinguish A from B.

### What is predicted?

| Measurement | Prediction conditional on the model | What it costs |
|---|---|---|
| [Exchange the two clocks](Exchange.md) | At the specified time, even indicates A and odd indicates B. Error below 1.5% in each case, including the stated slow expansion with mean-energy feedback. | Coherence between two momentum assignments, a timed collective measurement and three selected spatial modes. |
| [Trade one quantum of relative motion](Pairing.md) | At an accepted mean position, the separation is in its ground state with probability above 92.9% in A and below 0.7% in B. | A different apparatus with a relative potential, tuned frequency and long coherent evolution. Over 10% of trials pass the position gate. |
| [Compare two independent copies](Purity.md) | In either world the early antisymmetric probability exceeds 1/400. Identical pure states evolving unitarily on the visible pair alone give zero. | Two identical pure preparations at the same time. A noisy preparation or an ordinary environment could imitate the signal. |

The first two comparisons start with a common rest vacuum in the two hypotheses. Each uses a time-independent matter law in a static background. In the first comparison we also let the volume respond to the total mean energy. The numerical settings differ between the comparisons. The 1.5% result concerns only the specified A and B under ideal readout. None of these percentages measures the likelihood of a theory of nature.

### Can the whole active list be recovered?

[The return curve](Spectrum.md) answers yes under ideal coherent control for an arbitrary finite list. At a fixed filter strength $z>0$ its inverse fourth power is

$$
 F_z(t)=\prod_i\left(1+\frac{4r_i^2}{(1-r_i^2)^2}\sin^2(k_i t)\right),
 \qquad r_i=\frac{z b_i k_i}{1+z b_i k_i}.
$$

Each active mode leaves a row of complex zeros. Their spacing gives the wave number. The distance from the real line then gives the coupling. Counting multiplicities works even for overlapping harmonics. This is an exact inverse problem. The curve is inferred by combining limiting clock comparisons. Reconstructing very small contributions from noisy data can be unstable. Zero couplings never enter.

Open [index.html](index.html) locally to trace the assignments. The first tab shows the exact filtered model curve. The second shows the leading phase estimate alongside the established time window. Its plotted values are not exact probabilities of the feedback calculation.

## How to audit the argument

1. [Legendre](Legendre.md) derives the reciprocal kinetic law and locates a sharp failure of unique velocity. It specifies the regular interval used throughout the exchange test. It also proves a separate inverse-mass identification result.
2. [Exchange](Exchange.md) uses the regular transform on the full occupied momentum bands. Section 5 treats homogeneous expansion without cutting off the occupation ladders of the retained spatial modes. [Purity](Purity.md) addresses the alternative of a purely visible correction to clock phase.
3. [Resonance](Resonance.md) derives the finite error theorem for a moving oscillator and tests two earlier four-mode candidates. [Pairing](Pairing.md) applies that theorem to the three-mode A and B above. The two papers use different candidates.
4. [Gravity](Gravity.md) derives a failure of exact reunion for translated clocks in expansion and a pressure obstruction when clock coupling is asymmetric. Section 8 concerns the **four-mode** resonance example in a specified oscillator projection. It does not transfer that bound automatically to the three-mode resonance.
5. [Spectrum](Spectrum.md) gives the inverse theorem and a separate one-mode comparison. [Checks](Checks.md) distinguishes formal algebra, analytical estimates and numerical illustrations.

## What still determines the answer?

The finite mode assignment must have physical content. If every field has unrestricted access to the same spatial spectrum, relabeling entire fields can erase this particular distinction. The source of selective access is now a decisive question. Can a common local matter law, boundary conditions and a detector produce such assignments, with all other modes controlled?

A second question concerns the observer. The models explain evolution after launch. They still assume a prepared vacuum, coherence, clocks, the ability to read a joint observable, and either a timing window or a calibrated gate. The gravity law is a homogeneous expectation-value prescription. A complete treatment would have to account for local stress, the record left in the geometry, feasibility of the readout and the choice of interaction itself. These results give no empirical confirmation of extra fields or a unique dynamics of the universe.
