# Reproducing chapter 13

[Guide](README.md) · [Verifier](verify.py) · [File hashes](SHA256SUMS.txt) · [Earlier checks](../Sourced-Room/Checks.md)

Extract all thirteen folders together and start in Reading-Law. The original environment used Python 3.12.14 with NumPy 2.3.5 and SciPy 1.17.0. Use a separate environment if required.

    python -m pip install numpy==2.3.5 scipy==1.17.0
    python -B verify.py

For fresh compilation put Lean 4.37.0-rc2 and compiled Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e on the search path and run

    python -B verify.py --lean

For all earlier chapters too, allow several gigabytes and run

    python -B verify.py --lean --previous

The verifier checks hashes, new local link targets, the saved axiom report, and exact printed output for eight calculations. Floating-point output can vary by platform. Compare any discrepancy with the tolerances in the source. The release check uses the freshly extracted archive for chapter 13 and byte comparison to the twelve-chapter archive for everything it carries forward. That earlier archive has SHA-256 9a624ee0a822e3ca6783f8b6172c90e27cfcea1b9c35d3b0844e3f9373fad3ea.

| Calculation | What it checks |
|---|---|
| [Bound](bound.py) · [output](bound.txt) | 660 exact rational cases of the expansion cost decomposition and sample lower bounds at five finite sizes and five allowances. Hypothetical band parameters. |
| [Local construction](local.py) · [output](local.txt) | Exact central agreement, numerical constraint convergence, two amplitudes for the nonhomogeneous optimum. |
| [Evolution](flow.py) · [output](flow.txt) | Homogeneous time evolution, constraint propagation, a zero-source comparison and a failed frozen-label approximation. |
| [Loops](returns.py) · [output](returns.txt) | Parallel transport in coordinates and recovery under two error budgets, including all 256 sign corners per example. |
| [Ruler comparison](contrast.py) · [output](contrast.txt) | Signed prediction against one-sided derivative estimates in nine simulated trajectories including three clock forces. |
| [Observer](observer.py) · [output](observer.txt) | Position correction with delay, late clock exposure and approach to the mean-energy discrimination limit. |
| [Loop size](age.py) · [output](age.txt) | Continuous inputs at six ages and two numerical precisions, compared with predicted asymptotic scaling. |
| [Two stations](relay.py) · [output](relay.txt) | Axial light travel, two remote gradient ratios and central time series in ten simulated launches, plus a rational comparison of two extra sources. |

[Reading.lean](Reading.lean) has 35 statements with [axiom reports](Reading-log.txt). Coverage includes the separator square, the optimal scalar bound given the dual inequalities, unique scalar cost minimum, stretch and curvature penalties, trace and Hessian algebra, two radial estimates, trace inversion identities, relative parameter cancellation and signed ruler test, detector inequalities, the relay stress residual and finite logarithmic error propagation. The geometric separator, metric compactness, field evolution, quantum discrimination protocol and asymptotics are mathematical arguments in the notes. **The 35 statements do not certify these arguments as a whole.** Numerical checks use floating-point trajectories without rigorous error enclosures. The previous twelve chapters supply 317 selected statements and 90 calculation replays, bringing the package to 352 and 98 respectively. These are coverage counts.

[The interactive display](index.html) uses local code only. Its control logic was exercised in a simulated document interface over 2,296 pairs of settings and six ages. It uses the rounded [age table](age.txt). Browser rendering was not visually inspected. The prior one-law source is linked in [Returns](Returns.md) for context, and is not required to run this chapter's checks.
