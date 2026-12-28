# How to tell two worlds apart

**Daniel John Murray · The Bounded Observer · R320–R322 · 28 December 2026 · Working studies for review**

[Experiment 1](Inside-R320/index.html) · [Four directions](Inside-R321/Rays.md) · [Experiment 2](Inside-R322/index.html) · [Public programme through R308](https://github.com/thantiklermcirony/bounded-observer/blob/065563740ce7f47e6f6043f13812611d0a21fc14/docs/programme-overview.md)

Imagine that every time a clock ticks, an observer can read the entire state of the apparatus, remember what they learned, change the next experiment and start again. Is that enough to discover the underlying law?

In one precise example, **no number of such trials can distinguish two laws**. Yet the same person, with the same clock, could identify the correct law in a single ideal trial by applying a smaller change. The calculation shows how finely the answer depends on the physical operations open to that observer.

## Three ways of changing the question

| What an observer changes | What the model predicts | What must be controlled |
| --- | --- | --- |
| [Reorder 32 clock layers](R320.md) | A particular detector's static discrepancy goes from zero to 0.0452522. In the new order every detector has a strictly positive discrepancy. | The rate list, radius, positive sampling, shared first moment and the same detector across two field orientations. |
| [Compare four directions](R321.md) | Twelve readings give 3 for the forward lattice and 4 for a linear phase normal on a six-site side. A common change of basis cannot erase this. | The four labels are linked by phase addition. Recalibrating each wavelength separately can erase the difference. |
| [Change the observation time or applied squeeze](R322.md) | Two systems with opposite signs of a calibrated energy change have identical full-tick gates. A half tick or one smaller amplitude makes the outputs orthogonal for a suitable coherent preparation. | A common input, fixed access at tick boundaries, a specified amplitude family and no independent measurement of the switching energy. |

These are controlled mathematical systems. The values are predictions within them. None of the numerical values above is an observed property of the universe.

## What has become precise

For a protocol $a$, write $p_i(r\mid a)$ for the chance of record $r$ in model $i$. Once the allowed set $\mathcal A$ has been specified, a natural comparison is
$$
 D_\mathcal A=\sup_{a\in\mathcal A}\tfrac12\sum_r |p_1(r\mid a)-p_2(r\mid a)|.
$$
The best probability of choosing correctly with equal priors is $(1+D_\mathcal A)/2$. Take the larger of the two probabilities at each possible record and sum with prior one half. Repeated trials and shared records can be part of a protocol when permitted.

The [clock example](Inside-R322/Alias.md) realizes both endpoints. For its original tick operations the distance is exactly zero, even with arbitrary common controls at those boundaries. It reaches one when the observer can prepare the stated coherent input and make one extra comparison. The number of field channels, the bond dimension and the laws have stayed fixed.

The [energy calculation](Inside-R322/Reserve.md) also identifies a limitation of counting possible states. An available state can cost nothing while it is empty and still change the response to deformation. A separate [change of a cubical boundary](Inside-R322/Move.md) preserves every global cell count and the number of positive photon modes but changes the photon ground energy. One pair of arrangements even agrees on the first five spectral moments. Neither observation fixes the sign of gravity.

## Where this leaves the main problem

If a world is to explain its own observers, the set $\mathcal A$ must eventually come from the same physical law. In these studies the experimenter still supplies the clocks, reference phases, readout, switching method and measurement budget. Those supplied operations need a physical account.

A particularly sharp next test is to implement the change of squeeze by an internal quantum register, give it a finite energy supply and return it to a reusable state. Can a device that preserves total energy acquire a distinguishing record while making the switching work and reset cost identical in the two models? If the only apparent difference escapes into the actuator, does reading it require an additional time or phase reference? The example identifies exactly where to ask these questions.

## Verification

The three studies contain 51 Lean statements in three files. They cover the qualitative separation of sampled responses, the cross ratio, the finite polynomial obstruction, counting identities and parts of the energy and phase argument. The model reductions, time and spectral estimates and numerical enclosures carry their own assumptions. They require independent review.

[Reproduce R320](Inside-R320/Checks.md) · [Reproduce R321](Inside-R321/Checks.md) · [Reproduce R322](Inside-R322/Checks.md)
