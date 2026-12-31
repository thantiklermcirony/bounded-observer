# Proof ledger and replay

[Guide](README.md) · [Lean](Inside.lean) · [Reports](Inside-log.txt) · [Targets](comparator.json)

The 33 Lean targets are supporting statements, including adapted R514 polarization steps.

| Namespace in Inside515 | Machine-checked scope |
|---|---|
| Raw | Grouping and repeated-input equalities on a generating family imply that invisibility to weight and every first sign is equivalent to zero weight after every finite path. Arithmetic return holds modulo these invisible directions. No finite dimension or topology. |
| Rank | Coordinate separation in a first-sign profile subspace. In finite dimension the probes and readouts span, and triple consistency and symmetry yield a unit. This part uses a separated sign-only representation. It does not remove the possible extra weight coordinate by itself. |
| Pair | The four-input equality and associativity are equivalent under a faithful invariant form. Polarization turns tests on repeated preparations into all pairings on the cone. |
| Unit | Associativity after adjoining a unit. Separation of idempotents and their finiteness in compact regions under an associative commutative bilinear product in finite dimension. |
| Letters | Heavy-support inclusion gives the noisy rate bound. The numerical five-label contradiction given that bound. |
| Cut | With an invertible block and rank cap, the next corner is forced. The scalar identity for splitting an unmatched signed term into plus and minus paths. |

The identification of formal mixtures with an experiment, finite-rank completion and application of R514, simulator projection, the face and facet argument, the complete finite-alphabet theorem, the quadrature construction, optimality argument, antichain counting and statistical analysis remain written proofs. The machine checks do not certify these arguments as a whole. The earlier theorem used here is Inside514.Device.recordLaw in the separate R514 edition.

## Reproduce

In a trusted copy of this directory with Python assertions enabled, run

~~~text
python -B verify.py
python -B verify.py --numeric
python -B verify.py --numeric --lean PATH_TO_PREPARED_FORMAL --compare
~~~

The first checks source digests, internal links, declaration lists and saved axiom reports. The second reruns both Python scripts and compares their transcripts. Python 3.11.9 with its standard library was used. The last command requires a separately installed Lake environment with Lean 4.37.0-rc2 and built Mathlib at 6ab08a033f29692d52a38863426c26b85ddbd89e. It recompiles with warnings treated as errors. With the comparison flag, leanexport and the toolchain's con-leche and con-ron check the exported solution against the targets in [Questions.in](Questions.in). Temporary target placeholders are never imported by the proof file. The negative control negates the right side of Raw.sameFutures. Con-leche must reject the altered type.

[Experiment](experiment.py) · [Transcript](experiment.txt) · [Moment calculation](quadrature.py) · [Transcript](quadrature.txt)

All examples are synthetic. AI tools assisted with mathematical development, writing and internal checks. External review and hardware testing remain outstanding.
