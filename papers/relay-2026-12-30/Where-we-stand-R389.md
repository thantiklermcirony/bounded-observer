# Can an observer inside the universe discover its laws?

**Daniel John Murray · The Bounded Observer · Whole programme through R389 · 29 December 2026**

[The clock proof](Draft-R389/All.lean) · [Plain account and mathematics](Draft-R389/Time.md) · [Motion](Draft-R389/Motion.md) · [Three measurements](Draft-R389/Four.md) · [Six studies](Draft-R389/README.md) · [Verification](R389-replay.txt) · [Public overview through R362](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/docs/programme-overview.md)

An observer is part of the world being measured. The clock that tells us how fast a particle moves is made of matter that moves. The memory that tells us a change happened must itself change. Our aim is a single mathematical account of a world that supplies all three, together with the people who can compare their records.

**The strongest new result is that a numerical clock can be an output of the comparison rules.** This removes one assumption from a route to the dynamics of a finite quantum system. The price is an exact requirement on what happens when an observer repeats an experiment from a later starting point.

## A clock with its numbers rubbed off

Imagine watching a hand move, with no printed numbers and no known speed. You can tell which event came first. You can compare any two positions to see whether the change was large enough to distinguish. Count the maximum number of successive detectable changes inside each interval. Do this for a reference interval too. Then improve the resolution.

Suppose any segment with positive extent contains some detectable change, each fixed resolution admits only finitely many successive changes before any given mark, and the entire comparison pattern can be repeated starting at any mark. The [combined theorem](Draft-R389/All.lean) gives a unique increasing additive duration once one reference interval is called one unit. If there is a smallest step the order becomes regular ticks. Otherwise ratios of increasingly fine counts converge to duration. No choice between a continuum and discrete ticks is needed in advance.

**This says exactly where the observer's limits enter.** An instrument that inspects only a few marks could miss 100 complete turns. The same finite readings then support very different durations. [A finite error certificate](Draft-R389/Time.md) identifies the extra guarantee needed to rule this out.

## Can the same records supply a law of motion?

R388 supplied a time scale and a fixed rule of evolution. R389 starts with ordered comparisons and asks when that description is justified. In a finite common quantum representation with dense comparison opportunities, full replay of specified coherent exchange statistics implies [one fixed Hamiltonian per kind of system](Draft-R389/Motion.md) for the visible motion. This is a written proof. The clock theorem is the part checked in Lean.

One precise trap is now exposed. Two motions agree on **every ordinary pair of exchange readings**. Repeat a comparison three times and discard the middle answer. In the fixed model the chance of the outer signs disagreeing stays at 25%. For the other motion it drops from 25% to zero when we shift the start. Omitting the middle intervention makes that difference vanish. [See all eight histories and the calculation](Draft-R389/Four.md). The act of comparing can decide which explanations are distinguishable even when the answer is forgotten. No conscious observer is required for this effect.

Three related studies change the apparatus. [Three qubits](Draft-R389/Reader.md) can identify two nonparallel fields using a stable random counter, from repeated trials of at most ten arrivals. [A shared irregular bell](Draft-R389/Noise.md) can reveal its own gap distribution under much stronger access, with a counterexample to any universal bound on the number of copies. [Five laboratories](Draft-R389/Patches.md) can generically relate their time units through common kinds of matter in one network, without synchronizing their clocks. Each result has its own physical assumptions.

## Where the whole programme stands

The [founding law](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/papers/one-law-2026-12-17/THE_ONE_LAW.md) starts with comparisons of possible journeys, their composition and reversal, and positivity across copies. Under its stated assumptions the formal work relates the comparison data to finite matrix realizations. This gives mathematical structure to the words “go out, come back and compare”. A common matrix description leaves many physical rules of change available. Each row below separates the relevant mathematical result from the further step needed for a unified physical account.

