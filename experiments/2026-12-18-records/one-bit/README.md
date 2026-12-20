# What should a qubit controller remember?

18 December 2026 · Working manuscript and proposed reset experiment

**The archive shows a small predictive gain. The reset experiment has yet to run.** The manuscript discloses AI assistance and marks authorship and independent review as pending.

## What the numbers mean

- **60 of 62 held-out jobs** improved when a predictor used one bit about the preceding listed setting. This pilot chose each qubit’s high and low groups from training counts. Excluding Pittsburgh, where the setting list repeats, the count was 47 of 47. The relative Brier loss reductions across the five collections ranged from 0.000096% to 0.0154%. The next-position bit hurt on average in each collection. A continuous predictor beat the bit in all five. Archive order alone cannot establish physical execution order.
- **81.43%** is the predicted fraction of the optimal full-setting Brier gain retained by a balanced bit for 20 equally weighted settings. It equals `(4 + sqrt(2))² / 36` when post-reset probability varies linearly with ideal excitation plus an offset and the full gain is positive. This proposed bit uses ideal probabilities. Its retention remains unmeasured on hardware.
- The proposed six-million-trial design requires a high-minus-low gap above 0.002, positive full gain and retention within 10 percentage points of 81.43%, all subject to the specified uncertainty bounds. The device, timing, independence checks and actual schedule remain open. The draft requires completion and registration before confirmatory collection.

## Original files and timestamp

The [manuscript](What-should-a-qubit-controller-remember.pdf), [experiment kit](One-bit-experiment-kit.zip) and [protocol draft](Registration-draft.md) match the three hashes in the [timestamp receipt](One-bit-timestamp-receipt.zip). Keep these originals unchanged. The kit contains copies of the manuscript and protocol.

FreeTSA recorded the manifest digest at **14:43:57.020 Melbourne time** (03:43:57.020 UTC). Both offline OpenSSL checks passed against the supplied request and manifest using the bundled certificate chain. The root was not independently sourced and revocation was not checked. The receipt supports existence of those hashes by that time, subject to trust in the authority. It cannot establish authorship, publication, scientific validity or preregistration. The original draft predates this receipt.

## Later exploratory comparison

The [methods note](Does-the-circuit-bit-still-help.pdf) and [lab checks](One-bit-lab-checks.zip) fall outside that receipt. They ask what the setting bit adds once the first measurement is known. Two synthetic mechanisms give identical post-reset probabilities by setting. After the first measurement, the bit adds zero population Brier gain in one model and 4.12 millionths in the other. Recording both outcomes could distinguish those predictions. This comparison alone cannot determine a causal pathway.

## Offline checks on copies

All three ZIPs passed integrity checks. All 42 internal kit hashes matched. Both standalone PDFs and the protocol matched their respective archive copies byte for byte. The pilot and sensitivity tables, simulated scorer and 20,000-row rehearsal reproduced, including rejection of eight altered logs. The secondary simulations reproduced the reported results with a roughly 2 × 10⁻¹⁸ rounding difference in the printed marginal gap. These checks used the included count tables and simulations. They involved no fresh device data or download of the original acquisition archives.
