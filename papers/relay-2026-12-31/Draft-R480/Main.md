# When can a record describe a state that cannot be restored?

**Daniel John Murray · Bounded Observer · R480 · Research draft · 31 December 2026**

[Interactive example](Threshold.html) · [What survives without a clock](Invariant.md) · [Dimension theorem](Dimension.md) · [Proofs and replay](README.md)

## Abstract

A finite quantum walk separates what an observer can learn from repeated preparations from what a decoder can restore from a single unknown copy. The same apparatus can identify every source density matrix from three binary readouts in distribution at any uniform width of five or more possible ages starting at zero. At fourteen possible ages even an operation on the entire output cannot restore an arbitrary copy exactly with any nonzero probability. We obtain both cutoffs for an explicit step. A separate dimension theorem explains the latter threshold for generic encodings. We then discard even the assumption of a known clock law. An exact symmetry leaves a measurable product of two components that are individually hidden. Calibrating one reveals the other.

## 1. What can a reader know without a clock?

Take a probe spin and a source qubit, a carrier that moves between two vertices, and two displays. Use [the R477 interaction](../Draft-R477/Main.md) and follow each step with the same source turn $M=(3I-4iY)/5$. Use the [right Bell launch](Turn.md). The state evolves unitarily. An outside timestamp is unavailable. One tick is one application of this model step. No elapsed time in seconds is implied.

Suppose the reader knows the step and can measure its spectrum on the whole device. Give the reader repeated fresh preparations of the same joint input and allow any classical age distribution. In the input conventions of [the symmetry proof](Invariant.md) let
$$
 H=(4X+3Z)/5,\qquad G=(3X-4Z)/5
$$
on the source. The spectral measurement determines nine products from $`\{I,X,Z\}`$ on the probe and $`\{I,Y,H\}`$ on the source, including normalization. It also determines **one more product**, $Y\otimes G$. This exhausts the universally accessible linear information. A particular distribution supported entirely on the first 9,631 ages erases all remaining distinctions even from the full output. This is an existence bound for that distribution.

For product inputs, let $s$ and $g$ be the two local means of $Y$ on the probe and $G$ on the source. The record fixes $sg$. It need not fix either factor. With both preparations pure, the ambiguity reduces to a common reversal. With a calibrated $s\ne0$, the source is fully identifiable at any age. With $s=0$ that guarantee disappears. For a joint pure input the only ambiguity, up to global phase, is an explicit antiunitary conjugation.

This has a direct operational meaning. Prepare the probe and the source in eigenstates of these two axes. Swap both signs. The entire spectral law is unchanged. Swap just one and even the real fourth moment changes. The prediction involves one fixed measurement setting and four preparations. A spectral measurement is stronger than a display readout. The [proof and rank witness](Invariant.md) specify exactly what it requires.

## 2. A cheaper read if the clock law is known

Limit the reader to one binary parity of the displays per trial. Use a fresh copy of the source on each trial, one of three specified launch spins, and a fresh uniform age from $0,\ldots,N-1$. Let the response be the three means as an affine function of the three source coordinates. Compare this experiment to a second one in which a decoder gets the full **unmeasured** output of a single trial and may announce failure. On success it must return the input and preserve its correlations with any reference.

| Possible ages $N$ | Response rank, three settings | Exact single-copy recovery, known pure launch spin | Exact recovery, inaccessible full-rank spin mixture |
|---|---:|---|---|
| 1–3 | 0 | Possible | Possible |
| 4 | 1 | Possible | Possible |
| 5–6 | 3 | Possible | Possible |
| 7–13 | 3 | Possible | Impossible |
| 14 onward | 3 | Impossible | Impossible |

The mixed-spin column changes only the recovery preparation. The display experiment always uses the three calibrated settings. Possible means strictly positive average success. At width thirteen the best success for the first specified spin is about 9.936%. There are 520 exceptional pure spin rays at which that width forces zero success on one particular age. The average remains positive on each. The [all-spin proof](Spin.md) covers the complex two-dimensional spin sector.

[The response calculation](Turn.md) uses exact moments, integer tests up to width 220,000 and a uniform bound beyond. Identifiability can require many copies. At width fourteen, 47 million independent trials per setting suffice to estimate each coordinate within 0.1 with total failure probability below $1/50000$. The [binary decision problem](Short.md) is cheaper. Discriminating the two signed $Y$ alternatives with that error guarantee needs exactly 3,832 trials at width 23, even allowing adaptive choices among the three spins and any positive zero-start widths under the specified fixed-budget rules. The lower bound concerns those alternatives and that class of experiments only.

## 3. Why restoration ends

For an isometric launch $V$ of logical dimension $d$ in physical dimension $D$, write $U$ for the step and $V_t=U^tV$. An exact successful branch must have a nonzero list of scalars satisfying
$$
                 K V_t=\gamma_t I_d .
$$
The condition comes from positivity and the rank-one Choi matrix of the identity channel. The [dimension theorem](Dimension.md) gives the space of attainable lists dimension $dr-h$, with $r$ the rank of the concatenated launches and $h$ the rank of their nonscalar constraints. For generic spectra and launches and consecutive possible ages, the exact condition is

```math
                        (d^2-1)N<dD .
```

For qubits the generic launch result holds at any prescribed simple spectrum. The generic condition with $b$ independent inaccessible preparation labels replaces $N$ by $bN$ under the specified joint isometry assumptions. Deliberately designed encodings can do better. An accessible time label changes the problem.

Here $d=2,D=20$. The [concrete ranks](Cut.md) come from the motion itself, independently of genericity. Three scalar constraints per age consume the last available direction between thirteen and fourteen. In contrast, a statistical read only needs the dependence of output probabilities on the input to be injective. In the long uniform average the active spectrum is simple. The output is a mixture of known eigenvectors with input-dependent probabilities. This can retain enough information to reconstruct a preparation while destroying entanglement with an external reference.

## 4. What if the source stays still?

[The earlier comparison experiment](../Draft-R479/Main.md) keeps the source stationary, uses a different display preparation and discards carriers. With independent hidden counters and distinct subset sums of their rate rows, the limiting displays are identical for every source. Yet they carry a [flag](Flag.md) for whether the source was left intact or completely dephased. Balanced independent launches have intact probability $2^{-n}$ for $n$ probes. [Finite bounds](Finite.md) quantify how close actual averages are to this description.

[Relations between ages](Relation.md) can improve the best deterministic reconstruction. Two synchronized balanced probes raise the best retained coherence multiplier from $0.25$ to about $0.286273$. [The restoration proof](Restore.md) shows why exact success still cannot exceed $0.25$ for this launch. It gives the general $2^{-n}$ conclusion even for finite dependent ages whenever a populated tuple has every age at least two. The two experiments differ in source dynamics, launch and access. The numerical cutoffs are specific to those choices.

## 5. What this adds to Bounded Observer

The time record, the prepared reference and the available outputs all belong in a physical description of what an observer can deduce. Each is an explicit resource here. Removing the assumed clock law produces a precise equivalence between inputs, with a finite example that defeats any more ambitious decoder. There is a second boundary between identifying a preparation and returning the original system to an outside partner.

The model assumes complex quantum mechanics, a discrete unitary, a chosen source rotation and particular preparations. It does not derive those dynamics, select physical time or provide laboratory evidence for the programme. The next question is what a finite, imperfect physical clock can restore when it evolves alongside the same device.
