# Can observers check whether their measurements are enough?

**Daniel John Murray · Bounded Observer R512 · 31 December 2026 · Research draft for external review**

An observer can miss a distinction for at least two reasons. A motion can carry a record beyond the reach of familiar probes. The act of comparing two records can also leave behind information those probes miss. We ask how the observer can test both possibilities using further records.

**Main result, conditional written proof.** Start with two simple finite Jordan systems with at least two distinguishable levels each. Allow independent control of every connected local rotation. Suppose there is a genuine continuous reversible interaction, the linear span of independent preparations survives the controls, and all product-frame readings remain normalized and nonnegative. Then the accessible pair has the state space and reversible transformations of ordinary finite complex quantum theory, up to transposing the coordinates of one partner. An ambient system larger than the tested span is allowed. The proof leaves the particular Hamiltonian undetermined.

## How to read this

| Question | Read | What to check |
|---|---|---|
| Can a lost signal be recovered? | [Compare the survivors](Clocks.md) | Two models giving 75% on a fixed probe predict 100% and 83⅓% on a common-stop comparison. |
| Do two copies already force the available states? | [Local preparation](Faces.md) | Under R510 the full cone follows in simple rank three and higher. An octant survives in rank two. |
| Which systems permit this interaction? | [Main derivation](Interaction.md) | Look for each use of local rotations, positivity and the invariant span in §§1–5. |
| Where can a competing theory go? | [Real pairs](Real.md) | Real quantum theory permits interactions that reveal additional directions. The short-time coefficient measures the violation of span invariance. |
| Does a comparison stay in the same span? | [One three-input test](Spectator.md) | Under the joint hypotheses, one triple tests every signed return. A classical label can imitate the hidden sector at every order. |
| How well must one know the clock? | [Common random stops](Shared.md) | A sharp factor of four through the median wait under a nonincreasing density. |
| Which steps have formal proofs? | [Scope and replay](Kernels.md) | 15 new Lean targets, 27 carried forward, five synthetic calculations. |

## Assumptions a reader should challenge

We start with a finite real space of reproducible distinctions. Mixing, independent preparation and stable comparisons are assumed. The local results require a positive comparison form, consistent triple averages and a restriction on the result of comparing identical inputs. The interaction result additionally assumes enough local controls to explore a complete connected symmetry group. The clock tests require time-homogeneous motion and appropriate independent or synchronized stops. The stronger conclusions about both comparison branches require the specified average return or a separate test.

A mathematical inner product on records supplies no spatial coordinates. These calculations establish neither a physical time law nor the number of spatial dimensions. They do not derive a universal dynamics, gravity, matter content, constants, biological observers or experience. They do give concrete tests that can disqualify a proposed mechanism for making reliable records.

## Reproduction

See [proof scope](Kernels.md) for the exact commands and dependencies. The calculations and their transcripts are paired below.

[Faces](faces.py) · [result](faces.txt)  
[Dynamics](dynamics.py) · [result](dynamics.txt)  
[Clock controls](stops.py) · [result](stops.txt)  
[Shared stops](shared.py) · [result](shared.txt)  
[Comparison histories](spectator.py) · [result](spectator.txt)

AI assistance was used for mathematical development, writing, code and internal review. These tests use constructed models. No physical data, peer review or priority claim is implied.
