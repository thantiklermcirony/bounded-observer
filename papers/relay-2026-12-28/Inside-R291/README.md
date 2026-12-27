# R291 · How fast can a record arrive?

Daniel John Murray · Bounded Observer research programme · 27 December 2026 UTC · Local working edition

[Interactive experiment](index.html) · [Reproduce](Checks.md) · [Lean](Record.lean) · [Dependency report](Record-log.txt)

**Moving a prepared signal and advancing a whole clock are different tasks.** A swap can be cheap for a chosen starting state. Ask it to work from every reading and internal state, and both the dimension and the energy needed can grow sharply. The distinction is visible in the observable transition table.

## Start with twelve readings

1. Order the readings by their returns. Allow a fixed Hermitian generator to couple only consecutive readings. A perfect advance preserving the internal state needs **3,456 states per reading**. Allow couplings two readings away and the minimum drops to **24**. The [dimension theorem](Cycle.md) gives the exact answer for every size and range, allowing unrestricted energy and precision. With internal gates on the links the condition applies to each multiplicity of their product.
2. Allow controls that vary during a tick, still restricted to neighbors. Give them integrated spectral width four in radians. One swap is possible. The **mean probability of advancing the entire dial by one is at most 81.71%** under uniform sampling, whatever the hidden dimension. The [interval proof and proposed test](Window.md) use just the starting and ending readings. Even 855 successes out of 1,000 independent ideal trials would challenge these premises. No device data were used.
3. The number of hidden states and the energy width answer different questions. [Five readings](nextwidth.py) give an example where counting spectral roots substantially underestimates the required width. An [even family](ledger.py) attains both minima together.

## Follow one signal

The [speed law](Width.md) obtains a step count from the first nonvanishing response of one question to another. In the finite stationary model, the best arrival probability at any deadline is a uniform polynomial approximation error squared. The earliest exact arrival and the earliest high-probability arrival can be widely separated.

In the [97-state test](Trial.md), the [supplied rounded couplings](links.csv) predict **99.9717%** arrival after 96 links. Equal energy spacing gives about **0.000135%** at the same inspection time and energy ceiling. It reaches certainty later. [Integer arithmetic](integer.py) certifies the nominal interval. The proposed 2,000-trial study includes calibration tolerances and a rejection rule.

## Pay for the reader

R290 counted calls to an unknown device. The [common-clock comparison](Apparatus.md) charges the known reader too. At eight equal-cost layers, one known reader followed by seven unknown calls gives **99.6988%** equal-prior success versus **99.4773%** for [eight unknown calls](First.md). For certainty, eight unknown calls plus fourteen known readers work from blanks. A twelve-layer construction is faster. Whether eleven layers suffice remains open.

## What connects these results

Each starts with a finite return table and adds an explicit dynamics and questions. A clock's order can come from its own successive answers. The restriction to coupling nearby answers is an extra premise. The same prime-power factors that appear in the exact identification problem now measure the size required by a clock. The proofs explain that recurrence by cyclic phases.

These are conditional results in finite unitary models. They leave open which dynamics nature supplies, which couplings an observer can implement, whether the order is spatial and how a shared relativistic geometry emerges. The tests are also predictions of conventional quantum mechanics. A physical distinction requires a further constraint on allowed dynamics. The [evidence map](Checks.md) separates paper proofs, computations and 36 selected Lean statements.
