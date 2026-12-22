[All studies](../../ORDER.md) · [Original source](../../collection/Structure/Checks.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Reproduce chapter 29

[Guide](README.md) · [Verifier](../../collection/Structure/verify.py) · [Manifest](../../collection/Structure/SHA256SUMS.txt) · [Earlier chapters](../Return-Field/Checks.md)

Extract all 29 folders together and start in Structure. Use Python 3.12 with assertions enabled. The [interactive page](../../collection/Structure/index.html) works without network access.

    python -m pip install numpy==2.3.5 scipy==1.17.0
    python -B verify.py

To recompile the [formal statements](../../collection/Structure/Structure.lean), supply Lean 4.37.0-rc2 with compiled Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e on the Lean search path.

    python -B verify.py --lean

Optional recursive replay of all earlier verifiers requires several gigabytes. Exact text comparisons of numerical output can depend on platform and package versions.

    python -B verify.py --lean --previous

## What is checked

| Source and saved output | Scope |
|---|---|
| [transfer.py](../../collection/Structure/transfer.py) · [results](../../collection/Structure/transfer.txt) | Rational inequalities in the error proof, alternating series at actual integer modes, numerical slow equation on 121 modes and velocity bound. |
| [resolved.py](../../collection/Structure/resolved.py) · [results](../../collection/Structure/resolved.txt) | Direct numerical evolution of the original and reduced scalar systems in one solver at three **lower** masses including a rod wave. These runs do not extrapolate their precision to the target mass. |
| [split.py](../../collection/Structure/split.py) · [results](../../collection/Structure/split.txt) | 450 exact rational substitutions including phase turns, five kinetic couplings and nonzero marker velocities. |
| [twice.py](../../collection/Structure/twice.py) · [results](../../collection/Structure/twice.txt) | Projection coefficients, drive bounds and a separate cold-background illustration. The energy consistency check divides by the known normalization of each mode. |
| [tensor.py](../../collection/Structure/tensor.py) · [results](../../collection/Structure/tensor.txt) | Outward integer bounds including all degrees 2 through 200 and analytic impulse estimates. The coarser grid fails to separate the adjacent signs. Both grids are retained. |
| [clock.py](../../collection/Structure/clock.py) · [results](../../collection/Structure/clock.txt) | Rational checks of three exact families of initial data. |
| [ruler.py](../../collection/Structure/ruler.py) · [results](../../collection/Structure/ruler.txt) | Arc distances, starting-time bracket, scale modulation and the relation among wave coefficients. |
| [growth.py](../../collection/Structure/growth.py) · [results](../../collection/Structure/growth.txt) | Four redshift bins, full reported covariance within data blocks, galaxy calibration, quasar comparison and joint distance conditioning. [Input data](../../collection/Structure/sdss.txt) and [provenance](Growth.md) are included. |

The verifier recomputes the 650 embedded numbers, compares the normalized velocity from the slow equations to the independently integrated growth curve at all four bins and checks linked paths. The profiles of the doubled harmonics are evaluated directly from the formula in [Forced §5](Forced.md). Desktop checks covered all 121 input positions, six comparison buttons and nine degree pairs.

The [Lean log](../../collection/Structure/Structure-log.txt) has 52 entries in addition to 814 earlier entries. These cover algebraic identities and inequalities in the linear reduction, constraint propagation, phase rotation, error estimates, harmonic projection, quadratic forcing and lower bounds. The differential geometry, existence and stability arguments, projection theorem for arbitrary harmonics, numerical enclosures and observational interpretation remain written or computational arguments. The whole chain has not been formalized or externally peer reviewed. No count of the entries measures the fraction of physics explained.
