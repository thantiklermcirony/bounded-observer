# R393 · How much of a law can a bounded observer test?

**Daniel John Murray · 29 December 2026 · Local research edition**

[Whole programme](../Where-we-stand-R393.md) · [Main theorem](Inside.md) · [Local readings](Layers.md) · [Observer resources](Access.md) · [Proposed experiment](Challenge.md) · [Previous study](../Draft-R392/README.md)

[R392](../Draft-R392/Scale.md) found that the cheapest calibration at a specified instantaneous rate could leave a large collection of clocks almost motionless at finite delays. Here the clocks have to give the right answers **between ticks**. This changes the problem. A device can now be readable throughout the interval and still have a very different energy distribution on states the observer almost never reaches.

## Main result in one line

In several distinct models the leading minimum initial free energy per clock, in thermal units, is the same function

$$
 R_G(b)=\max_{0\le q\le1,\ I(q)\le b}(Gq-I(q)).
$$

Here $G$ is half-frequency times inverse temperature, in units with $\hbar=1$. The function $I(q)$ measures how rare a sign imbalance of fraction $q$ is for independent fair signs. It is the relative entropy of a coin of bias $q$ against the fair coin, in nats. The available observations decide which imbalances can be tested. The underlying count also sets the entropy cost of physically charging a register.

| What the observer can establish | Meaning of $b$ | Key assumption |
|---|---|---|
| [Agreement against all allowed autonomous readers](Inside.md) | Logarithm of total reader dimension divided by clock count | Fixed interaction norm bound, unbounded but subexponential deadline, no new supplies |
| [Highest net energy transfer to a real record](Pointer.md) | Cap on log excited multiplicity per clock | Tracial qubits, no bath, engineered resonances. Here the formula is a maximum output. |
| [Correct average local rotation throughout a window](Layers.md) | Exponential rate of decreasing population error | Common repeatable calibration and exact compatibility of separate labels |
| [Local rotation with imperfect compatibility](Infer.md) | Smaller of the rotation and compatibility error exponents | The same calibration, measured outer disagreements |
| [Agreement against every allowed experiment](Access.md) | $\log(D_n M_n)/n$ for blank workspace dimension $D_n$ and $M_n$ calls | Same tracial source space, arbitrary reversible control, no fresh entropy outlets |

The results concern limits of sequences of finite devices. At $G=1$ the full independent price of about 0.43378 nats per clock is forced once $b$ reaches roughly 0.47293 **bits** per clock after unit conversion. There are different microscopic dynamics at equal leading price.

## Which question to read next

1. **What can a fixed reader establish?** [Inside](Inside.md) proves the main result, including the converse against all allowed readers. [Pointer](Pointer.md) proves the physical energy certificate and gives a 33-state design.
2. **What happens when the observer can change the experiment?** [Access](Access.md) proves the sharp price for a memory-limited observer who can run coherent tests. A finite example has an exact tradeoff between blank bits and calls.
3. **Can a single statistic rule out many alternatives?** [Challenge](Challenge.md) derives a test of a thermal price using a reversible intervention. It retains a zero-price model that can fool a fixed digital schedule when the full energy span is unbounded.
4. **Are there really separate clocks?** [Infer](Infer.md) proves sharp information and factor bounds at different levels of compatibility. Section 7 extends the main theorem to imperfect separation and gives a matching energy-span bound.
5. **What additional physics would change the law?** [Local](Local.md) replaces arbitrary many-body terms with a fixed interaction order and restricts hidden couplings. The necessary accuracy changes from exponential to polynomial. Section 3 gives an exact finite two-body price with supplied rates under more general hidden couplings.
6. **Who pays for the clock and record?** [Reader](Reader.md) prices an autonomous reader and a family of source drifts jointly. Universal quantum inputs and product inputs require different resources at high precision. It retains a failed small-clock design.

The papers have different interfaces. The price in [Reader](Reader.md) cannot be added to [Layers](Layers.md) as though both had the same reference Hamiltonian. No one construction realizes all the controls required in this edition. That is a central open problem.

## What is checked

| Calculation | Output |
|---|---|
| [Autonomous indistinguishability](inside.py) | [Checks](inside.txt) |
| [Charged record, general certificate and thermal supply](pointer.py) | [Checks](pointer.txt) |
| [Nonstationary sign layers and large systems](layers.py) | [Checks](layers.txt) |
| [Reversible discrimination and compression](access.py) | [Checks](access.txt) |
| [Thermal rejection and the false pass](challenge.py) | [Checks](challenge.txt) |
| [Entropy, pair overlaps and approximate separation](infer.py) | [Checks](infer.txt) |
| [Fixed order, energy span and later responses](local.py) | [Checks](local.txt) |
| [Autonomous reader bounds and simulation](reader.py) | [Checks](reader.txt) |

The four Lean modules check **22 named supporting statements**.

- [Pointer.lean](Pointer.lean) proves the finite certificate from the energy and entropy premises, a bound for many copies, rate identities, accumulation of inspection errors and the conditional detection ceiling. [Dependencies](Pointer-log.txt)
- [Access.lean](Access.lean) proves the composition and rank bound for a sequence of linear maps and the dimension bound for any subspace whose nonzero vectors are all distinguished by an event. [Dependencies](Access-log.txt)
- [Layers.lean](Layers.lean) proves propagation of adjacent complex discrepancies, the finite expectation estimate and the exponential tangent bound used in the likelihood argument. [Dependencies](Layers-log.txt)
- [Challenge.lean](Challenge.lean) proves the exponential weight and filter inequalities for finite arrays given the indicated inputs, the rational timing bounds and the integer thresholds given the exceptional rank. [Dependencies](Challenge-log.txt)

The reductions to those statements, quantum operator proofs, full optimality results, constructions, limits and observational interpretation remain written mathematics. All calculations here are synthetic. Independent review and physical testing remain outstanding.

## Replay

Extract the complete archive and retain the sibling folders. The checked environment uses Python 3.11.9 with NumPy 2.3.3 and SciPy 1.16.2. For the last option see the [formal environment](../Draft-R383/README.md). From Draft-R393 run

~~~text
python -B verify.py
python -B verify.py --numeric
python -B verify.py --numeric --lean PATH_TO_FORMAL
~~~

The [verifier](verify.py) checks the [manifest](SHA256SUMS.txt), relative links, named reports and standard dependencies. The numerical option reruns eight scripts. The Lean option checks the pinned environment and compiles the four modules afresh in a temporary directory with warnings as errors. The new modules use Mathlib directly. The historical kernel digest checks environment identity.
