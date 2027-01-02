# Equal populations or alternatives in superposition?

**R594 · A test any joint quantum theory of the reader and source must face**

[Five classical signals](Signal.md) · [Earlier record bound](../Draft-R593/Return.md) · [Matrix tests](alternatives.py) · [Results](alternatives.txt) · [Lean algebra](Alternatives.lean)

The [clock calculation](Signal.md) assigns different labels to two opposite gas configurations, and a third label to a gas containing both populations in balance. This gives a quantitative test for a proposed extension to quantum matter. Can the physical response depend only on the average one-particle occupation?

## 1. Three preparations with the same mean occupations

Represent the five inputs by four equal batches of tetrahedral streams. A batch has one of two signs. With $j$ positive batches, the classical bias is $j/2-1$. All five preparations have equal initial energy, momentum and pressure. The classical computation uses continuum populations. Modeling the five preparations by orthogonal quantum alternatives $|j\rangle$ with the same apparatus state is an **additional hypothesis**. Number states of many disjoint modes are an ideal example. We need the one-body observables to have zero off-diagonal matrix elements between these alternatives, as happens when occupation lists differ by more than a single particle transfer.

| Preparation | Initial mean occupations | If the apparatus perfectly reads the five basis states |
|---|---|---|
| Two batches of each sign in each run | Balanced | Centre every time |
| All four positive or all four negative, chosen by a fair coin | Balanced | One or the other outer mark |
| Equal coherent amplitudes for those extremes | Balanced | One or the other outer mark under a fixed linear quantum experiment |

The equal classical mixture and balanced sample are already distinct. The interesting requirement on the coherent case is that the same physical processing, including any gravitational field, auxiliary systems and readout, be representable by a fixed quantum channel followed by measurement on the input code. We can then absorb everything into effects on the initial code. Calibration refers to the **same** apparatus, uncorrelated with the code choice before the experiment. A different gravitational state encoding the answer in advance could defeat that comparison.

## 2. How far can an imperfect experiment depart from this?

Use $m$ distinct noncentral labels, with $m=2$ for the extremes or $m=4$ for all outer inputs. Let $\eta$ be the average probability of recording the correct label under uniform basis testing. Denote the probability of a **central** record on an equal-amplitude coherent superposition $|\psi\rangle$ by $p$, with phases arbitrary but fixed. Then
$$
 \boxed{\displaystyle \eta\le
 \left(\frac{m-1+\sqrt{1-p}}{m}\right)^2 .}
$$
The bound is attainable. Other mistakes, including no readout, count against calibration.

**Proof.** Let $E_i$ be the effects for the outer labels and $`E_*`$ the central one, so $`\sum_i E_i+E_*\le I`$. Resolve each basis state as $|i\rangle=\alpha_i|\psi\rangle+v_i$, with $|\alpha_i|=1/\sqrt m$, $v_i\perp\psi$ and $`\|v_i\|^2=(m-1)/m`$. Write $\Pi$ for the orthogonal complement projector. By the triangle inequality and a trace bound,
$$
 \sqrt{m\langle i|E_i|i\rangle}
 \le \sqrt{\langle\psi|E_i|\psi\rangle}
 +\sqrt{(m-1)\mathrm{tr}(\Pi E_i\Pi)} .
$$
Indeed $`|v_i\rangle\langle v_i|\le\|v_i\|^2\Pi`$. The two vectors on the right, indexed by $i$, have squared norms at most $1-p$ and $(m-1)^2$ respectively. The norm on the left is $m\sqrt{\eta}$. [Lean](Alternatives.lean) verifies the sum inequality including the zero endpoint, after the quantum reduction.

To attain equality put $P=|\psi\rangle\langle\psi|$, $W=I-P+\sqrt{1-p}P$. Choose $`E_*=pP`$ and $E_i=W|i\rangle\langle i|W$. These sum to the identity on the outer code and give the stated diagonal scores. Extend by a separate central basis direction which always produces the central answer.

If the mean occupation is claimed to set the same output for **every** choice of phases, average over a Fourier basis of equal-amplitude superpositions. This gives the maximally mixed outer input and
$$
 \overline p\le1-\eta .
$$
This stronger bound is attained by discarding the correct result with probability $1-\eta$ and writing the centre instead.

At $`\eta=99\%`$ the largest possible central frequency on the equal superposition of the two extremes is **1.995%** rounded up to three decimal places. The phase-averaged ceiling is **1%**. These numbers are consequences of the hypothetical calibration, not measured rates. The [tests](alternatives.txt) include 606 saturating matrices and 202 random channels, with several input phases per channel.

## 3. What would this discriminate?

A rule that feeds a single mean velocity distribution to the classical signal equations, predicts the central mark with certainty whenever that distribution is balanced and also reads each basis label perfectly cannot be a fixed linear quantum measurement. This does not exclude all semiclassical dynamics. It identifies the specific assumptions in tension. The distinction between branches and a single expected gravitational source has substantial precedent, including [Page and Geilker, 1981](https://doi.org/10.1103/PhysRevLett.47.979).

A candidate for the missing dynamics must state how the source is prepared, what evolves coherently with it and what records survive. A central mark measured above the calibrated ceiling would require examining preparation leakage, input-dependent apparatus, statistical errors, calibration drift and the quantum-channel assumption itself. Agreement with the ceiling would not distinguish a coherent input from a classical mixture using this readout alone. An independent interference test is needed. No feasible apparatus for a superposition of these cosmological gases is supplied, and no quantum law of gravity is inferred from the inequality.
