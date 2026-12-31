# R527 · When both readers need the past

**Daniel John Murray · Bounded Observer · Local research draft · 31 December 2026**

[Main result](Need.md) · [Actual ion data](Evidence.md) · [Mathematical context](Prior.md) · [Formal scope and replay](Kernels.md)

Two readers try to coordinate without communication. Before they receive fresh questions a source prepares a pair of qubits in one of two ways. The readers get to keep certain records of the preparation. Can the results tell us whether either reader could have forgotten what happened?

**In the specified model, yes.** With equally frequent preparations, the maximum six-edge Bell score is 4.26542 when neither reader has preparation information, 4.48874 when only one knows, and 4.59808 when both know. A high achieved score places a lower bound on what **each reader separately** could reconstruct from their prior classical record. This requires the specified source, measurement access, timing and isolation. Extra preparation-dependent quantum information, an independent shared Bell pair or early knowledge of the question could change the answer.

## Three different experiments

| Question | What answers it |
|---|---|
| Did the recorded label help this particular strategy? | [Randomly replace it](Exchange.md). A change in success rate gives a bound on information used under an unchanged response law. |
| Was prior information necessary for any allowed strategy to achieve this score? | [Bound the best one-informed strategy](Need.md). This is a finite quantum problem with a known preparation. |
| Can two independently established capacities certify an extra label? | [Compare the four- and six-edge optima](Flags.md). With perfectly shared classical labels we can compute their minimum entropy. Raw measurements alone cannot certify capacities. |

## Where the result came from

* [Recover the two leading correlations](Inverse.md) from any two exact spin maxima, then predict the maxima at other lengths. The four- and six-edge inverse needs only square roots.
* [Check the precedents](Prior.md). The three-setting formula is already published. The general fixed-state solution connects to a theorem about the lengths of orbits on ellipses. A separate direct argument establishes strict ordering of the ratios.
* [Review the underlying R526 argument](Base.md) and [the finite choice of angles](Angles.md). The general result remains on paper.
* [Allow extra quantum systems](Extra.md) when a reader actually has a perfect copy of the other one's reference bit. The sharp outside guessing bound in that setting requires a protected endpoint. It is a separate and technically more demanding paper argument.
* [Compare with trapped-ion records](Evidence.md). The planar fit predicts omitted rows closely. A simpler two-rate description edges it out on combined predictive scoring. No preparation-label intervention or scan of the full optimum was performed in these data.

## The boundary of the conclusion

This is an example of an observable task forcing a certain quantity of usable history under explicit physical assumptions. Shared history can have different encodings at the two readers. The result does not select the underlying physics, force material memory of a particular kind or explain subjective experience. The open foundational task is to derive the admissible operations and their probabilities from more primitive requirements, or identify the additional assumptions needed.

[Verification](Kernels.md) covers 40 new Lean statements and eight reused statements, plus ten computational studies. The studies include one retrospective reanalysis of published data. All new experimental designs are prospective. AI cross-checks are internal. No external review or claim of priority is implied.
