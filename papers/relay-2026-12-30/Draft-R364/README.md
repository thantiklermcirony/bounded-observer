# Can one record force an interaction?

**Bounded Observer · R364 · Daniel John Murray · 29 December 2026 · Local research draft**

[Interactive study](index.html) · [Whole programme](../Where-we-stand-R364.md) · [R363](../Draft-R363/README.md) · [Reproduce](verify.py)

Imagine two dials. Each spends half the time at zero. Read them together in order and something surprising can happen. The labels can belong to two separate parts, yet the observed motion can require those parts to interact under every allowed division. An alternative sequence with the very same individual counts can rule out the division itself.

That distinction is the main result of this study. Its scope is a finite source with at most eight internal dimensions, one repeated unitary, a complete sharp reading that retains the projected state, a fixed interface and no hidden timing input. The calculation explores particular records. It does not establish a property of arbitrary physical observers.

## Read in this order

| Question | Result | Basis |
|---|---|---|
| [Can you test a division from one recording?](Protocol.md) | Nine readings fix a pattern. The next 96 transitions test it. An exact pass with the wrong rank table has conditional probability below 458 per billion. | Direct return-weight inequalities in Lean, written link to observed trials |
| [What does that motion cost?](Interaction.md) | For A the sharp confirmation probability with zero interaction is about $3.59\cdot10^{-24}$. Certain production requires an interaction angle of at least $\pi/4$ and an eight-dimensional example attains it. | Written operator proof and example, scalar optimum in Lean |
| [What if the generator is constant?](Static.md) | The minimum cost for perfect A with one constant generator lies between $\pi/4+10^{-5}$ and 1.40214. Its exact value is open. | Written uniform exclusion, explicit generator and conservative stability estimate |
| [Can a wrong division imitate the result?](Adversary.md) | The sharp common wrong-division probability given training is $(4/27)^{12}$. A reaches it. B has a tighter upper bound and an unresolved optimum. | Written argument plus integer certificate for the stronger B estimate |
| [Does a successful path make a fair reference?](Calibration.md) | A certain lap fixes the tick up to basis and phase. Near certainty gives different error rates with and without intermediate readings. Twelve laps need not give a useful calibration bound. | Written proof, analytic examples and numerical worst-case checks |
| [Who holds the record?](Reader.md) | A finite time-independent device can perform the trial and score it. A differently wired clock can supply the answer. | Constructed model and exhaustive small checks |
| [Can a gravity calculation distinguish two causes?](Response.md) | A separate spectral design loses one distinction exactly. Correlated responses can reproduce a full signal despite a nonzero extra term. | New conditional analysis and constructed example |

**A necessary caution.** The small probabilities are worst-case rates of a specified false report conditional on a training pattern under specified rival classes. They give no odds that the Bounded Observer programme is true. The confidence statements presume the interface. It cannot certify its own isolation from these records alone. The same example admits a classical simulation of the tested readings. No laboratory data or outside review are claimed.

## Reproduce

Use an intact extracted package with the parent overview and R363 companion directories. Use Python 3.11 or later with assertions enabled.

~~~sh
python -B verify.py
python -B verify.py --numeric
python -B verify.py --numeric --lean PATH_TO_BUILT_FORMAL_PROJECT
~~~

The default checks [hashes](SHA256SUMS.txt), local Markdown links and logged axiom declarations, then replays the [tape scorer](trial.py), [interaction curve](interaction.py), [reader](reader.py) and [integer certificate](adversary.py). The certificate checks 2,079,781 boxes with integer inequalities. The numeric option adds the [reference](reference364.py), [response](response.py) and [constant-generator](static_check.py) checks with NumPy. Tested on Python 3.11.9 and NumPy 2.3.3.

For a fresh Lean replay use the [pinned formal project](https://github.com/thantiklermcirony/bounded-observer/tree/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/papers/one-law-2026-12-17/formal) with Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. In that trusted project first build InsideKernel.Law with Lake. The verifier checks the 29 pinned kernel sources and uses the existing build, then recompiles all three new modules to a temporary directory with warnings treated as errors. The reports list only propext, Classical.choice and Quot.sound.

* [Cycle.lean](Cycle.lean) and [15 declarations](Cycle-log.txt) cover capacities, products and conditioning.
* [Exchange.lean](Exchange.lean) and [10 declarations](Exchange-log.txt) derive a direct capacity from the founding positivity law and prove a conditional survival bound.
* [Action.lean](Action.lean) and [11 declarations](Action-log.txt) optimize the scalar expressions supplied by the interaction proof.

The written parts include the physical interpretation, operator bounds, the sharp example and the comparison of constant and varying generators. An axiom log for the supporting lemmas does not formalize those parts.

To score a synthetic example from the shell, use

~~~sh
python -c "print('00112233'*13+'0')" | python -B trial.py --file -
~~~

For a real attempt use a predeclared rule, trusted interface and all 105 joint labels. Preserve inconclusive attempts. The scorer displays both rules for inspection.
