# An alternative error model on the measured signal

This diagnostic was added after inspecting the primary timing results. It asks how sensitive a crossing-time discrepancy is to changing the summary curve itself. It does not provide empirical error bars. The original marks are fixed in millimetres. The common time shift and all crossings must fall exactly on the recorded 20 ms grid. Durations at different marks must be nondecreasing within each row. A sufficiently large jump may cross several marks in one bin. If a signal originates from a continuous-time curve the exact sub-bin timing is lost. Only the sampled summary curves are tested.

Let y be the oriented diameter in a bin. For a given uniform tolerance ε ≥ 0, let each y vary independently in [y−ε,y+ε]. For mark M, bin k is a possible first hit if and only if

    M − y(k) ≤ ε  and  max(y(j) for j < k) − M < ε.

The maximum over an empty prefix is minus infinity. Allowing every time between the earliest and latest potential hit can be wrong because the observed curve may fall below reach after a first approach. Keep each feasible set of times exactly. Ordered choices of one time per mark are jointly achievable within a row. Away from chosen bins take the lower envelope. At a chosen bin raise it if needed to reach the largest mark requested there. It remains below any mark scheduled later by the strict prefix condition and the order of the distinct marks. The construction permits nonmonotone paths.

In a three-column table, additive sampled timings require the delays from mark one to marks two and three to be a common pair of integers, 0 ≤ d₂ ≤ d₃. For a row with hit sets H₁,H₂,H₃, the allowed pairs correspond to a k in H₁ with k+d₂ in H₂ and k+d₃ in H₃. Enumerate these via bit sets and intersect across rows. A surviving pair gives an exact witness. An empty intersection is an exclusion under these assumptions.

Feasibility is monotone in ε. Every change happens at an absolute difference between a summary sample and a mark. Search the finite list of such breakpoints, distinguishing the exact threshold from immediately above it because of strict inequalities. Output an infimum and an attainment flag. The implementation constructs valid modified curves at infimum plus one millionth of a millimetre, checks every first hit, and verifies the excluded side with a separate exhaustive matrix search. Computations use floating point to evaluate the measured means. The timing checker separately operates on exact rational durations.

Limitations. Errors in a real eye tracker can be correlated between bins, or they can move the marks themselves. Median curves and first-crossing times of individual responses are different objects. The family of allowed perturbations is a mathematical sensitivity test, without a noise calibration or a model of the source tracker. Non-rejection is not evidence that the full path is shared.
