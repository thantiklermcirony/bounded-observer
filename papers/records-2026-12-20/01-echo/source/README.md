# What the Echo Can Prove

Working paper for Daniel J. Murray, 19 December 2026. Unreviewed. No experimental input. The graph geometry and the finite matter model are separate constructions. No derivation of all physics from the original law is claimed.

Read paper.pdf, especially the opening page and section 9A on page 11. The online links in the paper refer to the source project and relevant literature. No remote data are needed for the numerical examples.

## Formal verification

The seven files are separate entry points. Lean checked the statements actually written in these files. A proof of an implication does not establish the physical hypotheses. The audit logs report the dependencies of 37 selected declarations. Each lists only propext, Classical.choice and Quot.sound.

* Quantum.lean uses the project's InsideKernel.Skeleton and retains the original hypotheses on the chance functional. It generalizes the rank-one theorem.
* Shell.lean verifies a shell moment given the first-arrival conditions.
* Echo.lean verifies the monitored return telescope and the sector calibration criterion. The infinite-sum conclusion assumes the indicated tail vanishes.
* Cut.lean verifies recovery of off-diagonal symmetric weights and the error bound.
* Thermometer.lean checks the arithmetic of calibrated comparisons and the clock bound. It takes population order as a hypothesis.
* Latch.lean verifies the finite link model's response and order of populations, conditional on its link count and energy calibration.
* Optics.lean verifies finite-beam calculus under the stated optical assumptions and the non-affinity of a specified area profile.

The paper arguments about word length, control, cyclic visibility, continuum convergence, common preparation, Lorentz frames, tensor recovery and the physical readings of the models have not been formalized here.

### Replay

Use Lean 4.37.0-rc2 via elan and mathlib at 6ab08a033f29692d52a38863426c26b85ddbd89e. The upstream project pins both. Example for a shell with git, elan and network access, starting from this unpacked directory. The sparse checkout avoids unrelated project data.

    KIT="$PWD"
    git clone --filter=blob:none --no-checkout https://github.com/thantiklermcirony/bounded-observer.git upstream
    cd upstream
    git sparse-checkout init --cone
    git sparse-checkout set papers/one-law-2026-12-17/formal
    git checkout --detach 4753353cbbaead0b7f61842c146f1b14f03e9bf1
    cd papers/one-law-2026-12-17/formal
    lake exe cache get
    lake build InsideKernel.Skeleton
    for name in Quantum Shell Echo Cut Thermometer Latch Optics
    do
        lake env lean "$KIT/$name.lean" || exit 1
    done

The recorded run used locally built dependencies with the same toolchain, mathlib revision and matching InsideKernel sources. The initial build downloads are not bundled. The clean online install was not repeated.

## Computational checks

Use Python 3.12 with NumPy 2.3.5 to match the recorded environment. Run from the unpacked directory with assertions enabled.

    python -m pip install numpy==2.3.5
    python record_checks.py
    python echo_checks.py
    python lens_check.py
    python swap_checks.py
    python latch_check.py

The matching -run.txt files give the expected results. Small floating point differences are normal. The graph tests include all 1,024 labelled simple five-vertex graphs. The six-moment calculation uses a core-only comparison. The continuum quadrature is separate from the three finite flat grids. In the flag-register example only interior slots are enumerated and the exterior factor is included exactly. The latch example enumerates actual local triples and computes the root moment by propagation.

## Typesetting

Run pdflatex -interaction=nonstopmode -halt-on-error paper.tex twice in this directory with the standard packages named in start.tex. The other .tex files are inputs. SHA256SUMS.txt lists file hashes for the distribution except for the hash list itself.