| Part of the world | Strongest relevant foothold | Missing step |
|---|---|---|
| Quantum structure | The [representation theorem](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/papers/one-law-2026-12-17/formal/README.md) characterizes finite matrix realizations of return data under explicit assumptions. The [interference bound](Draft-R380/Frame.lean) makes that structure testable with given controls. | The [fixed generator result](Draft-R389/Motion.md) leaves the available states and the actual interactions to be explained. [R387](Draft-R387/Order.md) derives the rules of a particular clock from two additional demands on observations. Explain the origin of those demands and of the marks themselves. |
| Observers, instruments and shared facts | [Calibration](Where-we-stand-R368.md), [the measured boundary](Where-we-stand-R370.md) and [records that force an explanation](Where-we-stand-R375.md) distinguish what a bounded observer can recover from what remains hidden. | [R388](Draft-R388/Parts.md) trades a given factorization for full exchange comparisons. Derive those comparisons, the supply of copies and the preparation of reusable instruments. |
| Time, information and thermodynamics | [Event clocks](Where-we-stand-R376.md), [prediction](Where-we-stand-R377.md) and R378 quantify the benefit of memory and the cost of reliable reuse. | Explain why the [replay assumptions](Draft-R389/Time.md) should hold for physical instruments and derive preparation, operation, correction and restoration in a common dynamics. The [R380 reader](Draft-R380/Reader.md) counts its initialized memory. [Conserved marks](Draft-R388/Bank.md) impose a cost in one hardware model. Derive a general supply and cost of reliable records. |
| Space, gravity and horizons | [Distance](Where-we-stand-R365.md) and [clocks responding to a source](Where-we-stand-R371.md) locate missing physical information. The [R382 bound](Draft-R382/Onset.md) and [R383 fast model](Draft-R383/Waves.md) separate mechanisms with similar spatial patterns. | Supply the finite origin of a shared causal geometry and its response to matter. [Distinct interaction graphs](Draft-R387/Boundary.md) can survive even perfect recovery of the clock order. The continuum cone argument and the balance premise in the gravity work remain conditional. |
| Matter, interactions and constants | [Matter as a reference](Where-we-stand-R373.md) and [shared particle experiments](Where-we-stand-R374.md) show why comparing across systems can reveal dynamics hidden within each. | [Shared motions](Draft-R388/Motion.md) are now classifiable for specified families. Select the actual particle spectrum, interactions and parameter values by the same law. |
| Cosmology | The [programme map](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/docs/programme-overview.md) records conditional geometric results and counterexamples. | Reconstruct a quantitative cosmic history, account for the initial conditions required by the observer models and check predictions against independent measurements. |
| Life and adaptation | [Adaptive records](https://github.com/thantiklermcirony/bounded-observer/tree/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/branches/adaptation) give examples in which history changes response. | Demonstrate when the content of a record is necessary for the carrier's persistence at matched resources, then explain its origin. |
| Experience, language and other people | A person can retain a compressed account of past events, model alternatives and exchange evidence. [IDA](https://github.com/thantiklermcirony/bounded-observer/tree/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/branches/ida) distinguishes reports from physiological signals. | Explain the origin of a self-model, emotion and subjective experience. Quantum fidelity makes no claim about consciousness. |

## How the last 26 studies led to the clock question

Two clocks give the same sequence probabilities for every ordinary reading of their three switches. One has a line of contacts. The other has a triangle. Put two blank copies of either design together, exchange their middle switches twice at the specified times and read just the first clock. The chance of seeing 110 is **3 in 16 for the line and zero for the triangle**. Even arbitrary phase errors confined to the exchanged pair leave this prediction intact. [The ambiguity](Draft-R387/Boundary.md) · [The comparison](Draft-R388/Twins.md)

What changed? The observer could bring two copies into a particular kind of contact. If the contact itself can secretly depend on the outer switches, the ambiguity can return. **What the observer can establish depends on what the world lets the observer do.**

The [founding law](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/papers/one-law-2026-12-17/THE_ONE_LAW.md) characterizes when comparisons of joined and reversed journeys admit a finite matrix description. These studies ask what else a physical observer needs. Each question below has its own assumptions. The results are mathematical arguments, selected Lean proofs and calculations. The quoted probabilities are predictions awaiting physical tests.

### Which parts of the world can an observer distinguish?

[R363](Draft-R363/Boundaries.md) tests whether two commuting families of operations can belong to separate factors of one system. Each side's private counts can agree while the joint dimensions rule out that division. Under an eight-dimensional cap and fixed reading rule, [R364](Draft-R364/README.md) gives records that permit a division yet force an interaction across every allowed division.

Even a message crossing a network need not reveal its route. In [R366](Draft-R366/Horizon.md), three links can look exactly like four from the ends. [R367](Draft-R367/README.md) recovers a generic pairwise qubit network and a timing ratio with stronger access at one site. [R368](Draft-R368/README.md), [R369](Draft-R369/Whose-clock.md) and [R370](Draft-R370/README.md) examine unknown detector disturbance, a detector with its own motion and a detector embedded in the network. Each retains trusted interventions.

### Can the observer trust a clock and reuse a memory?

[R375](Draft-R375/Turn.md) and [R376](Draft-R376/README.md) link a measured sign to a two-level rotation. In the specified stationary quantum model the probability of matching after three rings is at least **37.5%**. Equality fixes the rotation relative to the event rate. Relax a stationarity condition and the bound can fail. Allow a reading to move a hidden classical pointer and the signs alone can mislead.

[R377](Draft-R377/README.md) shows why a record that looks identical forwards and backwards can still expose hidden irreversibility under a prescribed reversal rule. [R378](Draft-R378/README.md) asks how much memory can survive a reliability requirement. [R379](Draft-R379/Six.md) separates knowing that each device has a weakness from having one test that catches them all.

In [R380](Draft-R380/README.md), the observer tests whether a device dephases or replaces a qubit afresh each time. For any one binary test through $D$ calls, some repeated unitary with hidden dimension at most $D$ can match the target probability. With protected storage and the stated controls, at most $8D-2$ calls suffice to design a test whose probability differs from the chosen target for every such device.

### What must the experiment cost?

In [R365](Draft-R365/README.md), a fresh fair bit must cross two links. The least integrated interaction strength in units of $\hbar$ is $\pi/2$ with separate timing control and $\pi/\sqrt{2}$ with one constant generator. How the clock enters the experiment changes the optimum.

[R371](Draft-R371/README.md) shows how the medium can conceal a factor of two in the source inferred from distant clock differences. [R381](Draft-R381/Patch.md) rules out the proposed long-wave mass signal from a stable local change alone in its periodic network. [R382](Draft-R382/Twins.md) separates two spin responses that agree at every tick of a specified measurement. [R383](Draft-R383/Reader.md) builds a finite reader for the chain example. [R384](Draft-R384/Scale.md), [R385](Draft-R385/Local.md) and [R386](Draft-R386/Corner.md) successively account for preparation dependence, returning one answer to one place and starting a special design from one local trigger. The models still supply the medium and couplings.

### What selects the motion?

[R372](Draft-R372/One-reading.md) and [R373](Draft-R373/README.md) give conditional tests for one rate governing different contributions to motion. In [R374](Draft-R374/Port.md), two devices agree at every separately tested particle count when the hidden apparatus starts fresh. Adding one link to a spare site lets the count inside the device change while the total stays fixed. The predicted transfer probabilities are **95.32% and 2.02%**.

[R386](Draft-R386/Count.md) starts with events that have prerequisites. [R387](Draft-R387/Order.md) works backwards. Assume connected quantum motion changing one binary mark at a time. If equal mean counts imply equal initial accelerations for every preparation, including coherent ones, the possible records are exactly the sets containing all their prerequisites in a unique partial order. Maximum interference between forward routes then fixes one strength per mark. Both tests are extra physical hypotheses. Under the [R388 charge assumptions](Draft-R388/Bank.md), pairwise contacts force a common supplier with at least $s+1$ consecutive charge levels for a connected component of $s$ marks.

### What would settle the next physical question?

[R388](Draft-R388/Parts.md) uses exchanges sharing a third copy to identify internal factors under exact channel tests. [Two-copy readings](Draft-R388/Contacts.md) detect which groups interact. With fresh copies, calibrated times and coherent control, [the motion theorem](Draft-R388/Motion.md) recovers the interactions up to local basis choices and classifies the shared local motions that remain invisible. [Two unlike qubits](Draft-R388/Three.md) can even reveal both rotation rates when their axes are nonparallel.

**Can the experiment supply its own trustworthy comparison and timing?** A concrete first check is the [permanent contact](Draft-R388/Twins.md). Independently check which switches it touches, fix its strength at $J=17/8$ and the readout time at $T=125/8$ in the paper's units, then measure how often both clocks return to blank. The models predict **26.39% for the line and 68.25% for the triangle**.

## The decisive distinction for a theory of everything

There are three questions we can now separate sharply.

1. **Can consistent records be represented mathematically?** The founding finite representation theorem answers this for its specified return law.
2. **Can an observer inside such a model identify a clock and a rule of change?** R389 gives a conditional yes for the stated experiments. The three-reading example gives a precise failure of a weaker premise.
3. **Does the same principle pick out the world that supplies the observer, apparatus and rule?** This remains open. Even the stronger replay condition allows different, observable physics.

For example, put one idle four-level carrier beside one with energies 0, 1, 2, 3. Replace the latter spectrum by 0, 1, 2, 4. Both examples satisfy the dense replay theorem. The spectra differ even after shifting the energy zero and choosing a time unit. Both mixed-pair sign correlations have least period $2\pi$ because the frequency differences include 1. At half that period the mean sign product is zero in the first example and $1/4$ in the second, by squaring the magnitude of the average of the four phases. A stronger principle must explain which spectrum occurs or why its value is contingent. An existence theorem alone leaves both choices.

## What this means for a human observer

Knowing what an instrument can distinguish changes what we can honestly infer about the world. Two accounts that agree today may part company when we gain a new way to intervene. Other differences may never affect any comparison available to us. A description can be precise about those limits without treating the human point of view as the centre of physical space.

The project has a practical way to ask when a memory matters. Compare two otherwise matched systems. Change only the retained record, keep resources and subsequent inputs fixed, and see whether the change affects what the system can predict or sustain. That can reveal a functional role for memory. Explaining why a person feels fear, relief or love requires a further account of experience. None of the clock or exchange tests identifies an emotion with a quantum correlation.

## What to test next

The most useful next step is to put the timing signal, the sign reader, the memory and the object being measured under the **same finite law**. Try to distinguish a steady microscopic interaction from a changing clock using only the surviving records. Require both alternatives to pay for preparing and retaining those records. The sharp outcome is either a comparison that survives this restriction or a pair of inequivalent mechanisms that give every allowed record the same probabilities. That tells us whether a reconstructed clock can serve as an internal standard for propagation and geometry.

## What was checked

The [verification receipt](R389-replay.txt) covers 24 named statements in four Lean modules and five reproduced calculation logs. The [guide](Draft-R389/README.md) separates the formal clock theorem from written arguments, finite certificates and numerical illustrations. There is no new physical measurement or independent scientific review in this edition.

The [public project](https://github.com/thantiklermcirony/bounded-observer/tree/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe) and [profile](https://github.com/thantiklermcirony/thantiklermcirony/tree/06327e82a08b22030f38f0e1080e2b44f0dc7093) document R362. R363 through R389 are local research drafts in this review copy. Extract the entire archive for the links between studies.
