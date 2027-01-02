"""Refresh marked reading panels after importing the release and rebuilding proofs.

    python site/build_observation.py
    python site/build_observation.py --check
    python site/build_observation.py --profile ../profile/README.md

The optional profile is a separate repository. No network access or Git operations.
"""
import argparse
import posixpath
import runpy
import json
from pathlib import Path
import re
import sys

sys.dont_write_bytecode = True
import discovery as d
import observation as obs
import holding as saved
import signals140 as signal
import relay327 as records327
import relay334 as records334
import relay363 as records363

START = '<!-- observation:begin -->'
END = '<!-- observation:end -->'


def signal_panel(profile, count327, count334, count363):
    base=d.PAGE_OF if profile else ''
    read=base+signal.READ
    site=d.BASE
    figure=(d.RAW if profile else '')+'site/media/r140-record.svg'
    relay=base+'papers/relay-2026-12-25/'
    waves=base+'papers/relay-2026-12-26/'
    latest=base+'papers/relay-2026-12-27/'
    reader=base+'papers/relay-2026-12-28/'
    shared=base+records327.ROOT
    questions=base+records334.ROOT
    current=base+records363.ROOT
    new=base+'papers/relay-2026-12-28b/'
    image=(d.RAW if profile else '')+'site/media/r308-timing.svg'
    text=f"""## How could you tell whether you and I see the same world?

**The goal is to explain the world and the observers it contains from one mathematical starting point.** Every clock, memory and measuring instrument must be possible under the laws it helps us discover. The programme asks which features of reality follow from that requirement and where an extra physical assumption still enters.

[**The whole programme in one guide**]({base}docs/programme-overview.md) · [The starting law]({base}papers/one-law-2026-12-17/formal/InsideKernel/Law.lean#L257) · [Assumptions]({base}docs/assumptions.md) · [Claims and failures]({base}docs/claims.md)

## R451 · Can one detector leave a record for another?

A signal changes twice and ends where it started. Can a second observer still find out that it changed? We built a mathematical model in which one detector activates another through a fixed interaction. The record lasts for a finite interval. We also found a design in which repeated checks can create a false alarm.

[**Read the result**]({base}papers/relay-2026-12-30b/Where-we-stand-R451.md) · [Two detectors]({base}papers/relay-2026-12-30b/Draft-R451/Relay.md) · [Failure case]({base}papers/relay-2026-12-30b/Draft-R451/Revival.md) · [Proof guide]({base}proofs/relay412.md) · [R412–R451 in order]({site}records.html#records412)

## How can a small error hide a large one?

A simulation reports how many runs are still going after each visit. Every answer is within **1.5625 percentage points** of the correct probability. Ask whether the first warning came at visit 3, 5, 7, 9, 10 or 12 and the error jumps to **11.04 points**. We found the strongest question for this example and checked all 4,096 input sequences.

[**Reproduce the test**]({base}branches/computing/Warning.md) · [Exact code]({base}branches/computing/warning.py) · [Software proposals and evidence]({base}branches/computing/README.md)

**R444 · Now count the observer too.** A reversible device has to imitate fresh noise inside a finite laboratory. How much memory must the device have? How much randomness must already be there? In one model, starting mixed can halve the required memory rate. The written proof gives both limits for complete phase loss and a permanent warning. [22 Lean statements]({base}proofs/relay412.md) check its finite counting and entropy steps. The experiment remains a model.

[**Change the memory and accuracy**]({site}records/Draft-R444/index.html) · [Why the timing matters]({site}records/Draft-R442/index.html) · [R444 in plain language]({base}papers/relay-2026-12-30b/Where-we-stand-R451.md) · [Two-visit prediction]({base}papers/relay-2026-12-30b/Draft-R444/Probe.md) · [Proof and assumptions]({base}papers/relay-2026-12-30b/Draft-R444/Main.md)

## Can a finite observer tell fresh noise from a repeating list?

One device makes a new random choice each time. The other reads a circular list. In a 17-visit simulation, the largest difference in event probability across the allowed two-path comparisons is **5.22 percentage points**. An observer keeping the entire sequence can expose a **98.68-point difference** on the same devices.

**R439 · The cost of keeping the option to ask a different question.** We derive how the necessary private memory changes with the observer's storage, the initial state and the required precision in two quantum models. These are written proofs for review, with [34 component results in Lean]({base}proofs/relay412.md) and seven reproducible calculations. The [computing branch]({base}branches/computing/README.md) applies the same question to software. Which differences between histories could change a future answer?

[**Change the observer**]({site}records/Draft-R439/index.html) · [Start here]({base}papers/relay-2026-12-30b/Where-we-stand-R439.md) · [See the numbers]({base}branches/computing/PathTest.md) · [The precision theorem]({base}papers/relay-2026-12-30b/Draft-R439/Precision.md) · [Keeping a record]({base}papers/relay-2026-12-30b/Draft-R438/README.md)

## Could a wrong law pass every test you run?

A clock makes an extra turn each minute. Check it on the minute and it always looks right. Check halfway through and the hands point the other way.

**R437 · We can identify exactly where two laws remain indistinguishable under specified operations.** The [first formal proof]({base}papers/relay-2026-12-30b/Draft-R437/Sector.lean) starts from the programme's return law. The physical application adds a finite quantum system, a reference and a shared clock. It leaves the hidden state in place between visits.

In one example a check at the midpoint catches a wrong prediction with certainty. A random wait catches it only 1% of the time. Even after 100 visits the chance of missing the difference is **36.6%**. The mathematics explains which part can eventually be detected. The example is a calculation with a particular hidden state. The laboratory assumptions and the full physical interpretation still need testing.

[**Move the clock**]({site}records/Draft-R437/index.html) · [What this means]({base}papers/relay-2026-12-30b/Where-we-stand-R437.md) · [The shared clock]({base}papers/relay-2026-12-30b/Draft-R437/Bell.md) · [The example]({base}papers/relay-2026-12-30b/Draft-R437/Peak.md) · [One continuing system]({site}records/Draft-R436/index.html)

## How much order does it take to catch a wrong prediction?

**R435 · The answer can fit in one bit. What has to be prepared before that answer can be trusted?** Imagine an instrument that never signals a mistake when the proposed law is exactly right. For every law wrong by more than a specified tolerance it must signal with at least 95% probability, whenever you look within an agreed interval.

In a finite quantum model, the minimum initial order approaches **4.32 bits** as that interval grows. Halving the allowed miss probability costs one extra bit in this limit. The proof bounds all initial states, then constructs detectors that approach the bound by sharing one check across their parts.

Initial order measures the entropy deficit relative to complete randomness. A worked example near the limit uses **10,570,920 replicas**. The model assumes controlled interactions, independently evolving replicas and a collective readout. The origin and cost of supplying those resources remain open. This is a mathematical result for review.

[**Try a detector at its blind time**]({site}records/Draft-R434/index.html) · [Plain-language overview]({base}papers/relay-2026-12-30b/Where-we-stand-R435.md) · [Proof]({base}papers/relay-2026-12-30b/Draft-R435/Window.md) · [Construction and cost]({base}papers/relay-2026-12-30b/Draft-R435/Label.md) · [Computing]({base}branches/computing/README.md)

## Could a hidden interaction change the prediction?

**R431 · Two laws for three spins agree on every one-spin reading through second order.** Even the largest coupling entry in the laboratory axes matches on every link. Change which direction you measure and the two laws give **29 versus 20**.

There is a general test. Start with a proposed law built from individual fields and pair interactions. Alongside the initial rates and curvatures of the one-spin responses, at most **two chosen joint coefficients per link** suffice to certify its motion on the observed spins. The rival can involve any number of those spins and an arbitrary finite hidden system. The proof assumes a static Hamiltonian, calibrated qubits and time, normalized trace and exact derivatives.

In a separate example one well-chosen measurement reveals a change over 4,000 times larger than either of two poorly placed measurements. These are model calculations. The same question guides the computing work. Which difference must a test preserve to prevent a wrong answer later?

[**Read the argument**]({base}papers/relay-2026-12-30b/Where-we-stand-R431.md) · [The triangle]({base}papers/relay-2026-12-30b/Draft-R431/Triangle.md) · [Loops]({base}papers/relay-2026-12-30b/Draft-R431/Directions.md) · [All ranks]({base}papers/relay-2026-12-30b/Draft-R431/Universal.md) · [Errors and sensitivity]({base}papers/relay-2026-12-30b/Draft-R431/Tolerances.md) · [Computing]({base}branches/computing/README.md)

## Can you discover the parts without a diagram?

**R427 · A line and a star can explain exactly the same motion.** Even a complete record of what happens when you use ten tested switches can leave the two diagrams tied. One more question separates them. Can a particular two-step effect be produced in one elementary step?

For a finite quantum system, suppose the available operations span every matrix on each allowed group of parts. A table of complex returns from sequences up to **three operations** then reveals the distinguishable parts and which groups can act together. **Four** can be necessary to check that assumption. In one example all 343 shorter comparisons agree and a fourth-order return changes from +1 to −1.

This gives an experiment to try. Freeze a prediction, compare it with the actual motion at varied times and record which parts fail to return. The calculations use generated systems. The elementary operations and clock still need physical calibration.

[**Read the argument**]({base}papers/relay-2026-12-30b/Where-we-stand-R427.md) · [The line and star]({base}papers/relay-2026-12-30b/Draft-R427/Choice.md) · [Three operations]({base}papers/relay-2026-12-30b/Draft-R427/Jacobi.md) · [Why a fourth matters]({base}papers/relay-2026-12-30b/Draft-R427/Normalizer.md) · [Test the motion]({base}papers/relay-2026-12-30b/Draft-R427/Echo.md) · [The same question in software]({base}branches/computing/README.md)

## How much of the world fits in one bit?

**R423 · Mark the fifth particle in a line. Flip a light whenever it crosses a gate, in either direction.** If the particles cannot pass one another and start on the near side, the light answers “are at least five on the far side?” The preparation stores the question. The light carries the answer.

A signal on a single qubit changes how readily particles cross. In this finite quantum model the time needed to deliver a reliable answer grows as distance along the interactions plus the logarithm of inverse error. The same order suffices for any finite sequence of ideal reads in the promised interval. A separate calculation bounds the error below 1% for **one** visit to a 105-position line throughout two continuous signal bands and a full time window. These are mathematical results under stated assumptions. The device has yet to be built.

[**What the result means**]({base}papers/relay-2026-12-30b/Where-we-stand-R423.md) · [The time bound]({base}papers/relay-2026-12-30b/Draft-R423/Flow.md) · [Check the 105 positions]({base}papers/relay-2026-12-30b/Draft-R423/Certificate.md) · [Several readers]({base}papers/relay-2026-12-30b/Draft-R423/Readers.md) · [What software must remember]({base}branches/computing/README.md)

## Can an answer survive a late arrival?

**R421 · A clock hand can point north for an instant. A record has to say “north” when the next person gets there.** In a finite quantum instrument with a linear signal coupling, that extra demand changes which questions can be answered.

Allow larger devices for finer accuracy. Require the same probability of “yes” throughout a fixed reading window, at every real value of the signal. Exactly the continuous probability curves with a common limit at both extremes can be approximated uniformly. Two calibrated drive strengths suffice for the construction. The theorem is a written proof under explicit assumptions. Lean checks supporting identities. The proposed experiments await physical tests.

[**Read the theorem**]({base}papers/relay-2026-12-30b/Draft-R421/Window.md) · [Remove the timing measurement]({base}papers/relay-2026-12-30b/Draft-R421/Drives.md) · [Test the clock]({base}papers/relay-2026-12-30b/Draft-R421/Test.md) · [From software to instruments]({base}papers/relay-2026-12-30b/Where-we-stand-R421.md) · [Computing examples]({base}branches/computing/README.md)

## How much must the machine know about the question?

**R419 · Three pairs can each pass perfectly. One shared device can score at most two in three.** Choose two of three paths. A visitor wants each path to move to its partner while a coherent sum or difference returns intact. What did the device learn about the chosen pair before the test?

| Record supplied | Best average score in the nine-state test |
|---|---:|
| No clue about the pair | 66.67% |
| One classical bit | 87.94% |
| One qubit used jointly with the input | 95.53% |
| Three distinguishable messages | 100% |

The comparison assumes trusted inputs and no previously shared entanglement. Let the sender and device share an entangled pair beforehand and one classical bit can reach 95.53% too. These are mathematical limits. No trials have been run.

[**Try the ring**]({site}records/Draft-R419/index.html) · [Run six software queries]({base}papers/relay-2026-12-30b/Draft-R419/route.py) · [Check the test and its assumptions]({base}papers/relay-2026-12-30b/Draft-R419/Game.md) · [Every odd cycle]({base}papers/relay-2026-12-30b/Draft-R419/Cycles.md)

**Can the visitors reconstruct one shared dynamics?** R418 recovers the energy levels seen by one probe. R419 shows how coherent mixtures align the energy zeros of different preparations. It also gives examples where every smaller group fits one model yet the whole set fails. The reconstruction assumes finite quantum mechanics, calibrated controls and exact data.

[Compare four clocks]({site}records/Draft-R418/index.html) · [Test one common generator]({base}papers/relay-2026-12-30b/Draft-R419/Main.md) · [Read the whole argument]({base}papers/relay-2026-12-30b/Where-we-stand-R419.md)

## Two clocks can agree forever, until you change the experiment

**R417 · A test you can rerun.** Two different sets of six energy levels give exactly the same return probability at every waiting time. Reverse the sign of the prepared state halfway through one wait. The predicted chances of return become **3.23% and 56.83%**. In the finite model these two kinds of test together recover the visible spectrum up to shifting and reversing it.

Read the same six numbers as timestamps in a log. Both logs give the same count of every gap. Append one event and their answers separate. The computing and physics examples lose exactly the same information. Each needs a different operation to recover it.

[**R412–R451 · Research supplement**]({base}papers/relay-2026-12-30b/README.md) · [Try the timestamps]({base}papers/relay-2026-12-30b/Draft-R417/History.md) · [Test the clocks]({base}papers/relay-2026-12-30b/Draft-R417/Echo.md) · [Build the instrument]({base}papers/relay-2026-12-30b/Draft-R417/Machine.md) · [537 Lean results]({base}proofs/relay412.md)

The experiment is proposed. The two hypotheses use standard quantum mechanics. The supplemental results have their own checks alongside the collected edition through R411.

## How many travellers does the law need?

**R411 · Take a world where staying put has weight 100.** The founding rule asks whether every mixture of trips has a nonnegative return weight, however many identical travellers exchange destinations. The new written proof says that testing **51 travellers** would be enough in this example. Some accounts pass at 50 and fail at 51.

More generally, for a known positive integer weight N, the sharp order is **ceiling(N/2) + 1**. The test still ranges over every finite mixture of journeys. [The classification]({current}Draft-R411/Weights.md) and [the stopping rule]({current}Draft-R411/Cutoff.md) await independent review. [Lean checks specific steps]({current}Draft-R411/Pair.lean). [R410 proves a separate four-way comparison directly from the founding law in Lean]({current}Draft-R410/Routes.lean).

## Can a record keep itself up to date?

A device can answer correctly whenever it can look back at the original data. Now take the data away. Can the device update its answer using only what it remembered?

In a [three-history example]({base}branches/computing/carry.py), a device with two memory states can keep its largest error to **3.5** if it can check the originals at each step. With only its own memory and a new command, the smallest possible worst error is **6.5**. A third state brings it down to **3**. Every option can be checked by enumeration.

The same question guides the physics. Which distinctions can an observer preserve through the very next operation? Software lets us keep the full history alongside the shortcut and locate the first disagreement. Each proposed correction has its own tests and review status.

[**Computing and the dated proposal register**]({base}branches/computing/README.md) · [Try a delayed correction]({base}branches/computing/revisions.py) · [R42 · Earlier work on memory]({base}papers/measure-2026-12-24/R42/README.md)

[**R363–R411 · 49 studies in order**]({current}README.md) · [Explore the studies]({site}records.html#records363) · [{count363:,} Lean statements]({base}proofs/relay363.md) · [Reproduction guide]({current}CHECKS.md) · [Where the whole programme stands]({base}docs/programme-overview.md)

## What if the question is part of the experiment?

**R362 · Two observers get one question each, 0 or 1.** They win if their answers differ when both questions are 1 and agree otherwise. Every pair of questions is equally likely. Does that mean the devices answering them have no advance information?

In this quantum model the questions are correlated with the devices. Reverse the labels on one question before the device sees it. Neither observer sees any change in the local statistics. The difference appears when they compare notebooks.

| Which labels are reversed? | Predicted win rate |
|---|---:|
| Neither or both | 96.23% |
| Left only or right only | 69.04% |

**The predicted difference is 27.20 percentage points** before rounding the two rates. At the same audit error, strategies using only shared classical plans reach at most 7.40 points under the stated restrictions. This is a calculation in ordinary quantum mechanics with correlated questions. The proposed trials have yet to be run.

[**Try all four settings**]({site}records/Draft-R362/index.html) · [Four-setting test and bounds]({base}docs/relay334/Draft-R362/Four.md) · [Separate unflipped test]({base}docs/relay334/Draft-R362/Trial.md) · [Read the draft]({base}docs/relay334/Draft-R362/README.md)

**Why it matters for a theory of everything** · If the world contains both the measuring device and the person choosing the question, we need to explain what keeps them independent when an experiment requires it. [R357]({site}records/Inside-R357/index.html) tests a clock, [R360]({site}records/Inside-R360/index.html) changes when the question arrives, and [R361]({base}docs/relay334/Draft-R361/README.md) asks what the observers can verify themselves.

[**R334–R360 and review drafts R361–R362**]({questions}README.md) · [Read in order]({base}docs/relay334/README.md) · [{count334:,} supporting Lean statements]({base}proofs/relay334.md) · [Reproduction checks]({questions}CHECKS.md) · [Browse by question]({site}records.html#records334)

## When every local comparison agrees

**R333 · Pick any triangle on a six-by-six grid that wraps around at the edges.** Rank its three readings from low to high. Two models predict exactly the same chance for each of the six possible orders. Even the exact probabilities for every triangle, taken separately, leave the models tied.

Now look at the two triangles sharing a diagonal **in the same trial**. For each, ask where its third reading falls relative to the two shared readings. Below both, between them or above both? In one model the answers differ with probability **11/18**. In the other they **never** differ.

[**Try the comparison**]({site}records/Inside-R333/index.html) · [Read R333]({shared}R333.md) · [Calibrate with right angles]({shared}Inside-R333/Calibration.md) · [How a triangle enters the mathematics]({shared}R332.md) · [Can two waves share a geometry?]({base}docs/relay327/README.md)

This is a calculation on two constructed worlds. To use it in ours, an observer needs a way to calibrate the readings and keep the two records together. Deriving the laws of motion that make such an observer possible remains an open problem.

[**All {len(records327.ENTRIES)} studies from R327 to R333**]({shared}README.md) · [{count327:,} supporting Lean statements]({base}proofs/relay327.md) · [Reproduction checks]({shared}CHECKS.md) · [Browse by question]({site}records.html#records327)

## Can a record reveal the law that made it?

**R309–R326 · Two clocks can agree at every tick while different things happen between ticks.** Give the observer a moving switch and the final position can reveal the difference. Give the rival model an extra hidden counter and it can imitate the first two readings. The size of the apparatus and the possible preparations have become part of the question.

[**Try the clock**]({site}records/Inside-R322/index.html) · [Put the switch inside]({new}R323.md) · [See the counterexample]({new}Inside-R323/Future.md)

| What can we learn? | What changed our answer? |
|---|---|
| Does a familiar gravitational ratio establish the law? | [R311]({new}R311.md) gets the ratio but also charges for a change of coordinates. That coupling fails. |
| Does the number of possible records fix their energy? | [R324]({new}R324.md) and [R325]({new}R325.md) separate how many states are counted, what can be copied and what a physical switch measures. |
| Do two readings with the same label share a history? | [R326]({new}R326.md) tests [published trapped-ion tables](https://zenodo.org/records/7054827). Our simplest pairing assumption fails in 400 of 400 comparisons. Grouping records changes the prediction. |

**The hardest question is how the observer prepares the test.** The starting theorem tells us when finite quantum matrices describe the returns. A complete account must also explain which experiments a person inside the world can build, what they can remember and how another person can check the result.

[**Read all 18 studies from R309 to R326**]({new}README.md) · [355 supporting Lean statements]({base}proofs/relay309.md) · [Run the checks]({new}CHECKS.md) · [Browse the experiments]({site}records.html#records309)

## Can a reader learn more by looking less often?

**R308 · Three bursts reach 92.79% at the same deadline where continuous visits reach 62.20%.** A moving reader takes a sample from a 32-site quantum ring. Each visit changes the field. At the chosen clock rate three waves look almost alike. Pauses let their phases separate.

[![Bell recovery at 403,070 ticks. Three bursts reach 92.79 percent and visits on every tick reach 62.20 percent.]({image})]({site}records/Inside-R308/index.html)

[**Try both schedules**]({site}records/Inside-R308/index.html) · [Why timing matters]({base}docs/relay252/Inside-R308/Scaling.md) · [Proposed experiment]({base}docs/relay252/Inside-R308/Timing.md) · [Reproduce the calculation]({base}docs/relay252/Inside-R308/Checks.md)

| Follow the question | What the mathematics establishes |
|---|---|
| [Can one clock reveal geometry?]({reader}Inside-R254/README.md) | In three spatial dimensions, a family of round-trip agreements in relatively moving laboratories forces a Lorentz cone under explicit relay assumptions. Finite samples leave rivals. |
| [Can memory constrain motion?]({base}docs/relay252/Inside-R300/README.md) | Optimal storage for a late choice of question forces three anticommuting readouts in one device. Turning those answers into motion needs an additional rule. |
| [How much of the past must one reader hold?]({base}docs/relay252/Inside-R307/README.md) | Across 6,336 boundary comparisons on eight states, every choice of six qubits falls short of a 90% Bell score. Every seven can pass. |
| [Can several people ask together?]({base}docs/relay252/Inside-R308/Tight.md) | With two old and two fresh qubits the best score for either requested partner is 75%. Requiring both outputs together reduces the best guarantee per partner to 62.5%. |

**Research status.** R252–R308 add 57 studies with 1,629 selected Lean statements. The clock and memory results are calculations in specified models. The programme has yet to derive one universal dynamics, the contents of our universe or subjective experience. Independent tests and reviews are welcome.

[**Read all 57 studies**]({reader}README.md) · [Typeset mathematics for R298–R308]({base}docs/relay252/README.md) · [Interactive collection]({site}records.html#records252) · [Proof directory]({base}proofs/relay252.md) · [Checks]({reader}CHECKS.md) · [Download ZIP]({d.REPO}/raw/refs/heads/main/papers/Bounded-Observer-R252-R308.zip) · [SHA-256]({base}papers/Bounded-Observer-R252-R308.zip.sha256)

<details>
<summary>R237–R251 · Detectors, hidden signals and the cost of a record</summary>

## Can two worlds agree at rest and disagree in motion?

**R251 · Yes, in an explicit family of finite quantum rings.** Every measurement on the ground state agrees. So does the mean energy cost of every local charge twist. Yet one travelling response can become so slow that a detector sees only its partner.

[**Try the two rings**]({site}records/Inside-R251/index.html) · [How the example works]({latest}Inside-R251/Clocks.md) · [Three readings that separate them]({latest}Inside-R251/Static.md) · [Lean and numerical checks]({latest}Inside-R251/Checks.md)

**R250 · How much space does silence require?** Two receivers give the same answer for a prepared wave. One uses nearly 80 times as many carrier positions. A different launch separates them. With access to each step, a return test puts a lower bound on hidden memory. The smaller design changes which paths can rejoin the signal.

[**Change the launch**]({site}records/Inside-R250/index.html) · [Return theorem]({latest}Inside-R250/Return.md) · [When the bound is exact]({latest}Inside-R250/Sharp.md) · [Two-step experiment]({latest}Inside-R250/Test.md)

| Follow the argument | What changes |
|---|---|
| [R237–R244 · The measuring instrument]({latest}R244.md) | A wave can pass while a change remains in the material used to measure it. |
| [R245–R248 · The light cone]({latest}Inside-R245/Review.md) | A finite record, a finite field of view and finite spectral weight impose different restrictions. [Read the short paper]({site}records/Inside-R245/Detector.pdf). |
| [R249 · The clock and the receiver]({site}records/Inside-R249/index.html) | A single excitation carries a quantum message through an array that also keeps time. |

**Research status.** These are model results. The 15 studies include 343 Lean statements covering selected steps. The complete arguments need independent review. A universal speed and the particle content of nature remain open.

[**R237–R251 in order**]({latest}README.md) · [15 interactive studies]({site}records.html#records237) · [Proof guide]({base}proofs/relay237.md) · [Full archive]({base}papers/Bounded-Observer-R237-R251.zip) · [SHA-256]({base}papers/Bounded-Observer-R237-R251.zip.sha256)

</details>

<details>
<summary>R192–R236 · Geometry, matter, gravity and the cost of a record</summary>

## What can a detector learn when it also gravitates?

**R236 · Two waves begin with the same energy.** One changes the shape of space. The other travels in a material field. A detector interacts with the material wave. That changes the motion of the wave and the geometry the detector inhabits.

In this reduced quantum model, **the detector can keep a reliable bit while the effect of switching on its sensitivity tends to zero**. The cost grows. With bounded sensitivity to squared material amplitude and a fixed energy density budget, doubling the wave number multiplies the lower bound on reference action by four. A construction reaches the same scaling. It assumes a collective phase reference. Whether one local observer can prepare and read it remains open.

[**Try the detector**]({site}records/Inside-R236/index.html) · [Construction]({waves}Inside-R236/Record.md) · [Cost bound]({waves}Inside-R236/Cost.md) · [Normalization correction]({waves}CORRECTIONS.md) · [What Lean checks]({waves}Inside-R236/Checks.md)

| Three ways to challenge the argument | What the test shows |
|---|---|
| [Can every pair agree while an instrument misses information?]({site}records/Inside-R204/index.html) | In [published qubit tables]({waves}Inside-R204/Data.md), removing a setting preserves 48 pair scores. Predicted accuracy for mixtures drops from 66.90% to 51.13%. The mixture trials are calculated. |
| [Does moving the observer select a geometry?]({site}records/Inside-R223/index.html) | A tetrahedral rival survives some motion comparisons. [R224]({waves}Inside-R224/Matter.md) excludes it under explicit assumptions about collisions and local response. |
| [Can clocks determine the form of gravity?]({site}records/Inside-R235/index.html) | [R234]({waves}Inside-R234/Resolution.md) and [R235]({waves}Inside-R235/Clocks.md) recover the Einstein energy expression up to constants under assumptions about geometry, locality and resolution. Rapid waves can evade finite sampling. |

[**R192–R236 in order**]({waves}README.md) · [All 44 interactive studies]({site}records.html#waves) · [Lean coverage]({base}proofs/relay192.md) · [Download all 45 studies]({base}papers/Bounded-Observer-R192-R236.zip) · [SHA-256]({base}papers/Bounded-Observer-R192-R236.zip.sha256)

</details>

<details>
<summary>R188–R191 · When can a clock restart?</summary>

## What changes when a clock restarts?

**R191 · Can waiting make one part of a record count for more?** The exchange law assigns whole counts. If the clock can start again under the same law, a change in the relative weights must clear a minimum. A continuous clock can take steps smaller than that.

Take one coherent clock with continuous advances that compose by adding elapsed times. If restarts obey the law at arbitrarily short positive times, **removing a common gain leaves unitary motion**. This preserves the overlaps between states. Every finite Hermitian generator still fits. The result leaves open which interactions occur in nature.

[**Compare two clocks**]({site}records/Inside-R191/index.html) · [Finite threshold in Lean]({relay}Inside-R191/LoadLaw.lean) · [Continuous argument on paper]({relay}Inside-R191/Clock.md) · [What was checked]({relay}Inside-R191/Checks.md)

### What can 150 separate readings predict?

[R190]({site}records/Inside-R190/index.html) measures two controls separately in a simulation, then predicts the probability of one outcome when both controls act. [R191]({relay}Inside-R191/Calibration.md) gives two other models that match all 150 readings by relaxing different assumptions. A [direct comparison]({site}records/Inside-R191/index.html) shows why two clocks with the same frequencies can disagree.

| Model | A then B | B then A |
|---|---:|---:|
| Shared inputs and two accessible levels | 1 / 57,122 | 57,121 / 57,122 |
| A hidden change in input alignment | 57,121 / 57,122 | 1 / 57,122 |
| Extra levels between sampled settings | Within 0.001 of ½ | Within 0.001 of ½ |

[Try reversing the order]({site}records/Inside-R190/index.html) · [Recover the input geometry]({relay}Inside-R190/Geometry.md) · [Compare the paths directly]({relay}Inside-R191/Compare.md) · [Check a local wave model]({relay}Inside-R191/Field.md)

**What changed in the gravity tests?** A [wave]({relay}Inside-R188/Carrier.md) reproduces both preferred decisions in R187. [R188]({site}records/Inside-R188/index.html) tests two fresh probes under isolation assumptions. [R189]({site}records/Inside-R189/index.html) limits how well a clock can copy the target at a fixed energy allowance. [R190 corrects the interpretation]({relay}R190.md). In the ring example the 3.75-unit cap excludes the target too. At 5 units a positive clock copies the selected channels exactly. These calculations leave the physical law of gravity open.

[**R188–R191 in order**]({relay}R188-R191.md) · [Assumptions]({base}docs/assumptions.md) · [Lean coverage]({base}proofs/relay141.md) · [Four studies with offline simulations]({base}papers/Bounded-Observer-R188-R191.zip) · [SHA-256]({base}papers/Bounded-Observer-R188-R191.zip.sha256)

</details>

<details>
<summary>R182–R187 · When the clock belongs to the experiment</summary>

## Can a clock test the law that makes it tick?

Give an observer three quantum registers in a model of an expanding world. Two act as switches. The third reads how their energies affect its timing. **Two rival laws predict almost the same first reading.** Change the preparation of the reader slightly and the second reading flips sign between the laws.

[**Try the two readings**]({site}records/Inside-R187/index.html) · [How the test works]({relay}Inside-R187/Three.md) · [Read R182–R187 in order]({relay}R182-R187.md) · [Reproduce the checks]({relay}Inside-R187/Checks.md)

| Model at nominal calibration | Joint response | Second reading |
|---|---:|---:|
| [One rate from the mean energy]({relay}Inside-R187/Three.md) | ≈ 2 | −0.99944 |
| [Square root applied to the energy operator]({relay}Inside-R187/Three.md) | ≈ 2 | +0.99946 |
| [Specified additive linear drives]({relay}Inside-R187/Three.md) | ≤ 1 | Depends on visibility |

The scores are **model predictions**. A [propagating wave]({relay}Inside-R187/Field.md) can imitate the earlier quadratic signal. The [R188 construction]({relay}Inside-R188/Carrier.md) passes both decisions here. [Timing variations]({relay}Inside-R187/Budget.md) can erase the difference. No physical test has been run.

**How we got here.** [R182]({site}records/Inside-R182/index.html) asks what a wait costs. [R183]({site}records/Inside-R183/index.html) stores time in the relation between two clocks. [R184]({site}records/Inside-R184/index.html) gives the device its own controls. [R185]({site}records/Inside-R185/index.html) compares two clock rules. [R186]({site}records/Inside-R186/index.html) asks who can see a shared record.

[Assumptions]({base}docs/assumptions.md) · [Lean coverage]({base}proofs/relay141.md) · [Six studies with offline experiments]({base}papers/Bounded-Observer-R182-R187.zip) · [SHA-256]({base}papers/Bounded-Observer-R182-R187.zip.sha256)

</details>

<details>
<summary>R176–R181 · What every pair can miss</summary>

## Two worlds. Every pair of clocks agrees. What does a third clock see?

Take six coupled oscillators. Put a clock at every site. In two explicit models, **every one-clock and two-clock experiment gives the same answer**, even with perfect timing. Three contacts in a single experiment reveal a sign around a loop that no choice of axes can hide.

[**Try the third clock**]({site}records/Inside-R181/index.html) · [See the sharp count]({relay}Inside-R181/Signs.md) · [Read R176–R181 in order]({relay}R176-R181.md) · [Check the proofs]({relay}Inside-R181/Checks.md)

| What can an observer recover? | Result and limit |
|---|---|
| [The accessible dynamics]({relay}Inside-R181/Records.md) | Complex comparisons of histories fix the evolution on the states the observer can reach, under reversible quantum dynamics and the stated energy conditions. |
| [Connections without a map]({relay}Inside-R181/Network.md) | Two contacts recover every weight of an eight-site ladder in one example. [Waves on wires]({relay}Inside-R181/Paths.md) show how a slower link can hide behind a faster route. |
| [The number of directions]({site}records/Inside-R180/index.html) | Within a specified family of periodic materials, the tenth inverse power can reveal a fourth direction. The lengths escape every power coefficient. |
| [An interaction invisible to pairs]({relay}Inside-R181/Echo.md) | A separate three-clock calculation gives an error below 0.32% under either of two candidate laws after 900 independent trials with ideal controls. This is a prediction awaiting experiment. |
| [From gravity to the clock itself]({site}records/Inside-R176/index.html) | R176 tests a gravitational wave prediction. [R177]({relay}R177.md), [R178]({relay}R178.md) and [R179]({site}records/Inside-R179/index.html) ask what a clock can expose in matter that appears quiet. |

[**Where the assumptions enter**]({base}docs/assumptions.md) · [Lean and written arguments]({base}proofs/relay141.md) · [All 51 studies in this collection]({relay}README.md)

</details>

<details>
<summary>R165–R175 · The physical record and gravity</summary>

## What can a clock tell us about gravity?

**Keep the system fixed. Change the clock rule. A current of 0.5 disappears from the balance test.** [Try the two readings]({site}records/Inside-R175/index.html). Select *Hide current* and then *Unit advance*. The current stays the same. The error goes from zero to −1 in the model’s units. A clock can hide the very effect it was supposed to reveal.

[R175 · One running clock]({relay}Inside-R175/One.md) asks how to rule that out. Use one material clock rule across many different preparations. In a smooth canonical model with three spatial dimensions, consistency fixes the shape of the gravitational kinetic term. The [independent mechanical test]({relay}Inside-R175/Balance.md) can fix its sign and relative scale under shared calibration. Whether a physical apparatus can meet all these conditions remains open.

| What leads to this question? | What the model gives us |
|---|---|
| [R165–R168 · What can a reader learn?]({relay}R165-R175.md) | Changing the measurement can expose an interaction invisible at equilibrium. A signal reaching a wire can still fail to deliver a record. |
| [R169–R171 · Do carriers share a speed?]({site}records/Inside-R169/index.html) | Almost perfect conversion is possible even at speeds 2 and 6. [Finite exchanges]({relay}Inside-R171/README.md) give a stronger test. |
| [R172 · How quickly can a record appear?]({site}records/Inside-R172/index.html) | At the earliest possible certain finish for six required steps, the chance of finishing by halfway is exactly **1 in 64** in the stated quantum model. |
| [R173 · Can a moving rod fool a clock?]({site}records/Inside-R173/index.html) | Two distinct signal comparisons recover a spacetime interval under [explicit hypotheses]({relay}Inside-R173/Interval.lean). |
| [R174 · What counts as balance?]({site}records/Inside-R174/index.html) | Two opposite signals can give a false balance. [Take the box apart and put it back together]({relay}Inside-R174/Assembly.md) to test the detector weights. |

[**R165–R175 in order**]({relay}R165-R175.md) · [Lean index]({base}proofs/relay141.md) · [Replay R175]({relay}Inside-R175/Checks.md) · [All 51 studies]({relay}README.md)

</details>

<details>
<summary>R128–R164 · Signals, moving laboratories, quantum controls and hidden interactions</summary>

## What can a shared measurement miss?

**Two spins can become entangled while an observer comparing only their common motion sees no change.** [R164 · Hidden interactions]({base}papers/relay-2026-12-25/Inside-R164/Profiles.md) shows what changes when one field acts more strongly at some sites than others. In a six-spin model, **44 exact probabilities** can reveal which groups evolve independently. Each probability takes repeated trials to estimate. The calculation assumes calibrated controls, independent preparations and two copies.

| Question | Result and limit |
|---|---|
| [How much preparation is enough?]({base}papers/relay-2026-12-25/Inside-R162/README.md) | R162 gives a bound even when the number of hidden states is unknown. [R163 sharpens it]({base}papers/relay-2026-12-25/Inside-R163/Shorter.md) for a specified way of covering the accessible states. |
| [Can identical spectra hide different dynamics?]({site}records/Inside-R163/index.html) | **Try four clock ticks.** Two simulated systems agree on the return signal at every fixed setting. Switching the order separates them. [A rule for one fails for two]({base}papers/relay-2026-12-25/Inside-R163/README.md). |
| [What survives composition?]({base}papers/relay-2026-12-25/Inside-R163/Plane.md) | A common response geometry survives combining independent systems with matched calibration. It also predicts [a distance between records]({base}papers/relay-2026-12-25/Inside-R163/Geometry.md). |
| [Why reverse three pulses?]({base}papers/relay-2026-12-25/Inside-R164/README.md) | Under a rotation symmetry, unequal return probabilities select **three control directions**. Identifying those with physical space is an open step. |

[Recover signed exchange strengths]({base}papers/relay-2026-12-25/Inside-R164/Exchange.md) · [See the Lean proof]({base}papers/relay-2026-12-25/Inside-R164/Turn.lean) · [What remains conditional]({base}papers/relay-2026-12-25/Inside-R164/Checks.md)

## How far can one detector see?

**[R161 · Find the hidden state]({site}records/Inside-R161/index.html)**. Start from a single state. Prepare the system in three steps. One model has a connection to an extra state. Keep only the leading signal at high momentum and the two models agree. At a chosen finite time, their chances of returning to the prepared state are **100% and about 57%**. [Twenty trials]({base}papers/relay-2026-12-25/Inside-R161/Tip.md) can distinguish this particular pair with less than 1.4% error under the stated independence and accuracy assumptions.

What can be tested across a whole family of models? [R160]({site}records/Inside-R160/index.html) uses a yes-or-no return detector and repeated trials at different delays. It requires a preparation covering every relevant state. [R161]({base}papers/relay-2026-12-25/Inside-R161/README.md) gives a test starting from just one state. In a finite quantum model with the specified controls, exact return probabilities can establish a shared quadratic law of motion on every state reachable from that start. In three dimensions, the leading signal can require four preparation steps. [A more demanding reading near zero time]({base}papers/relay-2026-12-25/Inside-R161/Short.md) needs only three.

[What two moving copies miss]({base}papers/relay-2026-12-25/Inside-R161/Frame.md) · [Test the controls]({base}papers/relay-2026-12-25/Inside-R161/Echo.md) · [Scope of the 23 Lean steps]({base}papers/relay-2026-12-25/Inside-R161/Checks.md) · [R161 files]({base}papers/relay-2026-12-25/R161.md) · [R160 files]({base}papers/relay-2026-12-25/R160.md)

These are mathematical tests and synthetic examples. Whether a physical system meets their assumptions remains open.

### IDA · Can silence be a message?

**[Try the reminder experiment]({site}ida-silence.html)**. Imagine an app that offers to show you the next step in a puzzle more often if that step has changed. The deadline passes without an offer. You have learned something about the puzzle. Does that help you let go, or leave you watching the clock?

In [an invented example]({base}apps/ida-lab/Silence/README.md), a predicted gain of 12 percentage points disappears if responses during silence change. The proposed experiment compares the entire routine with random offers and with a break free of early prompts. A [separate sampling check]({base}apps/ida-lab/Frozen/README.md) shows why the earlier 2.5-point example would be inconclusive with 100 people per group. No human benefit has been demonstrated.

<details>
<summary>R158–R159 · Measuring a ring from a small part, plus the IDA invitation study</summary>

### Can two short waves tell us what a whole ring would read?

**[R159 · Try the two waves]({site}records/Inside-R159/index.html)**. Give the second half of one wave a minus sign. Multiply the first reading by 1.5 and subtract half the second. For measurements whose Fourier range fits one block, the result is exactly the reading of a wave spanning the ring. **The worst-case error doubles.** On two blocks, no unbiased linear combination of these local measurements can do better.

[The paper]({base}papers/relay-2026-12-25/Inside-R159/README.md) shows how a nearby moving body changes the error budget. In a [30-site simulation]({base}papers/relay-2026-12-25/Inside-R159/Trial.md) six readings rule out a proposed energy law even with ±0.006 uncertainty per combined probability, under the stated clock and phase assumptions. A [published lattice simulation]({base}papers/relay-2026-12-25/Inside-R159/Evidence.md) leaves the direction of a related gap ratio unresolved.

**What if every instrument loses its energy zero?** Compare gaps in opposite directions. In a [specified limit of lattice models]({base}papers/relay-2026-12-25/Inside-R159/Width.md), comparisons across systems and narrowing within groups of levels force a shared geometry of motion. The instruments still cannot establish a common drift. [Where the test can fail]({base}papers/relay-2026-12-25/Inside-R159/Dual.md) · [20 Lean steps and their scope]({base}papers/relay-2026-12-25/Inside-R159/Checks.md) · [R159 files and download]({base}papers/relay-2026-12-25/R159.md)

### How can a third step break a tie?

**[R158 · Try the next reading]({site}records/Inside-R158/index.html)**. Three energy levels give gap ratios of 2 at rest, 2.05 after one momentum step and 2.15 after two. Two different sets of masses fit exactly. At three steps they predict **2.26186** and **2.24132**. A reading of 2.25 would exclude both. Under the common square-root law, rest and three known positive multiples of the same momentum can identify at most one mass assignment in rest-gap units. [Proof]({base}papers/relay-2026-12-25/Inside-R158/README.md) · [How to set the momentum]({base}papers/relay-2026-12-25/Inside-R158/Pair.md) · [R158 checks and download]({base}papers/relay-2026-12-25/R158.md)

### IDA · Would another reading help someone take a break?

**[Compare quiet with an optional offer]({site}ida-invitation.html)**. Start with the person's choice. When either option is welcome, could a signal help decide when to offer a reminder? In an invented example the signal is worth ten percentage points if the group effects are known. With some outcomes missing, the best fixed yes-or-no rule can lose five points. A planned chance of offering in the uncertain group guarantees a gain of 2.5 points before the cost of measuring. This calculation gives no evidence of a health benefit. [Proposed experiment]({base}apps/ida-lab/Invitation/README.md) · [Decision proof]({base}apps/ida-lab/Invitation/Choice.md) · [Lean and checks]({base}apps/ida-lab/Invitation/Checks.md)

</details>

<details>
<summary>R156–R157 · A moving detector and the IDA pause experiment</summary>

### Can a moving instrument test its own law of motion?

**[R157 · Try the moving detector]({site}records/Inside-R157/index.html)**. In a simulation, two proposed energy laws give the same long-run alarm probability, **3.295%**. Timing separates them. Take three labelled energy levels and divide the widest gap by the gap between the two lowest levels. As momentum doubles along one direction, one ratio rises from **5.18 to 5.45**. The other falls from **4.87 to 4.77**.

**The fall rules out the relativistic square-root law for the second example.** The ratio must rise if all three levels share the same momentum in each run and follow that law. The clocks can run at different rates between runs. In three dimensions, matching the ratio along six specified directions gives a candidate geometry of the momentum settings up to scale. Establishing the common momentum and identifying the levels independently are open experimental problems.

[Why the ratio must rise]({base}papers/relay-2026-12-25/Inside-R157/Motion.md) · [Lean proof]({base}papers/relay-2026-12-25/Inside-R157/Port.lean) · [What was checked]({base}papers/relay-2026-12-25/Inside-R157/Checks.md) · [R157 files and download]({base}papers/relay-2026-12-25/R157.md)

### How much of a system can one starting state reveal?

* **[R156 · Try the third turn]({site}records/Inside-R156/index.html)**. Two preparation steps can still hide a difference. In three dimensions, histories of up to three steps suffice for [this test]({base}papers/relay-2026-12-25/Inside-R156/README.md) on the reachable states of a finite quantum model with a generator linear in momentum plus a constant. It needs a specified mixture of histories and exact energy moments through order four at 19 final settings. [R156 download and checks]({base}papers/relay-2026-12-25/R156.md) · [Cost at finite precision]({base}papers/relay-2026-12-25/Inside-R157/Limit.md)
* **[R157 · One alarm]({base}papers/relay-2026-12-25/Inside-R157/README.md)**. With coherent access to the generators of that model, one fixed network stays exactly dark throughout a time interval if and only if the proposed energy identities hold on every reachable state. A long hidden chain can make a defect arbitrarily difficult to see in a finite trial.

### What can a quiet break tell us?

**[IDA · Take a pause by the water]({site}ida-pause.html)**. Leave a parcel puzzle and come back. Four routes vary when a reminder is confirmed and whether a question interrupts the break. The same card is available on return. This walkthrough saves no answers.

Who would report being able to focus as they chose with acceptable effort if asked, **and** return to the puzzle if left in quiet? In [two invented populations]({base}apps/ida-lab/Pause/Strata.md), all the pooled rates agree. Keep one detail recorded before assignment and the possible shares separate into **0–20%** and **30–50%**. [Why a report can still differ from a quiet experience]({base}apps/ida-lab/Pause/README.md) · [Lean proof of the mismatch bound]({base}apps/ida-lab/Pause/Quiet.lean)

</details>

<details>
<summary>R148–R155 · From moving observers to a common geometry, plus earlier IDA comparisons</summary>

### Can a finite set of readings reveal a common geometry?

**[Try the nineteenth reading]({site}records/Inside-R155/index.html)**. Two theories agree at 18 momentum settings, down to every energy level. Reverse one direction at setting 19. One predicts squared energies 12 and 15. The other predicts 9 and 18. These are constructed examples. Why can any finite check decide a law over infinitely many momenta?

**R155 gives three equivalent tests inside one model.** Start with finite Hermitian matrices that depend linearly on momentum plus a constant, with a fixed division of the bands. In a connected network, the absence of a persistent energy surplus for a specified particle emitting a pair at high momentum forces a common quadratic geometry and relativistic energy laws. In three dimensions, complete signed spectra at 19 settings per system can certify the same result in exact arithmetic. The law does not determine the masses or guarantee access to those bands in nature.

[**Read the proof**]({base}papers/relay-2026-12-25/Inside-R155/README.md) · [19 settings and error bounds]({base}papers/relay-2026-12-25/Inside-R155/Finite.md) · [What Lean checks]({base}papers/relay-2026-12-25/Inside-R155/Checks.md) · [Astronomical constraints]({base}papers/relay-2026-12-25/Inside-R155/Sky.md)

| Route to R155 | What the comparison can miss |
|---|---|
| [R148–R150 · Moving observers]({site}records/Inside-R148/index.html) | Agreement on waves can hide a disagreement about how a signal splits. [Recoil]({base}papers/relay-2026-12-25/R149.md) and [a third speed]({base}papers/relay-2026-12-25/R150.md) test that freedom. |
| [R151 · Four reflections]({site}records/Inside-R151/index.html) and [R152 · Finite records]({base}papers/relay-2026-12-25/R152.md) | Which information is available to a detector matters. Extra access can defeat a bound based on the final record. |
| [R153 · Preparing the pulse]({base}papers/relay-2026-12-25/R153.md) and [R154 · Two beams]({site}records/Inside-R154/index.html) | The energy to create two particles can conceal the individual motion laws. R155 supplies those laws with additional assumptions. |

**[IDA · Can asking change who returns?]({site}ida-asking.html)** A break can end with the same number returning to a task and different people doing so. Try the [bounds and study replay]({base}apps/ida-lab/Asking/README.md), [compare possible pairings]({site}ida-pairings.html) or [test whether a sensor could help enough]({site}ida-wear.html). The calculators use invented examples. Whether IDA helps people settle remains open.

</details>

<details>
<summary>R141–R147 · How a signal reaches a clock</summary>

### What does a successful signal prove?

**[R147 · Try sending a fading wave]({site}records/Inside-R147/index.html)**. Every fixed wavelength in this model eventually loses the original signal. Yet a message can reach a distant receiver almost perfectly, at twice the speed of the stable waves. How? Retune the packet for each journey and give both ends more space. The [calculation]({base}papers/relay-2026-12-25/Inside-R147/Aperture.md) gives the cost. For the example coupling, both widths must grow faster than the cube root of the journey time to make the error vanish.

| Study | What it establishes under its assumptions |
|---|---|
| [R145 · One clock, two returns]({base}papers/relay-2026-12-25/R145.md) | A single connected quantum model supports two different arrival times. A programmed internal clock can record both. [Try the clock]({site}records/Inside-R145/index.html) |
| [R146 · A common signal cone]({base}papers/relay-2026-12-25/R146.md) | If the specified transitions are available but have no strict energy crossings, slopes must agree on a connected directed network with paths both ways. The wave law needs further assumptions. [Try six lines]({site}records/Inside-R146/index.html) |
| [R147 · Where the inference fails]({base}papers/relay-2026-12-25/R147.md) | Reliable delivery alone does not forbid such a crossing. A cheaper carrier can travel more slowly. [Which waves must agree?]({base}papers/relay-2026-12-25/Inside-R147/Edge.md) |

[Lean statements and reports]({base}proofs/relay141.md) · [What remains a written derivation]({base}papers/relay-2026-12-25/Inside-R147/Checks.md). These are models. A common vacuum speed has yet to be derived from the observer assumptions.

**[IDA · Can knowing the way back change the break?]({base}apps/ida-lab/TimingReplay/README.md)** A rehearsal catches a reminder shown too early, even with exactly the same recorded answers. A [second test]({base}apps/ida-lab/Coordination/README.md) separates what a note stores from the effort of using it. The timing records are synthetic. Whether a person feels freer to pause remains open.

### What does a return time measure?

**[R144 · Try the spin echo]({site}records/Inside-R144/index.html)**. A switch connects one extra spin at the far end of a chain. The returning pattern reverses sign. With a local preparation on a maximally mixed background under a stated resource limit, the best leading time for a useful answer is d/(2J). The single-carrier model in R143 needs d/J. Here d counts layers and J limits the interaction across each layer, with ℏ = 1. Specifying the allowed physical carriers matters.

At 1,024 links the model gives more than 99.74% correct for either setting at the chosen time. A separate example changes how soon evidence appears by moving a signal that was already there. [Derivation and resources]({base}papers/relay-2026-12-25/Inside-R144/Echo/README.md) · [Background]({base}papers/relay-2026-12-25/Inside-R144/Background/README.md) · [Scope of six Lean statements]({base}papers/relay-2026-12-25/Inside-R144/Checks.md) · [R144 archive]({base}papers/relay-2026-12-25/R144.md)

**[IDA · What can I set down?]({site}ida-code.html)** Try a separate experiment in finite memory. A card saves two digits. Depending on which ones matter, that leaves 64, eight or one possible answer. Can saving the right information make a pause easier before the card appears? [Counting proof and proposed test]({base}apps/ida-lab/ReturnCode/README.md) · [Offline puzzle and code]({base}apps/ida-lab/IDA-Return-Code.zip). The human effect remains open.

### How fast can an answer come home?

**[R143 · Try the four-lane receiver]({site}records/Inside-R143/index.html)**. A single excitation travels out to a distant switch and brings its sign back. In a class of quantum networks with coupling across each layer bounded by J, useful evidence cannot return in a fixed fraction less than d/J for large distance d in hops, with ℏ = 1. A time-independent receiver approaches that limit. It can give a blank. In the calibrated model the wrong output stays dark.

**A slower launch can improve the reading.** At 1,024 hops and the same inspection time, weakening the first coupling raises the simulated chance of the right answer from 57.52% to 97.56%. Each output has 546 storage modes beyond its entrance. An error in the reference can produce a wrong sign. These are model predictions. [Time bound]({base}papers/relay-2026-12-25/Inside-R143/Time/README.md) · [Construction and limits]({base}papers/relay-2026-12-25/Inside-R143/Speed/README.md) · [R143 guide, checks and download]({base}papers/relay-2026-12-25/R143.md) · [Lean directory]({base}proofs/relay141.md)

### Can a reader remember which message came first?

**[R142 · Compare two arrivals]({site}records/Inside-R142/index.html)**. In a finite quantum apparatus, the reader can tell whether two incoming bits agree while leaving the motion unchanged. If an extra bit can distinguish the two direct arrival orders in separate trials, the leading probability of completing the comparison is halved when the routes interfere. Later reversals can erase the record.

**How could you tell from the starting point?** In a finite connected simple graph with positive hopping strengths and reversible unitary updates, set the launch site to the lowest energy, strictly below every other site. At most 2R−1 exact return probabilities, where R is the largest shortest distance in hops from the launch, then reveal whether different routes to the same place ever leave different memory vectors for the prepared input. A phase difference alone can also change that trace. The finite test can require extreme precision. The final inspection remains an external operation.

**Can a phase imitate a record?** In a separate single-loop test, one reading can always be fooled. [Two readings suffice in a calibrated range]({base}papers/relay-2026-12-25/Inside-R142/Probe/Rays.md). We give the case where two fail and three work.

[Inside the reader]({base}papers/relay-2026-12-25/Inside-R142/Readers/README.md) · [The return test]({base}papers/relay-2026-12-25/Inside-R142/Trace/README.md) · [Evidence and limits]({base}papers/relay-2026-12-25/Inside-R142/Evidence/README.md) · [Lean directory]({base}proofs/relay141.md) · [R142 guide and download]({base}papers/relay-2026-12-25/R142.md)

### Can both marks survive while the answer disappears?

**[R141 · Read the marks at different times]({site}records/Inside-R141/index.html)**. Three finite quantum devices agree on every simultaneous snapshot. Read one mark and make the other observer wait an unknown time. On a uniform 512-step path, in the limit of long independent time windows, two designs both give readable pairs about **97%** of the time. One preserves the answer whenever both marks are present. The other falls to **50%** correct.

[Why they differ]({base}papers/relay-2026-12-25/Inside-R141/Delay/README.md) · [Exact count]({base}papers/relay-2026-12-25/Inside-R141/Limits/README.md) · [R141 Lean source]({base}papers/relay-2026-12-25/Inside-R141/Delay/RelayGap.lean) · [Laboratory comparison]({base}papers/relay-2026-12-25/Inside-R141/Evidence/README.md) · [R141 guide and download]({base}papers/relay-2026-12-25/R141.md)

**[IDA · A separate study of 25 people]({site}ida-lab.html#next-cue)**. In an interrupted computer task with induced fatigue, 22 rated workload lower with a next-action cue than without one. Six of those 22 also rated their awareness lower. [Reproduce the paired counts]({base}apps/ida-lab/ReturnEvidence/README.md) and see how much a sensor could still improve on those scores. The study did not test IDA or relief during a break. [What would count as helping a busy mind?]({base}apps/ida-lab/WhatChanges.md)

</details>

### Where the physics question began

A source has just enough energy to make one pair of waves. Each wave leaves a mark. Give either observer their own mark and they cannot tell which way the source was set. Let them compare and, at one instant, **every run gives the right answer**. A little later, the source can take the energy back and both marks can vanish.

[![One-quantum model. The probability of a readable sign rises to one near time 7.273 and falls to about 58 percent at time 20.]({figure})]({site}records/Inside-R140/index.html)

**[Move through time in R140]({site}records/Inside-R140/index.html)** · [Check the exact crossing]({read}Inside-R140/Memory/README.md) · [Read the paper]({read}Inside-R140/README.md) · [What the optical data test]({read}Inside-R140/Evidence/README.md)

This is a finite quantum model with calibrated paths. Each point assumes no earlier inspection. The [ideal wave calculation]({read}Inside-R140/Window/README.md) asks a different question. How much information vanishes if a detector adds two opposite readings before comparing them? We can now calculate that loss. R141 replaces the counters with local files. The comparison still requires a reader who can retain the first answer.

### How the pieces connect

| Question | What the comparison settles |
|---|---|
| [Can a meter check its own scale?]({read}R129.md) | A single moving energy level identifies a finite chain under specified conditions. [Nine readings]({read}R130.md) can also hide an infinite system behind five effective levels. |
| [What shape does motion have?]({read}R135.md) | Three observers can rule out a flat squared-distance map of their relative kinetic costs. This tests motion, leaving spatial curvature open. |
| [Can reactions select a law of motion?]({read}R137.md) | Two reaction patterns survive the stated constraints. The same reaction probabilities can still hide different speeds. |
| [What does it cost to read a clock?]({read}R138.md) | Waves form a moving clock. [A disturbance returns]({read}R139.md) after appearing to fade. A separate quantum calculation bounds the cost of amplification. |

[**R128–R140 in order**]({read}README.md) · [All demonstrations]({site}records.html#signal) · [655 additional Lean statements]({base}proofs/signal.md) · [Reproduce]({base}{signal.ROOT}CHECKS.md) · [Download the collection]({signal.DOWNLOAD})

The checks distinguish proofs under stated assumptions, numerical examples and observations from published experiments. A common microscopic law connecting the models to matter and gravity is still missing.\n\n</details>"""
    if profile:
        return text
    lines=[text,'','<details>','<summary>R128–R140 · All thirteen papers, demonstrations and archives</summary>','','| Guide | Paper | Explore |','|---|---|---|']
    for entry in signal.ENTRIES:
        c,f=entry['code'],entry['folder']
        lines.append(f"| [{c}]({read}{c}.md) | [{entry['title']}]({read}{f}/README.md) | [Try it]({site}records/{f}/index.html) · [Checks]({read}{f}/Checks.md) · [ZIP]({signal.ROOT}Bounded-Observer-{c}.zip) |")
    return '\n'.join(lines+['','</details>'])


