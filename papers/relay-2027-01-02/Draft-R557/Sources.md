# What a clock inside the detector buys

The target is the probability that a fresh pair is adjacent at age 10. A reader arriving once at any specified age from 15 through 25 sees a flag intended to record that earlier event. The pair has kept moving. The guarantee concerns the marginal law of this bit. It does not establish a persistent classical history, a second undisturbed reading or a measurement at the arrival time.

## The precedents and the difference that matters

Feynman put gates on the hops of a clock, with adjoints on the return hops. Peres already engineered a clock for arrival at a definite time. The square-root couplings on a gate-labelled path have clear precedents. [Feynman, *Quantum Mechanical Computers*](https://opg.optica.org/on/abstract.cfm?uri=on-11-2-11), [Peres, *Reversible logic and quantum computers*](https://doi.org/10.1103/PhysRevA.32.3266), [Ciani, Terhal and DiVincenzo, Appendix B.1](https://arxiv.org/pdf/1812.00454#page=42).

For $N$ odd, the free clock $g\sum_i X_i$ from all zeros has binomial weight $j$ with parameter $\sin^2(gt)$. On normalized equal-weight layers the hop is $g\sqrt{(j+1)(N-j)}$. This is the hypercube reduction used in perfect state transfer. [Christandl et al., *Perfect state transfer in quantum spin networks*](https://arxiv.org/abs/quant-ph/0309131).

At $g=\pi/40$ the free wave crosses the middle at 10, reaches the opposite pole at 20 and crosses back at 30. With the contact-controlled flip $G$ on the middle link, changing basis by $G$ on the far side removes the gate from the hop and changes the pair Hamiltonian there from $H$ to $GHG$. Contact generally fails to commute with hopping. Free transfer therefore cannot certify this detector, and treating the crossing time as independent classical noise loses coherent back-action. The useful calculation is the error of the **projected flag** relative to an ideal switch. Taking the projection before bounding the error retains a cancellation around the midpoint.

## Which autonomy is supplied?

Clock-triggered measurement with a separate pointer also appears in Rogers and Jordan, who use a translating continuous clock with Hamiltonian $v\hat p$. Woods, Silva and Oppenheim analyze control and disturbance with finite clocks. Each uses a different clock model. [Rogers and Jordan, §II](https://arxiv.org/pdf/2207.14194#page=3), [Woods, Silva and Oppenheim](https://arxiv.org/abs/1607.04591).

Miyadera shows that exact absence of interaction on the prescribed inputs throughout the prior half-line together with later nontrivial interaction requires a total spectrum unbounded both ways. This finite clock has small early tails and a prepared starting age. It makes no exact switch-on claim. [Miyadera, Conditions 1–2 and Theorem 1](https://arxiv.org/pdf/1505.03707#page=5).

R474 already built records from the field itself over a window of discrete ticks. R556 supplied the pair reading time externally. Here an added clock supplies the trigger after synchronized preparation in continuous time. An arrival window, calibrated couplings, a clean bit and fresh trials remain inputs. R542 studied readiness for a different repair under additional energy restrictions. Conservation of the full static Hamiltonian alone does not establish conservation of the bare sum of pair and clock energies.

Zero size price in the pair law leaves substantial apparatus costs. The spin realization must identify the middle layer collectively. A single excitation on an engineered path needs $N+1$ sites. Its largest hop is $g(N+1)/2$, so a hop cap $\Omega$ forces the midpoint time to be at least $\pi(N+1)/(8\Omega)$. Scaling $N$ at fixed delay spends coupling strength. The contact control itself still needs a physical implementation.

## A sharper test for two moving lumps

In the exploratory ring calculation *Do lumps part?* (§§5, 7), both versions missed a proposed doubling of the whole distribution. A single long directed gap can go the long way back to a nearby lump. With the imposed pull, both gaps exceeding 20 at age 160 had reported weight rounding to zero in two runs, against about 0.26 without it. This suggests testing **both arcs** and reporting acceptance rates as well as conditional growth.

The gentle gap read there multiplies amplitudes by $A=\exp[-(d-x)^2/(4w^2)]$ and normalizes the accepted branch. A hard adjacency bit changes that instrument. A candidate replacement on a blank bit is

```math
G_A=\begin{pmatrix}\sqrt{I-A^2}&A\\ A&-\sqrt{I-A^2}\end{pmatrix}.
```

It is a Hermitian involution with acceptance probability $`\|A\psi\|^2`$. Two timed reads need separate records and an error analysis including conditioning on rare outcomes. [The two-gap study](Arcs.md) gives this extension for commuting gates on distinct records. The directed gap also requires a specified orientation and a way to identify the pair. These are proposed extensions beyond the single flag.
