# R566 · Three free responses from the same five operations

**Bounded Observer · Local research edition · 2 January 2027**  
[Plain-language overview](../Where-we-stand-R566.md) · [Eight-page paper](paper/SharedPole.pdf) · [New fluctuation theorem](Fluctuations.md) · [Replay](../R566-replay.txt) · [Manifest](SHA256SUMS.txt)

## The result in one calculation

In a commuting phase sector put $K=25-|\sum_i e^{i\theta_i}|^2$. This is **25 times the loss in the averaged return mode**. It is also **the stiffness of every transverse mode of the six-step ring**. The leading small-angle expression is $4|k|^2$ in the coordinates determined by the simplex spin couplings. As the register grows, accumulated returns, a filtered endpoint spinor and a vector response all have the same long-wave denominator. A time choice then gives the same free massless dispersion. The vector has two polarizations against conserved probes.

One step goes beyond comparing formulas. In a specified growing equilibrium the measured derivative of the ring cost, filtered by accumulated returns, has a Gaussian limit with the transverse covariance. Replacing the doors by an exactly commuting approximation before measuring would give **zero for every sample**. This is an important control. Access to the probe, a reference frame and the return filter are measurement assumptions.

## Read in this order

| Question | Result and status |
| --- | --- |
| What goes into the model? | [Original equilibrium](../Draft-R560/Microscopic.md), [parameter history](../Draft-R564/Places.md), [Fourier theorem](../Draft-R565/paper/Uniformity.pdf). The five operations, spin couplings, stack, Haar reference and action are supplied. |
| Do the scalar and spinor agree? | [Main paper](paper/SharedPole.pdf), [endpoint test](pole.txt). A stationary component grows like $b^{-L}$. The return filter removes it. Theorem 1 gives a distributional limit. |
| What failed? | [Wall test](wall.txt). The original $b=1/2$ fails already at four layers. Theorem 2 of the paper gives the sharp free one-particle threshold $`b_*=3\sqrt{10}/2-4`$. We use $3/4$, a change to this input. |
| Are there compatible parameters? | [Interval](Interval.md). The bulk Fourier sign survives throughout $1/2\le b<1$. [Integer certificate](interval.txt) and [independent convolution](paircheck.txt) support the proof. |
| Can the sizes grow together? | [Window](Window.md) then [Polynomial](Polynomial.md). A sufficient path has $\beta=q^{96}$ and layer count near $(3/16)\log_{1/b}\beta$. The certified test range grows only as $\log\log q$. |
| How is the ring linked to spin? | [Curvature](Curvature.md). An exact finite Clifford-square identity with anchored fundamental returns. The simpler paired matter square agrees to fifth order near identity and fails at finite angles. |
| Does the same model carry a vector response? | [Gauge](Gauge.md) and [VectorWall](VectorWall.md). The regulated Hessian gives the free transverse kernel. A separate exact positive site reflection test works on the infinite free tally lattice. |
| What would we actually measure? | [Fluctuations](Fluctuations.md) proves a Gaussian limit for the return-filtered force under the stated equilibrium hypotheses. [Small check](fluctuate.txt) uses the full determinant on a single-angle restriction. |

## Related clocks and what moves

[The many-mode transfer](Fock.md) realizes the original open determinant with a particular boundary state. Its trace connects to return probabilities even when the doors fail to commute. Its auxiliary step, the time chosen by reflection in the paper and the externally clocked steps of the [coherent walk](Packets.md) have different definitions. A derivation identifying the physical clock is open. The [round front](Front.md) of the decoded walk fills a ball of radius $2/\sqrt5$ in velocity coordinates, with exponentially rare paths reaching $\sqrt2$. The [one-bit test](Meter.md) detects propagation under calibrated preparation. Shared random offsets can imitate the result.

## What survived the third reader's handoff

The [private-source ledger](ReaderChecks.txt) covers all 14 indexed scripts. Each finished successfully and reported the reader's expected group count, totaling 74 checks or diagnostics. Seven transcripts matched the supplied text after trimming. Seven differed numerically. In particular the spin-network entropy derivative changed from about $-0.01485$ to $-0.03525$, with the two sides still agreeing to about $10^{-7}$ within each run. These counts do not certify physical conclusions. The supplied sources remain outside the archive.

| Index rows | Where to check the inference |
| --- | --- |
| 1–6, 8 | [Earlier audit](../Draft-R565/Referee.md), including closure claims, quantum codes, area and pair matching. |
| 7, 9 | [Boost](Boost.md) gives a static look-alike with no transport between dimers. [Shell](Shell.md) proves a rank obstruction on the specified six-site cut. |
| 10 | [Verdict](Verdict.md) checks the photon, chirality and color claims. The Maxwell calculation inspired the vector test above. The tested anomaly conditions leave alternatives. |
| 11–14 | [Score](Score.md) covers the remaining milestones and the three follow-ups on Higgs stability, generations and the cosmological constant. Five independent pairs reproduce the entire mean Page curve in the example. |

## Replay

Keep the sibling R560–R565 directories together. From this directory use Python with assertions enabled. The last command runs from the matching Mathlib working directory.

~~~text
python -B verify.py --exact
python -B verify.py --strict
lake env python -B /absolute/path/to/Draft-R566/verify.py --strict --lean
~~~

The [verifier](verify.py) checks this draft's manifest and runs all 18 root scripts, including five standard-library checks in exact mode. Strict mode compares numerical transcripts as well. Omit strict mode to allow platform-dependent last digits. Two independent checks compare all three paired polynomials at each reference parameter. The local reference setup used Python 3.11.9, NumPy 2.3.3, SciPy 1.16.2, Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. [Wall.lean](Wall.lean) checks seven scalar and volume lemmas with the [axiom log](Wall-log.txt). The analytical proofs await independent review. No complete Lean formalization is claimed.

To rebuild the [paper source](paper/SharedPole.tex) in a scratch copy, run [figure.py](paper/figure.py) with ReportLab 4 and then run pdfLaTeX twice on SharedPole.tex from its directory. The verifier checks the supplied PDF hashes. The review package is local.