def headline(profile, counts):
    source=d.PAGE_OF if profile else ''
    read=source+saved.READ
    lab=source+'apps/ida-lab/README.md'
    site=d.BASE
    figure=(d.RAW if profile else '')+'site/media/r127-time.svg'
    proofs=source+'proofs/holding.md'
    text=f"""## Can a detector tell you what happened first?

A click looks like a simple fact. But a signal can come back, hit the detector a second time and undo the first mark. **R127** separates two questions that a successful first reading leaves open.

| Question | What the mathematics establishes |
|---|---|
| **What will I see if I look at an unknown time?** | In one stationary model, a controlled register reports the correct count on more than 99.99% of inspections. The example needs at least 10,485 distinct occupied energies. [Clock and controls]({read}Inside-R127/Plateau/README.md) · [Energy cost]({read}Inside-R127/Plateau/Cost.md) |
| **Can I still recover the first answer on visit 10,000?** | With 17 possible answers, an initially blank pure state and fixed reversible updates, **170,001 levels** are necessary and sufficient for perfect retention through 10,000 visits. [Lower bound and construction]({read}Inside-R127/Visits/README.md) · [Detector model]({read}Inside-R127/Return/README.md) |

The two results use different devices. Both assume quantum dynamics. A [separate lattice test]({read}Inside-R127/Bench/README.md) shows why a short test can mislead. Both first-click probabilities exceed 99.97%. In the largest box their long-time means are 50% and 88.25%.

[![R127 simulation. In a box of length 512 both averages start near 77%. After 100,000 round trips one is at 50.00% and the other at 76.52%.]({figure})]({read}Inside-R127/Bench/README.md)

For a box of length 512, each point averages from launch to the labelled time. [Read the six comparisons]({source}{saved.ROOT}Inside-R127/Bench/chain.txt).

[**Try R127**]({site}records/Inside-R127/index.html) · [Plain-language guide]({read}R127.md) · [R117–R127 in order]({read}README.md) · [{counts:,} Lean statements]({proofs}) · [Check the files]({source}{saved.ROOT}CHECKS.md) · [Collection ZIP]({saved.DOWNLOAD})

### Three steps along the way

* **[R122 · Will the reply arrive?]({site}records/Inside-R122/index.html)** A signal can reach its destination after the chance of an answer has passed. [Compare the assumed expansion histories]({read}Inside-R122/Sky/README.md).
* **[R125 · Why ask a fifth reader?]({site}records/Inside-R125/index.html)** With sixteen readers each 75% accurate, every group of four can look independent while a majority is always right. Testing groups of five forces a chance of a tie or loss. [Check the probabilities]({read}Inside-R125/Copies/README.md).
* **[R126 · What did the clock count?]({site}records/Inside-R126/index.html)** Two clocks agree on a specified net crossing. A late record alone can miss the first crossing. [Inspect rival explanations]({read}Inside-R126/Rivals.md).

**[IDA · Recoverability Lab]({site}ida-lab.html)** explores a related question with simulated examples. Can signal history predict performance on an independent visual task? [Read the workflow]({lab}) and the [decision theorem]({source}proofs/idalab.md). In a separate [check on archived EEG]({source}apps/ida-lab/BASELINE.md), 107 of 109 participants showed higher posterior alpha power with eyes closed. Yet [only 11 pairs]({source}apps/ida-lab/coverage/Pairs.md) passed the shared posterior reference check. Simple alpha ranked all 11 correctly. [Explore the other 98]({site}ida-lab.html#coverage). The candidate missed [all three synthetic prediction tests]({source}apps/ida-lab/demo.txt).

**[Do you already have a way back?]({site}ida-card.html)** Try a voluntary bookmark or leave a plan alone. [Two studies]({source}apps/ida-lab/NextStep/Study/README.md) give reasons to measure effort separately from recall. [Test a prediction about late reminders]({source}apps/ida-lab/NextStep/README.md) with invented examples. Human benefit remains untested.

**[Can a sensor choose a better moment?]({site}ida-lab.html#match-test)** A signal can predict every answer and still tell us nothing about when to interrupt. Shuffle the same messages across similar visits and test what timing adds. The [calculator]({source}apps/ida-lab/Match/README.md) uses invented answers. [Compare two cues]({site}ida-lab.html#two-ways) that help equally when people want a break. Only one also helps when they want to stay. [Five related studies]({source}apps/ida-lab/Match/Evidence.md) distinguish checking the clock from feeling at ease.

**[Can you put a task down and pick it back up?]({site}ida-lab.html#return-study)** Explore an independent [320-student study](https://doi.org/10.3758/s13423-026-02985-6). Among students shown a reminder, the groups told 50% and 100% both got about 75% of later targets right. They mentioned the task on 29.9% and 15.9% of earlier checks respectively. [Reproduce our exploratory comparison]({source}apps/ida-lab/Return/README.md). The study did not test IDA. Whether [a prompt helps a person]({source}apps/ida-lab/CENTRE.md) remains open. [Try two worlds with identical averages]({site}ida-lab.html#choice-audit) to see [what even a perfect sensor could add]({source}apps/ida-lab/Choice/Ceiling.md)."""
    if profile:
        return text
    rows=[text, '', '<details>', '<summary>R117–R127 · All eleven papers, proofs and interactive studies</summary>', '', '| Guide | Study | Check or explore |','|---|---|---|']
    for entry in saved.ENTRIES:
        c,f=entry['code'],entry['folder']
        rows.append(f"| [{c}]({read}{c}.md) | [{entry['title']}]({read}{f}/README.md) | [Try it]({site}records/{f}/index.html) · [Checks]({read}{f}/Checks.md) · [ZIP]({saved.ROOT}Bounded-Observer-{c}.zip) |")
    return '\n'.join(rows+['','</details>'])


