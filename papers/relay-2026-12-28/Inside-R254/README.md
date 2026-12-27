# A triangle and one clock

**Daniel John Murray · The Bounded Observer · R254 · 27 December 2026 UTC · Research draft**

[Try it](index.html) · [Main theorem](Triangle.md) · [Critical proof step](Pair.md) · [Checks](Checks.md) · [Inventory](SHA256SUMS.txt)

Two signals leave the same clock, race round a triangle in opposite directions and return. Does one arrive first? One stationary laboratory can find perfect ties for every triangle in a world with a decidedly non-round signal cone.

**In three spatial dimensions, repeat those ties in two further laboratories moving slowly in independent directions. The common fastest signal cone is forced to have Lorentz geometry.** The starting point is an affine translation space with a convex cone of attainable displacements, parallel relay lines and additive earliest arrivals. No spatial ruler, angle, physical boost law or equality of clock rates is supplied. The tests require all triangle shapes in each motion. Each comparison uses one local clock.

This is a conditional derivation of the shape of a cone. Why observers can perform those tests, why they should find ties, why there are three spatial directions, and why all of nature should obey one dynamics are open questions.

## What to check first

| Question | Finding | Where |
| --- | --- | --- |
| Why are two motions special? | The two reflections obtained from moving triangles generate arbitrarily small changes, which yield continuous boosts. One line of motions leaves a nonquadratic rival. | [Proof](Pair.md) and [sharpness](Triangle.md) |
| Does everyone have to use the same cone? | Separately measuring the two carriers can miss a difference. Swapping carriers on the outward and return legs leaves just one possible transverse coefficient after the stated comparisons. One further echo determines it. | [Shared geometry](Shared.md) |
| What does the observer physically keep? | Two finite laboratories exchange corrected bits and compare clocks in a reversible simulation. They distinguish a pair of carrier speeds. Port delays can conceal the difference. | [Record model](Rails.md) |
| Can a finite observer establish exact roundness? | An explicit rival matches 144 leg times. A quantitative bound connects approximate reversals to approximate quadratic form. | [Finite derivation](Finite.md) |
| Can we test a proposed form more economically? | A cube survey gives upper and lower bounds in every direction. In three spatial dimensions the worst possible remaining discrepancy at perfect precision scales inversely with the number of sampled directions. | [Survey and obstruction](Cover.md) |

The earlier [R225 sign theorem](https://github.com/thantiklermcirony/bounded-observer/tree/e7bde25d3a1c12d7f879b53a19da8494da3028f5/papers/relay-2026-12-26/Inside-R225) concerned a response and its Fourier support. This argument works with return times, avoiding the infinite-spectral-weight issue in [R245](https://github.com/thantiklermcirony/bounded-observer/tree/e7bde25d3a1c12d7f879b53a19da8494da3028f5/papers/relay-2026-12-27/Inside-R245). The resulting statement about reachability is weaker than full symmetry of the spectrum.

The main proof is on paper. [24 Lean statements](Record.lean) check selected steps. The calculations are synthetic. Independent expert review and a physical test remain outstanding.
