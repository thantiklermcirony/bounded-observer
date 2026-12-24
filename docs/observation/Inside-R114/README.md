[All studies](../README.md) · [Original source](../../../papers/observation-2026-12-24/Inside-R114/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# How many clocks does it take to identify a law?

**Daniel John Murray · Bounded Observer R114 · 24 December 2026 · Working paper**

[Interactive example](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R114/index.html) · [Verification](Checks.md) · [Lean](../../../papers/observation-2026-12-24/Inside-R114/Bridge.lean) · [Earlier experiment](../Inside-R113/README.md)

## Abstract

A gravitational record can confuse the strength of an interaction with the waves exciting it. We solve an inverse problem in a specified expanding spacetime. A clock medium carries pressure and energy, so it changes the expansion it records. Its sensing rates can be partitioned while retaining the original mean stress. For an unknown spectrum of at most $r$ distinct squared wave numbers, **$2r+3$ sufficiently early cumulative phase durations suffice** under compact bounds on wave number and nonvanishing launch signals. For suitable fixed bounds one fewer can leave the coupling itself ambiguous. On a finite frequency menu a sharper test counts the sign changes a rival spectrum can introduce. We also certify a pair of one-frequency solutions with four exactly matching readings at specified thresholds. The fifth separates them by approximately $6.386\cdot10^{-39}$ cycles. A charge-conserving comparison can read that difference in the ideal model, with an extreme spectral span and calibration cost.

## What the observer is given

Use the [R112 action and field equations](../Inside-R112/Equations/README.md) with [R113 material](../Inside-R113/Material/README.md). The observer knows this family of equations, the winding and scale calibration, time and density units, launch conventions and the material law. The observer does **not** know the interaction coefficient $\eta$, the starting expansion offset $\xi$, the active clock fraction $\lambda$, the initial scalar velocity or the spectrum. The Hamiltonian constraint relates scalar velocity and wave energy. The prescribed gravity is classical and uses the expected stress of a continuous medium. Paired sine and cosine fields give homogeneous stress on a torus. Initial wave displacements vanish.

In the previous [three-reading experiment](../Inside-R113/Trigger/README.md) the launch spectrum was fixed. The distinction between a change of law and a change of launch now has to survive competing spectra. Write $s=\log(V/6)$ and let $t(s)$ be proper time. The readings, after multiplying cumulative durations by a known factor, are

```math
 H(w)=\int_0^w (w-s)^2t'(s)\,ds.
```

Each threshold is a prescribed local density. The construction keeps the late remainder and the other original clock in the material. Its early data use neither of their readings. Thus a count of $N$ early readings in this design involves $N+2$ registers. Each duration is an ideal parameter of a quantum state. The observation of a label in one finite quantum measurement is a different task.

## Results and proof in reading order

| Question | Result and full argument |
|---|---|
| What separates geometry, active material and interaction? | [Five derivatives](Replay/README.md) recover all three, the wave energy and its first spatial moment. Four derivatives can match at couplings 0 and 12. Outside the calibrated range even five can fail. |
| How does the rest of the spectrum enter? | [Moments](Moments/README.md) enter successively at orders $2n+2$ of log volume for $n\ge1$. Distinct launches on the original torus agree through order 13. At the seven-wave launch derivative 14 or 28 suffices depending on the allowed alternatives. |
| Can the medium obtain a history? | [Split rates](History/README.md) preserve mean energy and pressure. A third derivative in threshold recovers inverse expansion. A finite mesh of 92 cells recovers expansion within 0.278% under its precision assumptions. |
| Do exact early readings suffice without a continuous trajectory? | [Finite count](Finite/README.md) proves the $2r+3$ bound, a uniform early interval and worst-case necessity by constructing exact rivals. |
| How much information does prior knowledge provide? | [Finite menus](Menu/README.md) give $d+4$ for $d$ possible sign changes. The same interior seven-wave launch needs 10, 16 or 17 exact early readings on three different menus. |
| Does an exact ambiguity occur at specified positive density thresholds? | [Interval certificate](Alias/README.md) bounds a solution with wave numbers 21 and 20, couplings 1 and about 7.17666, and equal readings at four prescribed density marks. |
| Can a finite quantum system distinguish this pair with a conserved number? | [Internal comparison](Relative/README.md) uses two joint occupations and no external coherent anchor. Each marginal is identical across the two hypotheses. The readout uses a precisely specified phase operation. |
| How different is estimation from that binary decision? | [Precision calculation](Precision/README.md) bounds the error in $\eta$ below $8\cdot10^{-18}$ under its assumptions with 26 registers and failure below $3.9\cdot10^{-10}$. It needs phase calibration of order $10^{-87}$ cycles. |

## The main deduction in one paragraph

The first five coefficients recover the physical controls. Each subsequent independent coefficient recovers another spectral moment. Two spectra of bounded size can be evolved in the same finite system using a polynomial that vanishes on the union of their supports. This controls the difference of the entire remaining series even when peaks nearly coincide. A repeated division and differentiation argument limits the number of times their early cumulative readings can agree. For sharpness, start with interlacing spectra whose lower moments agree. Vary their weights and the controls. A fixed point argument turns the high-order contact at launch into exact agreement at prescribed positive thresholds. The fifth coefficient forces the competing interactions to differ. [Sections 1–5 give the details](Finite/README.md).

## Limits and the next test

The count applies to this family of observations. A local projection of a wave can distinguish examples immediately for which the expansion record remains identical to high order. Zero spatial excitation removes all sensitivity to $\eta$. Arbitrarily small excitation defeats any fixed precision without a lower bound. Grouped spectral weights leave signs and internal orientations undetermined.

The theorem for general early marks supplies no numerical safe interval. The interval certificate covers one concrete pair. The precision example has its own assumptions and is very expensive. A useful next test is whether comparable discrimination can be attained with bounded energy span, imperfect return of the phase reference and realistic fluctuations of the recording medium. A more fundamental question is which features persist for a different action or an unpaired inhomogeneous source. Recovering a coefficient **inside** this family leaves the choice of the family and its physical validity open.