def panel(profile, total):
    src = d.PAGE_OF if profile else ''
    root = src + obs.READ
    original = src + obs.ROOT
    site = d.BASE
    chart = (d.RAW if profile else '')+'site/media/r112-ranges.svg'
    page = site+'records/Inside-R112/index.html'
    proof = src+'proofs/observation.md'
    proof_label = f'{total:,} Lean statements' if total is not None else 'Lean statements'
    short = f'''## Do both waves slow down?

**R116** compares two laws that give the same speed for one signal in every direction. Bring in a second signal. In one law the two stay together. In the other the relationship between them can change. A yes-or-no comparison on two copies reveals the difference.

In three spatial dimensions, **six directions suffice** to test whether all the wave modes in the model share a propagation cone at one background. Five can miss a difference. If the test passes across an open range of gradients, a regular first-gradient action for two or more scalar fields is locally determined by its response through order four. The argument allows a nonlinear law in which the signals slow together.

Lean checks the central fifth-order calculation. The full classification has a written proof. The need for this particular record to survive perfectly remains an assumption.

[**Try R116**]({site}records/Inside-R116/index.html) · [Guide]({root}R116.md) · [Six directions]({root}Inside-R116/Six/README.md) · [Classification]({root}Inside-R116/Material/README.md) · [What Lean checked]({root}Inside-R116/Material/Kernel.md) · [Replay]({original}Inside-R116/Checks.md)

### Can a different world give the same answers?

**R115** asks whether a perfect record of expansion could identify the force behind a wave. In the model an elastic material can change its response so that all three dimensions of the room stretch in exactly the same way under two different interactions.

Repeat the experiment with the **same material and energy** but different wavelengths. The difference between the two histories reveals the interaction under the specified launch conditions. A second test uses the wave equation directly. In the simulation, leaving a mass term out gives a strength of 3.31563. Including it recovers 6 and predicts a measurement reserved for checking the answer.

[**Try R115**]({site}records/Inside-R115/index.html) · [Plain-language guide]({root}R115.md) · [One history]({root}Inside-R115/Elastic/README.md) · [Two launches]({root}Inside-R115/Twins/README.md) · [Local test]({root}Inside-R115/Weak/README.md) · [Verification]({original}Inside-R115/Checks.md)

### What changed from the earlier model?

[**R114**]({site}records/Inside-R114/index.html) counted the early readings needed to distinguish competing wave spectra with a calibrated family of materials. [**R113**]({site}records/Inside-R113/index.html) showed how splitting a clock can reveal its own influence while preserving mean stress. R115 allows the pressure law itself to be unknown. In that wider family, any fixed finite set of the direct volume and stretch readings can have an exact rival.

**R111** studies two laws of matter. When fields vary only in time and along one spatial axis, the extra interaction drops out of the equations. Repeat any of those experiments with a better clock and the laws still agree. [Send a wave across that axis]({root}Inside-R111/Across/README.md) and the predicted speeds separate.

**R112** shows how even a perfect measurement can give the right number for the wrong reason. Two different laws give exactly the same final separation of two marks if we change how fast the expansion started. [Measure the same marks once earlier]({site}records/Inside-R112/Meter/index.html) and the two measurements together identify both unknowns throughout the specified model family.

A separate calculation includes a gravitating receiver that reads the wave itself. During the chosen interval, even a measurement offset of ±0.0004 leaves one reading above 0.0103 and the other below.

[![R112 · Model field with offset. At coupling 12 the range is 0.0076 to 0.0098. At coupling zero the range is 0.0108 to 0.0130.]({chart})]({page})

The detector uses these conservative bounds over proper times 0.555 to 0.565 in model units. The interactive plot uses tighter bounds. They assume a prescribed wave train, classical gravity and an ideal receiver whose mean energy enters the equations. Choosing between the laws in nature still requires an experiment.

[**Try R112**]({page}) · [Two ruler readings]({site}records/Inside-R112/Meter/index.html) · [Inverse proof]({root}Inside-R112/Meter/README.md) · [Short guide]({root}R112.md) · [Full study]({root}Inside-R112/README.md) · [Receiver]({root}Inside-R112/Receiver/README.md) · [R112 source]({original}Inside-R112/README.md) · [R111 blind spot]({root}Inside-R111/README.md) · [Directional test]({site}records/Inside-R111/index.html)

[**{obs.SPAN} in order**]({root}README.md) · [All demonstrations]({site}records.html#observation) · [{proof_label}]({proof}) · [Reproduce the checks]({original}CHECKS.md) · [Download the collection]({obs.DOWNLOAD})'''
    if profile:
        return short
    lines = [short, '', '<details>', f'<summary>Open the guide, mathematics and demonstration for each study from R102 through R{obs.LAST}</summary>',
             '', '| Guide | Question | Explore |', '|---|---|---|']
    for study in obs.ENTRIES:
        code, folder = study['code'], study['folder']
        lines.append(f"| [{code}]({root}{code}.md) | [{study['title']}]({root}{folder}/README.md) | [Try it]({site}records/{folder}/index.html) · [Files]({original}{folder}/) |")
        if code=='R110':
            lines.append(f'| After R110 | [Can two readings replace a prediction?]({root}Next-observation/README.md) | [Lean]({original}Next-observation/Window.lean) |')
    lines.extend(['', 'The Lean statements cover individual steps. Each paper identifies its written arguments, computational checks and remaining assumptions.', '', '</details>'])
    return '\n'.join(lines)


