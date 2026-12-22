[All studies](../../ORDER.md) · [Original source](../../collection/Quantum-Initial/Checks.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Reproduce chapter 19

[Guide](README.md) · [Verifier](../../collection/Quantum-Initial/verify.py) · [Manifest](../../collection/Quantum-Initial/SHA256SUMS.txt) · [Prior checks](../Initial-Data/Checks.md)

Extract all nineteen folders together. In Quantum-Initial use Python 3.12 with assertions enabled. The test environment used 3.12.14.

    python -m pip install numpy==2.3.5 scipy==1.17.0
    python -B verify.py

For a fresh compilation put Lean 4.37.0-rc2 and compiled Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e on the search path.

    python -B verify.py --lean

To include all earlier calculation replays and compilations as well, allow several gigabytes and use

    python -B verify.py --lean --previous

The packaging check compares all 634 previous entries byte for byte against the prior archive with SHA-256 68af740a5f29d11c330ef4cfe0be0d313f1218cf513fd7c17cbe2b72a8a2ba8e. The new verifier checks all hashes in this chapter's manifest, the chapter's local links, the new axiom report, nine calculation logs and all 1,127 plotted values. The optional recursive mode reruns previous chapters. Exact log comparison can be sensitive to numerical library and platform differences in final digits. Chapter 19 adds 28 selected Lean statements and nine calculation replays to 458 and 131 from earlier chapters.

## Formal scope

[Quantum.lean](../../collection/Quantum-Initial/Quantum.lean) · [Axiom report](../../collection/Quantum-Initial/Quantum-log.txt)

The code checks algebra in the mean equations, determinant scaling, finite decision margins and the channel correction, covariance and variance inequalities, the radial potential, an uncertainty bound at two times given the input determinant, and matrix and conservation identities from the interval argument. It treats warnings as errors. It does not formalize quantum field theory, the full discrimination argument, existence and convergence theorems, numerical interval implementations or a theory of gravity.

## Exact interval calculations

[Source dynamics](../../collection/Quantum-Initial/bounds.py) · [log](../../collection/Quantum-Initial/bounds.txt) · [Binary tests](../../collection/Quantum-Initial/counts.py) · [log](../../collection/Quantum-Initial/counts.txt) · [First variation](../../collection/Quantum-Initial/limit.py) · [log](../../collection/Quantum-Initial/limit.txt) · [Two times](../../collection/Quantum-Initial/twotimes.py) · [log](../../collection/Quantum-Initial/twotimes.txt)

Intervals have integer endpoints in units of $10^{-40}$. Products take the minimum and maximum over all four endpoint products. Division by positive constants, reciprocal and square root round outward. Logs print endpoints rounded out again to the displayed units. Compare to [Model](Model.md) and [Limit](Limit.md).

For a polynomial system $r'=P(r)$ put $r(t_0+u\Delta t)=\sum c_j u^j$. Convolution gives $`c_{j+1}=\Delta t[P(c)]_j/(j+1)`$. A passive accumulated time or path coordinate is zeroed and restored at each step since it never feeds back. If initial absolute values are bounded by $B\ge1$, all degrees by two and each row's sum of absolute coefficients by $C$, then
$$
 Y(u)=B/(1-q u),\qquad q=BC\Delta t,\qquad Y'=C\Delta t Y^2
$$
majorizes the series coefficient by coefficient. The coefficients of $Y^2$ also dominate those of $1$ and $Y$. Absolute convergence gives the ODE solution on the step for $q<1$, and the discarded part after degree $m$ is at most $Bq^{m+1}/(1-q)$. The scripts check the starting bounds and include that tail with either sign at every step.

| System | $B$ | $C$ | Step | Degree |
|---|---:|---:|---:|---:|
| Proper time | 2 | 8 | 1/100 | 24 |
| Short conformal path including the coherent mixture range | 1 | 6 | 1/25 | 32 |
| Proper time plus rescaled first variation | 5/4 | 16 | 1/100 | 31 |

The positive reciprocal scale obeys $\dot b=-Hb$, making $s$ strictly increasing. For the finite clock test the calculation brackets the return path $1107/400$ and bisects 27 times, checking strict inequalities at the subdivisions. It encloses the Gaussian probability using 32 terms of the integrated alternating exponential series on $`0<x<1.5`$, with an omitted-term bound. The interval for $\pi$ uses Machin's identity with 33 terms of each arctangent and margin $10^{-38}$. For $|x|<1/4$ the sine uses 12 terms and an omitted-term bound. The binomial recurrence for at least $k$ yes answers is monotone in the input probability, so its two endpoints can be evaluated separately with outward integer rounding.

## Other checks

| Source and log | Coverage |
|---|---|
| [fields.py](../../collection/Quantum-Initial/fields.py) · [log](../../collection/Quantum-Initial/fields.txt) | Exact covariance, rank, direction, symbol and stress checks. Finite-order examples to order 24 and leading factors of the infinite adjustment through 64. |
| [interval.py](../../collection/Quantum-Initial/interval.py) · [log](../../collection/Quantum-Initial/interval.txt) | Floating-point test of one directional control with known mode functions, two patch sizes, four cutoffs and separate evaluation grid. |
| [radial.py](../../collection/Quantum-Initial/radial.py) · [log](../../collection/Quantum-Initial/radial.txt) | Floating-point Hamiltonian propagation, symplectic, energy and independent moment checks, six initial widths and a numerical crossing. |
| [channels.py](../../collection/Quantum-Initial/channels.py) · [log](../../collection/Quantum-Initial/channels.txt) | Integer and rational calculations for the mixed preparation, approximation bias and memory restrictions. See [Channels §6](Channels.md). |
| [vacuum.py](../../collection/Quantum-Initial/vacuum.py) · [log](../../collection/Quantum-Initial/vacuum.txt) | Rational Taylor bounds including the two different echo powers. See [Vacuum §5](Vacuum.md). |

The [interactive figure](../../collection/Quantum-Initial/index.html) is offline. Its six widths and 161 time settings were exercised in a separate control test. The layout was inspected at wide and narrow widths. The data are model probabilities. The full field constructions, including the all-orders counterexample, short-interval fixed point, state overlap and Gaussian propagation, are written arguments awaiting external review.
