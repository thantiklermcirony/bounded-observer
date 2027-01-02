# Can the same observer keep both answers?

**Bounded Observer R567 · 2 January 2027 · Local research edition**  
[Plain language](../Where-we-stand-R567.md) · [Eight-page paper](paper/Order.pdf) · [Replay](../R567-replay.txt) · [Previous step](../Draft-R566/README.md)

A shared two-point function leaves open whether the order of observations matters. The strongest result here connects three questions about the same family of readings.

1. Can a single instrument report two fluctuations together with vanishing error?
2. Do all fixed ordered moments converge to Gaussian pairings?
3. In the specified positive-energy reconstruction, do separated fields commute at spacelike separation?

Under the assumptions below, **the three answers are the same**. They are yes precisely when no one independent carrier keeps a nonvanishing fraction of the variance. This is an equivalence in a model. The first question requires two orthogonal unit tests, a product trace input and the RMS error of [Records](Records.md). The third requires a choice of time, conserved currents and removal of the bandwidth cutoff after the moment limit. We do not infer that spacelike commutation in nature is caused by observers.

## Where to start

| Read | What it establishes | What it uses |
| --- | --- | --- |
| [Paper](paper/Order.pdf), pp. 1–4, and [Carriers](Carriers.md) | A visible order effect and the locality test | The same matrix on independent tensor slots |
| [Records](Records.md), paper pp. 7–8 | Lower bound for any joint apparatus and a sharp asymptotic construction | Known operators for the sharp coefficient, tracial input |
| [Route](Route.md) | Finite controlled paths achieve the same power of the error with unknown doors | Two ancillary Fourier registers and simultaneous access to all slots |
| [Matrix](Matrix.md) | Noncrossing joint moments and the spectral edge | The [R566 equilibrium](../Draft-R566/Polynomial.md) and the filtered force |
| [Pulse](Pulse.md) and [Limits](Limits.md), paper pp. 5–6 | Closed routes attain matching upper and lower query orders for a band comparison | A prescribed alternative distribution, stable controls and inverse queries |
| [Pair](Pair.md) | Which responses paired transport loses at finite size | Explicit indistinguishable inputs |
| [Scale](Scale.md) and [Transfer](Transfer.md) | Further sufficient schedules and separate checks of which estimates transfer | Additional volume and inverse bounds, with weaker error estimates |
| [Probes](Probes.md) | Finite probes matching the covariance and its sampling variance, plus a typical-basis result | Extra probe preparation and access to expectation values |
| [Audit](Audit.md) | An alias, a moving probe and an exact collision saddle | Follow-up to three reviewer tests |
| [Web](Web.md) | A two-trip detector for adjacent swaps and its query cost | A restricted permutation model with distinct directed differences |

The calibrated optimum on $n$ equal slots is asymptotic to $(\pi n)^{-1/4}$ for the two orthogonal unit tests as $q,n\to\infty$. A control with Pauli matrices has a different coefficient. [Route](Route.md) realizes the error order for $n\le q^{1/3}$ without fitting the individual matrices. Its cost is an upper bound only. The matching query lower bound in Limits concerns a **different decision**, the presence of a fluctuation band.

## What came from parallel work

The third reader identified a real finite alias and suggested a shorter internal Fourier cutoff. The same reader proposed replacing random pure probes with a finite design. We recovered the covariance identity, found the sampling-variance counterexample, and constructed a fourth-moment remedy. [Probes §5](Probes.md) documents a local derivative check that needed repair before the other tests could run. The other reader supplied a warning about single rewiring costs. [Web](Web.md) gives the exact count, a second traversal that resolves the difference and its limitations. The original private notes remain separate.

**Attribution for the wider programme.** A parallel review also drew attention to [McNamara and Wang, Theorem 1.1 and §6.1](https://arxiv.org/abs/2607.01322), posted 1 July 2026. Their reconstruction from reflection-positive partition functions on closed manifolds is prior work directly relevant to the finite loop reconstruction. A comparison of the source categories and the treatment of an unmarked starting point is needed before claiming exact equivalence in the most general version. Any future public edition should credit that theorem and its predecessors next to the programme's reconstruction claim. No priority for reconstruction is claimed here. The order, error and finite-query calculations have separate hypotheses.

## Reproduction

Keep the sibling R560–R566 directories with the R567 folder for references. From this directory run Python with assertions enabled. For the last command use the matching Mathlib working directory and replace the path.

~~~text
python -B verify.py --exact
python -B verify.py --strict
lake env python -B /absolute/path/to/Draft-R567/verify.py --strict --lean
~~~

[Verifier](verify.py) · [Manifest](SHA256SUMS.txt) · [Lean file](Reader.lean) · [Axiom transcript](Reader-log.txt)

The first mode runs five standard-library scripts. Strict replay checks all 13 root scripts against the saved output. Without strict mode, last-digit differences in numerical scripts are reported. The reference setup used Python 3.11.9, NumPy 2.3.3, SciPy 1.16.2, Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. The Lean file checks 22 selected identities and inequalities, including the group factorizations, collision bounds, clipping losses and the arithmetic implications of two sets of exponent inequalities. It does not formalize the analytical proofs. To regenerate the figures in a scratch copy run [figures.py](paper/figures.py) with ReportLab 4, then run pdfLaTeX twice on [Order.tex](paper/Order.tex) from the paper directory.

| Main controls | Transcript |
| --- | --- |
| [Alias](alias.py), [pairings](crossing.py), [comparison](limits.py), [exponents](powers.py), [probe moments](probes.py) | [Alias](alias.txt) · [Pairings](crossing.txt) · [Comparison](limits.txt) · [Exponents](powers.txt) · [Probes](probes.txt) |
| [Matrix](matrix.py), [fringes](order.py), [paired](pair.py), [pulse](pulse.py) | [Matrix](matrix.txt) · [Fringes](order.txt) · [Paired](pair.txt) · [Pulse](pulse.txt) |
| [Joint error](records.py), [finite pointer](route.py), [stack](stack.py), [single edits](web.py) | [Error](records.txt) · [Pointer](route.txt) · [Stack](stack.txt) · [Edits](web.txt) |

## Unresolved

The action, five doors, independent slots, stability and readout resources remain inputs. The volume estimates for the lower penalties deserve separate review. There is no large equilibrium simulation or physical experiment here. A derivation of independent, persistent records from dynamics remains open, as do the interacting matter content, gravity and cosmology. The sharp coefficient supplies a target for testing the model. It does not select this world.
