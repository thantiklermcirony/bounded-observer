[All studies](../../ORDER.md) · [Original source](../../collection/Adaptation/Plan.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Locked replay design

[Guide](README.md)

This rule is recorded locally before viewing or scoring the experimental event rows for this study. It is a design note with no independent timestamp or public registration. Both the existence and the expected sign structure of Bell correlations are public knowledge.

Look for the original ordered two-setting, binary-outcome Delft 2015 entangled-pair trials. If unavailable, use the first comparably documented ordered laboratory sample with binary outcomes and setting labels that can be verified. Use the original event inclusion rule. Keep all eligible trials in original order. Group by the ordered pair of measurement settings, without using the theoretical sign of any setting. Map the two local binary values to signs by a fixed coding, 0 to +1 and 1 to −1. Keep directly supplied ±1 signs. Declare any source-specific treatment, such as herald classes. Never choose a coding based on the realized scores.

In each setting pair, after four eligible trials, use **only the preceding four** to form the signed agreement sum $S=\sum xy$. Predict the second outcome in the next trial given the first outcome $z$ of that trial using $z\sin(\pi S/8)$. No new label is included in its own training window. This models fresh four-example devices per query with an externally prepared window. It does not assert that one continuously operating detector can reset itself. The comparison is an offline replay requiring access to both settings and one outcome before scoring the other. It cannot send a signal between spacelike-separated labs.

Report pooled and per-setting mean squared error, with a neutral prediction of zero (loss 1), last-pair sign $z x_{\rm last}y_{\rm last}$, and empirical four-pair mean $zS/4$. Also circularly shift the four training labels forward by one place inside each window, preserving both marginal counts and changing the pairings, and score the same sine rule. Use outward bounds for the physical score given a uniform absolute response tolerance of 0.01. Report failures even if the matched linear comparator is better. No independent-trial significance or causal effect is inferred from overlapping replay windows. If only aggregate counts are available do not reconstruct a chronology from them.
