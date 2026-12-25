# What can I set down?

**I Develop Awareness · Daniel John Murray · 25 December 2026 · Research software**

[Open the offline puzzle](index.html) · [Three Lean statements](ReturnCode.lean) · [Analysis](check.py) · [Reproduce](#replay) · [Original IDA corrections](https://github.com/thantiklermcirony/bounded-observer/blob/main/apps/ida-lab/ORIGINAL.md)

If you keep a thought alive because you might need it later, a reliable way back could free some of your attention now. This study asks whether the **particular information** a note saves matters during the pause. It uses a made-up task. The demonstration collects no reports. There are no human IDA results here.

We propose that centre means being able to stay with something, turn away or return as you choose, with effort you find acceptable. Only the person can tell us which choice they wanted and what it cost them. The project cannot choose a person's aim from a trace of brain or heart activity.

## A simple limit on any reader

Two rows A and B each have two independent digits, drawn uniformly from 1 through 8. In the model, all four digits are mutually independent. Pick a target row independently of the digits. Before the break tell the reader which positions the card will reveal when they come back. It always reveals two digits. Suppose k of those positions belong to the target. The card and the target label are freely available at return. Count all other information the reader can bring to bear on the missing answer in a state with at most M distinguishable values, M at least one. The positions are assigned independently of the digits. The target and saved positions are known at encoding.

| What the card reveals | Answers still possible with that card | Minimum states for certainty | Best accuracy with four states |
|---|---:|---:|---:|
| The other row | 64 | 64 | 6.25% |
| One from each row | 8 | 8 | 50% |
| Both target digits | 1 | 1 | 100% |

**[P] Counting step.** Fix the labels and the revealed digits. A decoder can give one answer per retained state. Its image has at most M elements. [Lean](ReturnCode.lean) checks that ceiling, recovery on the image of an injective codebook with a left inverse, and the necessary cardinality for perfect return. [Dependency report](ReturnCode-log.txt)

**[D] Probability calculation.** There are $N=8^{2-k}$ equally likely target answers left for every such card. The best possible chance of returning the exact answer is

$$
P_{\rm best}=\min(1,M/N).
$$

The ceiling follows by counting. Assign a distinct state to each of the first $\min(M,N)$ possible answers in a shared ordering. Encode any leftovers with the first state. This attains the ceiling. Independent randomization averages over deterministic rules and cannot raise the ceiling. Equivalently, for perfect recall the missing record requires 6, 3 or 0 bits respectively. Even a perfect device still has to be understood and trusted. The calculation does not measure energy, effort, memory capacity in a person, or subjective relief. Repeated or predictable codes, an uncounted aid, differential display failures or an informative choice of positions can change it.

**Why this matters.** A note of a fixed size can remove the need to keep the answer active, or remove none of it. A device that only knows how much was written cannot tell the two jobs apart. [Prior work on offloading](https://doi.org/10.1016/j.cognition.2024.105783) already models the tradeoff between mental effort and reminders. Our question concerns how a break feels before the reminder arrives. The counting argument is elementary.

## The comparison that can fail [H]

The walkthrough lets someone try a puzzle privately, with no timer. It uses a browser pseudorandom draw for illustration. Neither the demonstration nor the calculator enrolls people. A prospective comparison needs independent review, participant input, consent, a privacy plan, verified assignments, accessible presentation, tested delivery, sensible burden limits and a fixed analysis plan.

1. Use one occasion per independent volunteer, with ordinary supports intact and an invented task. Check that each condition is welcome. Ask what they want to do during the pause. Make stopping easy at every point. Avoid personal memories. Use the same preparation time, message layout, two saved positions and pause length in all four groups.
2. Use two independent fair assignments, target A or B and saved row A or B, independent of the digits. Show both rows, which one matters and exactly which one will reappear. Confirm comprehension in a separate pilot. Keep the target label available on return. Mixed cards in the calculator illustrate the theory and are outside this first comparison.
3. **Before showing the card**, ask “Could you give your attention to what you chose with effort you found acceptable?” Accept yes, no or no answer. Keep change of goal, sustained activity, unwanted difficulty, intrusive thoughts, worsening, and stopping separate. No reports are collected by this demonstration.
4. Show the assigned card. Record delivery, the exact answer and any refusal separately. An agreed later unaided opportunity on a fresh low-stakes task can check dependence or transfer without removing ordinary support. [Two prospective memory experiments](https://doi.org/10.1037/xlm0001630) found poorer subsequent performance on a previously offloaded task when reminders were removed. These were different tasks.
5. A separate comparison against ordinary quiet is essential before saying the service helps. A mismatched note might itself be irritating. The contrast below could be positive entirely because that condition is worse. Check against planning alone too. If the question becomes certainty versus delivery, [hold the return cue fixed and change when it is confirmed](https://github.com/thantiklermcirony/bounded-observer/blob/main/apps/ida-lab/Match/README.md).

### What cancels and what survives

Let $p_{AB}$ mean the chance of a yes when A is needed and B is saved, with analogous names for the other cells. The primary contrast is

$$
\Delta=(p_{AA}+p_{BB}-p_{AB}-p_{BA})/2.
$$

A purely additive preference for one target row or one display row cancels. Substitute $p_{ij}=a_i+b_j$ and each term occurs with both signs. Interaction effects survive. Expectations, easier reading of matching labels, demand effects, frustration about a mismatch or a change in rehearsal strategy could all matter. A positive contrast alone cannot identify a unique cause.

**Fixed-sample test.** Assume independent identically distributed participants, independent fair assignments for each, no interference, well-defined binary responses under assignment and a fixed N of people chosen in advance. Give one statistical point to a matched yes or a mismatched no. A no never counts as good for that person. By averaging across the four equally probable cells, the probability of a point is $(1+\Delta)/2$. The total has a binomial law. This adapts the [earlier fixed-sample comparison](https://github.com/thantiklermcirony/bounded-observer/blob/main/apps/ida-lab/Return/First.md) to content. Fixed quotas, repeated visits, peeking or adaptive enrollment need another analysis.

At a prespecified useful margin, compare the exact tails to 0.025 each. For evidence above the margin count every missing report as zero points. For evidence below, count every missing report as one. The binomial tails are monotone in the success probability, by coupling on shared uniform draws. Unknown outcomes are bounded across completions, they are never silently discarded. If an outcome is undefined the range only describes hypothetical completions. Respect withdrawal and data permissions. If denominators cannot be reconstructed, stop the analysis. Show all four cell counts alongside the result. The default ten percentage points is illustrative and has no established clinical significance.

* If a precise comparison excludes the agreed useful effect, retire that magnitude of relief for this design. If only return improves, keep the much narrower description of a recall aid.
* If the available evidence is too imprecise or the intended distinction was never understood, leave the question open. Check delivery and acceptability before revisiting the design.
* Any material worsening or loss of choice, unacceptable burden or uncertain safety needs review regardless of the score. Stop on request or safety concerns. No statistical result here authorizes use.

## What to build first

A card or screen, a clock and the person's own answers suffice. Start with an ordinary, optional bookmark or quiet. A reliable aid lets a person verify, change or dismiss it. Keep real commitments on the person's usual reliable system. The toy card can disappear if the page is closed.

* Test a static picture or ordinary audio with the same content and timing if access or comfort is the problem. [Bone conduction](https://www.accessdata.fda.gov/cdrh_docs/pdf10/K103594.pdf) is one route for conveying sound. The calculation gives no preferred stimulus or frequency.
* If a choice remains unresolved, compare a rule using the person's preference, task, existing plan and timing with one adding a synchronized pre-offer EEG feature or verified beat intervals. Account for contact loss, movement, eye activity, posture, breathing, latency, failed readings and burden. Test on new people against both a matched schedule and a no-device comparison. [Beat timing guidance](https://pubmed.ncbi.nlm.nih.gov/42495990/) · [The existing sensor lab](https://github.com/thantiklermcirony/bounded-observer/tree/main/apps/ida-lab) · [Choice calculation](https://github.com/thantiklermcirony/bounded-observer/blob/main/apps/ida-lab/WhatChanges.md)
* A [double-blind neurofeedback trial](https://doi.org/10.1038/s41598-021-96893-5) found no significant separation in reported relaxation between groups despite a selective alpha effect. Measuring a signal and establishing a benefit are separate tests. Keep the person's answer primary.
* Optical pulse sensing and direct tissue exposure are different uses of light. Neither [near-infrared stimulation research in depression](https://pubmed.ncbi.nlm.nih.gov/35950904/) nor [clinical TMS](https://www.nimh.nih.gov/health/topics/brain-stimulation-therapies/brain-stimulation-therapies) establishes a way to support an ordinary pause. These interventions are outside this project. A failed note does not justify escalating stimulation.

## Replay

Open [index.html](index.html) locally. Run the following from this directory. The first two commands use only Python's standard library. The others require the indicated tools. Use Python with assertions enabled.

~~~text
python -B check.py
python -B check.py --margin 1/10 --counts 800 160 40 0 100 100 0 100 100 0 160 40 0
python -B browser.py "/path/to/chromium"
lean -DwarningAsError=true ReturnCode.lean
~~~

The second command uses invented counts. Give the total number assigned, then yes, no and unknown in each of AA, AB, BA, BB order. The tool accepts 1 to 5,000 people and margins in [0,1) with reduced denominator at most 1,000. No trial size is recommended. The exact computation reports tails as rounded decimals. The verdict uses integers.

[Calculation source](check.py) · [Expected output](check.txt) · [Playwright checks](browser.py) · [Browser output](browser.txt). Tested on Python 3.12, Chromium-based Edge, Lean 4.37.0-rc2 and Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e. The Lean proofs cover the counting step. No empirical, psychological, or therapeutic conclusion was machine proved.
