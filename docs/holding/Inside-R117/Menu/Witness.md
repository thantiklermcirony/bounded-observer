[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R117/Menu/Witness.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# How to test phase return without an outside clock

[Clock bound](README.md) · [Numerical tests](../../../../papers/records-2026-12-25/Inside-R117/Menu/check.py) · [Output](../../../../papers/records-2026-12-25/Inside-R117/Menu/check.txt) · [Optimization](../../../../papers/records-2026-12-25/Inside-R117/Menu/optimize.py) · [Solver log](../../../../papers/records-2026-12-25/Inside-R117/Menu/optimize.txt)

The detector needs a way to see the phase that the reader is supposed to restore. Without one, moving the phase into an unobserved degree of freedom can look exactly like success.

## 1. A sealed comparison

Supply two identical path qubits prepared in $|+\rangle=(|0\rangle+|1\rangle)/\sqrt2$ with matched gaps at the announced wave number. Send one through the port and the recovery. Keep the other inaccessible to the reader until recovery ends. Call it the witness. If the signal includes a degenerate message, compare the path alone. The calculation of Section 2 of the [clock bound](README.md) is unchanged because all other degrees of freedom can be included in the waste vector for this projection.

Measure exchange symmetry of the returned path and witness. The swap $S$ commutes with the sum of their free energies. At a fixed common phase the mean sign is
$$
 \mathrm{tr}\big[S(\rho_{\rm path}\otimes |+\rangle\langle+|)\big]
 = \langle+|\rho_{\rm path}|+\rangle.
$$
Thus the antisymmetric probability equals half the path infidelity. This is an independent check of phase return. It cannot verify the fate of an unrelated logical state by itself.

One can remove the absolute time origin completely. Apply a common free translation to the signal, witness and reader clock before the experiment. Covariance and invariance of the final comparison give identical probabilities for every translation. Averaging over that origin, or equivalently dephasing the joint preparation between unequal **total** energies, preserves the result. The fixed-phase calculation is a convenient representative. The full invariant preparation still costs a pair with the specified relative phase and, for the optimum, a reference aligned with them. A path in the calibrated space must be returned on every trial, with leakage or missing detections explicitly modeled before using the rate. A differently correlated input need not obey this formula. Access to the witness before recovery would give the reader a replacement signal.

For the R111 launch pair $v_0=\sqrt{3/4}, v_1=1$, take $\kappa=\pi/4$ and the added path phase of the [menu calculation](README.md). Choose uniformly among three wave numbers in ratio 1, 2, 4. The bound is attained in the ideal model.

| Occupied clock energies | Minimum mean antisymmetric probability | Independent trials for at least 95% chance of one or more events at this minimum |
|---|---|---|
| 1 | 0.001382719 | 2,166 |
| 2 | 0.000921813 | 3,249 |
| 4 | 0.000460906 | 6,499 |
| 8 | 0 | No finite guarantee |

Each trial begins with a new independent preparation. The count is $\lceil\log(0.05)/\log(1-p)\rceil$ for event rate $p>0$. If there are no events after the stated count, the specified unequal speeds and resource limit together give probability at most 5% for that result. Equal speeds alone do not guarantee a particular noisy apparatus succeeds. False negatives, state preparation, setting leakage and calibrated departures from the assumed nondispersive dynamics need to be measured. No experiment is reported here.

## 2. A different question with a secret phase

The balanced phase above is known in the common preparation convention. Suppose instead the input is equally likely to be $|+\rangle$ or $|-\rangle=(|0\rangle-|1\rangle)/\sqrt2$ and the sign is unavailable to the reader. Supply a matched, sealed witness of the **same** sign. All other reader-accessible inputs must be jointly independent of the sign, including the reference, which can be arbitrarily large.

In port $z$ the unnormalized difference between the two input density matrices after the port has off-diagonal entries $c_{z,0}c_{z,1}$ and zero diagonal. Thus their total trace distance, with the port retained, is $\sum_z c_{z,0}c_{z,1}$. Tensoring an independent clock leaves it unchanged. Testing the reader's output in the sign basis would discriminate the two inputs with success equal to their average return fidelity. That success cannot exceed half of one plus the trace distance. Ignoring the flag already attains the bound. The **minimum infidelity is $`e_*`$ at every wave number** even for unrestricted recovery. This is a different protocol. The secret sign is itself the message. Its loss cannot be fixed by replacing the path with a known phase.

## 3. Independent check by optimizing the recovery

We optimized directly over the input clock populations and allowed the best output isometry in each total energy. The [program](../../../../papers/records-2026-12-25/Inside-R117/Menu/optimize.py) takes a fixed set of clock energies, measured in units of the smallest gap. Its constraints contain no entropy inequality or proposed bound.

Let $p_j$ denote the initial clock probabilities. At setting $h$ let $g=2^h$. In one port the unnormalized mass at total energy $n$, after subtracting the signal's base energy, is
$$
 M_n=(c_{z,0}^2 p_n+c_{z,1}^2p_{n-g})/2 .
$$
Treat missing levels as zero. Split $M_n=A_n+B_n$ into output paths zero and one. The off-diagonal contribution to the return fidelity is at most $\sum_n\sqrt{A_n B_{n+g}}$ because only equal waste energies can interfere. This bound is attainable for a pure known input envelope. Choose common waste vectors at each coinciding energy and align their phases. The image of each populated input vector in that energy block has the correct norm and extends to an isometry. Extra stationary energy offsets can support all required waste levels. A spectator message can be carried unchanged.

Sum these contributions over both ports, average over settings and add $1/2$. Maximizing this concave function under linear mass constraints gives a convex optimization problem. The optimization for $m=3$ and speeds 0.18 and 1 on three consecutive levels gave error 0.047760 versus a lower bound of 0.047242. At 1, 2, 4 and 8 levels it agreed with the sharp formula. These are numerical solutions, with the analytic attainers and inequalities providing the exact results at powers of two. A finite search of other level placements does not establish a global optimum for three levels.
