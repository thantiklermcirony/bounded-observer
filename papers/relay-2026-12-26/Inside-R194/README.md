# Can the observer hide the energy bill?

**Bounded Observer · R194 · Daniel John Murray · 26 December 2026 · Ongoing research**

Imagine a detector that lights up on half the trials. Could a battery inside it pay for every flash, yet look the same when examined after a flash? With four possible battery energies, at least one energy threshold must show a change of **one part in fourteen** or more in the probability of being above it. The reference is the whole starting population. The result assumes every flash draws energy, the full battery is counted, and the thresholds resolve the levels.

An infinite energy ladder can look exactly unchanged after success even when its **average** energy is finite. Inspect failed trials and the cost reappears. A finite display alone gives no bound on the energy storage hidden behind it.

## Read the result

1. [The sharp bound and its limits](Main.md) gives the proof, a unitary interaction attaining equality, a version for consecutive successes, and the minimum mean energy. [Calculation](reuse.py) · [Results](reuse.txt)
2. [A test using counts](Sampling.md) uses separate reference and attempted trials, with allowances for false positives and calibration error. Its hypothetical counts could exclude four ordered classes and leave five undecided. [Calculation](sampling.py) · [Results](sampling.txt)
3. [A specified quantum transition](Overlap.md) uses a known overlap inequality for energy distributions with finite widths. A generic detector click can have probability one when the specified final state has probability zero. [Calculation](overlap.py) · [Results](overlap.txt)

## The frame comparison

In R193 we asked why interacting kinds of matter should measure the same geometry. R194 examines a loophole. A clock, memory or moving apparatus could be transferring energy in the background. The following implication requires a separate test for each possible imbalance and its sign.

Use a common time unit. Match the same process across frame settings. In each sector let $e$ be its starting energy change and $p_i$ the projected momentum change including the scale of move $i$. The input form for each sector is supplied by the free-sector model. For $u=\pm 1$ use

$$
 E_i(u)=c_i e+u p_i,\qquad
 E_{ij}(u)=c_j E_i(u)+u\left(p_j+\frac{g_{ij}p_i}{1+c_i}+u g_{ij}e\right).
$$

Here $c_i\ge1$ and $g$ is a symmetric Gram matrix of move vectors with $g_{ii}=c_i^2-1$. The values may initially differ by sector. Take the starting frame, both signs of each move and both simultaneous signs of each pair in a fixed order. Three independent directions give $1+6+6=13$ settings, each potentially requiring many records.

Suppose each nonzero total imbalance would require the ordered draw studied here, and independent return tests beat the corresponding lower bound. Then all the energy rows balance. Require also that the only weights annihilating all starting transfer rows are constant across sectors. Averaging over signs gives coefficients $c_i$ and $c_i c_j+g_{ij}$ multiplying $e$. The weight condition forces agreement first on the individual coefficients and then on the cross terms. Taking differences gives balance of the projected momentum changes. For full spatial bases with positive inner products, equal Gram matrices identify the geometry up to isometry.

The comparison assumes the transformation law, matched processes, complete energy accounting and sufficiently informative exchanges. Finite resolution usually excludes only a range of imbalances. Neither the existence of these comparisons nor the physical selection of these frame laws follows from the battery bound.

## Verify the work

The three [Lean sources](Reuse.lean) contain 29 checked statements in total. [Energy.lean](Energy.lean) supplies seven unchanged R193 statements. [Reuse.lean](Reuse.lean) proves the scalar recurrence with error and the implication from its certificates to the shared coefficients. [ContactEnergy.lean](ContactEnergy.lean) treats the separate overlap and residual estimates. The [energy](Energy-log.txt), [reuse](Reuse-log.txt) and [overlap](ContactEnergy-log.txt) dependency reports are included. The physical reduction to ordered operations, constructions attaining equality, interpretations and statistical design are mathematical arguments in the notes. They have no claim to a full Lean verification or laboratory confirmation.

Use Python 3.12 with NumPy. Run the [verifier](verify.py) from this directory.

~~~console
python -B verify.py --portable
python -B verify.py
~~~

The first command checks the [manifest](SHA256SUMS.txt), local links and saved proof reports using only Python. The second also runs all three numerical checks. For a fresh Lean build, use the [pinned formal project](https://github.com/thantiklermcirony/bounded-observer/tree/98faa37e79fc2d4ddd2ff3c7ed511071f7431e7e/papers/one-law-2026-12-17/formal) with dependencies built. It uses Lean 4.37.0-rc2 and Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e. From that project run

~~~console
lake env python -B /absolute/path/to/Inside-R194/verify.py --lean
~~~

The verifier builds in a temporary directory, treats warnings as errors and compares all reports. No separate R193 download is needed.
