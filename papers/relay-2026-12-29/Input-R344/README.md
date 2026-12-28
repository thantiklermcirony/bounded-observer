# Four input counts can tell us where a quantum link must be

**Daniel John Murray · Bounded Observer · R344 companion · 28 December 2026**

[Project context](../Inside-R344/Overview.md) · [Main study](../Inside-R344/README.md) · [The sharp boundary](Sharp.md) · [Proposed experiment](RatioTrials.md) · [Partial access](Sites.md) · [Lean](Ratio.lean)

**The ordinary reading alone cannot tell where the link resides. Sometimes it tells us exactly which extra question will settle it.**

Imagine two rows of lights. An observer watches a machine produce a curve as a dial turns. Even if they repeat the experiment perfectly and exchange whole rows between copies, they can miss whether the source already joins the rows quantum mechanically or whether the device reading them does. [The two designs](../Inside-R344/Rewire.md) prove this for the specified experiment.

Now inspect fresh inputs before the reader acts. Count how often both rows are dark, both are fully lit, only the first is fully lit with the other dark, and the reverse. Put every other result in a fifth box. For the model and scan below those five totals are enough to identify at least one place a quantum connection must occur. A fresh source and trustworthy access to its internal occupations are additional physical resources.

## The result in one calculation

Assume the [R343 minimum one-pass setting](../Inside-R343/Depth.md). Each bank contains 60 two-level spins. The state and binary reader are fixed with no shared side channel, the phase acts on the signal bank once and the reader respects common rotations. Keep every outcome. The ideal probability curve must fit [122 processed values](../Inside-R341/Bao60.csv) within three printed uncertainty bars per row. This tolerance has no assigned confidence level. The [source notes](../Inside-R341/Sources.md) explain why the construction cannot be identified with the physical laboratory.

Let $c$ be the magnitude of the top complex Fourier coefficient, $m$ half the mean of the curve, and $x=c/m$. Call the four probabilities $r_O,r_F,r_A,r_B$ in the order above. Form

$$
R=\sqrt{\frac{r_O r_F}{r_A r_B}} .
$$

The top response guarantees a positive denominator. The [two partial-transpose inequalities](Sharp.md) give

$$
\text{PPT input}\ \Longrightarrow\ R\ge x,\qquad
\text{PPT yes effect}\ \Longrightarrow\ R\le(1-x)/x.
$$

PPT means positive partial transpose on one bank. Failure rules out separability across the banks. The [earlier directed bounds](../Inside-R343/depth.txt) give $x\ge2(0.06541990)/0.20191930>0.64798$. Therefore the following exact inferences hold.

| Input statistic | What is ruled out |
|---|---|
| $R<0.6479$ | A separable input |
| $R>0.5434$ | A separable yes effect |
| $0.5434\le R\le0.6479$ | Both possibilities above, so each operator is nonseparable |

The implications overlap deliberately. At least one always applies. This result needs no new use of the original reader once the scan constraints are known. The [coherent pointer](../Inside-R344/Probe.md) remains an alternative under different physical access. Its total and difference statistics alone suffice here since its four extreme input coefficients give $R$.

## The exact limit

The two ratio bounds cross when $x^2+x=1$, at $(\sqrt5-1)/2$. The number comes from comparing the two inequalities. It has no assumed cosmological role. A second limit comes from absolute signal size. For a mean below one half, **two opposite assignments with the same full input populations and some common curve at those two summaries exist exactly when**

$$
x^2+x\le1\quad\text{and}\quad 4c\le1-x .
$$

[The proof and explicit matrices](Sharp.md) include the boundary. The constructed inputs agree even after discarding any one spin. They illustrate what happens for other curves. The processed 122-point fit lies on the side where the ratio already separates.

## Three kinds of access

| What can be read on one input? | Sufficient design under its own assumptions |
|---|---|
| The four extreme patterns or other | [28,800 fresh inputs](RatioTrials.md), total variation error at most 0.0001 in the five categories and conditional error at most 0.00399577. Use the count test there in place of dividing noisy frequencies. |
| 61 uniformly sampled spins | [Four bounded scores](Sites.md) per launch. Four million independent launches suffice under the stated mean error budget. |
| 31 uniformly sampled spins | [Exact expectation](Sites.md) suffices, but large signed weights make this a poor noise model. |

The last two sample sizes are minimal for the specified endpoint approximation problem with and without bounded scores. They are sufficient access levels for the broader diagnosis. The minimum over every possible intervention remains open.

## What is the smallest kind of probe?

Even a noisy **classical** record from each visited site can suffice in exact expectation. Suppose a fixed binary test preserves occupations, has conditional yes probabilities $p_0\ne p_1$, and acts independently at different sites given the string. Assume fresh probes, an unchanged occupation basis, no extra channel and the ability to compare their answers. After tracing out the input, the joint record is a mixture of product distributions with weights equal to the input populations. This follows by expanding in input strings. Off-diagonal terms have zero trace because the occupations are preserved.

The [three repeated tests at one site](../Inside-R344/Contact.md) determine the unordered pair of probabilities from exact launch statistics, provided repeated uses have the same conditional product law. Both occupations occur at every site since $r_A r_B>0$. For a bit $Y$ the score $(Y-p_0)/(p_1-p_0)$ has conditional expectations zero and one. Its complement tests the other occupation. Multiply the matching scores across a launch and average to recover a desired extreme probability. Reversing the two labels globally just exchanges $O,F$ and $A,B$. It leaves $R$ unchanged. If the two responses coincide, this probe gives no record of the input. The ordinary curve and the specified wirings then still admit the [opposite examples](../Inside-R344/Rewire.md).

This exact alternative replaces preserving phase on a travelling pointer with repeated readout and reliable classical records. The product can be very noisy. A common complementary label convention, repeated identical inputs and stable local tests remain physical assumptions. The next question is whether the same dynamics can provide the signal, these records and a reset without granting an external operator all three.

## Offline replay

Run **python -B verify.py** in this folder with assertions enabled. It checks the manifest, the earlier scan bounds, local links, three standard-library calculations and the stored [Lean log](Ratio-log.txt). To rebuild [Ratio.lean](Ratio.lean) run **lake env python -B PATH/verify.py --lean** in the [pinned formal environment](../Inside-R344/Checks.md) with PATH the absolute Input-R344 directory. The 12 new statements formalize the scalar implications and threshold. The matrix derivation, sharp physical constructions, finite-sample arguments and approximation proofs are on paper, with rational checks. No new physical measurements were performed.
