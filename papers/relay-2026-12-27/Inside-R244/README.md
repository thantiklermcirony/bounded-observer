# After the pulse, the rods remember

**Daniel John Murray · The Bounded Observer · R244 · 26 December 2026 UTC · Ongoing research**

[Interactive experiment](index.html) · [Main proof](Rods.md) · [Formal statements](Record.lean) · [Reproduce](Checks.md)

Imagine a wave that disappears completely after crossing a measuring grid. Can a person arriving later tell which of two possible laws governed the wave?

In one self-gravitating classical model, yes. A clock and the measuring material take part in the same process as the wave. One preset interaction can bring the signal to rest under every candidate on a finite list. The rate at which one rod length changes relative to the other retains the answer. Making that possible for a longer list increases what the clock has to pay.

## A measurable difference in the model

Read the logarithmic ratio of the two physical lengths per tick of the clock. In the illustrative calculation the drive stops at clock reading 0.32. The rates below are in millionths, in the specified units.

| Law used in the evolution | At the end | 12% later |
|---|---:|---:|
| Quadratic, stiffness 3/8 | 6.36276 | 6.24538 |
| Single tension, stiffness 1/2 | 8.99929 | 8.83366 |

The same profile ran in both simulations. The residual signal and momentum were below $3\times10^{-10}$ on the sampled tail. A second integrator using different gravitational variables reproduced the distinction. **These numbers are calculations. No physical data were used.**

## Four questions about one experiment

1. **Who operates the source?** [Rods](Rods.md) gives a locally coupled source set by the physical clock and winding labels, with backreaction. For finitely many distinct constant weak stiffnesses and a common background, a single short profile can give exact returns and strictly ordered rod readings. The proof is local in amplitude and requires precision tuning.
2. **What if the true law is between the choices?** [Common](Common.md) characterizes every exact linear return for that list. A nonzero prescribed linear drive cannot give exact silence throughout a parameter interval. The rod rate can nevertheless order a continuous family, with a bound on residual motion. The exact and approximate statements have different quantifiers.
3. **What changes in the clock?** [Gravity](Gravity.md) gives an expansion budget, conditions for a strictly positive clock momentum change and a sharp short-time cost. With other scales fixed, the least clock charge gain per normalized rod reading grows at least quadratically in the number of alternatives and inversely with duration squared. The charge gain measures half the change in squared canonical clock momentum.
4. **What does this have to do with a quantum phase?** [Variation](Variation.md) shows that a corrected history of the rod strain measures the stiffness derivative of the linear displacement phase at a closed setting. The full classical action requires additional endpoint terms. In one check, omitting those terms predicts even the wrong sign.

## Two independent ways to challenge the inference

[Pressure](Pressure.md) starts with a freely moving field, with no pulse controller. At one calibrated nonzero velocity, density and directional pressures give a sum of squares. If it vanishes, the whole nonlinear signal law is fixed within the positive determinant mixture family. An explicit deformation outside that family is invisible to all the standing patterns in this edition. A new polarization test can see it.

[Dynamics](Dynamics.md) realizes the four operations of R243 in chronological order for a separately quantized linear field. Its counterexample leaves the desired phase unchanged when the last operation is omitted. The wave is then still present. **A correct phase alone does not certify return.**

## A shorter test of the finite record

R243 showed that an exact continuous loop on the entire unweighted finite record conflicts with the [exchange law](https://github.com/thantiklermcirony/bounded-observer/blob/dfbf16cc31d6b48a9cbeb13bef1fb79c93fb83bf/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean#L107). A prepared state can reproduce the loop over a limited range.

[Short](Short.md) now shows how to exclude records of six or fewer dimensions with **three nonzero powers** of one drive, given visibility at least 0.90 and aligned returns of at least 0.9999995 at powers 1, 4 and 6. Any two powers can be imitated exactly in four dimensions. Even the first five consecutive powers can be imitated in six. All six together allow a lower threshold of 0.99803. That design can be much cheaper in repetitions.

These dimensions count directions in the common quantum record used by the test. The witness assumes two repeatable unitary operations, their inverses and an unchanged preparation. A controller allowed to supply the answer independently would void the interpretation.

## Where the pieces meet

| Ingredient | Established here | What still has to be supplied |
|---|---|---|
| An internal observer | The clock times a comparison and the material retains distinguishable records | A physical reader, fabrication tolerances and a theory of preparation |
| Matter and gravity | A coupled return theorem, costs for clock and geometry, and conditional selection within one action family | Selection of the action family and gravitational equations themselves |
| Quantum experiment | A loop on a varying background, its phase derivative and a finite dimension witness | A single quantum apparatus carrying its full gravitational cost and passing the control assumptions |
| Evidence | Analytical derivations, 25 Lean declarations, seven reproducible calculations and failure controls | Independent physical measurements |

The main open problem is to keep the useful alternatives coherent while the same apparatus also carries physically distinguishable records. The classical and prescribed quantum constructions do not yet give one such instrument. The results do not derive the particle content of nature, cosmological history or subjective experience. They establish conditional limits on a measurement and a way to test the material implementing it.

[Verification instructions and scope](Checks.md) · [File hashes](SHA256SUMS.txt)
