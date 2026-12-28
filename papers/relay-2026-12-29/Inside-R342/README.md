# When a measurement has to keep its own time

**Daniel John Murray · Bounded Observer · R342 · 28 December 2026 · Local research draft**

[Explore the costs](index.html) · [Programme overview](Overview.md) · [Verify](Checks.md) · [Preceding study](../Inside-R341/README.md)

A qubit can reproduce a published 60-qubit phase curve if someone supplies a sequence of 60 calibrated operations. Who chooses the next operation? Who knows the experiment is over? Who keeps the answer when it is time to start again?

## Count the controller

In a fixed, reversible model one unknown phase enters once per tick. Every tick uses the same matrix. Require a particular answer curve at the earliest possible tick and an unmistakable sign of completion for either answer. The minimum size of the device under these assumptions is **121 independent complex directions** for the 60-use example. An ideal seven-qubit state space can accommodate that many directions. Implementing the required operations is a separate resource.

| What the device must do | Dimension with 60 phase uses | Result |
|---|---:|---|
| Keep a yes light dark before the deadline | 120 | Exact minimum |
| Announce completion for either answer | 121 | Exact minimum |
| Finish on schedule from either of two orthogonal starts | 122 | Exact minimum, curve specified for the first start |
| Return the unmeasured computation to its launch at tick 120 | 240 | Working construction, time optimal, least size open |
| Keep three successive answers readable, even through later phase actions | 848 | Exact minimum with the stated history rules |

[Clock theorem](Clock.md) · [Reset proof](Return.md) · [History theorem](Archive.md) · [Finite errors](Errors.md)

At the 121-dimensional minimum the device must pass through a sequence of two-dimensional stages. No such minimum device can return to its initial state at any one fixed later time for every possible phase. The 240-dimensional construction restores the initial ray and keeps no answer. Keeping a history is a different physical task.

## A way to tell the devices apart

Two designs can reproduce the same answers and keep the same histories at every scheduled check. One uses spare directions in the memory during a step. The other protects the history throughout the phase action.

For the smallest scheduled design in the 60-use example, interrupt the first tick with angle $\pi$ just after the phase acts and before the fixed advance. A test of the complete-history space must click with probability **at least 6.8476%**. The explicit design gives about 16.54%. The protected design gives zero. This [proposed test](Archive.md) needs access to those substeps. It has not been performed. A transient occupation is not a forecast of the eventual answer.

There is also a [comparison using only complete ticks](Compare.md). Run two copies for different amounts of time and measure their exchange symmetry. In the one-answer task the protected design gives a 50% probability for the antisymmetric outcome. The example minimum implementation gives 48.4441%. The test requires access to the entire state of both devices. It remains unperformed.

## What came from experiments

The preceding study [tested 273 processed measurements](../Inside-R341/Experiment.md) from [Minnella and colleagues](https://doi.org/10.1038/s41565-026-02254-6) and [Bao and colleagues](https://doi.org/10.1038/s41467-024-53140-5). It used a retrospective tolerance of three printed uncertainty bars per point. This study translates those results to conditional size bounds and tests the constructed alternatives on the same numbers. It adds no new laboratory measurements. The data do not establish the timing promises or imply either laboratory used our alternative devices.

## What the founding law contributes

The [original theorem](https://github.com/thantiklermcirony/bounded-observer/blob/0fdb27c6de50bc2a17bbd9c55c30078ebb478dbc/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean) represents admissible whole return weights $W$ by finite matrices with $D=W(1)$. This supplies a language for a size requirement in the original units. For sharp words $X,F$ representing projections, $W(X)=1$ selects a rank-one launch. If $V$ is a unitary word, the probability of finishing at a chosen time on a fresh run is

$$
W(X (V^j)^\dagger F V^j X).
$$

Zeros and ones here give the exact silence and completion tests. With a phase family of the stated form, the clock theorem bounds $W(1)$ even without specifying spatial coordinates. The [previous formal connection](../Inside-R341/Reach.lean) shows how to certify a complete set of sharp readings. This step still requires a pure launch, the chosen words, a controllable phase, sharp answers and a repeated operation. The founding law does not select those resources or the dynamics of our universe.

The strongest consequence for the larger project is practical. One can make the controller part of the calculation and find an extra reading that distinguishes otherwise matching explanations. Whether the phase source, the clock tick and the means of making that reading can arise from one physical law is still open.