def update(target, profile, total, count25, index, check):
    raw = target.read_text(encoding='utf8')
    # The short personal profile points to the complete generated panel in the repository.
    if profile and START not in raw:
        for required in ("https://github.com/thantiklermcirony/bounded-observer",
                         "signs601.html", "room600.html", d.READER + "README.md", d.ROOM_PDF,
                         "records570.html", "Contributions.md", "R570",
                         "papers/marks-2027-01-02/README.md",
                         "papers/marks-2027-01-02/Draft-R571/paper/The-Missing-Record.pdf",
                         d.SCALES_PDF, d.RETURNS + "README.md",
                         d.RETURNS_PDF, d.ODDS_PDF):
            if required not in raw:
                raise ValueError(f"Check profile link for {required}")
        if not any(folder + "README.md" in raw for folder in (d.SCALES, d.SCALES_DRAFT)):
            raise ValueError("Check profile link for the R572 study guide")
        return
    if raw.count(START)!=1 or raw.count(END)!=1 or raw.index(START)>raw.index(END):
        raise ValueError(f'Expected exactly one observation panel in {target}')
    before, after = raw.split(START)[0], raw.split(END)[1]
    before, count = re.subn(r'Ongoing research through R[0-9]+ · [0-9]+ (?:December 2026|January 2027)',f'Ongoing research through R601 · {d.in_words(d.READER_DAY)}',before)
    if count!=1:
        raise ValueError(f'Check edition heading in {target}')
    public = sum(not t['private'] for t in index['theorems'])
    sources = len(index['files'])
    after, n = re.subn(r'[\d,]+ public theorems and lemmas (in|across) [\d,]+ Lean files',
                       lambda m:f"{public:,} public theorems and lemmas {m[1]} {sources:,} Lean files",after)
    if n!=1:
        raise ValueError(f'Check proof totals in {target}')
    if not profile and signal.READ+'README.md' not in before:
        before = before.replace(' · [Search the proofs]',f' · [{signal.SPAN}]({signal.READ}README.md) · [Search the proofs]')
    if not profile:
        before = before.replace(' · [R412–R451](papers/relay-2026-12-30b/README.md)', '')
        # Replace the previous collected range as well as early single-study links.
        before = re.sub(r' · \[R141–R\d+\]\(papers/relay-2026-12-25/README.md\)', '', before)
        before = re.sub(r' · \[R141\]\(papers/relay-2026-12-25/R141.md\).*? · \[Search the proofs\]', ' · [Search the proofs]', before)
        before = re.sub(r' · \[R192–R\d+\]\(papers/relay-2026-12-26/README.md\)', '', before)
        before = re.sub(r' · \[R237–R\d+\]\(papers/relay-2026-12-27/README.md\)', '', before)
        before = re.sub(r' · \[R252–R\d+\]\(papers/relay-2026-12-28/README.md\)', '', before)
        before = re.sub(r'Explore the research through \d+ December','Explore the research through 30 December',before)
        before = re.sub(r' · \[R309–R\d+\]\(papers/relay-2026-12-28b/README.md\)', '', before)
        before = re.sub(r' · \[R327–R\d+\]\(papers/relay-2026-12-28c/README.md\)', '', before)
        before = re.sub(r' · \[R334–R\d+\]\(papers/relay-2026-12-29/README.md\)', '', before)
        before = re.sub(r' · \[R363–R\d+\]\(papers/relay-2026-12-30/README.md\)', '', before)
        before = before.replace(' · [Search the proofs]', f' · [R141–R191](papers/relay-2026-12-25/README.md) · [R192–R236](papers/relay-2026-12-26/README.md) · [R237–R251](papers/relay-2026-12-27/README.md) · [R252–R308](papers/relay-2026-12-28/README.md) · [R309–R326](papers/relay-2026-12-28b/README.md) · [R327–R333]({records327.ROOT}README.md) · [R334–R362]({records334.ROOT}README.md) · [R363–R{signal.CURRENT}]({records363.ROOT}README.md) · [R412–R451](papers/relay-2026-12-30b/README.md) · [Search the proofs]')
    old, lab = headline(profile,count25).split('**[IDA · Recoverability Lab]',1)
    latest = signal_panel(profile,records327.proof_count(index),records334.proof_count(index),records363.proof_count(index))+'\n\n<details>\n<summary>IDA · Human decisions and the recoverability lab</summary>\n\n### How would a person use a record?\n\n**[IDA · Recoverability Lab]'+lab+'\n\n</details>\n\n<details>\n<summary>R117–R127 · The cost of keeping the first answer</summary>\n\n'+old.strip()+'\n\n</details>'
    if profile:
        previous = f'[R102–R116 · Earlier clock studies]({obs.READ_URL}README.md) · [Research catalogue]({d.BASE}records.html#holding)'
    else:
        previous = '<details>\n<summary>R102–R116 · Earlier clock studies and wave tests</summary>\n\n'+panel(profile,total)+'\n\n</details>'
    text = before + START + '\n' + latest + '\n\n' + previous + '\n' + END + after
    if text!=raw:
        if check:
            raise SystemExit(f'Refresh the observation links in {target}')
        target.write_text(text, encoding='utf8', newline='\n')
        print(f'Updated {target}')


