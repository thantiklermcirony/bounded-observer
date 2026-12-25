# Replaying R162

[Paper](README.md) · [Formal statements](Moves.lean) · [Dependency reports](Moves-log.txt) · [Exact example](paired.py) · [Transcript](paired.txt) · [Manifest](SHA256SUMS.txt)

From a clean extraction use the following commands with assertions enabled.

```text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean
```

The first checks the manifest, local links and saved proof dependencies. The second also replays the Python example. The third additionally compiles the Lean file with warnings treated as errors. Reference environment includes Python 3.12.14, Lean 4.37.0-rc2 and Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e on the import path.

**Machine-checked portion.** The 13 statements work in a real module, which can be the underlying real space of a complex state space. The core is the span of the last four blocks in Section 4. The induction in **commuteThrough** pushes the reflected generator through any power of the first one under the stated commutation and crossing identities. **ordered** proves stability after successively adjoining the spatial axes, assuming the local identities on the indicated subspaces. Adding axes on the left produces the reverse sorted order, equivalent to any fixed sorting convention here.

For [the version with fixed settings](Fixed.md) use the rest generator in place of the shifted generator and its adjusted partner in place of the reflected one. The induction accepts opposite scalar contributions in the two crossing equations. The replay checks the two recurrences for 36 different exponent pairs in each good model.

The proof that the experiment supplies these identities, the depth bound, the genericity argument, the link to physical controls and the identification of the reachable sector are written arguments. These have not all been formalized.

**Arithmetic.** For two and three axes the script uses the signed subset toggles for one mass and the spatial generators. It adds a two-level factor. The mass carries the diagonal sign matrix on that factor. In one model the extra motion has the same diagonal sign matrix, in the other it exchanges the two levels. The first derivatives of the axes agree. The final commutator test distinguishes the models.

To exercise the observation equations, the code computes Gram entries of commutator words on a fixed integer vector, fits the shift by linear equations, then evaluates the residual. Removing the known factors of the imaginary unit makes all arithmetic rational. The last test puts a third eigenvalue at three when the original levels are minus and plus one. The root vector sees two levels. A single additional axis action exposes the third. These are checks of operator identities on specified inputs, with no simulated timing, random sampling or physical outcomes. The squared residuals are reported before normalizing the input and have no direct probability interpretation.
