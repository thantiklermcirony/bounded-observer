# Can a signal determine its own geometry?

**Daniel John Murray · The Bounded Observer · R225 · 26 December 2026 · Local research draft**

[Try the two experiments](index.html) · [Main proof](Signs.md) · [Physical interpretation](Work.md) · [Reproduce the results](Checks.md)

A response has two records. One says where the source has an effect. The other says which frequencies it contains. R225 asks how little agreement between those records can force the geometry used to describe them.

**The proposed theorem.** Give a nonzero tempered response on a real translation space with at least three total dimensions. Its support and the support of its Fourier transform must each span their spaces. Pick two responding separations $x,z$ and two contributing frequencies $p,q$. If every such choice satisfies

$$
 \boxed{p(x)p(z)q(x)q(z)\ge0},
$$

then the two records select a common Lorentz cone up to reversal, and a quadratic interval up to positive scale. The supports are invariant under the connected Lorentz group of that interval. The converse holds for the two support containments. A zero reading is allowed. No time orientation is chosen in the sign test.

**What has changed since R224.** The geometry proof no longer starts from a smooth energy band, collision table, observer comparisons, known speed limit, prescribed dimension four or a quantum field algebra. It starts from continuous translations, their Fourier pairing and a universal sign rule. The new rule is a serious physical requirement. Bounded memory alone does not supply it. This result concerns causal and spectral geometry. Amplitudes, interactions, gravity and the origin of the observer require further work.

## Follow the proof

1. [Signs](Signs.md) rules out the thin supports that could hide inconsistent orientations. It then recovers a common orientation and two dual cones.
2. [Wedge](Wedge.md) shows why two missing regions, one in each record, force a continuous symmetry of support and a reflection. No physical change of laboratory has been assumed.
3. [Shape](Shape.md) uses those symmetries to construct the bilinear form and rule out zero or extra time directions. This part also stands alone if opposite dual support cones are given from the start.
4. [Star](Star.md) treats fewer inputs with a known spectral orientation. In four dimensions two suitably calibrated pairs of contacts suffice for the spectral cone type. Each test requires an entire region of silence.

## What could an observer actually measure?

| Question | Result and limitation |
| --- | --- |
| [Can the sign rule arise from work?](Work.md) | A common bound on extractable work, adequate repeatability and access to the directions of response suffice. A two-pulse check can refute the premise. |
| [How accurately can one recover the geometry?](Bounds.md) | Excited transfers bound it from one side and signal locations from the other. Twelve directional intervals in a synthetic three-space example predict a withheld direction. |
| [Can four readings reject an alternative?](Tests.md) | The tetrahedral rival gives one negative and three positive readings. At the chosen setting the signs persist up to a relative component error just below 17.16 percent. This assumes correct support labels. |
| [What if there are weak tails?](Resolution.md) | A sharp low-frequency power criterion recovers the cone in a limit. Some gapped continua can conceal their non-Lorentz geometry even behind exponential suppression. |
| [Will the matter actually scatter?](SelfTest.md) | A specified repulsive encounter between distinguishable gapped objects populates every pair of angular patches near threshold. A separate nonlinear wave model gives both four-wave and five-wave records. |

## Two particularly useful checks

**Reverse a collision.** Both model energies agree along one axis. At the example momentum and aperture the ratio of angular count ratios approaches **1** for a centred relativistic band and **3593.88** for the specified product band. The latter has an analytical lower bound above 2600 in the threshold limit. The [interactive calculation](index.html) shows why. There is no universal claim about the energy window, number of counts or instrument needed.

**Change the sign of a second pulse.** In the product model a pair of pulses can reverse the sign of directed work where one pulse reads zero. [The numerical check](signs.txt) compares a direct spectral calculation with a finite difference of real responses. These are synthetic predictions.

## Status

[Verification](Checks.md) covers 20 Lean statements, five scripts and an offline browser replay. The full sign-to-geometry implication is a written mathematical argument. It needs independent review. The proposed empirical conditions have not been established for nature.

The central remaining question is whether the same material that carries a signal can supply stable clocks and repeatable controls in all the directions needed to test it. A proof of geometry does not fix the material dynamics. Any proposed continuation should confront the one-pulse time orientation, the finite interval method and the counterexamples with weak tails.
