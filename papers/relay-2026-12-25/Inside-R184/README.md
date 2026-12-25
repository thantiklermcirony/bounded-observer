# R184 · Can the device supply its own timing?

**Daniel John Murray · Bounded Observer · Main physics · Ongoing research**

[Try the two models](index.html) · [Reproduce the results](Checks.md) · [Lean](InsideClock.lean)

Two clocks appear unchanged individually. A coherent comparison can reveal whether reversing the order of two operations changes their joint state by a sign. R183 supplied the order controls as inputs. Here one fixed Hamiltonian carries out the comparison after launch. The observer can check an arrival flag and read a bit. Each hop acts on neighboring positions and the carried internal states.

## Start with the physics

1. [One generator](Main.md) gives the operation, its inputs and its energy account. The same carrier motion can conceal different interactions.
2. [Seven positions](Seven.md) shows two ways of reading the answer. On a calibrated energy ladder the first four energy moments and every position probability can agree while the energy spectra are disjoint. The fifth moment is the first to reveal the difference. Six positions suffice with a less restrictive energy classifier.
3. [Challenge the apparatus](Challenge.md) gives it a quantum input whose value it was never told. A controlled extra step and an undo transfer the input in the ideal model. Tests can exclude specified classical alternatives. A coherent quantum replacement can still imitate all the endpoints.
4. [Expansion](Scale.md) couples the whole energy account to one homogeneous gravitational model. The clocks can keep advancing while the carrier runs out of usable time. Omitting its energy can reverse the prediction of certain arrival.

## Follow the energy result

What is the cheapest perfect transfer in time $T$ through $L$ required steps? The answer depends on whether we limit the average, fluctuations or full range. Put $X=(K-\inf\sigma K)T/\hbar$ for the controller generator $K$.

1. [Price](Price.md) gives a counterexample to a linear mean cost and finds the sharp general infimum $`3.07422779<C<3.07422780`$ for $L\ge2$. No system attains it. A path with one state at each position has the higher infimum $\pi$.
2. [Spread](Spread.md) shows that approaching $C$ necessarily makes the relative fluctuations diverge. This tests the use of only mean energy in the gravitational model.
3. [Bandwidth](Band.md) gives the energy range required near the infimum. Its leading factor for three or more steps grows with the square of the number of steps beyond two.
4. [Rigidity](Rigidity.md) derives the joint limiting tradeoff. At the smallest possible range, every optimal sequence has the same scaled distribution of energies and phases when weighted by the second moment. In ordinary sampling the highest energy scale is seen only with probability of order $(\mathbb E X-C)^3$.

The limit is taken at fixed $L$. The calculations allow arbitrarily large finite energy scales, exact coupling control and additional states at the endpoint. The [verification guide](Checks.md) separates the 18 Lean statements, seven computational checks and written arguments.

## What remains unresolved

A local marker can supply order and a completion flag. It is still prepared and governed by specified quantum interactions. Nothing here selects those interactions from observation alone. The use of mean energy as a gravitational source and the redshift of the two energy terms are hypotheses. There are no experimental data. A priority is to replace the prescribed scale dependence by a derived physical coupling and to determine which records survive when the source itself fluctuates.
