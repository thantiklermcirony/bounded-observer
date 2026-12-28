# What can an observer tell from a return?

**Daniel John Murray · Bounded Observer · R341 · 28 December 2026 · Local research draft**

[Programme overview](Overview.md) · [Phase scans](index.html) · [Halfway measurement](writer.html) · [Verification](Checks.md)

A curve measured on a sixty-qubit processor can be reproduced by a single qubit. The catch is that the single qubit needs to experience the unknown phase sixty times. Holding the number of uses fixed puts a hard limit on what the observer can infer about the machine from that curve alone.

This study asks that question in three ways. What can be deduced from the founding law? What would a perfect record cost? What do actual experimental records decide?

## 1. What the law rules out

Start with a list of mutually exclusive sharp readings covering the whole return weight and one repeatable operation. Draw a link whenever one application can connect two readings. **If every route takes at least five steps, a four-step transition is impossible.** The point is that each premise and the prediction are expressed in the original loop weights. A dimension, metric, coordinates or clock need not be chosen first.

[Reach](Reach.md) gives the derivation. [Lean](Reach.lean) checks the connection to the original one_law_iff_quantum. A path can exist while contributions along it cancel. Moreover the physical content of one step is essential. Two devices in [Waits](Waits.md) have identical ticks at one sampling period, even though one flips three bits together and the other has three separate terms. Six shorter waits with a common spectral bound separate them in the [noisy model test](waits.txt).

## 2. What it costs to leave a record

In [Speed](Speed.md), a perfect transfer that meets the time limit for a given spectral width selects the energy levels and their weights on the accessible part of the device. The sharp limit depends on how the blank was prepared. A small error can change the optimum substantially.

A further consequence predicts what happens when the transfer itself leaves a record. At the exact speed limit, the chance of being a given number of steps along the route is binomial. If a device records that number halfway through an eight-step journey, even when nobody reads its record, ideal success at the original deadline falls from 100% to **19.64%**. This is a conditional prediction in a static quantum model. [Explore it](writer.html) · [Derivation](Interruption.md) · [Formal portion](Watch.lean).

## 3. What two physical experiments actually decide

We tested 273 processed phase measurements from [two published experiments](Sources.md) against a rule allowing one unknown phase action per use and otherwise fixed controls. The [certificates](cert.txt) establish both a minimum and a working alternative at each recorded setting, allowing three of the published uncertainty bars per point. That rule is a tolerance, with no confidence level attached.

For the sixty-qubit trace, one coherent qubit with 60 fixed phase calls reproduces all 122 points with a worst deviation below 0.13 printed bars. Any device using at most 59 of those elementary calls must miss at least one point by more than 25.58 bars. This rules out a smaller phase budget in the model. Inferring the hardware size or certifying entanglement needs further information. The authors have additional experimental information beyond these curves.

[Inspect every data point](index.html) · [Read the analysis and countermodels](Experiment.md) · [Replay without the optimizer](cert.py).

## 4. A separate geometric consequence

The [web counting study](Webs.md) addresses a parallel question about a finite ensemble of triangulated spheres with a bound on every enclosing ring. A sparse sequence of explicit spheres is enough to bound the chance of tiny occupancy, even without showing fast mixing. [Lean checks the counting step](Share.lean). This is an example of how many worlds are allowed under an extra rule. It does not derive that rule or a spatial dimension.

## What remains

The formal starting point constrains which records can coexist. The calculations show how additional resources, including time, controls and prepared blanks, can trade against each other. A fundamental theory still has to explain why the same physical world supplies particular operations, stable readers, particles, clocks and geometry. [The overview](Overview.md) keeps that full question in view.
