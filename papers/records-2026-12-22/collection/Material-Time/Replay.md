# Reproduce the material-time results

[Guide](README.md) · [Verifier](verify.py) · [Manifest](SHA256SUMS.txt) · [Previous chapter](../Local-Gravity/Replay.md)

Extract all ten folders together. Open [the interactive figure](index.html) offline. For the current chapter use the Material-Time folder with Python assertions enabled.

    python -m pip install numpy==2.3.5 scipy==1.17.0
    python -B verify.py

The original numerical environment is Python 3.12.14. The shell sum uses a large Fourier transform with tens of millions of entries. Allow several gigabytes of available memory. To recompile the algebra add **--lean** using Lean 4.37.0-rc2 and compiled Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e on the search path. To include all previous replays run

    python -B verify.py --lean --previous

The verifier checks archived file hashes, local file targets and stored algebra reports, then repeats the seven numerical calculations and compares printed results. The outer manifest includes all earlier manifests and excludes itself. Floating point printouts can vary by platform, particularly the small residuals in the oscillator calculation. Review differences numerically. The rotor certificate uses integer and rational comparisons.

| Source and record | Scope |
|---|---|
| [Material.lean](Material.lean) · [axioms](Material-log.txt) | 31 algebraic statements on constraint identities, initial speed, mode variance, the phase optimum, the affinity factor, rotor costs, control separation, transfer identities and exponent accounting |
| [sector](sector.py) · [log](sector.txt) | Direct evolution of a homogeneous reduced gravitational system and two derivative checks |
| [kick](kick.py) · [log](kick.txt) | Time-ordered quantum oscillator kicks, back action, phase cancellation and visibility |
| [transfer](transfer.py) · [log](transfer.txt) | The order of the common cubic drive and branch readout in the joint-limit argument |
| [modes](modes.py) · [log](modes.txt) | Spatial shell sums and pulse convergence for two preparations |
| [weak](weak.py) · [log](weak.txt) | Independent numerical integration of the contrast, phase-area optimization, trial rule and high-noise affinity |
| [rotor](rotor.py) · [log](rotor.txt) | Enclosures of the leading detection cost using a tridiagonal bound and feasible sequences |
| [control](control.py) · [log](control.txt) | Quartic and sixth-order homogeneous scaling, limiting register controls and conditional error bounds |

The previous nine chapters contained 230 selected Lean statements and 68 calculation replays. The total here is **261 selected statements and 75 replays**. These counts are not independent physical results. Lean checks the indicated algebra. The hyperbolic estimates, operator convergence, variational arguments, experimental assumptions and interpretation need independent scientific review. There is no simulation of the entire inhomogeneous quantum gravitational apparatus at a finite physical scale and there are no new observations.
