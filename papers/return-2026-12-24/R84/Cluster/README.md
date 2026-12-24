# What distinguishes a shared system from two independent ones?

[Overview](../README.md) · [Same frequency comparison](../Probe/README.md) · [Pair rule](../Pair/README.md) · [Exact 64-state check](check.py) · [Output](results.txt) · [Lean](Cluster.lean) · [Proof log](Lean-log.txt)

**Two sets of spins can have no direct spin link and still influence each other through the coordinate that moves them.** The same curvature that separates the two equal gaps in Probe lets us test this by observing only one pair. We get an explicit contradiction to using a single common separation coordinate for devices required to be independent.

## An experiment with no entangled preparations

Take three disjoint pairs sharing the same half-line and launch as [Escape](../Escape/README.md). The angular operator is

$$
M=6T_{12}+6T_{34}+12T_{56}.
$$

Prepare 12 up-down and 56 up-up. Randomize between two preparations of 34. Keep initial motion identical and independent of that setting. Read **only spins 1 and 2**, along z, and count the reversed result down-up. No final measurement on 34 or 56 is needed.

| Preparation on 34 | Limiting flip probability on 12 with shared motion |
|---|---:|
| Up-up | 0.73038546 |
| Up-down | 0.80375654 |
| Singlet, an optional stronger comparison | 0.87712762 |

All rows here are predictions. For a product evolution of the devices, or one mixture of such evolutions with common randomness independent of the setting, changing only the second device cannot affect the unconditioned local rate. The first two rows must then agree. They also agree under any prescribed common scalar drive multiplying this $M$, with matched timing distributions. The three pairs commute at fixed drive, so the spin propagator factors at each drive value. No conditioning on the state of 34 is allowed.

**Derivation.** The receiver's up-down has equal singlet and zero-magnetization triplet amplitudes. Its reversed answer detects their relative phase. Pair 56 contributes a constant angular weight 12. If pair 34 is a singlet, the receiver compares 12 and 18. If pair 34 is a triplet, it compares 18 and 24. Writing $p(b)$ for the limiting flip rate,

$$
p(b)=\frac{1-\cos[\pi(\sqrt{b+6+1/4}-\sqrt{b+1/4})]}2.
$$

An up-down control has equal singlet and triplet weights, and these components are orthogonal after tracing out 34. Its flip rate is the arithmetic mean. The [full matrix check](check.py) confirms this at the operator level. Unlike a global spin-independent constant in a fixed-duration unitary, the bias on 56 changes the radial force. One must include it in the model.

The same two active gaps also occur for two disjoint copies of the [six-term writer](../Pair/README.md) placed under a single radial coordinate. Each has eigenstates at 6 and 12, the double singlet and fully aligned spins. The two-copy sums are 12, 18 and 24. A coherent superposition of these eigenstates on one device would be a more demanding way to test the same principle.

## Finite test and a failure mode

At $T=1024$ with a single inspection at $t\ge T$, the [two-mode error bounds](../Probe/README.md) imply that the singlet-control difference is above 0.138. The difference for the two fully product inputs is above **0.069**. For this last inference use matched read-time distributions in the two groups, so the common triplet response cancels under subtraction.

Any single input-independent rate must therefore miss at least one of these two predictions by more than 0.0345.

Use 4,000 independent trials for each product input with a preregistered threshold 0.0345. For a difference of two independent rates with $n$ shots per group, either one-sided classification error is bounded by $`\exp(-n\,0.0345^2)`$, below 1% at this design point. The singlet versus up-up version uses threshold 0.069 with 1,000 trials per group. These bounds exclude apparatus errors. Per-rate uncertainty in systematic biases of $\epsilon$ reduces each margin by $2\epsilon$. Background coupling, changing launch conditions or setting-dependent sample loss can counterfeit an effect. A nonzero result alone cannot identify the Hamiltonian. No claim of action at a distance follows. Shared motion is a physical path of influence.

## The general constraint

For a spin operation with phases $e^{-i\pi F(M)}$, suppose two devices can each offer a zero increment and an arbitrary nonnegative increment $x,y$ above a fixed background $b$. Require their combined scattering phase to factor up to a common phase for every choice. The 2-by-2 array of four phases then has zero determinant, so

$$
f(x+y)-f(x)-f(y)\in 2\mathbb Z,\qquad f(x)=F(b+x)-F(b).
$$

A continuous real lift has no nonzero defect. For fixed $y$, changing $x$ continuously from zero to a point of nonzero defect would have to pass through absolute defect one, which is excluded. The additive law on the positive half-line follows. Extending $f$ oddly and using continuity gives $f(x)=xf(1)$. Conversely an affine phase factors. [Cluster.phase_linear](Cluster.lean) uses the existing [R82 classification](../../R82/Bridge/Bridge.lean) to prove this last implication from the gap condition. This classification concerns a continuum of increments. A finite set with accidental phase wraps need not determine an affine function.

The square-root phase is strictly concave and fails the test. Even on the three specific levels in the table it fails by a directly predicted amount. Thus a nontrivial common radial coordinate cannot serve as a universal clock for independent laboratories. Distinct coordinates for disconnected devices restore tensor factorization if their Hamiltonians sum and the propagator splits. What physical dynamics determine when two devices acquire or lose a common coordinate is still open.
