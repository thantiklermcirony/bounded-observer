# Bounded Observer · Which observation reveals a hidden law?

**Daniel John Murray · R575–R576 · 2 January 2027 · Local research edition**

[Open the interactive experiment](Observation-Lab-R576/Turn.html) · [Main derivation](Draft-R576/README.md) · [Agent 3 evidence register](Observation-Lab-R576/README.md)

Imagine two instruments that play exactly the same notes. The notes alone cannot tell you how the instruments are wired. Can you change one setting and hear the difference? For a particular pair of finite quantum systems, we can calculate exactly which setting works. We can also say how much of the wiring is recoverable.

## The experiment to try first

Open the [demonstration](Observation-Lab-R576/Turn.html) offline. In the lower panel choose **Starting model**, then **Equal spectrum**. Keep the same starting point and the same quantum memory. Both models give the same first step from the specified launch. With no phase applied they agree on every history visible through the allowed observation port. Even their full lists of frequencies, counting repetitions, coincide. They share four slow modes and the same leading wave equation.

Apply a quarter turn to the second path label on each of two ticks. Ask whether the walker has come home.

| Hidden delay | 0° | 120° | 180° |
|---|---:|---:|---:|
| Return probability | 0% | 75% | 100% |
| Number of slow modes | 4 | 4 | 8 |

The 180° setting shows the price of pushing the contrast to its limit. It breaks the four-mode condition. At the common 60° gap between zero and the nearest other phase, **75 percentage points is the largest possible difference** in the specified family. The upper panel uses a [different pair](Observation-Lab-R576/Turn.md) where only one walk preserves a separate quantum bit.

The [written classification and inverse](Observation-Lab-R576/Hidden.md) assume a known set of eight path labels, the same law at every site, a shared conserved qubit and matching complex first steps across all twists. Four complex return amplitudes then determine the remaining two-by-two unitary. Measuring these amplitudes requires a phase reference and repeated trials. A single return count cannot generally identify the hidden rule. [All 120 numerical reconstruction cases passed](Observation-Lab-R576/hidden.txt).

## Where this fits

1. [R575 measures memory](Draft-R575/README.md). For a specific five-tick instrument, the minimum number of internal classical states needed to reproduce the full record rises from two to three to four as retained coherence increases. The result assumes a fixed time-homogeneous machine.
2. [R576 constrains geometry](Draft-R576/Direction.md). Start with a finite real direction space of dimension at least two, without a supplied ruler. Assume linear Hermitian first-order propagation, two conserved record sectors, no stationary mode in any nonzero direction, at most one more slow mode than directions, and a particular straight response for one launch. The [Lean theorem](Draft-R576/Direction.lean) forces three directions and two complex modes in each sector. The bound on the total number of modes needs independent justification.
3. [The mass calculation](Draft-R576/Mass.md) asks when a phase comparison distinguishes two laws with the same ordinary return probability. The finite construction supplies a partner wave and a choice of coupling. Its strength remains free.
4. [The measurement branch](Observation-Lab-R576/README.md) asks how an observer can tell competing laws apart with specified access. The public extract retains the reviewed measurement examples, corrections and counterexamples. The [four-copy experiment](Draft-R576/Observe.md) and [gate audit](Observation-Lab-R576/Frame.md) give separate checks on what a readout can establish.

## What to attack next

The most consequential open step is to derive or test what limits the **total** number of slow modes. If hidden modes can be present without changing ordinary observations, counting only the modes we can see is insufficient. The next experiment should also establish how an observer inside the system could implement the phase setting, and how much preparation or detector error could imitate the response. The circuit task and the question of physical access are separate.

This edition establishes conditional mathematical results. There is no quantum hardware measurement here. A programmed circuit can test the implementation. Identifying a law of nature requires an independently selected physical system and evidence that the assumptions apply. A common derivation of dynamics, gravity, particle content, life and experience remains open.

## Check the work

[Five-tick replay](R575-replay.txt) · [R576 replay](R576-replay.txt) · [Measurement replay](R576-lab-replay.txt)

R576 replayed 14 calculation scripts and checked 43 Lean declarations across five files. The measurement branch replayed five additional scripts. The classification of hidden dynamics is a written proof supported by matrix tests. The Lean checks cover the named formal statements only. Each study folder includes a SHA-256 manifest. Extract the archive before opening local links. AI assisted with drafting, code and checking.