def readings(check,obs=obs):
    """Render GitHub math without changing the checksummed paper files."""
    source = d.ROOT/obs.ROOT
    live = d.ROOT/obs.READ
    anchor = 'signal' if obs is signal else 'holding' if obs is saved else 'observation'
    render = runpy.run_path(str(d.ROOT/'.github/scripts/formulas.py'))['to_github']
    def view(part):
        return 'Series.md' if re.fullmatch(r'R102-R[0-9]+\.md',part) else obs.original(part)
    expected = set()
    for path in sorted(source.rglob('*.md')):
        part = path.relative_to(source).as_posix()
        if obs.original(part)!=part:
            if (source/obs.original(part)).read_bytes()!=path.read_bytes():
                raise ValueError('Reused text changed '+part)
            continue
        target = live/view(part)
        if target in expected:
            raise ValueError('Conflicting reading copies for '+part)
        expected.add(target)
        folder = posixpath.dirname(obs.READ+part)

        def relative(entry):
            return posixpath.relpath(entry,folder)

        def link(m):
            url=m[1]
            if url.startswith(('#','http:','https:','mailto:')) or '\\' in url:
                return m[0]
            name,sep,anchor=url.partition('#')
            entry=posixpath.normpath(posixpath.join(posixpath.dirname(part),name))
            if not (source/entry).exists():
                raise ValueError('Missing link '+part+' '+entry)
            if entry.endswith('.md'):
                dest=relative(obs.READ+view(entry))
            elif entry.endswith('.html') and entry.startswith('Inside-R'):
                dest=d.BASE+'records/'+obs.original(entry)
            else:
                dest=relative(obs.ROOT+entry)
            return ']('+dest+sep+anchor+')'

        text=re.sub(r'\]\(([^)\s]+)\)',link,path.read_text('utf-8-sig'))
        guide=relative(obs.READ+'README.md')
        research=relative(obs.ROOT+part)
        head='' if part=='README.md' else f'[All studies]({guide}) · '
        text=head+f'[Original source]({research}) · [Interactive collection]({d.BASE}records.html#{anchor})\n\n'+text
        for _ in range(3):
            converted=render(text)
            if text==converted:
                break
            text=converted
        if obs is signal and re.fullmatch(r'R\d+\.md',part):
            text=text.replace('\n\n','\n\n*This guide preserves the state of work on the day it was written. The [collected edition]('+guide+') now includes R128–R140.*\n\n',1)
        if obs is signal:
            text=re.sub(r'\\ +\n',r'\\space\n',text)
            text='\n'.join(row.rstrip() for row in text.splitlines()).rstrip()+'\n'
        if obs is saved:
            # Preserve the TeX space without trailing whitespace in reading copies.
            text=text.replace(r'\boxed{\ '+'\n',r'\boxed{\space'+'\n').rstrip()+'\n'
        if text!=render(text):
            raise ValueError('Unstable math formatting '+part)
        if not target.is_file() or target.read_text('utf8')!=text:
            if check:
                raise ValueError('Rebuild reading copy '+part)
            target.parent.mkdir(parents=True,exist_ok=True)
            target.write_text(text,encoding='utf8',newline='\n')
    extra=set(live.rglob('*.md'))-expected
    if extra:
        raise ValueError('Review stale reading copies '+str(sorted(extra)))
    print(len(expected),'GitHub formula views matched to the observation release.')


