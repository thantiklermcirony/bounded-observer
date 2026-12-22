[All studies](../../ORDER.md) · [Original source](../../collection/Material-Time/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# The clock is part of the experiment

**Bounded Observer · Material time · Ongoing research · 21 December 2026**  
[Try the detector](../../collection/Material-Time/index.html) · [Simultaneous limit](JointLimit.md) · [What the first test misses](Selection.md) · [Reproduce](Replay.md)

Imagine an observer trying to detect a small change in the rate of a clock. The clock is made of the same kinds of fields that the observer is studying. The measuring device nudges those fields. The starting geometry is uncertain. Can the observer still get a dependable answer?

**In this model, yes, under explicit conditions.** We obtain the clock signal, the disturbance from the register and the loss of contrast from the initial clock and geometry fluctuations in one regulated dynamics. The last chapter calculated the sourced part of the clock in isolation. The new calculation identifies when that prediction survives. It also gives a regime in which the old detector loses essentially all of its contrast.

## What has changed

The experiment uses one set of clocks and rulers to label where and when things happen. Solving the gravitational constraints in those coordinates leaves the spatial geometry, an active clock, a signal and probes as dynamical quantum variables. A two-state detector responds to the clock. Its two possible branches exert opposite forces. The overlap of those branches determines what the observer records.

The first comparison asks whether one excitation gives a different click rate from an equal mixture of zero and two. These inputs have the same average and different fluctuations. A second comparison reverses the input to test for direct pickup. The [initial proposal](../Local-Gravity/OnePort.md) predicted a first difference of 20.06 percentage points with an ideal clock. The quadratic clock gives zero in the reversal comparison by symmetry.

| Incoming variance in calibrated units | Original gap | Best gap with adjusted pulse | Sufficient independent trials per group for the revised rule |
|---:|---:|---:|---:|
| 0, ideal limit | 20.06 points | 20.06 points | 729 |
| 0.1 | 16.43 points | 17.29 points | 981 |
| 0.5 | 7.38 points | 12.45 points | 1,893 |
| 1 | 2.72 points | 9.66 points | 3,144 |
| 5 | 0.00091 points | 3.83 points | 19,976 |

[Explore the curve](../../collection/Material-Time/index.html) or [read the calculations](../../collection/Material-Time/weak.txt). The counts use four groups and a revised, conservative rule in the limiting model. The earlier 700-per-group rule used a different cutoff optimized for the ideal case. Neither figure includes calibration or the cost of constructing a receiver. **No physical trials have been run.**

## Can all the scales move at once?

[The joint-limit argument](JointLimit.md) gives one explicit path. Increase the Fourier cutoff $N$, set the expansion $H=1/N$, take $`0<x\le N^{-4096}`$ and set $`\sqrt\eta=\rho_0 H|x^2d_*|`$ with fixed positive $\rho_0$. For the specified independent preparation the register overlap approaches a finite, attenuated signal with error $O(1/N)$. The attenuation is calculated from the incoming clock and geometry. The proof uses a regularized Hamiltonian density in each local set of fields and derivatives, [uniform wave estimates](Uniform.md) and [a transfer check](../../collection/Material-Time/transfer.txt).

The exponent 4096 is deliberately very conservative. It gives a mathematical scaling path with a severe normalization and detector gain cost. It does not certify a practically usable setting or the smallest required exponent.

## Three results to challenge

1. **The initial geometry can drown out the record.** The difference between the two clocks is independent of the unknown first perturbation of the wave operator, yet its initial speed depends on the gravitational constraints. For one explicit class of independent Gaussian preparations, keeping a fixed pulse visible requires the normalized commutator scale to fall to order $x^4H^8$ or smaller. Here $x$ is the signal scale and $H$ the initial expansion in apparatus units. A correlated preparation can allow order $x^4H^6$. These powers are conditional on the preparation and the ordered limits. [Noise](Noise.md) · [Mode sums](Modes.md)
2. **One carefully chosen collective mode suffices for one prescribed reading.** The best leading preparation cost for a specified interference visibility reduces to a familiar equation for a particle on a circle. A non-Gaussian state can save about 21% over one squeezed Gaussian at 50% visibility. At 99% the saving is about 0.00042%. The cost counts excitations relative to a specified basis. It does not price physical energy or construction. [Derivation](Cost.md) · [Numerical bounds](Rotor.md)
3. **A new force can hide in every leading test.** A family of higher-power interactions preserves the original results. A control with the usual probe switch turned off separates a selected member from the baseline at higher resolution. The ability to maintain a record still leaves a choice of dynamics. [Competing laws and control](Selection.md)

## Follow the argument

| Stage | Present scope |
|---|---|
| [Solve the constraints](Reduction.md) · [Check a homogeneous sector](Sector.md) | Canonical reduction on an advancing material-time branch. Restores the rod and passive-clock forces. |
| [Propagate the response](Response.md) | The first two derivatives controlling the leading experiment converge under spatial refinement. The full nonlinear finite-amplitude flow is a harder question. |
| [Add the register](Pointer.md) · [Quantize the experiment](Quantization.md) | Weyl quantization in a finite regular chart. An interaction-picture argument gives the limiting overlap. |
| [Check time ordering](Kick.md) · [Use one worldline](Point.md) | The common phase drops out of the comparison. A label-volume variant uses a single rod and smooth time gate. |
| [Obtain visibility](Visibility.md) · [Adapt the pulse](Weak.md) | With large Gaussian incoming noise, a suitably weak binary measurement and the complete noisy scalar require the same order of copies to discriminate the two equal-mean preparations. |

## Where the result stops

The general argument takes the limits in order. The simultaneous estimate applies to the independent Gaussian preparation, the indicated local density extension and the original leading experiment. It does not justify arbitrary paths or all initial states. We have no controlled finite apparatus settings realizing the asymptotic accuracy, no fixed-quantum-scale continuum limit and no proof of complete microcausality for the regulated system. The point variant uses a metric-independent detector interaction and a supplied register.

This construction assumes Einstein gravity, a positive internal metric for the rods, a flat initial torus with dynamical geometry, specific fields, a quantum measurement rule and carefully chosen preparations. It does not derive those inputs from bounded observation. Particle and constant selection, life, subjective experience and empirical confirmation of a unified theory remain open. An important next test is to replace the conservative scales by finite, independently checkable bounds on the resources and resolution of an actual detector.

## Ten connected chapters

[1 · Clock and sky](../Clock-Sky/README.md) · [2 · Joint geometry](../Joint-Geometry/README.md) · [3 · Record law](../Record-Law/README.md) · [4 · Quantum slice](../Quantum-Slice/README.md) · [5 · Physical reader](../Physical-Reader/README.md) · [6 · Autonomous reader](../Autonomous-Reader/README.md) · [7 · Quantum trace](../Quantum-Trace/README.md) · [8 · Clock tail](../Clock-Tail/README.md) · [9 · Local gravity](../Local-Gravity/README.md) · [10 · Material time checks](Replay.md)
