# What has been checked

**R522 · [Guide](README.md) · [Manifest](SHA256SUMS.txt) · [Lean names](comparator.json) · [Statement templates](Questions.in)**

## The formal core

[Refinement.budget](Refinement.lean) joins three proofs. Start with a ring of matrices, a central cancellable element $z$ that reduces to zero, a reduction into endomorphisms over a field of characteristic three, $V-U=zB$, $U^n=1$, $V^n=1+z$, and $n=3^k$. The conclusion is that the residue space has dimension $n$ times the nullity of the reduced $U-I$. In particular $n$ divides the dimension. This statement makes no commutativity assumption on the two matrices.

| Module | Lean statements | Scope |
|---|---:|---|
| [Reduce](Reduce.lean) | 2 | Noncommuting power difference, cancellation before reduction |
| [TraceStep](TraceStep.lean) | 5 | Polynomial identity in prime characteristic and the final image of the nilpotent operator |
| [Blocks](Blocks.lean) | 5 | Image filtration, rank loss, dimension and divisibility |
| [Refinement](Refinement.lean) | 4 | Combined argument, consequences below the threshold and four-level arithmetic |
| [Poles](Poles.lean) | 8 | The arithmetic of the finite rotation alternatives and character lower bound under the supplied pole and trace conditions |
| [Angle](Angle.lean) | 6 | Cubic mean inequality, impossibility of the singleton wrap under the derived dispersion bounds, and the four-level threshold arithmetic |
| [Spacing](Spacing.lean) | 7 | Exact output collisions including clipped boundaries, packing and saturating grid |

**The bridge into the formal core is a written proof.** Deriving the finite remainder from a compact group, putting it into the common integral basis, and establishing its matrix hypotheses require the arguments in [Root](Root.md). The simultaneous eigenphase argument and continuity implications in Flow, phase choices, experimental interpretation, control classification, stability estimates, source, codes, and protocols also contain written proofs. No Lean declaration here claims a physical model of a laboratory, the emergence of spacetime or a complete physical theory.

## Reproduction

Use Python 3.11 with assertions and NumPy. Local replay used NumPy 2.3.3. From this directory run

~~~text
python -B verify.py
python -B verify.py --numeric
python -B verify.py --numeric --lean PATH_TO_FORMAL --compare
~~~

The last command requires a prepared Lake project with Lean 4.37.0-rc2, built Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e, leanexport, con-leche and con-ron. Dependencies are external. [verify.py](verify.py) checks manifests, references and expected axiom reports, then optionally executes programs and rebuilds proofs with warnings as errors. [compare.py](compare.py) compares exports using both checkers. A control changes the conclusion of fourLevels from two remaining active dimensions to one and must be rejected by con-leche. Question placeholders are used only during export. They are never imported by a proof. The templates are generated from the declarations. This checks matching and justification of statements, leaving the choice of statements open to review.

| Calculation | Output |
|---|---|
| [Counter, modular equations, words](witness.py) | [witness.txt](witness.txt) |
| [Finite twist possibilities and quantitative bound](guard.py) | [guard.txt](guard.txt) |
| [Lie algebra and symplectic alternatives](closure.py) | [closure.txt](closure.txt) |
| [Two carriers from finite generators](two.py) | [two.txt](two.txt) |
| [Nested refinements, cutoff and late alternatives](angle.py) | [angle.txt](angle.txt) |
| [Packet intervals, errors and matrices](packet.py) | [packet.txt](packet.txt) |
| [Writer and retained memory](source.py) | [source.txt](source.txt) |
| [Physical collection and pilot alignment](arrival.py) | [arrival.txt](arrival.txt) |

The arithmetic checks use constructed cases. Floating-point ranks and word errors are diagnostics. No hardware was measured, no astronomical or clinical data were used and no independent peer review is claimed.
