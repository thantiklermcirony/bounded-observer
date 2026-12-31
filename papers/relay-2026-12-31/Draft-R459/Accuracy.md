# What survives measurement error?

[Temperature theorem](Heat.md) · [Readout](Test.md) · [Exact and numerical checks](robust.py) · [Results](robust.txt)

These are prospective comparisons. They specify what to measure and when to reject a reference model. They assume the reference or the stated alternative is correct. Outside that choice the verdict need not identify a physical mechanism.

## A direct test of the four-spin example

Take only the reference and the particular spectator alternative in [the example](Heat.md), at $\beta=3$. Set $\hbar=1$ and use the displayed energy units. Prepare the visible qubit in the positive $X$ state, evolve for $\pi/6$, then read $X$. For each exterior level the probability of plus is zero, for each interior level it is $3/4$. The overall probabilities are $0.375$ and greater than $0.4159$. The latter bound follows by bracketing $x$ between $4.57559896$ and $4.57559897$ and using
$$
 W(3)=s^3(x^6-6x^4+9x^2-2+2x^3-6x).
$$
The [script](robust.py) verifies the strict bound by rational inequalities.

With independent launches, allow at most 0.001 absolute bias in the plus probability per launch including all systematic effects. At 16,384 launches select the spectator model when the fraction of plus outcomes exceeds 0.395. The probability of a wrong decision in either direction is at most $\exp[-2(16384)(0.019)^2]<0.0000073$ by Hoeffding's inequality. This test is for two specified Hamiltonians. It does not count arbitrary hidden spins.

## Two broader tests

Use the four calibrated levels in [the example](Heat.md), the same uniform reference, and the commuting Gibbs assumptions there. Read each entire level using the [two-visit version](Test.md) of the phase protocol. Each launch must give a recorded label. Assume independent launches with absolute probability bias per bin at most 0.001 relative to the ideal model, including preparation and readout errors. The active alternatives have **more** than two sites. The exact four-level grid implies three positive integer flip sizes summing to three in grid units, so all three are one and each interior count is three.

**A. One temperature with a local energy bound.** Allow arbitrary spectator size. Suppose the local width budget satisfies $\beta L_j\le\log 2$ at one interior level. Its ratio to the lowest endpoint is at least $3/2$. Both probabilities cannot be in $[0.23,0.27]$ because $27/23<3/2$.

**B. Two temperatures with only a within-level energy bound.** No spectator. Use $\beta,2\beta$. Suppose the spread $D$ of energies **within** one interior level satisfies $\beta D\le\log 3$. That does not limit how far the whole level may move relative to the endpoint. The largest of its three conditional probabilities is at most $1/(1+2/3)=3/5$, so their purity is at most $3/5$. If every relevant bin lay in $[0.23,0.27]$ at both settings, the measured ratio of ratios in the ideal laws would be at least $(23/27)^3>3/5$. This is impossible. The algebra for the last comparison is in [robustBox](Price.lean). The three-spin example with no spectator meets this within-level restriction even when it agrees perfectly at the first temperature.

**Common decision.** At each required temperature use 65,536 fresh launches. Retain the reference exactly when every empirical bin frequency is in $[0.24,0.26]$. Under the reference all means have margin at least $0.009$ after bias. Under the alternative at least one bin is farther than $0.02$ from $0.25$ before bias, giving the same margin for erroneous acceptance. Hoeffding and the union bound give a common error bound $8k\exp[-2(65536)(0.009)^2]$ for $k$ temperatures. This is below 0.0002 for one and 0.0004 for two. The number of waits is twice the total launches. No experimental achievement of these budgets is assumed.

## Why perfect identifiability can coexist with a practically invisible difference

Take the three equal active fields but now set $H_E=-J Z_2Z_3$. At inverse temperature $\beta$, signs 2 and 3 align with probability $1/(1+e^{-2\beta J})$. Conditional on alignment the probe sees the uniform reference law. Otherwise it sees just the two inner levels. The total variation distance to the reference is exactly $1/[2(1+e^{2\beta J})]$. It is nonzero at each finite positive temperature for finite $J$.

For any fixed finite set of positive inverse temperatures and finite number of fresh launches, the probability that even one misaligned pair occurs is at most the number of launches times $e^{-2\beta_{\min}J}$. Conditional generation with a shared uniform draw on alignment gives a coupling even for adaptive choice from that set. On agreement, all probe operations have identical statistics. The distance between the record laws can therefore be made arbitrarily small by raising $J$. No test has both worst-case errors bounded strictly below one half uniformly over this class. This comparison presumes the same restriction to the visible probe and no separate access to the heat source or its energy cost.

The [replay](robust.txt) also checks the local estimate with noncommuting terms and exact power-sum inversion for 461 lists. Those finite checks do not establish the general theorems. An internally constructed clock and temperature standard remain missing.