def ida_tools(check):
    for name in ('Wear', 'Pairings', 'Asking', 'Pause', 'Invitation', 'Silence'):
        source = f'apps/ida-lab/{name}/'
        target = d.ROOT / 'site' / f'ida-{name.lower()}.html'
        page = (d.ROOT / source / 'index.html').read_text('utf8')
        def href(m):
            local = m.group(1)
            if not (d.ROOT / source / local).is_file():
                raise ValueError(local)
            return f'href="{d.PAGE_OF}{source}{local}"'
        page = re.sub(r'href="([^#:"]+)"', href, page)
        descriptions = {
            'Silence': 'A reminder can convey information even when it never arrives. Try two invented examples and examine the proposed test of a quiet break.',
            'Invitation': 'Can one extra reading help decide when to offer a reminder? Try an invented example with missing responses and measurement costs.',
            'Wear': 'Can the decisions a sensor might change justify wearing it? Explore the maximum possible benefit in a proposed IDA experiment.',
            'Pairings': 'How many people could both pause and return? Compare different ways of pairing outcomes in the IDA research lab.',
        }
        if name in descriptions:
            page = page.replace('<title>', f'<meta name="description" content="{descriptions[name]}"><title>', 1)
        if name in ('Invitation', 'Silence'):
            related = ('ida-invitation.html', 'Compare offers') if name == 'Silence' else ('ida-pause.html', 'Try the pause')
            nav = ('<div style="font:500 14px/1.5 system-ui;padding:9px 4%;background:#123f38">'
                   '<a style="color:white" href="ida-lab.html">← IDA lab</a>'
                   f' &nbsp; <a style="color:white" href="{related[0]}">{related[1]}</a></div>')
            page = page.replace('<body>', '<body>'+nav, 1)
        page = d.put(page,target.name)
        if check:
            if target.read_text('utf8') != page:
                raise ValueError(f'Stale IDA page {target}')
        elif not target.exists() or target.read_text('utf8') != page:
            target.write_text(page, encoding='utf8', newline='\n')


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check',action='store_true')
    parser.add_argument('--profile',type=Path)
    args=parser.parse_args()
    ida_tools(args.check)
    obs.check()
    saved.check()
    signal.check()
    readings(args.check,signal)
    readings(args.check)
    readings(args.check,saved)
    index=json.loads((d.ROOT/'proofs/index.json').read_text('utf8'))
    proofs=[t for t in index['theorems'] if t['library']=='observation' and not t['private']]
    if not all(any('/'+s['folder']+'/' in t['path'] for t in proofs) for s in obs.ENTRIES+[obs.NEXT]):
        raise ValueError('Missing observation proof sources. Rebuild proofs/build_index.py first.')
    current=[t for t in index['theorems'] if t['library']=='holding' and not t['private']]
    if not all(any('/'+s['folder']+'/' in t['path'] for t in current) for s in saved.ENTRIES):
        raise ValueError('Missing 25 December proof sources. Rebuild proofs/build_index.py first.')
    fresh = [t for t in index['theorems'] if t['library']=='signal' and not t['private']]
    if len(fresh)!=655 or not all(any('/'+s['folder']+'/' in t['path'] for t in fresh) for s in signal.ENTRIES):
        raise ValueError('Check the combined source index and IDA exclusions')
    update(d.ROOT/'README.md',False,len(proofs),len(current),index,args.check)
    if args.profile:
        update(args.profile,True,len(proofs),len(current),index,args.check)


if __name__=='__main__':
    main()
