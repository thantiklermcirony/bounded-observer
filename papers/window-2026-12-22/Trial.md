# A proposed test at one third of a tick

[Paper, pages 2–3](Which-law.pdf) · [Interactive calculation](index.html) · [Exact tails and model checks](trial.py) · [Calculated results](trial.txt) · [Return to overview](README.md)

**Design only.** No observations have been made. This is a test of interaction models within finite quantum mechanics. It does not compare Bounded Observer against quantum mechanics.

## Before collecting any outcomes

1. Fix the identities of the three qubits, their X axes, the tick duration τ and the time standard. The device has to evolve passively under one time-independent Hermitian Hamiltonian between preparation and measurement. Exclude intermediate controls, leakage, unmodelled extra levels and coupling to outside systems to the claimed accuracy.
2. Establish an independent upper bound on the full spectral width W in these units. For the ideal comparison use W ≤ 2π/τ with ℏ = 1. A return period alone cannot certify this. An unobserved level can run through an extra cycle. Record the uncertainty and its failure probability separately.
3. Characterize state preparation, pulse timing and joint readout against independent standards. Fix all exclusion rules, record failures, and set a bound on net probability distortion. If the budgets below do not hold, the advertised error rates do not apply.
4. Preselect one design below. Keep control shots separate from the primary count. Verify the usual copy and reset task independently if claiming this is a writer. That task starts from |b00⟩ in the computational basis. The diagnostic starts from a different state.

## Primary run

In every fresh trial prepare |+++⟩ in the X basis, wait τ/3, then measure all three X signs. Count one hit exactly when all are minus. Use a fixed sample with independent, identically prepared runs and no early stopping. Save all eight counts and the ordered run record. Report timing, calibration, drift, preparation and rejection criteria along with the observed hit count.

| Preselected design | Null probability | Design probability | Reject the null at | Maximum false alarm | Maximum miss at design floor |
|---|---:|---:|---:|---:|---:|
| Ideal | ≤ 1/16 | ≥ 3/16 | 9 or more of 74 | 4.0874% | 4.8124% |
| With independent error budgets | ≤ 0.078 | ≥ 0.1775 | 15 or more of 120 | 4.7100% | 4.6853% |

The percentages are rounded upward. For count K, sample n and cutoff k, the worst false alarm is Pr(K ≥ k) at the null ceiling. The worst miss is Pr(K < k) at the alternative floor. The script sums the rational binomial tails exactly. It checks every lower sample size and possible nontrivial deterministic threshold for the ideal design. Randomized or sequential designs fall outside that claim.

The second row permits Wt up to 1.02 times the nominal product and an additional 0.01 absolute probability inflation under the null. To check the bound put x = (22/7) × 1.02/6. For this interval the alternating sine series gives (x − x³/6 + x⁵/120)⁴ + 0.01 < 0.078. The alternative separately requires total loss at most 0.01 from 3/16, including all timing and preparation effects. These rates are conditional on the budgets. Additional probabilities of failed calibration must be accounted for in any overall claim.

## Controls and interpretation

* Use the two R13 pair devices as zero-hit controls, then test the pair Hamiltonian (W/4)(Z₁Z₂ + Z₃). It reaches the bound exactly. It is a control for the diagnostic alone.
* At half a tick both the direct writer and this last control reach 25%. Repeat at one third with the control widened by the factor (6/π) arcsin((3/16)^(1/4)). It now matches the 18.75% signal. Separately report these checks.
* Conditional on the model, every sum of terms acting on at most two of the three qubits has zero direct matrix element between the sign strings. The converse fails. A low count leaves some genuine three-body terms possible.
* A high count challenges the joint null. Investigate timing, width, other levels, state preparation, drift and measurement before attributing it to a direct term. A programmed gate simulation can validate the calculation but cannot by itself certify a passive interaction.
* If credible independent calibration is unavailable, report the measurement without using these thresholds to claim detection of an interaction. The [sharper amplitude estimate](NoDirect.lean#L21) also permits an explicit bound on a residual direct matrix element.
