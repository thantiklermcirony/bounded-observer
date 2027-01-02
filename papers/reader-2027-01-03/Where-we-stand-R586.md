# What an observer can infer from one end of a system

**Bounded Observer · R586 · 2 January 2027 · Local research edition**

[Try the experiments](R586-links.html) · [All arguments and checks](Draft-R586/README.md) · [Replay log](R586-replay.txt) · [Previous edition](Where-we-stand-R585.md)

Imagine trying to find out what is inside a sealed machine with a single accessible switch. The same five notes in its response might mean five things moving together, or one thing moving at a different frequency each time you receive a new machine. A frequency plot can make the two explanations look identical.

**A third reading can tell the difference.** Take one reading, interrupt the motion with another measurement and then test for a return. Under specified conditions, the [interrupted return](Draft-R586/Three.md) reveals whether the first two readings concealed variation inside the box. The result can be used to test the very structure assumed in the last edition.

## The question that changed the experiment

In R585 two preparations of a five-switch chain were indistinguishable through four brief visits. On the fifth visit they could differ by 37.5 percentage points. Could seeing that full effect identify what was hidden?

**No.** There are 112 independent ways to change a general preparation without affecting any permitted four-visit experiment in that particular chain. Even if both preparations are stationary, four directions remain. Parity measures just one. We constructed three alternatives with exactly the same energy, all the same shorter records and the same large parity effect. Three additional sensor comparisons distinguish them. [Classification](Draft-R586/Hidden.md) · [Numerical contrasts](Draft-R586/pointer.txt)

## A complete solution for that model

A stationary preparation of this chain has 43 independent real parameters. The [reconstruction](Draft-R586/Plan.md) recovers them all from one end. It works even when the state has quantum coherence between different arrangements with equal energy.

| Visits per fresh specimen | Number of settings |
|---|---:|
| Two | 7 |
| Three | 13 |
| Four | 19 |
| Five | 4 |
| **Total** | **43** |

The count reaches two separate lower bounds. At least 43 scalar linear measurements are required, and at least four must reach beyond the fourth visit. The [exact inverse](Draft-R586/plan.txt) was verified with rational arithmetic. A local simulator then operated a single sensor on the first site, recovered a previously generated state from the 43 expectations and matched it to a trace distance below $10^{-11}$. A test of complex states caught a reversed purification order in an early run. The corrected [site calculation](Draft-R586/sensor.py) keeps that failure as a control.

Each of the 43 settings supplies a mean sign. Precise estimates can require many specimens. Stationarity, phase calibration and the dynamics have to be justified independently. The [always-on sensor](Draft-R586/Clock.md) can answer the parity question without a pulse schedule. That supplies one property of the state.

## From switches to geometry

Two further results concern systems with general interactions.

* [Is the system closed?](Draft-R586/System.md) A test asks how much of the motion of each exposed switch remains inside the observable algebra. Under full-rank preparation, ideal probabilities at two times with irrational ratio can rule out coupling to unseen degrees of freedom. A hidden clock example explains why a finite collection of observations alone can be deceptive. The finite-error guarantee is for the schedules tested.
* [How far apart are two switches?](Draft-R586/Distance.md) Rotate the intermediate controls and ask whether touching the far switch affects a return reading. The first surviving power of the waiting time is twice the fewest interaction steps. A direct link gives a square, two steps give a fourth power. [The three-switch experiment](Draft-R586/Experiment.md) predicts 0% versus 50% disagreement at the selected timing.

This is a distance measured in interactions. It gives no conversion to meters and selects no spatial dimension. It explains exactly when a particular operational notion of distance can be recovered without first drawing the apparatus in space.

## What this changes for the whole programme

Within finite quantum mechanics, we can now pose separate tests for the structure of the observed motion, the completeness of the accessible register and the hidden preparation. We can also identify explicit failures when the assumptions are removed. A [different single-switch method](Draft-R586/Thermal.md) recovered all 63 nonconstant interaction coefficients of a synthetic three-qubit system when the total dimension and bandwidth were bounded. A [change of the dynamics](Draft-R586/Sectors.md) can move the first informative visit from five to nine.

These results constrain an inference from observations to a model. They leave open why nature supplies this quantum dynamics, which interactions and constants it selects, how a spacetime with gravitational dynamics emerges and what accounts for subjective experience. The 20 Lean declarations verify supporting mathematics. The general theorems remain written arguments. All numerical data are synthetic. None of the tests distinguishes the whole programme from ordinary quantum mechanics.

A decisive next question for the geometry branch is which distances remain invariant when two observers can control different groups of switches and still exchange the same records.
