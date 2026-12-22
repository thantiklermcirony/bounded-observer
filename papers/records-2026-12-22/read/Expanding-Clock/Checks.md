[All studies](../../ORDER.md) · [Original source](../../collection/Expanding-Clock/Checks.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Reproduce chapter 20

[Guide](README.md) · [Verifier](../../collection/Expanding-Clock/verify.py) · [Manifest](../../collection/Expanding-Clock/SHA256SUMS.txt) · [Earlier edition](../Quantum-Initial/Checks.md)

Keep all twenty extracted folders together. In Expanding-Clock run with assertions enabled. The checked environment used Python 3.12.14.

    python -m pip install numpy==2.3.5 scipy==1.17.0
    python -B verify.py

For compilation place Lean 4.37.0-rc2 and the compiled Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e on the search path.

    python -B verify.py --lean

Include all previous replays with the following command. Allow several gigabytes for the older simulations.

    python -B verify.py --lean --previous

At packaging, the previous 666 entries were compared byte for byte against the archive with SHA-256 b8222166fd288bae61d445952b3bc6dff21aa0a0cb2e7e6ebe54715c0b10726a. Verification checks the listed hashes, chapter link targets, the new axiom report, nine calculation logs and all 903 values in the figure. The earlier chapters are byte-checked unless the recursive option is supplied. Floating-point log comparisons can be sensitive to platform and package versions in the last digits.

## Formal scope

[Expanding.lean](../../collection/Expanding-Clock/Expanding.lean) · [Axiom report](../../collection/Expanding-Clock/Expanding-log.txt)

The 26 selected results cover the constraint transformation and phase response, leading determinant and inverse controls, commutation identities, the sign of the fourth-order term, entanglement and success margins, memory involutions, pressure and error bounds and calibration identities. They treat warnings as errors. These add to 486 statements in earlier editions. The operator dynamics, existence and asymptotic arguments, input channel classification and continuum regularity are written mathematics. The numerical error programs are separate from Lean. A count of checked statements does not certify a complete physical theory.

## Nine reproducible calculations

| Source and output | Scope |
|---|---|
| [certify.py](../../collection/Expanding-Clock/certify.py) · [log](../../collection/Expanding-Clock/certify.txt) | Integer arithmetic, no third-party dependencies. Full radial residual, entanglement witness, pulse, decision and trial bounds. Derivation in [Certificate](Certificate.md). |
| [witness.py](../../collection/Expanding-Clock/witness.py) · [log](../../collection/Expanding-Clock/witness.txt) | Rational bounds for one and two responses using the explicit integer decision matrix in [decision.py](../../collection/Expanding-Clock/decision.py). |
| [selection.py](../../collection/Expanding-Clock/selection.py) · [log](../../collection/Expanding-Clock/selection.txt) | Outward interval phase comparisons plus exact current, stability and readout checks. |
| [cutoff.py](../../collection/Expanding-Clock/cutoff.py) · [log](../../collection/Expanding-Clock/cutoff.txt) | Thirty-six matrix certificates using approximate inverses validated by integer intervals. |
| [response.py](../../collection/Expanding-Clock/response.py) · [log](../../collection/Expanding-Clock/response.txt) | Central trajectory and derivatives against separate perturbed evolutions. Numerical phase optimum and crossing. |
| [finite.py](../../collection/Expanding-Clock/finite.py) · [log](../../collection/Expanding-Clock/finite.txt) | Finite radial integrations at two resolutions per case and direct phase decisions. Edge amplitudes are sampled diagnostics. |
| [pulse.py](../../collection/Expanding-Clock/pulse.py) · [log](../../collection/Expanding-Clock/pulse.txt) | Joint memory, clock and field calculation at two cutoffs per case. Uses the gentler pulse from Readout. |
| [reference.py](../../collection/Expanding-Clock/reference.py) · [log](../../collection/Expanding-Clock/reference.txt) | Nine floating-point partial-transpose tests repeated at larger cutoff and tighter tolerance plus a limiting witness. The separate integer certificate uses a different energy gap. |
| [transfer.py](../../collection/Expanding-Clock/transfer.py) · [log](../../collection/Expanding-Clock/transfer.txt) | Two-response matrices, energy coefficients, finite-difference validation, optimal clock decisions for several sets of levels. |

The [figure](../../collection/Expanding-Clock/index.html) uses no network connection. The slider covers 301 settings and three presets. Its controls were tested separately at every setting and the layout inspected at wide and narrow widths. The chart shows limiting model probabilities. All quoted trial counts are conditional planning calculations. No physical samples were collected.
