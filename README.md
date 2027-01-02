# The Bounded Observer

**Daniel John Murray · Ongoing research through R601 · 3 January 2027**

The observer is part of the world being measured. What can a finite instrument learn when it has to carry its own clock, pay for its memory and live with the disturbance it creates?

[**Start with the new experiment**](https://thantiklermcirony.github.io/bounded-observer/signs601.html) · [Programme overview](docs/programme-overview.md) · [The starting law](papers/one-law-2026-12-17/README.md) · [Proof directory](proofs/README.md) · [Claims and failures](docs/claims.md)

## Six histories, three comparisons and a seventh possibility

Six simulated gases begin with the same energy, momentum and stress. The particles move in different combinations of directions. Send a wave through the recording material and listen for the point where a faint second wave reverses. In the model, **three yes-or-no comparisons after a reference wave** identify which of the six histories occurred.

Then we added a seventh gas. The signs confidently gave the wrong answer in both rooms. [Checking the signal sizes as well](papers/reader-2027-01-03/Draft-R601/Signs.md) let the reader say “unresolved”. The result shows exactly how a limited observer can be right about every reading and wrong about the list of possible explanations.

[**Explore R575–R601**](papers/reader-2027-01-03/README.md) · [A Room for a Record](papers/reader-2027-01-03/R600-paper/A-Room-for-a-Record.pdf) · [Compare a tube and a box](https://thantiklermcirony.github.io/bounded-observer/room600.html) · [693 supporting Lean declarations](proofs/relay601.md) · [Review archive](papers/Bounded-Observer-R601-review.zip)

The calculations use specified Einstein and matter equations. The exact launch construction and the decision theorem have explicit assumptions. The finite wave responses are numerical predictions awaiting independent tests. The programme still seeks a common physical law that selects the dynamics, matter and observers it models.

[Software contributions and reviews](branches/computing/2027-01-03.md) · [Finite rescue windows](docs/finite-rescue-windows.md) · [Research website](https://thantiklermcirony.github.io/bounded-observer/)

## R574 · What the fifth tick reveals

At a weak setting the two models predict the same 18.30% chance of four silent ticks. After five ticks the monitor predicts **11.86%** and a closest reversible walk predicts **12.11%**. The [proof of optimality](papers/returns-2027-01-02/Draft-R574/Sharp.md) shows that adding more hidden states cannot close the gap for this class of passive, time-homogeneous, detailed-balance models. The result concerns probabilities over repeated trials.

Allow irreversible transitions and the question changes. At full coherence a classical machine needs exactly [four states for five ticks and six for eight](papers/returns-2027-01-02/Draft-R574/Memory.md). Every finite record length admits a finite copy. The [proposed experiment](papers/returns-2027-01-02/Draft-R574/Run.md) has been checked by ideal simulation. Hardware testing is open.

## R573 · Four bits and a ruler

Can an observer test how fluctuations depend on size without being told which of two webs is larger? [Four binary comparisons](papers/returns-2027-01-02/Draft-R573/paper/Four-Bits-and-a-Ruler.pdf) suffice under specific matching assumptions. A distorted volume reading can imitate a different dimension. R574 shows how [visits on a walk](papers/returns-2027-01-02/Draft-R574/Mesh.md) recover the scale covariance in two simulated geometries.

[**Review both studies**](papers/returns-2027-01-02/README.md) · [65 supporting Lean declarations](proofs/relay574.md) · [Download both papers, code and proofs](papers/Bounded-Observer-R574-review.zip) · [Assumptions](docs/assumptions.md)

## R572 · One scale per vertex

**A web with 11 vertices and 223 edges has just 10 independent directions in which the gravitational action rises. Why ten?** Give every vertex its own scale. A uniform change leaves the angles unchanged. The [proposed theorem](papers/scales-2027-01-02/Draft-R572/Global.md) says those ten relative scales already account for every positive direction in the quadratic form on this web.

The count is **N − 1** for flat periodic triangulations in three dimensions and for strict Delaunay triangulations in four. The [proof of the four-dimensional step](papers/scales-2027-01-02/Draft-R572/Four.md) asks whether curvature can hide when different contributions cancel. The [measurement example](papers/scales-2027-01-02/Draft-R572/Contour.md) shows how to keep the variance of two readings when the rest of the web is hidden.

This is a written result for independent review. It assumes a Euclidean background and a specific action. The [17 Lean statements](papers/scales-2027-01-02/Draft-R572/Index.lean) verify supporting algebra. The [numerical checks](papers/scales-2027-01-02/Draft-R572/README.md) use synthetic meshes.

[**Review R572**](papers/scales-2027-01-02/README.md) · [Download the calculations](papers/Bounded-Observer-R572-review.zip) · [What remains open](docs/assumptions.md)

## R571 · The missing record

[Read the five-page R571 paper](papers/marks-2027-01-02/Draft-R571/paper/The-Missing-Record.pdf)

**Both readings average to zero. What if you remember which two belong together?** In a finite quantum model, a family of interactions gives exactly the same energy spectrum and the same motion for a single particle. After two calibrated launches, a comparison of paired readings can reveal the hidden interaction phase.

In the [quarter-turn example](papers/marks-2027-01-02/Draft-R571/Dressing.md), the expected paired score is **i/8** when the readings share a random sign. Give each reading an independent sign and it falls to **zero**. The [simulation](papers/marks-2027-01-02/Draft-R571/samples.txt) uses synthetic data. How a physical observer could keep those readings matched remains open.

[**Explore the supplement**](papers/marks-2027-01-02/README.md) · [15 supporting identities in Lean](papers/marks-2027-01-02/Draft-R571/Mark.lean) · [Assumptions and limits](docs/assumptions.md)

## R570 · Can a world supply its own clock?

Imagine a reader who can turn a sample as a whole but cannot address its individual parts. How many different messages can those turns encode? How much initialized quantum memory could the same sample supply instead?

**The same count answers both questions to within a fixed number of bits.** The [written argument](papers/relay-2027-01-02/Draft-R570/Scale.md) assumes a collective reader, fixed accuracy and a lower bound on fluctuations. Those uses are alternatives. Giving the reader extra access to eight groups of modes provides room for a logical clock and two records at sufficiently large size.

Then comes the harder question. [Two different programs](papers/relay-2027-01-02/Draft-R570/Clock.md) can agree on every return to the initial clock reading and still write different answers. What selects the actual interaction? That remains open. [Eleven Lean statements](papers/relay-2027-01-02/Draft-R570/Capacity.lean) check supporting steps. The full counting argument awaits independent review.

[**Start with the evidence**](papers/relay-2027-01-02/README.md) · [R562 · Three deadlines for losing a record](papers/relay-2027-01-02/Draft-R562/paper/SharpLifetimes.pdf) · [R567 · Joint readings and locality](papers/relay-2027-01-02/Draft-R567/paper/Order.pdf) · [Reproduce the checks](papers/relay-2027-01-02/CHECKS.md) · [Download](papers/Bounded-Observer-R554-R570-review.zip)

## When does a tiny weight change the answer?

In a fixed two-particle example from NASA’s SMCPy, an intermediate step rounded a tiny weight to zero. A later observation should have made that particle dominant. Adding just that intermediate step changed the final estimate from **1 to 0**. [Run the arithmetic](branches/computing/weight_recovery.py) or inspect [the proposed fix](https://github.com/nasa/SMCPy/pull/58).

In NASA’s fmdtools, a representable probability could disappear during [repeated sampling](https://github.com/nasa/fmdtools/pull/442) or [multiplication of densities](https://github.com/nasa/fmdtools/pull/443). Both proposed corrections are open for review.

[RxPY merged a queue fix](https://github.com/ReactiveX/RxPY/pull/945) and [Graphiti adopted a temporal fix](https://github.com/getzep/graphiti/commit/22731bddfd23362df6032544d37c2af52d8cfa81) in a separate commit. The [dated register](branches/computing/2027-01-02.md) tracks decisions and outstanding reviews. [Five more runnable tests](branches/computing/five-tests/README.md) cover DeepSeek, NASA, OpenAI, Anthropic and Apache DataFusion.

## R553 · What survives when a label is erased?

Divide two circles and two diamonds between two labels. If a detector really forgets the labels, rearranging them must leave its accepted reading alone. When identical inputs always pass and total scores are conserved, the rejected reading measures precisely half the quadratic score of the difference.

The [Lean theorem](papers/relay-2027-01-01b/Draft-R553/Archive.lean) connects that test to one finite complex matrix model of all the specified journeys. It proves the equivalence in both directions. It uses composition, reversal, stable idles, exchange of endpoints, short duplicate checks and access to consistent flag readings at every finite order. The physical origin of these operations remains open.

[**Read the argument**](papers/relay-2027-01-01b/Draft-R553/Flags.md) · [See how a weaker rule fails](papers/relay-2027-01-01b/Draft-R553/Rate.md) · [Reproduce the checks](papers/relay-2027-01-01b/CHECKS.md) · [Download R546–R553](papers/Bounded-Observer-R546-R553-review.zip)

## Choose a question

| Question | Start here |
|---|---|
| Where does the mathematics begin? | [The original law](papers/one-law-2026-12-17/formal/InsideKernel/Law.lean#L107) · [Earlier reconstruction and priority](docs/reconstruction-prior-work.md) · [Matrix size](papers/one-law-2026-12-17/formal/InsideKernel/Law.lean#L215) |
| How much of the future is fixed? | [Try the two notebooks](https://thantiklermcirony.github.io/bounded-observer/records545/R545.html) · [Check the interval](papers/relay-2027-01-01/Draft-R545/Interval.md) |
| Where does the method help in software? | [Reports, replications and proposals](branches/computing/Contributions.md) · [Computing experiments](branches/computing/README.md) |
| What would a theory of nature still have to explain? | [Programme map](docs/programme-overview.md) · [Premises and limits](docs/assumptions.md) · [Claims](docs/claims.md) |
| Can I audit the research? | [R572 proof guide](proofs/relay572.md) · [R571 supplement](papers/marks-2027-01-02/README.md) · [R554–R570 studies](papers/relay-2027-01-02/R554-R570.md) · [Proof guide](proofs/relay554.md) · [Study data](registry/studies-R554-R570.json) · [Machine-readable guide](llms.txt) |

## Featured hypothesis · Can recovery predict the time left for rescue?

**[Finite rescue windows in NRF2-active cancer: an exact relation between recovery and commitment](https://thantiklermcirony.github.io/bounded-observer/rescue-window.html)**

Daniel John Murray · Accepted for publication in *Advances in Redox Research* · 29 December 2026

How quickly a cell recovers from a small disturbance may tell us how long rescue remains possible under greater stress. The paper derives a bound from one matched recovery rate. Under stronger assumptions, three rates give a specific forecast. The test is whether that forecast holds for durable recovery in cells.

[**Illustrated article**](https://thantiklermcirony.github.io/bounded-observer/rescue-window.html) · [Exact result and assumptions](docs/finite-rescue-windows.md) · [Lean proof](formal/RescueWindow.lean#L269) · [Earlier preprint](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7427059)

This is ongoing AI-assisted work. [Follow Daniel on GitHub](https://github.com/thantiklermcirony) for new tests, corrections and examples. Please [submit a reproduction or counterexample](https://github.com/thantiklermcirony/bounded-observer/issues) with the smallest input you can find.

<details>
<summary>Earlier highlights, proofs and the archive through R545</summary>

## What has to survive the next observation?

The lists 1, 2, 3 and 3, 2, 1 have the same mean. Drop the oldest number and append 4. The new means are 3 and 7/3. If you kept only the mean, **you cannot tell which answer is right**. What a record must preserve depends on what you will ask it to do.

## The first theorem

**The first result is an equivalence.** Start with trips that can be joined and reversed, an identity trip and complex weights for returns. Require positivity for every finite mixture of journeys with identical travellers exchanging endpoints. This holds **if and only if** finite complex matrices reproduce every return by their traces. Joining trips multiplies their matrices, staying put gives the identity, and reversing a trip takes the conjugate transpose. The matrix size is derived. It equals the weight of staying put.

[**Read the exact law**](papers/one-law-2026-12-17/formal/InsideKernel/Law.lean#L107) · [Where the size comes from](papers/one-law-2026-12-17/formal/InsideKernel/Law.lean#L215) · [Lean proof in both directions](papers/one-law-2026-12-17/formal/InsideKernel/Law.lean#L257) · [Earlier reconstruction and priority](docs/reconstruction-prior-work.md)

Composition, reversal, complex weights and the exchange tests are assumptions. A laboratory clock, a spatial geometry and a particular set of particles each require further arguments. [What follows and what remains open](docs/assumptions.md).

## R545 · When do two observers have to agree about tomorrow?

A device takes one step at a time. Two people compare what happens when they apply a probe before and after a wait. Both record how often the order matters. One also compares paths of **different lengths**.

The first notebook can fit any finite sequence of later answers if the size of the device is unrestricted. The second can settle a future question exactly. In [one example](papers/relay-2027-01-01/Draft-R545/Paths.md), the record ends at count two. **Every compatible device gives 50% disagreement at count three. At count four, any rate from 0% to 100% is possible.**

The argument identifies what it takes for the entire future of this test to be fixed. It assumes repeatable reversible operations, a stable source and exact comparisons with controlled relative phase. A separate experiment would test a prediction from finite samples. The results so far are mathematical and computational.

[**Try the device**](https://thantiklermcirony.github.io/bounded-observer/records545/R545.html) · [Plain-language overview](papers/relay-2027-01-01/Where-we-stand-R545.md) · [Exact interval](papers/relay-2027-01-01/Draft-R545/Interval.md) · [Proposed test](papers/relay-2027-01-01/Draft-R545/Validation.md) · [What Lean checks](papers/relay-2027-01-01/Draft-R545/README.md)

<details>
<summary>Earlier highlight · What can a late answer change?</summary>

## R500 · What is an answer worth after the guess?

Each reader guesses a fresh sign, equally likely to be + or −. One reader learns the truth once in a hundred trials on average. Another gets a hint every time, right 55% of the time for either sign. Both must guess first. What can each do with one qubit and a notebook?

In our four-site quantum model their lasting advantages have the same **scaling**, though their accuracies can differ. The controlling quantity is how strongly the report predicts the sign, measured by the mean square of the posterior sign. The rare reports give 0.01 × 1². The hints give (0.55 − 0.45)². Both equal 0.01. The report helps correct the state left in the instrument. The next sign is independent.

| Which reports arrive? | Best long-run expected accuracy in this model |
|---|---|
| No information about the answer | [50%](papers/relay-2026-12-31/Draft-R494/Rate.md) |
| The correct sign after each guess | [Between 68.88208% and 68.88216%](papers/relay-2026-12-31/Draft-R495/Certificate.md) |
| A fixed independently sampled reporting channel | [Upper and lower bounds of matching order](papers/relay-2026-12-31/Draft-R500/Feedback.md) |

[**Try the two readers**](https://thantiklermcirony.github.io/bounded-observer/records500/R500.html) · [Inspect the calculation](papers/relay-2026-12-31/Draft-R500/renewal.txt) · [What Lean checked](papers/relay-2026-12-31/Draft-R500/Kernels.md)

</details>

## Where the work reaches

* **Quantum references.** [A uniform estimate](papers/relay-2026-12-31/Draft-R496/Uniform.md) and [a direct proof](papers/relay-2026-12-31/Draft-R497/Direct.md) constrain what a nearly unchanged reference can supply. [A three-level counterexample](papers/relay-2026-12-31/Draft-R498/Power.md) shows why one exponent cannot cover all reference sizes.
* **Motion and gravity.** [Trace the extra assumptions](docs/assumptions.md) behind the move from records to clocks, geometry and gravitational equations.
* **Scientific computing.** [Software cases and their status](branches/computing/README.md) show where keeping a record can corrupt later answers.
* **Human observation.** [The recoverability lab](branches/ida/README.md) studies which distinctions a person or device could recover. Subjective experience remains open.

## Read or reproduce the evidence

[**R501–R545 in order**](papers/relay-2027-01-01/R501-R545.md) · [Reproduce the checks](papers/relay-2027-01-01/CHECKS.md) · [Study index](registry/studies-R501-R545.json) · [Proof guide](proofs/relay501.md) · [Reading notes](docs/assumptions.md) · [Review ZIP](https://github.com/thantiklermcirony/bounded-observer/raw/main/papers/Bounded-Observer-R501-R545-review.zip)

The 45 studies in R501–R545 include 39 interactive models and 12 PDFs. The [R545 verification record](papers/relay-2027-01-01/R545-replay.txt) covers 22 Lean statements and eight numerical transcripts. The full arguments about which future probabilities are attainable remain written proofs.

[**R452–R500 in order**](papers/relay-2026-12-31/R452-R500.md) · [Replay instructions](papers/relay-2026-12-31/CHECKS.md) · [R412–R500 study index](registry/studies-R412-R500.json) · [Claims and failed tests](docs/claims.md) · [Full website](https://thantiklermcirony.github.io/bounded-observer/)

Those 49 earlier studies include 1,201 named Lean reports and 291 calculation transcripts. These counts describe proof components and checks. The wider physical arguments remain open to review. A derivation of one universal dynamics, particle content, constants, cosmological history, life and subjective experience is still outstanding.

<details>
<summary>Earlier studies, branch guides and research record through R451</summary>

[**Explore the research through 30 December**](https://thantiklermcirony.github.io/bounded-observer/records.html) · [R01–R13](papers/records-2026-12-22/ORDER.md) · [R14](papers/witness-2026-12-22/README.md) · [R15](papers/window-2026-12-22/README.md) · [R16–R22](papers/memory-2026-12-23/README.md) · [R23–R36](papers/renewal-2026-12-23/README.md) · [R37–R40](papers/motion-2026-12-23/README.md) · [R41–R77](papers/measure-2026-12-24/README.md) · [R78–R101](papers/return-2026-12-24/README.md) · [R102–R116](docs/observation/README.md) · [R117–R127](docs/holding/README.md) · [R128–R140](docs/signal/README.md) · [R141–R191](papers/relay-2026-12-25/README.md) · [R192–R236](papers/relay-2026-12-26/README.md) · [R237–R251](papers/relay-2026-12-27/README.md) · [R252–R308](papers/relay-2026-12-28/README.md) · [R309–R326](papers/relay-2026-12-28b/README.md) · [R327–R333](papers/relay-2026-12-28c/README.md) · [R334–R362](papers/relay-2026-12-29/README.md) · [R363–R411](papers/relay-2026-12-30/README.md) · [R412–R451](papers/relay-2026-12-30b/README.md) · [Search the proofs](https://thantiklermcirony.github.io/bounded-observer/records.html#find) · [Reproduce R117–R127](papers/records-2026-12-25/CHECKS.md)

<!-- observation:begin -->
## How could you tell whether you and I see the same world?

**The goal is to explain the world and the observers it contains from one mathematical starting point.** Every clock, memory and measuring instrument must be possible under the laws it helps us discover. The programme asks which features of reality follow from that requirement and where an extra physical assumption still enters.

[**The whole programme in one guide**](docs/programme-overview.md) · [The starting law](papers/one-law-2026-12-17/formal/InsideKernel/Law.lean#L257) · [Assumptions](docs/assumptions.md) · [Claims and failures](docs/claims.md)

## R451 · Can one detector leave a record for another?

A signal changes twice and ends where it started. Can a second observer still find out that it changed? We built a mathematical model in which one detector activates another through a fixed interaction. The record lasts for a finite interval. We also found a design in which repeated checks can create a false alarm.

[**Read the result**](papers/relay-2026-12-30b/Where-we-stand-R451.md) · [Two detectors](papers/relay-2026-12-30b/Draft-R451/Relay.md) · [Failure case](papers/relay-2026-12-30b/Draft-R451/Revival.md) · [Proof guide](proofs/relay412.md) · [R412–R451 in order](https://thantiklermcirony.github.io/bounded-observer/records.html#records412)

## How can a small error hide a large one?

A simulation reports how many runs are still going after each visit. Every answer is within **1.5625 percentage points** of the correct probability. Ask whether the first warning came at visit 3, 5, 7, 9, 10 or 12 and the error jumps to **11.04 points**. We found the strongest question for this example and checked all 4,096 input sequences.

[**Reproduce the test**](branches/computing/Warning.md) · [Exact code](branches/computing/warning.py) · [Software proposals and evidence](branches/computing/README.md)

**R444 · Now count the observer too.** A reversible device has to imitate fresh noise inside a finite laboratory. How much memory must the device have? How much randomness must already be there? In one model, starting mixed can halve the required memory rate. The written proof gives both limits for complete phase loss and a permanent warning. [22 Lean statements](proofs/relay412.md) check its finite counting and entropy steps. The experiment remains a model.

[**Change the memory and accuracy**](https://thantiklermcirony.github.io/bounded-observer/records/Draft-R444/index.html) · [Why the timing matters](https://thantiklermcirony.github.io/bounded-observer/records/Draft-R442/index.html) · [R444 in plain language](papers/relay-2026-12-30b/Where-we-stand-R451.md) · [Two-visit prediction](papers/relay-2026-12-30b/Draft-R444/Probe.md) · [Proof and assumptions](papers/relay-2026-12-30b/Draft-R444/Main.md)

## Can a finite observer tell fresh noise from a repeating list?

One device makes a new random choice each time. The other reads a circular list. In a 17-visit simulation, the largest difference in event probability across the allowed two-path comparisons is **5.22 percentage points**. An observer keeping the entire sequence can expose a **98.68-point difference** on the same devices.

**R439 · The cost of keeping the option to ask a different question.** We derive how the necessary private memory changes with the observer's storage, the initial state and the required precision in two quantum models. These are written proofs for review, with [34 component results in Lean](proofs/relay412.md) and seven reproducible calculations. The [computing branch](branches/computing/README.md) applies the same question to software. Which differences between histories could change a future answer?

[**Change the observer**](https://thantiklermcirony.github.io/bounded-observer/records/Draft-R439/index.html) · [Start here](papers/relay-2026-12-30b/Where-we-stand-R439.md) · [See the numbers](branches/computing/PathTest.md) · [The precision theorem](papers/relay-2026-12-30b/Draft-R439/Precision.md) · [Keeping a record](papers/relay-2026-12-30b/Draft-R438/README.md)

## Could a wrong law pass every test you run?

A clock makes an extra turn each minute. Check it on the minute and it always looks right. Check halfway through and the hands point the other way.

**R437 · We can identify exactly where two laws remain indistinguishable under specified operations.** The [first formal proof](papers/relay-2026-12-30b/Draft-R437/Sector.lean) starts from the programme's return law. The physical application adds a finite quantum system, a reference and a shared clock. It leaves the hidden state in place between visits.

In one example a check at the midpoint catches a wrong prediction with certainty. A random wait catches it only 1% of the time. Even after 100 visits the chance of missing the difference is **36.6%**. The mathematics explains which part can eventually be detected. The example is a calculation with a particular hidden state. The laboratory assumptions and the full physical interpretation still need testing.

[**Move the clock**](https://thantiklermcirony.github.io/bounded-observer/records/Draft-R437/index.html) · [What this means](papers/relay-2026-12-30b/Where-we-stand-R437.md) · [The shared clock](papers/relay-2026-12-30b/Draft-R437/Bell.md) · [The example](papers/relay-2026-12-30b/Draft-R437/Peak.md) · [One continuing system](https://thantiklermcirony.github.io/bounded-observer/records/Draft-R436/index.html)

## How much order does it take to catch a wrong prediction?

**R435 · The answer can fit in one bit. What has to be prepared before that answer can be trusted?** Imagine an instrument that never signals a mistake when the proposed law is exactly right. For every law wrong by more than a specified tolerance it must signal with at least 95% probability, whenever you look within an agreed interval.

In a finite quantum model, the minimum initial order approaches **4.32 bits** as that interval grows. Halving the allowed miss probability costs one extra bit in this limit. The proof bounds all initial states, then constructs detectors that approach the bound by sharing one check across their parts.

Initial order measures the entropy deficit relative to complete randomness. A worked example near the limit uses **10,570,920 replicas**. The model assumes controlled interactions, independently evolving replicas and a collective readout. The origin and cost of supplying those resources remain open. This is a mathematical result for review.

[**Try a detector at its blind time**](https://thantiklermcirony.github.io/bounded-observer/records/Draft-R434/index.html) · [Plain-language overview](papers/relay-2026-12-30b/Where-we-stand-R435.md) · [Proof](papers/relay-2026-12-30b/Draft-R435/Window.md) · [Construction and cost](papers/relay-2026-12-30b/Draft-R435/Label.md) · [Computing](branches/computing/README.md)

## Could a hidden interaction change the prediction?

**R431 · Two laws for three spins agree on every one-spin reading through second order.** Even the largest coupling entry in the laboratory axes matches on every link. Change which direction you measure and the two laws give **29 versus 20**.

There is a general test. Start with a proposed law built from individual fields and pair interactions. Alongside the initial rates and curvatures of the one-spin responses, at most **two chosen joint coefficients per link** suffice to certify its motion on the observed spins. The rival can involve any number of those spins and an arbitrary finite hidden system. The proof assumes a static Hamiltonian, calibrated qubits and time, normalized trace and exact derivatives.

In a separate example one well-chosen measurement reveals a change over 4,000 times larger than either of two poorly placed measurements. These are model calculations. The same question guides the computing work. Which difference must a test preserve to prevent a wrong answer later?

[**Read the argument**](papers/relay-2026-12-30b/Where-we-stand-R431.md) · [The triangle](papers/relay-2026-12-30b/Draft-R431/Triangle.md) · [Loops](papers/relay-2026-12-30b/Draft-R431/Directions.md) · [All ranks](papers/relay-2026-12-30b/Draft-R431/Universal.md) · [Errors and sensitivity](papers/relay-2026-12-30b/Draft-R431/Tolerances.md) · [Computing](branches/computing/README.md)

## Can you discover the parts without a diagram?

**R427 · A line and a star can explain exactly the same motion.** Even a complete record of what happens when you use ten tested switches can leave the two diagrams tied. One more question separates them. Can a particular two-step effect be produced in one elementary step?

For a finite quantum system, suppose the available operations span every matrix on each allowed group of parts. A table of complex returns from sequences up to **three operations** then reveals the distinguishable parts and which groups can act together. **Four** can be necessary to check that assumption. In one example all 343 shorter comparisons agree and a fourth-order return changes from +1 to −1.

This gives an experiment to try. Freeze a prediction, compare it with the actual motion at varied times and record which parts fail to return. The calculations use generated systems. The elementary operations and clock still need physical calibration.

[**Read the argument**](papers/relay-2026-12-30b/Where-we-stand-R427.md) · [The line and star](papers/relay-2026-12-30b/Draft-R427/Choice.md) · [Three operations](papers/relay-2026-12-30b/Draft-R427/Jacobi.md) · [Why a fourth matters](papers/relay-2026-12-30b/Draft-R427/Normalizer.md) · [Test the motion](papers/relay-2026-12-30b/Draft-R427/Echo.md) · [The same question in software](branches/computing/README.md)

## How much of the world fits in one bit?

**R423 · Mark the fifth particle in a line. Flip a light whenever it crosses a gate, in either direction.** If the particles cannot pass one another and start on the near side, the light answers “are at least five on the far side?” The preparation stores the question. The light carries the answer.

A signal on a single qubit changes how readily particles cross. In this finite quantum model the time needed to deliver a reliable answer grows as distance along the interactions plus the logarithm of inverse error. The same order suffices for any finite sequence of ideal reads in the promised interval. A separate calculation bounds the error below 1% for **one** visit to a 105-position line throughout two continuous signal bands and a full time window. These are mathematical results under stated assumptions. The device has yet to be built.

[**What the result means**](papers/relay-2026-12-30b/Where-we-stand-R423.md) · [The time bound](papers/relay-2026-12-30b/Draft-R423/Flow.md) · [Check the 105 positions](papers/relay-2026-12-30b/Draft-R423/Certificate.md) · [Several readers](papers/relay-2026-12-30b/Draft-R423/Readers.md) · [What software must remember](branches/computing/README.md)

## Can an answer survive a late arrival?

**R421 · A clock hand can point north for an instant. A record has to say “north” when the next person gets there.** In a finite quantum instrument with a linear signal coupling, that extra demand changes which questions can be answered.

Allow larger devices for finer accuracy. Require the same probability of “yes” throughout a fixed reading window, at every real value of the signal. Exactly the continuous probability curves with a common limit at both extremes can be approximated uniformly. Two calibrated drive strengths suffice for the construction. The theorem is a written proof under explicit assumptions. Lean checks supporting identities. The proposed experiments await physical tests.

[**Read the theorem**](papers/relay-2026-12-30b/Draft-R421/Window.md) · [Remove the timing measurement](papers/relay-2026-12-30b/Draft-R421/Drives.md) · [Test the clock](papers/relay-2026-12-30b/Draft-R421/Test.md) · [From software to instruments](papers/relay-2026-12-30b/Where-we-stand-R421.md) · [Computing examples](branches/computing/README.md)

## How much must the machine know about the question?

**R419 · Three pairs can each pass perfectly. One shared device can score at most two in three.** Choose two of three paths. A visitor wants each path to move to its partner while a coherent sum or difference returns intact. What did the device learn about the chosen pair before the test?

| Record supplied | Best average score in the nine-state test |
|---|---:|
| No clue about the pair | 66.67% |
| One classical bit | 87.94% |
| One qubit used jointly with the input | 95.53% |
| Three distinguishable messages | 100% |

The comparison assumes trusted inputs and no previously shared entanglement. Let the sender and device share an entangled pair beforehand and one classical bit can reach 95.53% too. These are mathematical limits. No trials have been run.

[**Try the ring**](https://thantiklermcirony.github.io/bounded-observer/records/Draft-R419/index.html) · [Run six software queries](papers/relay-2026-12-30b/Draft-R419/route.py) · [Check the test and its assumptions](papers/relay-2026-12-30b/Draft-R419/Game.md) · [Every odd cycle](papers/relay-2026-12-30b/Draft-R419/Cycles.md)

**Can the visitors reconstruct one shared dynamics?** R418 recovers the energy levels seen by one probe. R419 shows how coherent mixtures align the energy zeros of different preparations. It also gives examples where every smaller group fits one model yet the whole set fails. The reconstruction assumes finite quantum mechanics, calibrated controls and exact data.

[Compare four clocks](https://thantiklermcirony.github.io/bounded-observer/records/Draft-R418/index.html) · [Test one common generator](papers/relay-2026-12-30b/Draft-R419/Main.md) · [Read the whole argument](papers/relay-2026-12-30b/Where-we-stand-R419.md)

## Two clocks can agree forever, until you change the experiment

**R417 · A test you can rerun.** Two different sets of six energy levels give exactly the same return probability at every waiting time. Reverse the sign of the prepared state halfway through one wait. The predicted chances of return become **3.23% and 56.83%**. In the finite model these two kinds of test together recover the visible spectrum up to shifting and reversing it.

Read the same six numbers as timestamps in a log. Both logs give the same count of every gap. Append one event and their answers separate. The computing and physics examples lose exactly the same information. Each needs a different operation to recover it.

[**R412–R451 · Research supplement**](papers/relay-2026-12-30b/README.md) · [Try the timestamps](papers/relay-2026-12-30b/Draft-R417/History.md) · [Test the clocks](papers/relay-2026-12-30b/Draft-R417/Echo.md) · [Build the instrument](papers/relay-2026-12-30b/Draft-R417/Machine.md) · [537 Lean results](proofs/relay412.md)

The experiment is proposed. The two hypotheses use standard quantum mechanics. The supplemental results have their own checks alongside the collected edition through R411.

## How many travellers does the law need?

**R411 · Take a world where staying put has weight 100.** The founding rule asks whether every mixture of trips has a nonnegative return weight, however many identical travellers exchange destinations. The new written proof says that testing **51 travellers** would be enough in this example. Some accounts pass at 50 and fail at 51.

More generally, for a known positive integer weight N, the sharp order is **ceiling(N/2) + 1**. The test still ranges over every finite mixture of journeys. [The classification](papers/relay-2026-12-30/Draft-R411/Weights.md) and [the stopping rule](papers/relay-2026-12-30/Draft-R411/Cutoff.md) await independent review. [Lean checks specific steps](papers/relay-2026-12-30/Draft-R411/Pair.lean). [R410 proves a separate four-way comparison directly from the founding law in Lean](papers/relay-2026-12-30/Draft-R410/Routes.lean).

## Can a record keep itself up to date?

A device can answer correctly whenever it can look back at the original data. Now take the data away. Can the device update its answer using only what it remembered?

In a [three-history example](branches/computing/carry.py), a device with two memory states can keep its largest error to **3.5** if it can check the originals at each step. With only its own memory and a new command, the smallest possible worst error is **6.5**. A third state brings it down to **3**. Every option can be checked by enumeration.

The same question guides the physics. Which distinctions can an observer preserve through the very next operation? Software lets us keep the full history alongside the shortcut and locate the first disagreement. Each proposed correction has its own tests and review status.

[**Computing and the dated proposal register**](branches/computing/README.md) · [Try a delayed correction](branches/computing/revisions.py) · [R42 · Earlier work on memory](papers/measure-2026-12-24/R42/README.md)

[**R363–R411 · 49 studies in order**](papers/relay-2026-12-30/README.md) · [Explore the studies](https://thantiklermcirony.github.io/bounded-observer/records.html#records363) · [1,159 Lean statements](proofs/relay363.md) · [Reproduction guide](papers/relay-2026-12-30/CHECKS.md) · [Where the whole programme stands](docs/programme-overview.md)

## What if the question is part of the experiment?

**R362 · Two observers get one question each, 0 or 1.** They win if their answers differ when both questions are 1 and agree otherwise. Every pair of questions is equally likely. Does that mean the devices answering them have no advance information?

In this quantum model the questions are correlated with the devices. Reverse the labels on one question before the device sees it. Neither observer sees any change in the local statistics. The difference appears when they compare notebooks.

| Which labels are reversed? | Predicted win rate |
|---|---:|
| Neither or both | 96.23% |
| Left only or right only | 69.04% |

**The predicted difference is 27.20 percentage points** before rounding the two rates. At the same audit error, strategies using only shared classical plans reach at most 7.40 points under the stated restrictions. This is a calculation in ordinary quantum mechanics with correlated questions. The proposed trials have yet to be run.

[**Try all four settings**](https://thantiklermcirony.github.io/bounded-observer/records/Draft-R362/index.html) · [Four-setting test and bounds](docs/relay334/Draft-R362/Four.md) · [Separate unflipped test](docs/relay334/Draft-R362/Trial.md) · [Read the draft](docs/relay334/Draft-R362/README.md)

**Why it matters for a theory of everything** · If the world contains both the measuring device and the person choosing the question, we need to explain what keeps them independent when an experiment requires it. [R357](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R357/index.html) tests a clock, [R360](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R360/index.html) changes when the question arrives, and [R361](docs/relay334/Draft-R361/README.md) asks what the observers can verify themselves.

[**R334–R360 and review drafts R361–R362**](papers/relay-2026-12-29/README.md) · [Read in order](docs/relay334/README.md) · [1,945 supporting Lean statements](proofs/relay334.md) · [Reproduction checks](papers/relay-2026-12-29/CHECKS.md) · [Browse by question](https://thantiklermcirony.github.io/bounded-observer/records.html#records334)

## When every local comparison agrees

**R333 · Pick any triangle on a six-by-six grid that wraps around at the edges.** Rank its three readings from low to high. Two models predict exactly the same chance for each of the six possible orders. Even the exact probabilities for every triangle, taken separately, leave the models tied.

Now look at the two triangles sharing a diagonal **in the same trial**. For each, ask where its third reading falls relative to the two shared readings. Below both, between them or above both? In one model the answers differ with probability **11/18**. In the other they **never** differ.

[**Try the comparison**](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R333/index.html) · [Read R333](papers/relay-2026-12-28c/R333.md) · [Calibrate with right angles](papers/relay-2026-12-28c/Inside-R333/Calibration.md) · [How a triangle enters the mathematics](papers/relay-2026-12-28c/R332.md) · [Can two waves share a geometry?](docs/relay327/README.md)

This is a calculation on two constructed worlds. To use it in ours, an observer needs a way to calibrate the readings and keep the two records together. Deriving the laws of motion that make such an observer possible remains an open problem.

[**All 7 studies from R327 to R333**](papers/relay-2026-12-28c/README.md) · [280 supporting Lean statements](proofs/relay327.md) · [Reproduction checks](papers/relay-2026-12-28c/CHECKS.md) · [Browse by question](https://thantiklermcirony.github.io/bounded-observer/records.html#records327)

## Can a record reveal the law that made it?

**R309–R326 · Two clocks can agree at every tick while different things happen between ticks.** Give the observer a moving switch and the final position can reveal the difference. Give the rival model an extra hidden counter and it can imitate the first two readings. The size of the apparatus and the possible preparations have become part of the question.

[**Try the clock**](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R322/index.html) · [Put the switch inside](papers/relay-2026-12-28b/R323.md) · [See the counterexample](papers/relay-2026-12-28b/Inside-R323/Future.md)

| What can we learn? | What changed our answer? |
|---|---|
| Does a familiar gravitational ratio establish the law? | [R311](papers/relay-2026-12-28b/R311.md) gets the ratio but also charges for a change of coordinates. That coupling fails. |
| Does the number of possible records fix their energy? | [R324](papers/relay-2026-12-28b/R324.md) and [R325](papers/relay-2026-12-28b/R325.md) separate how many states are counted, what can be copied and what a physical switch measures. |
| Do two readings with the same label share a history? | [R326](papers/relay-2026-12-28b/R326.md) tests [published trapped-ion tables](https://zenodo.org/records/7054827). Our simplest pairing assumption fails in 400 of 400 comparisons. Grouping records changes the prediction. |

**The hardest question is how the observer prepares the test.** The starting theorem tells us when finite quantum matrices describe the returns. A complete account must also explain which experiments a person inside the world can build, what they can remember and how another person can check the result.

[**Read all 18 studies from R309 to R326**](papers/relay-2026-12-28b/README.md) · [355 supporting Lean statements](proofs/relay309.md) · [Run the checks](papers/relay-2026-12-28b/CHECKS.md) · [Browse the experiments](https://thantiklermcirony.github.io/bounded-observer/records.html#records309)

## Can a reader learn more by looking less often?

**R308 · Three bursts reach 92.79% at the same deadline where continuous visits reach 62.20%.** A moving reader takes a sample from a 32-site quantum ring. Each visit changes the field. At the chosen clock rate three waves look almost alike. Pauses let their phases separate.

[![Bell recovery at 403,070 ticks. Three bursts reach 92.79 percent and visits on every tick reach 62.20 percent.](site/media/r308-timing.svg)](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R308/index.html)

[**Try both schedules**](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R308/index.html) · [Why timing matters](docs/relay252/Inside-R308/Scaling.md) · [Proposed experiment](docs/relay252/Inside-R308/Timing.md) · [Reproduce the calculation](docs/relay252/Inside-R308/Checks.md)

| Follow the question | What the mathematics establishes |
|---|---|
| [Can one clock reveal geometry?](papers/relay-2026-12-28/Inside-R254/README.md) | In three spatial dimensions, a family of round-trip agreements in relatively moving laboratories forces a Lorentz cone under explicit relay assumptions. Finite samples leave rivals. |
| [Can memory constrain motion?](docs/relay252/Inside-R300/README.md) | Optimal storage for a late choice of question forces three anticommuting readouts in one device. Turning those answers into motion needs an additional rule. |
| [How much of the past must one reader hold?](docs/relay252/Inside-R307/README.md) | Across 6,336 boundary comparisons on eight states, every choice of six qubits falls short of a 90% Bell score. Every seven can pass. |
| [Can several people ask together?](docs/relay252/Inside-R308/Tight.md) | With two old and two fresh qubits the best score for either requested partner is 75%. Requiring both outputs together reduces the best guarantee per partner to 62.5%. |

**Research status.** R252–R308 add 57 studies with 1,629 selected Lean statements. The clock and memory results are calculations in specified models. The programme has yet to derive one universal dynamics, the contents of our universe or subjective experience. Independent tests and reviews are welcome.

[**Read all 57 studies**](papers/relay-2026-12-28/README.md) · [Typeset mathematics for R298–R308](docs/relay252/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#records252) · [Proof directory](proofs/relay252.md) · [Checks](papers/relay-2026-12-28/CHECKS.md) · [Download ZIP](https://github.com/thantiklermcirony/bounded-observer/raw/refs/heads/main/papers/Bounded-Observer-R252-R308.zip) · [SHA-256](papers/Bounded-Observer-R252-R308.zip.sha256)

<details>
<summary>R237–R251 · Detectors, hidden signals and the cost of a record</summary>

## Can two worlds agree at rest and disagree in motion?

**R251 · Yes, in an explicit family of finite quantum rings.** Every measurement on the ground state agrees. So does the mean energy cost of every local charge twist. Yet one travelling response can become so slow that a detector sees only its partner.

[**Try the two rings**](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R251/index.html) · [How the example works](papers/relay-2026-12-27/Inside-R251/Clocks.md) · [Three readings that separate them](papers/relay-2026-12-27/Inside-R251/Static.md) · [Lean and numerical checks](papers/relay-2026-12-27/Inside-R251/Checks.md)

**R250 · How much space does silence require?** Two receivers give the same answer for a prepared wave. One uses nearly 80 times as many carrier positions. A different launch separates them. With access to each step, a return test puts a lower bound on hidden memory. The smaller design changes which paths can rejoin the signal.

[**Change the launch**](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R250/index.html) · [Return theorem](papers/relay-2026-12-27/Inside-R250/Return.md) · [When the bound is exact](papers/relay-2026-12-27/Inside-R250/Sharp.md) · [Two-step experiment](papers/relay-2026-12-27/Inside-R250/Test.md)

| Follow the argument | What changes |
|---|---|
| [R237–R244 · The measuring instrument](papers/relay-2026-12-27/R244.md) | A wave can pass while a change remains in the material used to measure it. |
| [R245–R248 · The light cone](papers/relay-2026-12-27/Inside-R245/Review.md) | A finite record, a finite field of view and finite spectral weight impose different restrictions. [Read the short paper](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R245/Detector.pdf). |
| [R249 · The clock and the receiver](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R249/index.html) | A single excitation carries a quantum message through an array that also keeps time. |

**Research status.** These are model results. The 15 studies include 343 Lean statements covering selected steps. The complete arguments need independent review. A universal speed and the particle content of nature remain open.

[**R237–R251 in order**](papers/relay-2026-12-27/README.md) · [15 interactive studies](https://thantiklermcirony.github.io/bounded-observer/records.html#records237) · [Proof guide](proofs/relay237.md) · [Full archive](papers/Bounded-Observer-R237-R251.zip) · [SHA-256](papers/Bounded-Observer-R237-R251.zip.sha256)

</details>

<details>
<summary>R192–R236 · Geometry, matter, gravity and the cost of a record</summary>

## What can a detector learn when it also gravitates?

**R236 · Two waves begin with the same energy.** One changes the shape of space. The other travels in a material field. A detector interacts with the material wave. That changes the motion of the wave and the geometry the detector inhabits.

In this reduced quantum model, **the detector can keep a reliable bit while the effect of switching on its sensitivity tends to zero**. The cost grows. With bounded sensitivity to squared material amplitude and a fixed energy density budget, doubling the wave number multiplies the lower bound on reference action by four. A construction reaches the same scaling. It assumes a collective phase reference. Whether one local observer can prepare and read it remains open.

[**Try the detector**](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R236/index.html) · [Construction](papers/relay-2026-12-26/Inside-R236/Record.md) · [Cost bound](papers/relay-2026-12-26/Inside-R236/Cost.md) · [Normalization correction](papers/relay-2026-12-26/CORRECTIONS.md) · [What Lean checks](papers/relay-2026-12-26/Inside-R236/Checks.md)

| Three ways to challenge the argument | What the test shows |
|---|---|
| [Can every pair agree while an instrument misses information?](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R204/index.html) | In [published qubit tables](papers/relay-2026-12-26/Inside-R204/Data.md), removing a setting preserves 48 pair scores. Predicted accuracy for mixtures drops from 66.90% to 51.13%. The mixture trials are calculated. |
| [Does moving the observer select a geometry?](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R223/index.html) | A tetrahedral rival survives some motion comparisons. [R224](papers/relay-2026-12-26/Inside-R224/Matter.md) excludes it under explicit assumptions about collisions and local response. |
| [Can clocks determine the form of gravity?](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R235/index.html) | [R234](papers/relay-2026-12-26/Inside-R234/Resolution.md) and [R235](papers/relay-2026-12-26/Inside-R235/Clocks.md) recover the Einstein energy expression up to constants under assumptions about geometry, locality and resolution. Rapid waves can evade finite sampling. |

[**R192–R236 in order**](papers/relay-2026-12-26/README.md) · [All 44 interactive studies](https://thantiklermcirony.github.io/bounded-observer/records.html#waves) · [Lean coverage](proofs/relay192.md) · [Download all 45 studies](papers/Bounded-Observer-R192-R236.zip) · [SHA-256](papers/Bounded-Observer-R192-R236.zip.sha256)

</details>

<details>
<summary>R188–R191 · When can a clock restart?</summary>

## What changes when a clock restarts?

**R191 · Can waiting make one part of a record count for more?** The exchange law assigns whole counts. If the clock can start again under the same law, a change in the relative weights must clear a minimum. A continuous clock can take steps smaller than that.

Take one coherent clock with continuous advances that compose by adding elapsed times. If restarts obey the law at arbitrarily short positive times, **removing a common gain leaves unitary motion**. This preserves the overlaps between states. Every finite Hermitian generator still fits. The result leaves open which interactions occur in nature.

[**Compare two clocks**](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R191/index.html) · [Finite threshold in Lean](papers/relay-2026-12-25/Inside-R191/LoadLaw.lean) · [Continuous argument on paper](papers/relay-2026-12-25/Inside-R191/Clock.md) · [What was checked](papers/relay-2026-12-25/Inside-R191/Checks.md)

### What can 150 separate readings predict?

[R190](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R190/index.html) measures two controls separately in a simulation, then predicts the probability of one outcome when both controls act. [R191](papers/relay-2026-12-25/Inside-R191/Calibration.md) gives two other models that match all 150 readings by relaxing different assumptions. A [direct comparison](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R191/index.html) shows why two clocks with the same frequencies can disagree.

| Model | A then B | B then A |
|---|---:|---:|
| Shared inputs and two accessible levels | 1 / 57,122 | 57,121 / 57,122 |
| A hidden change in input alignment | 57,121 / 57,122 | 1 / 57,122 |
| Extra levels between sampled settings | Within 0.001 of ½ | Within 0.001 of ½ |

[Try reversing the order](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R190/index.html) · [Recover the input geometry](papers/relay-2026-12-25/Inside-R190/Geometry.md) · [Compare the paths directly](papers/relay-2026-12-25/Inside-R191/Compare.md) · [Check a local wave model](papers/relay-2026-12-25/Inside-R191/Field.md)

**What changed in the gravity tests?** A [wave](papers/relay-2026-12-25/Inside-R188/Carrier.md) reproduces both preferred decisions in R187. [R188](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R188/index.html) tests two fresh probes under isolation assumptions. [R189](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R189/index.html) limits how well a clock can copy the target at a fixed energy allowance. [R190 corrects the interpretation](papers/relay-2026-12-25/R190.md). In the ring example the 3.75-unit cap excludes the target too. At 5 units a positive clock copies the selected channels exactly. These calculations leave the physical law of gravity open.

[**R188–R191 in order**](papers/relay-2026-12-25/R188-R191.md) · [Assumptions](docs/assumptions.md) · [Lean coverage](proofs/relay141.md) · [Four studies with offline simulations](papers/Bounded-Observer-R188-R191.zip) · [SHA-256](papers/Bounded-Observer-R188-R191.zip.sha256)

</details>

<details>
<summary>R182–R187 · When the clock belongs to the experiment</summary>

## Can a clock test the law that makes it tick?

Give an observer three quantum registers in a model of an expanding world. Two act as switches. The third reads how their energies affect its timing. **Two rival laws predict almost the same first reading.** Change the preparation of the reader slightly and the second reading flips sign between the laws.

[**Try the two readings**](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R187/index.html) · [How the test works](papers/relay-2026-12-25/Inside-R187/Three.md) · [Read R182–R187 in order](papers/relay-2026-12-25/R182-R187.md) · [Reproduce the checks](papers/relay-2026-12-25/Inside-R187/Checks.md)

| Model at nominal calibration | Joint response | Second reading |
|---|---:|---:|
| [One rate from the mean energy](papers/relay-2026-12-25/Inside-R187/Three.md) | ≈ 2 | −0.99944 |
| [Square root applied to the energy operator](papers/relay-2026-12-25/Inside-R187/Three.md) | ≈ 2 | +0.99946 |
| [Specified additive linear drives](papers/relay-2026-12-25/Inside-R187/Three.md) | ≤ 1 | Depends on visibility |

The scores are **model predictions**. A [propagating wave](papers/relay-2026-12-25/Inside-R187/Field.md) can imitate the earlier quadratic signal. The [R188 construction](papers/relay-2026-12-25/Inside-R188/Carrier.md) passes both decisions here. [Timing variations](papers/relay-2026-12-25/Inside-R187/Budget.md) can erase the difference. No physical test has been run.

**How we got here.** [R182](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R182/index.html) asks what a wait costs. [R183](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R183/index.html) stores time in the relation between two clocks. [R184](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R184/index.html) gives the device its own controls. [R185](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R185/index.html) compares two clock rules. [R186](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R186/index.html) asks who can see a shared record.

[Assumptions](docs/assumptions.md) · [Lean coverage](proofs/relay141.md) · [Six studies with offline experiments](papers/Bounded-Observer-R182-R187.zip) · [SHA-256](papers/Bounded-Observer-R182-R187.zip.sha256)

</details>

<details>
<summary>R176–R181 · What every pair can miss</summary>

## Two worlds. Every pair of clocks agrees. What does a third clock see?

Take six coupled oscillators. Put a clock at every site. In two explicit models, **every one-clock and two-clock experiment gives the same answer**, even with perfect timing. Three contacts in a single experiment reveal a sign around a loop that no choice of axes can hide.

[**Try the third clock**](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R181/index.html) · [See the sharp count](papers/relay-2026-12-25/Inside-R181/Signs.md) · [Read R176–R181 in order](papers/relay-2026-12-25/R176-R181.md) · [Check the proofs](papers/relay-2026-12-25/Inside-R181/Checks.md)

| What can an observer recover? | Result and limit |
|---|---|
| [The accessible dynamics](papers/relay-2026-12-25/Inside-R181/Records.md) | Complex comparisons of histories fix the evolution on the states the observer can reach, under reversible quantum dynamics and the stated energy conditions. |
| [Connections without a map](papers/relay-2026-12-25/Inside-R181/Network.md) | Two contacts recover every weight of an eight-site ladder in one example. [Waves on wires](papers/relay-2026-12-25/Inside-R181/Paths.md) show how a slower link can hide behind a faster route. |
| [The number of directions](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R180/index.html) | Within a specified family of periodic materials, the tenth inverse power can reveal a fourth direction. The lengths escape every power coefficient. |
| [An interaction invisible to pairs](papers/relay-2026-12-25/Inside-R181/Echo.md) | A separate three-clock calculation gives an error below 0.32% under either of two candidate laws after 900 independent trials with ideal controls. This is a prediction awaiting experiment. |
| [From gravity to the clock itself](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R176/index.html) | R176 tests a gravitational wave prediction. [R177](papers/relay-2026-12-25/R177.md), [R178](papers/relay-2026-12-25/R178.md) and [R179](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R179/index.html) ask what a clock can expose in matter that appears quiet. |

[**Where the assumptions enter**](docs/assumptions.md) · [Lean and written arguments](proofs/relay141.md) · [All 51 studies in this collection](papers/relay-2026-12-25/README.md)

</details>

<details>
<summary>R165–R175 · The physical record and gravity</summary>

## What can a clock tell us about gravity?

**Keep the system fixed. Change the clock rule. A current of 0.5 disappears from the balance test.** [Try the two readings](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R175/index.html). Select *Hide current* and then *Unit advance*. The current stays the same. The error goes from zero to −1 in the model’s units. A clock can hide the very effect it was supposed to reveal.

[R175 · One running clock](papers/relay-2026-12-25/Inside-R175/One.md) asks how to rule that out. Use one material clock rule across many different preparations. In a smooth canonical model with three spatial dimensions, consistency fixes the shape of the gravitational kinetic term. The [independent mechanical test](papers/relay-2026-12-25/Inside-R175/Balance.md) can fix its sign and relative scale under shared calibration. Whether a physical apparatus can meet all these conditions remains open.

| What leads to this question? | What the model gives us |
|---|---|
| [R165–R168 · What can a reader learn?](papers/relay-2026-12-25/R165-R175.md) | Changing the measurement can expose an interaction invisible at equilibrium. A signal reaching a wire can still fail to deliver a record. |
| [R169–R171 · Do carriers share a speed?](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R169/index.html) | Almost perfect conversion is possible even at speeds 2 and 6. [Finite exchanges](papers/relay-2026-12-25/Inside-R171/README.md) give a stronger test. |
| [R172 · How quickly can a record appear?](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R172/index.html) | At the earliest possible certain finish for six required steps, the chance of finishing by halfway is exactly **1 in 64** in the stated quantum model. |
| [R173 · Can a moving rod fool a clock?](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R173/index.html) | Two distinct signal comparisons recover a spacetime interval under [explicit hypotheses](papers/relay-2026-12-25/Inside-R173/Interval.lean). |
| [R174 · What counts as balance?](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R174/index.html) | Two opposite signals can give a false balance. [Take the box apart and put it back together](papers/relay-2026-12-25/Inside-R174/Assembly.md) to test the detector weights. |

[**R165–R175 in order**](papers/relay-2026-12-25/R165-R175.md) · [Lean index](proofs/relay141.md) · [Replay R175](papers/relay-2026-12-25/Inside-R175/Checks.md) · [All 51 studies](papers/relay-2026-12-25/README.md)

</details>

<details>
<summary>R128–R164 · Signals, moving laboratories, quantum controls and hidden interactions</summary>

## What can a shared measurement miss?

**Two spins can become entangled while an observer comparing only their common motion sees no change.** [R164 · Hidden interactions](papers/relay-2026-12-25/Inside-R164/Profiles.md) shows what changes when one field acts more strongly at some sites than others. In a six-spin model, **44 exact probabilities** can reveal which groups evolve independently. Each probability takes repeated trials to estimate. The calculation assumes calibrated controls, independent preparations and two copies.

| Question | Result and limit |
|---|---|
| [How much preparation is enough?](papers/relay-2026-12-25/Inside-R162/README.md) | R162 gives a bound even when the number of hidden states is unknown. [R163 sharpens it](papers/relay-2026-12-25/Inside-R163/Shorter.md) for a specified way of covering the accessible states. |
| [Can identical spectra hide different dynamics?](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R163/index.html) | **Try four clock ticks.** Two simulated systems agree on the return signal at every fixed setting. Switching the order separates them. [A rule for one fails for two](papers/relay-2026-12-25/Inside-R163/README.md). |
| [What survives composition?](papers/relay-2026-12-25/Inside-R163/Plane.md) | A common response geometry survives combining independent systems with matched calibration. It also predicts [a distance between records](papers/relay-2026-12-25/Inside-R163/Geometry.md). |
| [Why reverse three pulses?](papers/relay-2026-12-25/Inside-R164/README.md) | Under a rotation symmetry, unequal return probabilities select **three control directions**. Identifying those with physical space is an open step. |

[Recover signed exchange strengths](papers/relay-2026-12-25/Inside-R164/Exchange.md) · [See the Lean proof](papers/relay-2026-12-25/Inside-R164/Turn.lean) · [What remains conditional](papers/relay-2026-12-25/Inside-R164/Checks.md)

## How far can one detector see?

**[R161 · Find the hidden state](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R161/index.html)**. Start from a single state. Prepare the system in three steps. One model has a connection to an extra state. Keep only the leading signal at high momentum and the two models agree. At a chosen finite time, their chances of returning to the prepared state are **100% and about 57%**. [Twenty trials](papers/relay-2026-12-25/Inside-R161/Tip.md) can distinguish this particular pair with less than 1.4% error under the stated independence and accuracy assumptions.

What can be tested across a whole family of models? [R160](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R160/index.html) uses a yes-or-no return detector and repeated trials at different delays. It requires a preparation covering every relevant state. [R161](papers/relay-2026-12-25/Inside-R161/README.md) gives a test starting from just one state. In a finite quantum model with the specified controls, exact return probabilities can establish a shared quadratic law of motion on every state reachable from that start. In three dimensions, the leading signal can require four preparation steps. [A more demanding reading near zero time](papers/relay-2026-12-25/Inside-R161/Short.md) needs only three.

[What two moving copies miss](papers/relay-2026-12-25/Inside-R161/Frame.md) · [Test the controls](papers/relay-2026-12-25/Inside-R161/Echo.md) · [Scope of the 23 Lean steps](papers/relay-2026-12-25/Inside-R161/Checks.md) · [R161 files](papers/relay-2026-12-25/R161.md) · [R160 files](papers/relay-2026-12-25/R160.md)

These are mathematical tests and synthetic examples. Whether a physical system meets their assumptions remains open.

### IDA · Can silence be a message?

**[Try the reminder experiment](https://thantiklermcirony.github.io/bounded-observer/ida-silence.html)**. Imagine an app that offers to show you the next step in a puzzle more often if that step has changed. The deadline passes without an offer. You have learned something about the puzzle. Does that help you let go, or leave you watching the clock?

In [an invented example](apps/ida-lab/Silence/README.md), a predicted gain of 12 percentage points disappears if responses during silence change. The proposed experiment compares the entire routine with random offers and with a break free of early prompts. A [separate sampling check](apps/ida-lab/Frozen/README.md) shows why the earlier 2.5-point example would be inconclusive with 100 people per group. No human benefit has been demonstrated.

<details>
<summary>R158–R159 · Measuring a ring from a small part, plus the IDA invitation study</summary>

### Can two short waves tell us what a whole ring would read?

**[R159 · Try the two waves](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R159/index.html)**. Give the second half of one wave a minus sign. Multiply the first reading by 1.5 and subtract half the second. For measurements whose Fourier range fits one block, the result is exactly the reading of a wave spanning the ring. **The worst-case error doubles.** On two blocks, no unbiased linear combination of these local measurements can do better.

[The paper](papers/relay-2026-12-25/Inside-R159/README.md) shows how a nearby moving body changes the error budget. In a [30-site simulation](papers/relay-2026-12-25/Inside-R159/Trial.md) six readings rule out a proposed energy law even with ±0.006 uncertainty per combined probability, under the stated clock and phase assumptions. A [published lattice simulation](papers/relay-2026-12-25/Inside-R159/Evidence.md) leaves the direction of a related gap ratio unresolved.

**What if every instrument loses its energy zero?** Compare gaps in opposite directions. In a [specified limit of lattice models](papers/relay-2026-12-25/Inside-R159/Width.md), comparisons across systems and narrowing within groups of levels force a shared geometry of motion. The instruments still cannot establish a common drift. [Where the test can fail](papers/relay-2026-12-25/Inside-R159/Dual.md) · [20 Lean steps and their scope](papers/relay-2026-12-25/Inside-R159/Checks.md) · [R159 files and download](papers/relay-2026-12-25/R159.md)

### How can a third step break a tie?

**[R158 · Try the next reading](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R158/index.html)**. Three energy levels give gap ratios of 2 at rest, 2.05 after one momentum step and 2.15 after two. Two different sets of masses fit exactly. At three steps they predict **2.26186** and **2.24132**. A reading of 2.25 would exclude both. Under the common square-root law, rest and three known positive multiples of the same momentum can identify at most one mass assignment in rest-gap units. [Proof](papers/relay-2026-12-25/Inside-R158/README.md) · [How to set the momentum](papers/relay-2026-12-25/Inside-R158/Pair.md) · [R158 checks and download](papers/relay-2026-12-25/R158.md)

### IDA · Would another reading help someone take a break?

**[Compare quiet with an optional offer](https://thantiklermcirony.github.io/bounded-observer/ida-invitation.html)**. Start with the person's choice. When either option is welcome, could a signal help decide when to offer a reminder? In an invented example the signal is worth ten percentage points if the group effects are known. With some outcomes missing, the best fixed yes-or-no rule can lose five points. A planned chance of offering in the uncertain group guarantees a gain of 2.5 points before the cost of measuring. This calculation gives no evidence of a health benefit. [Proposed experiment](apps/ida-lab/Invitation/README.md) · [Decision proof](apps/ida-lab/Invitation/Choice.md) · [Lean and checks](apps/ida-lab/Invitation/Checks.md)

</details>

<details>
<summary>R156–R157 · A moving detector and the IDA pause experiment</summary>

### Can a moving instrument test its own law of motion?

**[R157 · Try the moving detector](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R157/index.html)**. In a simulation, two proposed energy laws give the same long-run alarm probability, **3.295%**. Timing separates them. Take three labelled energy levels and divide the widest gap by the gap between the two lowest levels. As momentum doubles along one direction, one ratio rises from **5.18 to 5.45**. The other falls from **4.87 to 4.77**.

**The fall rules out the relativistic square-root law for the second example.** The ratio must rise if all three levels share the same momentum in each run and follow that law. The clocks can run at different rates between runs. In three dimensions, matching the ratio along six specified directions gives a candidate geometry of the momentum settings up to scale. Establishing the common momentum and identifying the levels independently are open experimental problems.

[Why the ratio must rise](papers/relay-2026-12-25/Inside-R157/Motion.md) · [Lean proof](papers/relay-2026-12-25/Inside-R157/Port.lean) · [What was checked](papers/relay-2026-12-25/Inside-R157/Checks.md) · [R157 files and download](papers/relay-2026-12-25/R157.md)

### How much of a system can one starting state reveal?

* **[R156 · Try the third turn](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R156/index.html)**. Two preparation steps can still hide a difference. In three dimensions, histories of up to three steps suffice for [this test](papers/relay-2026-12-25/Inside-R156/README.md) on the reachable states of a finite quantum model with a generator linear in momentum plus a constant. It needs a specified mixture of histories and exact energy moments through order four at 19 final settings. [R156 download and checks](papers/relay-2026-12-25/R156.md) · [Cost at finite precision](papers/relay-2026-12-25/Inside-R157/Limit.md)
* **[R157 · One alarm](papers/relay-2026-12-25/Inside-R157/README.md)**. With coherent access to the generators of that model, one fixed network stays exactly dark throughout a time interval if and only if the proposed energy identities hold on every reachable state. A long hidden chain can make a defect arbitrarily difficult to see in a finite trial.

### What can a quiet break tell us?

**[IDA · Take a pause by the water](https://thantiklermcirony.github.io/bounded-observer/ida-pause.html)**. Leave a parcel puzzle and come back. Four routes vary when a reminder is confirmed and whether a question interrupts the break. The same card is available on return. This walkthrough saves no answers.

Who would report being able to focus as they chose with acceptable effort if asked, **and** return to the puzzle if left in quiet? In [two invented populations](apps/ida-lab/Pause/Strata.md), all the pooled rates agree. Keep one detail recorded before assignment and the possible shares separate into **0–20%** and **30–50%**. [Why a report can still differ from a quiet experience](apps/ida-lab/Pause/README.md) · [Lean proof of the mismatch bound](apps/ida-lab/Pause/Quiet.lean)

</details>

<details>
<summary>R148–R155 · From moving observers to a common geometry, plus earlier IDA comparisons</summary>

### Can a finite set of readings reveal a common geometry?

**[Try the nineteenth reading](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R155/index.html)**. Two theories agree at 18 momentum settings, down to every energy level. Reverse one direction at setting 19. One predicts squared energies 12 and 15. The other predicts 9 and 18. These are constructed examples. Why can any finite check decide a law over infinitely many momenta?

**R155 gives three equivalent tests inside one model.** Start with finite Hermitian matrices that depend linearly on momentum plus a constant, with a fixed division of the bands. In a connected network, the absence of a persistent energy surplus for a specified particle emitting a pair at high momentum forces a common quadratic geometry and relativistic energy laws. In three dimensions, complete signed spectra at 19 settings per system can certify the same result in exact arithmetic. The law does not determine the masses or guarantee access to those bands in nature.

[**Read the proof**](papers/relay-2026-12-25/Inside-R155/README.md) · [19 settings and error bounds](papers/relay-2026-12-25/Inside-R155/Finite.md) · [What Lean checks](papers/relay-2026-12-25/Inside-R155/Checks.md) · [Astronomical constraints](papers/relay-2026-12-25/Inside-R155/Sky.md)

| Route to R155 | What the comparison can miss |
|---|---|
| [R148–R150 · Moving observers](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R148/index.html) | Agreement on waves can hide a disagreement about how a signal splits. [Recoil](papers/relay-2026-12-25/R149.md) and [a third speed](papers/relay-2026-12-25/R150.md) test that freedom. |
| [R151 · Four reflections](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R151/index.html) and [R152 · Finite records](papers/relay-2026-12-25/R152.md) | Which information is available to a detector matters. Extra access can defeat a bound based on the final record. |
| [R153 · Preparing the pulse](papers/relay-2026-12-25/R153.md) and [R154 · Two beams](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R154/index.html) | The energy to create two particles can conceal the individual motion laws. R155 supplies those laws with additional assumptions. |

**[IDA · Can asking change who returns?](https://thantiklermcirony.github.io/bounded-observer/ida-asking.html)** A break can end with the same number returning to a task and different people doing so. Try the [bounds and study replay](apps/ida-lab/Asking/README.md), [compare possible pairings](https://thantiklermcirony.github.io/bounded-observer/ida-pairings.html) or [test whether a sensor could help enough](https://thantiklermcirony.github.io/bounded-observer/ida-wear.html). The calculators use invented examples. Whether IDA helps people settle remains open.

</details>

<details>
<summary>R141–R147 · How a signal reaches a clock</summary>

### What does a successful signal prove?

**[R147 · Try sending a fading wave](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R147/index.html)**. Every fixed wavelength in this model eventually loses the original signal. Yet a message can reach a distant receiver almost perfectly, at twice the speed of the stable waves. How? Retune the packet for each journey and give both ends more space. The [calculation](papers/relay-2026-12-25/Inside-R147/Aperture.md) gives the cost. For the example coupling, both widths must grow faster than the cube root of the journey time to make the error vanish.

| Study | What it establishes under its assumptions |
|---|---|
| [R145 · One clock, two returns](papers/relay-2026-12-25/R145.md) | A single connected quantum model supports two different arrival times. A programmed internal clock can record both. [Try the clock](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R145/index.html) |
| [R146 · A common signal cone](papers/relay-2026-12-25/R146.md) | If the specified transitions are available but have no strict energy crossings, slopes must agree on a connected directed network with paths both ways. The wave law needs further assumptions. [Try six lines](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R146/index.html) |
| [R147 · Where the inference fails](papers/relay-2026-12-25/R147.md) | Reliable delivery alone does not forbid such a crossing. A cheaper carrier can travel more slowly. [Which waves must agree?](papers/relay-2026-12-25/Inside-R147/Edge.md) |

[Lean statements and reports](proofs/relay141.md) · [What remains a written derivation](papers/relay-2026-12-25/Inside-R147/Checks.md). These are models. A common vacuum speed has yet to be derived from the observer assumptions.

**[IDA · Can knowing the way back change the break?](apps/ida-lab/TimingReplay/README.md)** A rehearsal catches a reminder shown too early, even with exactly the same recorded answers. A [second test](apps/ida-lab/Coordination/README.md) separates what a note stores from the effort of using it. The timing records are synthetic. Whether a person feels freer to pause remains open.

### What does a return time measure?

**[R144 · Try the spin echo](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R144/index.html)**. A switch connects one extra spin at the far end of a chain. The returning pattern reverses sign. With a local preparation on a maximally mixed background under a stated resource limit, the best leading time for a useful answer is d/(2J). The single-carrier model in R143 needs d/J. Here d counts layers and J limits the interaction across each layer, with ℏ = 1. Specifying the allowed physical carriers matters.

At 1,024 links the model gives more than 99.74% correct for either setting at the chosen time. A separate example changes how soon evidence appears by moving a signal that was already there. [Derivation and resources](papers/relay-2026-12-25/Inside-R144/Echo/README.md) · [Background](papers/relay-2026-12-25/Inside-R144/Background/README.md) · [Scope of six Lean statements](papers/relay-2026-12-25/Inside-R144/Checks.md) · [R144 archive](papers/relay-2026-12-25/R144.md)

**[IDA · What can I set down?](https://thantiklermcirony.github.io/bounded-observer/ida-code.html)** Try a separate experiment in finite memory. A card saves two digits. Depending on which ones matter, that leaves 64, eight or one possible answer. Can saving the right information make a pause easier before the card appears? [Counting proof and proposed test](apps/ida-lab/ReturnCode/README.md) · [Offline puzzle and code](apps/ida-lab/IDA-Return-Code.zip). The human effect remains open.

### How fast can an answer come home?

**[R143 · Try the four-lane receiver](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R143/index.html)**. A single excitation travels out to a distant switch and brings its sign back. In a class of quantum networks with coupling across each layer bounded by J, useful evidence cannot return in a fixed fraction less than d/J for large distance d in hops, with ℏ = 1. A time-independent receiver approaches that limit. It can give a blank. In the calibrated model the wrong output stays dark.

**A slower launch can improve the reading.** At 1,024 hops and the same inspection time, weakening the first coupling raises the simulated chance of the right answer from 57.52% to 97.56%. Each output has 546 storage modes beyond its entrance. An error in the reference can produce a wrong sign. These are model predictions. [Time bound](papers/relay-2026-12-25/Inside-R143/Time/README.md) · [Construction and limits](papers/relay-2026-12-25/Inside-R143/Speed/README.md) · [R143 guide, checks and download](papers/relay-2026-12-25/R143.md) · [Lean directory](proofs/relay141.md)

### Can a reader remember which message came first?

**[R142 · Compare two arrivals](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R142/index.html)**. In a finite quantum apparatus, the reader can tell whether two incoming bits agree while leaving the motion unchanged. If an extra bit can distinguish the two direct arrival orders in separate trials, the leading probability of completing the comparison is halved when the routes interfere. Later reversals can erase the record.

**How could you tell from the starting point?** In a finite connected simple graph with positive hopping strengths and reversible unitary updates, set the launch site to the lowest energy, strictly below every other site. At most 2R−1 exact return probabilities, where R is the largest shortest distance in hops from the launch, then reveal whether different routes to the same place ever leave different memory vectors for the prepared input. A phase difference alone can also change that trace. The finite test can require extreme precision. The final inspection remains an external operation.

**Can a phase imitate a record?** In a separate single-loop test, one reading can always be fooled. [Two readings suffice in a calibrated range](papers/relay-2026-12-25/Inside-R142/Probe/Rays.md). We give the case where two fail and three work.

[Inside the reader](papers/relay-2026-12-25/Inside-R142/Readers/README.md) · [The return test](papers/relay-2026-12-25/Inside-R142/Trace/README.md) · [Evidence and limits](papers/relay-2026-12-25/Inside-R142/Evidence/README.md) · [Lean directory](proofs/relay141.md) · [R142 guide and download](papers/relay-2026-12-25/R142.md)

### Can both marks survive while the answer disappears?

**[R141 · Read the marks at different times](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R141/index.html)**. Three finite quantum devices agree on every simultaneous snapshot. Read one mark and make the other observer wait an unknown time. On a uniform 512-step path, in the limit of long independent time windows, two designs both give readable pairs about **97%** of the time. One preserves the answer whenever both marks are present. The other falls to **50%** correct.

[Why they differ](papers/relay-2026-12-25/Inside-R141/Delay/README.md) · [Exact count](papers/relay-2026-12-25/Inside-R141/Limits/README.md) · [R141 Lean source](papers/relay-2026-12-25/Inside-R141/Delay/RelayGap.lean) · [Laboratory comparison](papers/relay-2026-12-25/Inside-R141/Evidence/README.md) · [R141 guide and download](papers/relay-2026-12-25/R141.md)

**[IDA · A separate study of 25 people](https://thantiklermcirony.github.io/bounded-observer/ida-lab.html#next-cue)**. In an interrupted computer task with induced fatigue, 22 rated workload lower with a next-action cue than without one. Six of those 22 also rated their awareness lower. [Reproduce the paired counts](apps/ida-lab/ReturnEvidence/README.md) and see how much a sensor could still improve on those scores. The study did not test IDA or relief during a break. [What would count as helping a busy mind?](apps/ida-lab/WhatChanges.md)

</details>

### Where the physics question began

A source has just enough energy to make one pair of waves. Each wave leaves a mark. Give either observer their own mark and they cannot tell which way the source was set. Let them compare and, at one instant, **every run gives the right answer**. A little later, the source can take the energy back and both marks can vanish.

[![One-quantum model. The probability of a readable sign rises to one near time 7.273 and falls to about 58 percent at time 20.](site/media/r140-record.svg)](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R140/index.html)

**[Move through time in R140](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R140/index.html)** · [Check the exact crossing](docs/signal/Inside-R140/Memory/README.md) · [Read the paper](docs/signal/Inside-R140/README.md) · [What the optical data test](docs/signal/Inside-R140/Evidence/README.md)

This is a finite quantum model with calibrated paths. Each point assumes no earlier inspection. The [ideal wave calculation](docs/signal/Inside-R140/Window/README.md) asks a different question. How much information vanishes if a detector adds two opposite readings before comparing them? We can now calculate that loss. R141 replaces the counters with local files. The comparison still requires a reader who can retain the first answer.

### How the pieces connect

| Question | What the comparison settles |
|---|---|
| [Can a meter check its own scale?](docs/signal/R129.md) | A single moving energy level identifies a finite chain under specified conditions. [Nine readings](docs/signal/R130.md) can also hide an infinite system behind five effective levels. |
| [What shape does motion have?](docs/signal/R135.md) | Three observers can rule out a flat squared-distance map of their relative kinetic costs. This tests motion, leaving spatial curvature open. |
| [Can reactions select a law of motion?](docs/signal/R137.md) | Two reaction patterns survive the stated constraints. The same reaction probabilities can still hide different speeds. |
| [What does it cost to read a clock?](docs/signal/R138.md) | Waves form a moving clock. [A disturbance returns](docs/signal/R139.md) after appearing to fade. A separate quantum calculation bounds the cost of amplification. |

[**R128–R140 in order**](docs/signal/README.md) · [All demonstrations](https://thantiklermcirony.github.io/bounded-observer/records.html#signal) · [655 additional Lean statements](proofs/signal.md) · [Reproduce](papers/signal-2026-12-25/CHECKS.md) · [Download the collection](https://github.com/thantiklermcirony/bounded-observer/raw/refs/heads/main/papers/Bounded-Observer-R128-R140.zip)

The checks distinguish proofs under stated assumptions, numerical examples and observations from published experiments. A common microscopic law connecting the models to matter and gravity is still missing.

</details>

<details>
<summary>R128–R140 · All thirteen papers, demonstrations and archives</summary>

| Guide | Paper | Explore |
|---|---|---|
| [R128](docs/signal/R128.md) | [Can a meter check its own dial?](docs/signal/Inside-R128/README.md) | [Try it](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R128/index.html) · [Checks](docs/signal/Inside-R128/Checks.md) · [ZIP](papers/signal-2026-12-25/Bounded-Observer-R128.zip) |
| [R129](docs/signal/R129.md) | [Can one moving line reveal a hidden chain?](docs/signal/Inside-R129/README.md) | [Try it](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R129/index.html) · [Checks](docs/signal/Inside-R129/Checks.md) · [ZIP](papers/signal-2026-12-25/Bounded-Observer-R129.zip) |
| [R130](docs/signal/R130.md) | [How many hidden levels do nine readings require?](docs/signal/Inside-R130/README.md) | [Try it](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R130/index.html) · [Checks](docs/signal/Inside-R130/Checks.md) · [ZIP](papers/signal-2026-12-25/Bounded-Observer-R130.zip) |
| [R131](docs/signal/R131.md) | [Can an echo distinguish two laws?](docs/signal/Inside-R131/README.md) | [Try it](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R131/index.html) · [Checks](docs/signal/Inside-R131/Checks.md) · [ZIP](papers/signal-2026-12-25/Bounded-Observer-R131.zip) |
| [R132](docs/signal/R132.md) | [What does a second recording cost?](docs/signal/Inside-R132/README.md) | [Try it](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R132/index.html) · [Checks](docs/signal/Inside-R132/Checks.md) · [ZIP](papers/signal-2026-12-25/Bounded-Observer-R132.zip) |
| [R133](docs/signal/R133.md) | [Where did the recorder get its energy?](docs/signal/Inside-R133/README.md) | [Try it](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R133/index.html) · [Checks](docs/signal/Inside-R133/Checks.md) · [ZIP](papers/signal-2026-12-25/Bounded-Observer-R133.zip) |
| [R134](docs/signal/R134.md) | [What do three clocks leave unknown?](docs/signal/Inside-R134/README.md) | [Try it](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R134/index.html) · [Checks](docs/signal/Inside-R134/Checks.md) · [ZIP](papers/signal-2026-12-25/Bounded-Observer-R134.zip) |
| [R135](docs/signal/R135.md) | [Can a flat map represent the cost of motion?](docs/signal/Inside-R135/README.md) | [Try it](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R135/index.html) · [Checks](docs/signal/Inside-R135/Checks.md) · [ZIP](papers/signal-2026-12-25/Bounded-Observer-R135.zip) |
| [R136](docs/signal/R136.md) | [What can one calibrated signal settle?](docs/signal/Inside-R136/README.md) | [Try it](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R136/index.html) · [Checks](docs/signal/Inside-R136/Checks.md) · [ZIP](papers/signal-2026-12-25/Bounded-Observer-R136.zip) |
| [R137](docs/signal/R137.md) | [Can a list of reactions fix how fast energy travels?](docs/signal/Inside-R137/README.md) | [Try it](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R137/index.html) · [Checks](docs/signal/Inside-R137/Checks.md) · [ZIP](papers/signal-2026-12-25/Bounded-Observer-R137.zip) |
| [R138](docs/signal/R138.md) | [Can the same waves build a clock and carry its reading?](docs/signal/Inside-R138/README.md) | [Try it](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R138/index.html) · [Checks](docs/signal/Inside-R138/Checks.md) · [ZIP](papers/signal-2026-12-25/Bounded-Observer-R138.zip) |
| [R139](docs/signal/R139.md) | [What must a clock supply before a probe arrives?](docs/signal/Inside-R139/README.md) | [Try it](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R139/index.html) · [Checks](docs/signal/Inside-R139/Checks.md) · [ZIP](papers/signal-2026-12-25/Bounded-Observer-R139.zip) |
| [R140](docs/signal/R140.md) | [How long can two counters keep a perfect answer?](docs/signal/Inside-R140/README.md) | [Try it](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R140/index.html) · [Checks](docs/signal/Inside-R140/Checks.md) · [ZIP](papers/signal-2026-12-25/Bounded-Observer-R140.zip) |

</details>

<details>
<summary>IDA · Human decisions and the recoverability lab</summary>

### How would a person use a record?

**[IDA · Recoverability Lab](https://thantiklermcirony.github.io/bounded-observer/ida-lab.html)** explores a related question with simulated examples. Can signal history predict performance on an independent visual task? [Read the workflow](apps/ida-lab/README.md) and the [decision theorem](proofs/idalab.md). In a separate [check on archived EEG](apps/ida-lab/BASELINE.md), 107 of 109 participants showed higher posterior alpha power with eyes closed. Yet [only 11 pairs](apps/ida-lab/coverage/Pairs.md) passed the shared posterior reference check. Simple alpha ranked all 11 correctly. [Explore the other 98](https://thantiklermcirony.github.io/bounded-observer/ida-lab.html#coverage). The candidate missed [all three synthetic prediction tests](apps/ida-lab/demo.txt).

**[Do you already have a way back?](https://thantiklermcirony.github.io/bounded-observer/ida-card.html)** Try a voluntary bookmark or leave a plan alone. [Two studies](apps/ida-lab/NextStep/Study/README.md) give reasons to measure effort separately from recall. [Test a prediction about late reminders](apps/ida-lab/NextStep/README.md) with invented examples. Human benefit remains untested.

**[Can a sensor choose a better moment?](https://thantiklermcirony.github.io/bounded-observer/ida-lab.html#match-test)** A signal can predict every answer and still tell us nothing about when to interrupt. Shuffle the same messages across similar visits and test what timing adds. The [calculator](apps/ida-lab/Match/README.md) uses invented answers. [Compare two cues](https://thantiklermcirony.github.io/bounded-observer/ida-lab.html#two-ways) that help equally when people want a break. Only one also helps when they want to stay. [Five related studies](apps/ida-lab/Match/Evidence.md) distinguish checking the clock from feeling at ease.

**[Can you put a task down and pick it back up?](https://thantiklermcirony.github.io/bounded-observer/ida-lab.html#return-study)** Explore an independent [320-student study](https://doi.org/10.3758/s13423-026-02985-6). Among students shown a reminder, the groups told 50% and 100% both got about 75% of later targets right. They mentioned the task on 29.9% and 15.9% of earlier checks respectively. [Reproduce our exploratory comparison](apps/ida-lab/Return/README.md). The study did not test IDA. Whether [a prompt helps a person](apps/ida-lab/CENTRE.md) remains open. [Try two worlds with identical averages](https://thantiklermcirony.github.io/bounded-observer/ida-lab.html#choice-audit) to see [what even a perfect sensor could add](apps/ida-lab/Choice/Ceiling.md).

<details>
<summary>R117–R127 · All eleven papers, proofs and interactive studies</summary>

| Guide | Study | Check or explore |
|---|---|---|
| [R117](docs/holding/R117.md) | [When a detector returns to normal, has the observer changed?](docs/holding/Inside-R117/README.md) | [Try it](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R117/index.html) · [Checks](docs/holding/Inside-R117/Checks.md) · [ZIP](papers/records-2026-12-25/Bounded-Observer-R117.zip) |
| [R118](docs/holding/R118.md) | [Can a signal be read and returned?](docs/holding/Inside-R118/README.md) | [Try it](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R118/index.html) · [Checks](docs/holding/Inside-R118/Checks.md) · [ZIP](papers/records-2026-12-25/Bounded-Observer-R118.zip) |
| [R119](docs/holding/R119.md) | [What can one instrument measure?](docs/holding/Inside-R119/README.md) | [Try it](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R119/index.html) · [Checks](docs/holding/Inside-R119/Checks.md) · [ZIP](papers/records-2026-12-25/Bounded-Observer-R119.zip) |
| [R120](docs/holding/R120.md) | [Can two readings test gravity?](docs/holding/Inside-R120/README.md) | [Try it](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R120/index.html) · [Checks](docs/holding/Inside-R120/Checks.md) · [ZIP](papers/records-2026-12-25/Bounded-Observer-R120.zip) |
| [R121](docs/holding/R121.md) | [How long can a record last?](docs/holding/Inside-R121/README.md) | [Try it](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R121/index.html) · [Checks](docs/holding/Inside-R121/Checks.md) · [ZIP](papers/records-2026-12-25/Bounded-Observer-R121.zip) |
| [R122](docs/holding/R122.md) | [Will the answer get back?](docs/holding/Inside-R122/README.md) | [Try it](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R122/index.html) · [Checks](docs/holding/Inside-R122/Checks.md) · [ZIP](papers/records-2026-12-25/Bounded-Observer-R122.zip) |
| [R123](docs/holding/R123.md) | [What lasts after the message?](docs/holding/Inside-R123/README.md) | [Try it](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R123/index.html) · [Checks](docs/holding/Inside-R123/Checks.md) · [ZIP](papers/records-2026-12-25/Bounded-Observer-R123.zip) |
| [R124](docs/holding/R124.md) | [What survives a change of record?](docs/holding/Inside-R124/README.md) | [Try it](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R124/index.html) · [Checks](docs/holding/Inside-R124/Checks.md) · [ZIP](papers/records-2026-12-25/Bounded-Observer-R124.zip) |
| [R125](docs/holding/R125.md) | [What does a fifth reader expose?](docs/holding/Inside-R125/README.md) | [Try it](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R125/index.html) · [Checks](docs/holding/Inside-R125/Checks.md) · [ZIP](papers/records-2026-12-25/Bounded-Observer-R125.zip) |
| [R126](docs/holding/R126.md) | [When do two clocks agree?](docs/holding/Inside-R126/README.md) | [Try it](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R126/index.html) · [Checks](docs/holding/Inside-R126/Checks.md) · [ZIP](papers/records-2026-12-25/Bounded-Observer-R126.zip) |
| [R127](docs/holding/R127.md) | [Can a detector keep an answer without choosing when to look?](docs/holding/Inside-R127/README.md) | [Try it](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R127/index.html) · [Checks](docs/holding/Inside-R127/Checks.md) · [ZIP](papers/records-2026-12-25/Bounded-Observer-R127.zip) |

</details>

</details>

<details>
<summary>R117–R127 · The cost of keeping the first answer</summary>

## Can a detector tell you what happened first?

A click looks like a simple fact. But a signal can come back, hit the detector a second time and undo the first mark. **R127** separates two questions that a successful first reading leaves open.

| Question | What the mathematics establishes |
|---|---|
| **What will I see if I look at an unknown time?** | In one stationary model, a controlled register reports the correct count on more than 99.99% of inspections. The example needs at least 10,485 distinct occupied energies. [Clock and controls](docs/holding/Inside-R127/Plateau/README.md) · [Energy cost](docs/holding/Inside-R127/Plateau/Cost.md) |
| **Can I still recover the first answer on visit 10,000?** | With 17 possible answers, an initially blank pure state and fixed reversible updates, **170,001 levels** are necessary and sufficient for perfect retention through 10,000 visits. [Lower bound and construction](docs/holding/Inside-R127/Visits/README.md) · [Detector model](docs/holding/Inside-R127/Return/README.md) |

The two results use different devices. Both assume quantum dynamics. A [separate lattice test](docs/holding/Inside-R127/Bench/README.md) shows why a short test can mislead. Both first-click probabilities exceed 99.97%. In the largest box their long-time means are 50% and 88.25%.

[![R127 simulation. In a box of length 512 both averages start near 77%. After 100,000 round trips one is at 50.00% and the other at 76.52%.](site/media/r127-time.svg)](docs/holding/Inside-R127/Bench/README.md)

For a box of length 512, each point averages from launch to the labelled time. [Read the six comparisons](papers/records-2026-12-25/Inside-R127/Bench/chain.txt).

[**Try R127**](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R127/index.html) · [Plain-language guide](docs/holding/R127.md) · [R117–R127 in order](docs/holding/README.md) · [945 Lean statements](proofs/holding.md) · [Check the files](papers/records-2026-12-25/CHECKS.md) · [Collection ZIP](https://github.com/thantiklermcirony/bounded-observer/raw/refs/heads/main/papers/Bounded-Observer-R117-R127.zip)

### Three steps along the way

* **[R122 · Will the reply arrive?](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R122/index.html)** A signal can reach its destination after the chance of an answer has passed. [Compare the assumed expansion histories](docs/holding/Inside-R122/Sky/README.md).
* **[R125 · Why ask a fifth reader?](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R125/index.html)** With sixteen readers each 75% accurate, every group of four can look independent while a majority is always right. Testing groups of five forces a chance of a tie or loss. [Check the probabilities](docs/holding/Inside-R125/Copies/README.md).
* **[R126 · What did the clock count?](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R126/index.html)** Two clocks agree on a specified net crossing. A late record alone can miss the first crossing. [Inspect rival explanations](docs/holding/Inside-R126/Rivals.md).

</details>

<details>
<summary>R102–R116 · Earlier clock studies and wave tests</summary>

## Do both waves slow down?

**R116** compares two laws that give the same speed for one signal in every direction. Bring in a second signal. In one law the two stay together. In the other the relationship between them can change. A yes-or-no comparison on two copies reveals the difference.

In three spatial dimensions, **six directions suffice** to test whether all the wave modes in the model share a propagation cone at one background. Five can miss a difference. If the test passes across an open range of gradients, a regular first-gradient action for two or more scalar fields is locally determined by its response through order four. The argument allows a nonlinear law in which the signals slow together.

Lean checks the central fifth-order calculation. The full classification has a written proof. The need for this particular record to survive perfectly remains an assumption.

[**Try R116**](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R116/index.html) · [Guide](docs/observation/R116.md) · [Six directions](docs/observation/Inside-R116/Six/README.md) · [Classification](docs/observation/Inside-R116/Material/README.md) · [What Lean checked](docs/observation/Inside-R116/Material/Kernel.md) · [Replay](papers/observation-2026-12-24/Inside-R116/Checks.md)

### Can a different world give the same answers?

**R115** asks whether a perfect record of expansion could identify the force behind a wave. In the model an elastic material can change its response so that all three dimensions of the room stretch in exactly the same way under two different interactions.

Repeat the experiment with the **same material and energy** but different wavelengths. The difference between the two histories reveals the interaction under the specified launch conditions. A second test uses the wave equation directly. In the simulation, leaving a mass term out gives a strength of 3.31563. Including it recovers 6 and predicts a measurement reserved for checking the answer.

[**Try R115**](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R115/index.html) · [Plain-language guide](docs/observation/R115.md) · [One history](docs/observation/Inside-R115/Elastic/README.md) · [Two launches](docs/observation/Inside-R115/Twins/README.md) · [Local test](docs/observation/Inside-R115/Weak/README.md) · [Verification](papers/observation-2026-12-24/Inside-R115/Checks.md)

### What changed from the earlier model?

[**R114**](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R114/index.html) counted the early readings needed to distinguish competing wave spectra with a calibrated family of materials. [**R113**](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R113/index.html) showed how splitting a clock can reveal its own influence while preserving mean stress. R115 allows the pressure law itself to be unknown. In that wider family, any fixed finite set of the direct volume and stretch readings can have an exact rival.

**R111** studies two laws of matter. When fields vary only in time and along one spatial axis, the extra interaction drops out of the equations. Repeat any of those experiments with a better clock and the laws still agree. [Send a wave across that axis](docs/observation/Inside-R111/Across/README.md) and the predicted speeds separate.

**R112** shows how even a perfect measurement can give the right number for the wrong reason. Two different laws give exactly the same final separation of two marks if we change how fast the expansion started. [Measure the same marks once earlier](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R112/Meter/index.html) and the two measurements together identify both unknowns throughout the specified model family.

A separate calculation includes a gravitating receiver that reads the wave itself. During the chosen interval, even a measurement offset of ±0.0004 leaves one reading above 0.0103 and the other below.

[![R112 · Model field with offset. At coupling 12 the range is 0.0076 to 0.0098. At coupling zero the range is 0.0108 to 0.0130.](site/media/r112-ranges.svg)](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R112/index.html)

The detector uses these conservative bounds over proper times 0.555 to 0.565 in model units. The interactive plot uses tighter bounds. They assume a prescribed wave train, classical gravity and an ideal receiver whose mean energy enters the equations. Choosing between the laws in nature still requires an experiment.

[**Try R112**](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R112/index.html) · [Two ruler readings](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R112/Meter/index.html) · [Inverse proof](docs/observation/Inside-R112/Meter/README.md) · [Short guide](docs/observation/R112.md) · [Full study](docs/observation/Inside-R112/README.md) · [Receiver](docs/observation/Inside-R112/Receiver/README.md) · [R112 source](papers/observation-2026-12-24/Inside-R112/README.md) · [R111 blind spot](docs/observation/Inside-R111/README.md) · [Directional test](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R111/index.html)

[**R102–R116 in order**](docs/observation/README.md) · [All demonstrations](https://thantiklermcirony.github.io/bounded-observer/records.html#observation) · [278 Lean statements](proofs/observation.md) · [Reproduce the checks](papers/observation-2026-12-24/CHECKS.md) · [Download the collection](https://github.com/thantiklermcirony/bounded-observer/raw/refs/heads/main/papers/Bounded-Observer-R102-R116.zip)

<details>
<summary>Open the guide, mathematics and demonstration for each study from R102 through R116</summary>

| Guide | Question | Explore |
|---|---|---|
| [R102](docs/observation/R102.md) | [What survives in a quantum clock?](docs/observation/Inside-R102/README.md) | [Try it](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R102/index.html) · [Files](papers/observation-2026-12-24/Inside-R102/) |
| [R103](docs/observation/R103.md) | [Can three clocks agree without a master clock?](docs/observation/Inside-R103/README.md) | [Try it](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R103/index.html) · [Files](papers/observation-2026-12-24/Inside-R103/) |
| [R104](docs/observation/R104.md) | [Is the room expanding, or is the ruler changing?](docs/observation/Inside-R104/README.md) | [Try it](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R104/index.html) · [Files](papers/observation-2026-12-24/Inside-R104/) |
| [R105](docs/observation/R105.md) | [Can a finite device record the difference?](docs/observation/Inside-R105/README.md) | [Try it](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R105/index.html) · [Files](papers/observation-2026-12-24/Inside-R105/) |
| [R106](docs/observation/R106.md) | [How local is a bit?](docs/observation/Inside-R106/README.md) | [Try it](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R106/index.html) · [Files](papers/observation-2026-12-24/Inside-R106/) |
| [R107](docs/observation/R107.md) | [How much can three readings prove?](docs/observation/Inside-R107/README.md) | [Try it](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R107/index.html) · [Files](papers/observation-2026-12-24/Inside-R107/) |
| [R108](docs/observation/R108.md) | [What survives the trip to another observer?](docs/observation/Inside-R108/README.md) | [Try it](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R108/index.html) · [Files](papers/observation-2026-12-24/Inside-R108/) |
| [R109](docs/observation/R109.md) | [Can gravity miss a stored record?](docs/observation/Inside-R109/README.md) | [Try it](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R109/index.html) · [Files](papers/observation-2026-12-24/Inside-R109/) |
| [R110](docs/observation/R110.md) | [Can the clock carry its own reference?](docs/observation/Inside-R110/README.md) | [Try it](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R110/index.html) · [Files](papers/observation-2026-12-24/Inside-R110/) |
| After R110 | [Can two readings replace a prediction?](docs/observation/Next-observation/README.md) | [Lean](papers/observation-2026-12-24/Next-observation/Window.lean) |
| [R111](docs/observation/R111.md) | [What if every test has the same blind spot?](docs/observation/Inside-R111/README.md) | [Try it](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R111/index.html) · [Files](papers/observation-2026-12-24/Inside-R111/) |
| [R112](docs/observation/R112.md) | [When do two readings distinguish a law from a launch condition?](docs/observation/Inside-R112/README.md) | [Try it](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R112/index.html) · [Files](papers/observation-2026-12-24/Inside-R112/) |
| [R113](docs/observation/R113.md) | [Can the clocks hide the law they measure?](docs/observation/Inside-R113/README.md) | [Try it](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R113/index.html) · [Files](papers/observation-2026-12-24/Inside-R113/) |
| [R114](docs/observation/R114.md) | [How many clocks does it take to identify a law?](docs/observation/Inside-R114/README.md) | [Try it](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R114/index.html) · [Files](papers/observation-2026-12-24/Inside-R114/) |
| [R115](docs/observation/R115.md) | [Can a different world give the same answers?](docs/observation/Inside-R115/README.md) | [Try it](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R115/index.html) · [Files](papers/observation-2026-12-24/Inside-R115/) |
| [R116](docs/observation/R116.md) | [Which wave laws preserve a shared record?](docs/observation/Inside-R116/README.md) | [Try it](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R116/index.html) · [Files](papers/observation-2026-12-24/Inside-R116/) |

The Lean statements cover individual steps. Each paper identifies its written arguments, computational checks and remaining assumptions.

</details>

</details>
<!-- observation:end -->

## Can you put a circuit back together from its readings?

Take a record from Google Quantum AI’s Sycamore experiment. Erase the labels on all **421 columns** and shuffle them the same way for every shot. Now even the final readings are mixed in with the earlier ones. **Which meters were neighbours? Which contact came first?**

[R101](papers/return-2026-12-24/R101/Map/README.md) starts with a clue about the apparatus. The meters repeatedly check neighbouring pairs along a chain. A change in one shared bit can turn up in both neighbours’ reports. We use half of each layout’s 200,000 shots to fit the order. Comparing the timing across shots gives the chain a direction. The algorithm gets no coordinates or gate lists. We use the published circuits to score its answers.

| What the records revealed | All 13 layouts | Six scored after the revision |
|---|---:|---:|
| Meter contacts correctly recovered | 520 / 520 | 240 / 240 |
| Timing errors using all earlier comparisons | 14 / 5,200 | 4 / 2,400 |
| Timing errors using the revised local comparison | 0 / 5,200 | 0 / 2,400 |
| Layouts with the two contact layers in the correct order | 13 / 13 | 6 / 6 |

**The map worked even where the explanation failed.** The revised rule placed all 421 fields correctly in every layout. The proposed error model predicted zero correlation between changes one round apart in the reverse direction. An [exploratory check on the other half of the shots](papers/return-2026-12-24/R101/Map/results.txt) found a positive correlation in every layout. We recovered the intended contact sequence. The records alone leave the cause of the correlations and the device’s shape in space unresolved.

This is a retrospective analysis of [Google Quantum AI’s public data](https://zenodo.org/records/11403595) from one apparatus. The [proposed next test](docs/claims.md) freezes the algorithm before a fresh acquisition. One misplaced field would defeat the exact recovery claim for that test.

[**Explore R101**](https://thantiklermcirony.github.io/bounded-observer/records/R101/Explore/index.html) · [Read the research map](papers/return-2026-12-24/R101/README.md) · [Replay the reconstruction](papers/return-2026-12-24/R101/Map/check.py) · [Download the R101 archive](papers/Bounded-Observer-R101.zip)

## Can the need to keep one bit constrain motion?

Send a signal with one of two meanings along two paths, recombine them and record which output fired. Give the reader that label and the remaining signal. Suppose the reader can still recover the meaning perfectly, whatever journey came before and whichever allowed paths were compared.

The [R101 derivation](papers/return-2026-12-24/R101/Cone/README.md) finds a **Dirac form of propagation with one common signal cone** in a continuum model with at least two active directions and no common nontrivial invariant internal subspace. It assumes continuous unitary evolution, translation symmetry, strict finite propagation and the ability to perform those coherent comparisons. It derives the quadratic form that sets the cone. [Independent checks](docs/assumptions.md) remain open. The circuit reconstruction above does not test those physical assumptions.

[**R78–R101 in order**](papers/return-2026-12-24/README.md) · [1,131 additional Lean statements](proofs/return.md) · [Verification and archive scope](papers/return-2026-12-24/CHECKS.md) · [502 registered claims, including 66 falsified extensions](docs/claims.md)

## What disappears when you count only the successes?

**R101 · A reader inside an expanding universe.** In three [cosmological models](papers/return-2026-12-24/R101/Engine/README.md) the same matter powers a seven-step reader and enters the equation for expansion. Start it at peak density. When the density has fallen to about **0.7442%** of that peak, ask whether the reader has reached the final step and made the right prediction.

Among readers at the final step the score is **71.36%** in all three models. Across all launches the chances of reaching that step with the right answer are **71.36%, 7.52% and 0.15%**. Counting unfinished trials exposes a difference of nearly 475-fold between the extremes. These [calculated probabilities](papers/return-2026-12-24/R101/Engine/results.txt) depend on the specified homogeneous constraint, preparation and time of observation. A [test at two boundaries](papers/return-2026-12-24/R101/Choice/README.md) selects one of the three curves under a particular ordering of the quantum operations. Changing that ordering can undo the selection.

**R77 · A clock with a probe.** A clock makes a step. Look more closely and that step contains three moves. If you attach the probe to every move, will it tell you the same thing? In the model, the answer depends on which records you keep.

| How the probe interacts | Flips among clocks that finish | Clocks that finish among all launches |
|---|---:|---:|
| One direct transition | 20.00% | 97.76% |
| Three smaller transitions | 20.00% | 67.04% |

The designs agree on the unprobed transition at zero energy. They differ in where the probe acts. The [calculation](papers/measure-2026-12-24/R77/Refinement/results.txt) rules out a tempting shortcut. We cannot simply apply the same feedback rule to every smaller move and expect the original prediction to survive. These percentages are **model predictions** at a fixed read time.

**Which observation would settle the difference?** In a separate [six-state model](papers/measure-2026-12-24/R77/Port/README.md), a weaker probe can imitate a stronger one throughout a scan. Move the two levels together instead of in opposite directions and the reading separates to **10.00% versus 26.47%**. The next physical test needs independent calibration and a prediction withheld from the fit.

[**Try the two controls**](https://thantiklermcirony.github.io/bounded-observer/records/R77/Demo/index.html) · [Read R77](papers/measure-2026-12-24/R77/README.md) · [Check the failed rule](papers/measure-2026-12-24/R77/Refinement/README.md) · [How many frequencies suffice?](papers/measure-2026-12-24/R77/Inverse/README.md)

## From a single exchange rule to a working instrument

| Question | Where to start |
|---|---|
| Why do finite matrices appear? | [The exchange rule and its converse in Lean](papers/one-law-2026-12-17/formal/InsideKernel/Law.lean#L257) |
| Can every fresh trial miss a memory? | [R42 · Change the experiment midway](papers/measure-2026-12-24/R42/README.md) |
| What can a clock reveal about an expanding world? | [R47 · A record of expansion](papers/measure-2026-12-24/R47/README.md) |
| Does curvature belong to the world or the reader? | [R56 · Three readings](papers/measure-2026-12-24/R56/README.md) and [R63 · The biased receiver](papers/measure-2026-12-24/R63/README.md) |
| What does one probe predict about two? | [R76 · The original bounded addition law returns](papers/measure-2026-12-24/R76/Bridge/README.md) |
| What can a collision record determine? | [R82 · A calibrated test for coherent exchange](papers/return-2026-12-24/R82/Synthesis/README.md) |
| What can a person’s past ratings predict? | [R87 · Forecasting later reports of happiness](papers/return-2026-12-24/R87/Reports/README.md) |
| Can a clock detect expansion if its own rate changes? | [R92 · Measuring two signal speeds](papers/return-2026-12-24/R92/Sound/README.md) |
| When does a qubit leave out information? | [R98 · A test with measured counts at 500 nanoseconds](papers/return-2026-12-24/R98/Certificate/README.md) |
| What must a reader give back to measure again? | [R100 · Exact return](papers/return-2026-12-24/R100/Reuse/README.md) and [R101 · The cost of keeping only the average](papers/return-2026-12-24/R101/Return/README.md) |
| How does evidence change a human decision? | [Try the observer exercise](https://thantiklermcirony.github.io/bounded-observer/observer.html) |

[**R41–R77 in order**](papers/measure-2026-12-24/README.md) · [41 interactive pages](https://thantiklermcirony.github.io/bounded-observer/records.html#measure) · [1,947 additional Lean entries](proofs/measure.md) · [Reproduction and archive](papers/measure-2026-12-24/CHECKS.md) · [What remains open](docs/assumptions.md)

The new work narrows which descriptions fit a record. Quantum evolution and the specified apparatus remain inputs. A universal law of motion, the particle spectrum and a physical account of subjective experience remain open.

<details>
<summary>Earlier clock, memory and copying studies through R40</summary>

## Can two local clocks share one law?

Three qubits form two clocks that share a part. A referee privately picks one clock to test. Every candidate must finish perfectly. Check halfway and **the best scores differ by one pass in eight**.

| Fixed motion on three qubits | Best halfway score | Best average over the run |
|---|---:|---:|
| One-site and two-site terms | 21/32 | 53/64 |
| Three-site terms allowed | **25/32** | **57/64** |

These numbers follow from the specified three-to-one preparations and a closed, time-independent Hamiltonian. They are predictions in a finite quantum model. **The counterexample matters.** A fast pairwise interaction can imitate the higher score at scheduled stops when the finish is only approximately right. The paper derives a sufficient calibration for a fairer test.

[**Try the experiment**](https://thantiklermcirony.github.io/bounded-observer/records/Inside-SharedMotion/index.html) · [Read the eight-page paper](https://thantiklermcirony.github.io/bounded-observer/records/Inside-SharedMotion/Shared-motion.pdf) · [R37–R40 in order](https://thantiklermcirony.github.io/bounded-observer/records.html#motion) · [89 new Lean statements](proofs/motion.md) · [Proof scope](papers/motion-2026-12-23/README.md) · [Download the four studies](https://github.com/thantiklermcirony/bounded-observer/raw/refs/heads/main/papers/Bounded-Observer-R37-R40.zip)

## Which clock wins?

**Change only the reader and the answer changes twice.** Guess how far one clock is ahead of another. Use two fresh pairs with the same hidden offset. Leave the clocks ready for the next observer. In this finite quantum model, the two designs trade places as the reader gains or loses access to a prepared bit.

| Reader | A · 7, 6, 4 | B · 9, 6, 4 |
|---|---:|---:|
| One known answer slot | 71/128 | **73/128** |
| Two equally likely slots | **93/256** | 92/256 |
| Two slots and a returned bit at odds 2 to 1 | 54/128 | **55/128** |

The bit comes back independent of the clocks. It can still be correlated with the answer. Require complete independence before readout and the advantage disappears. These are exact model probabilities under specified energy-conserving controls. A hardware test remains open.

[**Try all three readers**](https://thantiklermcirony.github.io/bounded-observer/records/Inside-Meter/index.html) · [Read the paper](https://thantiklermcirony.github.io/bounded-observer/records/Inside-Meter/Inside-meter.pdf) · [14 studies in order](https://thantiklermcirony.github.io/bounded-observer/records.html#renewal) · [Proof scope](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/renewal-2026-12-23/Inside-Meter/Checks.md)

**R23–R36 follow one question.** What does an observer need to keep a usable record? [R23](papers/renewal-2026-12-23/After-R22-Two-Contacts/README.md) reuses a single cell. [R33](papers/renewal-2026-12-23/Inside-TimeLaw/README.md) asks when a shared record selects a logarithmic time family. [R34](papers/renewal-2026-12-23/Inside-Places/README.md) shows when that history can locate the laboratories and when six different divisions fit. [R35](papers/renewal-2026-12-23/Inside-Renewal/README.md) distinguishes a second look from a new preparation. [Download R23–R36](https://github.com/thantiklermcirony/bounded-observer/raw/refs/heads/main/papers/Bounded-Observer-R23-R36.zip) · [Reproduce all 14 studies](papers/renewal-2026-12-23/README.md) · [562 new Lean entries](proofs/renewal.md)

## The bit that never flipped

**What makes a comparison trustworthy when the clock belongs to the experiment?** In a stationary quantum model an isolated bit can read 1 in 10% of entrance samples and 90% of exit samples without a single flip. For a finite clock on a path we can say exactly when the two ends sample every standing wave equally.

R21 shows how identical starting populations can hide opposite phase information. R22 builds the clock, contacts and memory into a single fixed Hamiltonian. In a 61-site example, **one blank output bit** suffices alongside fresh randomly filled cells. The paper derives the preparation cost for a noisy bit and retains a failure on memory reuse. Quantum mechanics and the apparatus design are inputs. The examples are calculated.

[**Test the clock**](https://thantiklermcirony.github.io/bounded-observer/records/Inside-Absorption/index.html) · [12-page paper](https://thantiklermcirony.github.io/bounded-observer/records/Inside-Absorption/Internal-record.pdf) · [R21 phase comparison](papers/memory-2026-12-23/Inside-Phase/README.md) · [R22 overview](papers/memory-2026-12-23/Inside-Absorption/README.md) · [Proofs and checks](papers/memory-2026-12-23/Inside-Absorption/Checks.md) · [Download R22](https://github.com/thantiklermcirony/bounded-observer/raw/refs/heads/main/papers/memory-2026-12-23/downloads/Bounded-Observer-Inside-Absorption.zip)

## One reading, three futures

**Three groups give identical odds when you sample one member.** Let the members interact. In two groups about a third reach a previously empty level. In the third the level stays empty forever. What could an observer have measured at the start to see the difference?

Sample a second member of the same group. In this three-level model, that lets us estimate how much the conserved amount per member varies between groups. The mathematics gives a precise condition. After mixing, the prediction from the mean alone becomes exact as groups grow **if and only if that variation tends to zero**. The result assumes random pair contacts and loss of coherence in the measured basis. All figures are calculated.

[**Try the three groups**](https://thantiklermcirony.github.io/bounded-observer/records/Inside-Delay/index.html) · [R19 timer comparison](papers/memory-2026-12-23/Memory-Timers/README.md) · [R20 overview](papers/memory-2026-12-23/Inside-Delay/README.md) · [Read the bound](papers/memory-2026-12-23/Inside-Delay/Room.md) · [51 Lean statements](papers/memory-2026-12-23/Inside-Delay/Checks.md) · [Exact counts](papers/memory-2026-12-23/Inside-Delay/room.txt)

## What did the memory cost?

A change costs one unit of energy. The memory bit pays that unit as it flips, so a first reading gives **zero**. Reverse the bit and the reading gives **two**. Average them and the original **one** reappears.

In this finite quantum model, a stable memory can serve as the unit for comparing energy gaps across a system. That lets us test whether the gaps follow from independently supplied probabilities, without a time stamp on each trial. The test needs detectable transfers and matched measurements. Change the coupling during reversal and the answer can be wrong. These are calculated results awaiting physical tests.

[**Reverse the bit**](https://thantiklermcirony.github.io/bounded-observer/records/Inside-Store/index.html) · [R16–R22 in order](papers/memory-2026-12-23/README.md) · [Nine-page clock paper](https://thantiklermcirony.github.io/bounded-observer/records/Inside-Pace/Invisible-swap.pdf) · [Detector derivation](papers/memory-2026-12-23/Inside-Store/README.md) · [Lean proofs](papers/memory-2026-12-23/Inside-Store/Checks.md) · [Failure cases](papers/memory-2026-12-23/Inside-Store/Apparatus.md)

## Can a memory tell what wrote it?

**Prepare three plus signs. Look for three minus signs one third of a tick later.** In the finite model one writer gives **18.75%**. Every fixed sum of one- and two-qubit terms on the same three qubits gives **at most 6.25%** within the same energy range. A pair control with 37.17% more range can imitate the reading. The proposed experiment requires independent calibration. No hardware data have been collected.

**Follow-up.** When two machines both give 18.75%, [an alternative timer test](papers/memory-2026-12-23/Inside-Delay/Trial.md) separates the direct writer from every fixed sum of one- and two-qubit terms on the same closed three qubits, without an energy cap. The timer requires a specified waiting distribution. A wrong clock can produce a false signal.

[**Move the reading time and energy limit**](https://thantiklermcirony.github.io/bounded-observer/records/Window/index.html) · [Nine-page paper](papers/window-2026-12-22/Which-law.pdf) · [72 Lean statements](papers/window-2026-12-22/Checks.md) · [Test design and controls](papers/window-2026-12-22/Trial.md)

Why this matters for the larger question is clearest in the opposite case. [Two different worlds](papers/window-2026-12-22/README.md) can agree on every available local history and both protect a three-bit record against one flip. The paper identifies which part of the dynamics is fixed by those histories.

## What happens with the ordinary copy input?

Give three machines a bit. Each copies it perfectly in one tick and resets in two. **Stop halfway.** A joint reading can distinguish the interactions. In the exact quantum model the probability difference between inputs is **50 percentage points** at minimum preparation cost and **25 points** for pair interactions at their returning bandwidth threshold.

[**Run the comparison**](https://thantiklermcirony.github.io/bounded-observer/records/00-RELAY.html) · [Eight-page paper](papers/records-2026-12-22/collection/Inside-Relay/Clock-writes.pdf) · [Combined theorem in Lean](papers/records-2026-12-22/collection/Inside-Relay/RelayLaw.lean#L100) · [Limits and proposed experiment](papers/records-2026-12-22/read/Inside-Relay/Tests.md)

The same spectrum of energy levels and the same preparation cost can support **copying or ignoring the input**. The interaction changes. This gives a concrete limit to what equilibrium alone can explain. The result is mathematical. It has yet to face a physical test.

</details>

| Follow a question | Read the result | Check its limits |
|---|---|---|
| How much mathematics follows from one exchange rule? | [Finite trace representation](papers/one-law-2026-12-17/THE_ONE_LAW.md) | [Which descriptions can still agree?](papers/records-2026-12-22/read/One-Proof/Counterexample.md) |
| How can two observers share a time? | [The shared clock](papers/records-2026-12-22/read/Inside-Reuse/README.md) | [Two-way influence](papers/records-2026-12-22/read/Inside-Atlas/README.md) |
| Can charges, matter and geometry be reconstructed? | [Counting matter](papers/records-2026-12-22/read/Matter/README.md) · [A working reference](papers/internal-record-2026-12-21/README.md) | [Gravity assumptions](papers/records-2026-12-22/read/Common-Cone/README.md) · [Sky data](papers/records-2026-12-22/read/Forest/Survey.md) |
| What connects order, memory and learning? | [Negentropy](papers/records-2026-12-22/read/Collective/Negentropy.md) · [Prediction](papers/records-2026-12-22/read/Locality/README.md) | [Correction](papers/records-2026-12-22/read/Learning/README.md) · [Usable order](papers/records-2026-12-22/read/Selection-Clock/Work.md) |

**What would identify the interaction?** Two model machines agree on every smaller group of bits at equilibrium. After a controlled preparation, a single bit can give opposite answers with certainty. [Try the one-bit test](https://thantiklermcirony.github.io/bounded-observer/records.html#witness) · [Follow-up to R13](papers/witness-2026-12-22/README.md) · [Two tests and their error bounds in Lean](papers/witness-2026-12-22/WitnessLaw.lean#L56) · [32 local checks in seven further files](papers/witness-2026-12-22/Checks.md)

The [22 December formal directory](papers/records-2026-12-22/PROOFS.md) covers 306 Lean files, including reused prerequisites. The [writer study](papers/records-2026-12-22/read/Inside-Relay/Checks.md) has 90 locally checked declarations in 23 files. The [proof index](proofs/README.md) distinguishes work in the earlier collections from the new statements in each release.

**Why begin here?** A complete map can show two boundaries with six and four links. An observer can hear identical echoes from both, at every time. Even the best AI given only those echoes has a 50% chance of identifying an equally likely location. Change the available measurement and the difference becomes visible. The framework tells us when to stop improving a predictor and change the experiment.

[**Try the two observers**](https://thantiklermcirony.github.io/bounded-observer/echo.html) · [Follow the results in order](docs/reading-order.md) · [What the assumptions buy](docs/assumptions.md) · [What failed and why](docs/claims.md) · [Find a proof](proofs/README.md) · [Offline catalogue of papers, proofs and visuals](docs/library.html)

## What can you know from inside?

| Question | Result and evidence |
| --- | --- |
| When is it worth checking yourself? | In one twenty-step decision problem, map five features, then check the instrument. [Change the odds](https://thantiklermcirony.github.io/bounded-observer/observer.html) · [Paper](papers/clock-control-2026-12-20/SelfMap.md) · [Lean steps](papers/clock-control-2026-12-20/SelfMap.lean) |
| How far does the mathematics go? | Additional preparation conditions fix probabilities for yes-or-no quantum questions. A suitable network and interactions let influence reveal distance. [Assumptions and theorems](docs/assumptions.md) |
| Can a physical system produce a shared record? | A local preparation can reach distant readers in a specified quantum model. A separate simulation shows why read time matters. [Six illustrated pages](papers/clock-control-2026-12-20/When-the-Clocks-Cross.pdf) · [Analysis](papers/clock-control-2026-12-20/SlowClock.md) · [Travelling source](papers/clock-control-2026-12-20/TravellingSource.md) · [Numerical results](papers/clock-control-2026-12-20/FiniteClock.txt) |
| Where does the argument stop? | The trace theorem leaves the physical interactions open. Gravity still needs a relation between matter and geometry. [Gravity and assumptions](papers/from-inside-2026-12-17/GRAVITY_IN_A_LAWFUL_WEB.md) · [Area correction](papers/inside-2026-12-20/CORRECTION.md) |
| Could this change how people and AI do science? | [AI and the missing measurement](https://thantiklermcirony.github.io/bounded-observer/observer.html#ai) · [A human singularity?](https://thantiklermcirony.github.io/bounded-observer/observer.html#singularity) is a proposed interpretation with a first test. |

The aim is to recover familiar physics from fewer assumptions and make the limits of an observer explicit. Independent review is open. For the searchable offline catalogue, extract the complete repository and open `docs/library.html` in a browser.

[**Explore the website**](https://thantiklermcirony.github.io/bounded-observer/) · [Quick links](https://thantiklermcirony.github.io/bounded-observer/#quick-links) · [Observatory](https://thantiklermcirony.github.io/bounded-observer/labs.html) · [Lean proofs](https://thantiklermcirony.github.io/bounded-observer/proofs.html) · [Evidence](https://thantiklermcirony.github.io/bounded-observer/claims.html) · [Reading guide](https://thantiklermcirony.github.io/bounded-observer/papers.html) · [For AI](llms.txt)

[**IDA · I Develop Awareness**](https://thantiklermcirony.github.io/bounded-observer/ida.html) asks when a device should leave you alone. [Try the headband](https://thantiklermcirony.github.io/bounded-observer/ida.html#try) · [Clinical research proposal](branches/ida/clinical.md) · [Open mathematical questions](branches/ida/replicate.md)

## Which records can an observer use? · 20 December 2026

At tick 15 in a square lattice model, the best way to divide whole sites costs **60 bits**. A quantum circuit acting on the boundary can bring that down to **57 bits**, but only if information has time to travel far enough. [The Cost of a Boundary](papers/inside-2026-12-20/18-boundary/The-Cost-of-a-Boundary.pdf) explains the difference.

[**Browse 18 working papers**](papers/inside-2026-12-20/README.md) · [Research map](papers/inside-2026-12-20/RESEARCH.md) · [Correction to the area argument](papers/inside-2026-12-20/CORRECTION.md) · [Separate Lean guide](papers/inside-2026-12-20/PROOFS.md)

A [two-site control](papers/clock-control-2026-12-20/README.md) can tune the energy clock while leaving the joint state outside the strip unchanged. A universal clock rule must specify which preparations are allowed.

Can the whole energy history tell us how the boundary changed? In [a 26-site model](papers/clock-control-2026-12-20/BALANCE.md), two preparations give the same expected local energy at every site and tick. Three ticks later, the minimum boundary entropy rises in one run and falls in the other.

Does a common description of matter then force the geometry? [The pressure test on page 5](papers/clock-control-2026-12-20/What-an-Energy-Record-Misses.pdf) holds the geometry and rest density fixed. Two allowed preparations give different pressures. Both obey conservation. Only one fits the geometric equation. A [conditional result on page 6](papers/clock-control-2026-12-20/BALANCE.md) narrows the missing rule. If geometry responds to the matter table at the same location by one symmetric rule that preserves every local balance, continuity of one calibration forces a single multiplier. Why nature would meet those conditions remains open.

What if the meter remembers? [Moving boundaries](papers/clock-control-2026-12-20/Moving-Boundaries.pdf) let us test a meter with a finite history. In a [reversible model](papers/clock-control-2026-12-20/FRONTS.md), conservation still forces one multiplier for changes between uniform regions. A response delayed by one tick passes those same tests. The two rules disagree on all 40 moving fronts. [Exact comparison](papers/clock-control-2026-12-20/joint.txt) · [Error bounds](papers/clock-control-2026-12-20/STABILITY.md).

[What a record must keep](papers/clock-control-2026-12-20/What-a-Record-Must-Keep.pdf) starts with two runs that look identical until particles cross a boundary. It derives [how much history a coarser observer needs](papers/clock-control-2026-12-20/RESOLUTION.md) in one gas. The [quantum version](papers/clock-control-2026-12-20/MEMORY.md) separates what one qubit can store alone from what it can do with one shared random bit. The experiment awaits real data.

[What crosses a boundary](papers/clock-control-2026-12-20/What-Crosses-a-Boundary.pdf) shows how an unchanged count can hide a persistent flow. The [gravity test](papers/clock-control-2026-12-20/FACES.md) asks whether a second meter can detect a change that cancels on every face. A one-tick lag makes four faces register a change in the model. The physical test remains open.

[Two neighbours, one face](papers/clock-control-2026-12-20/Two-Neighbours-One-Face.pdf) lets the second meter see the entire apparatus. [Shared measurements](papers/clock-control-2026-12-20/ROOMS.md) and [clock orderings](papers/clock-control-2026-12-20/Movers.md) give separate conditional routes to the field law. The [wave test](papers/clock-control-2026-12-20/WAVES.md) exposes an instability if the original equation is used for unrestricted vacuum evolution. A new grid passes the linear wave test. Its physical selection remains open.

[Stability and the Sky](papers/clock-control-2026-12-20/Stability-and-the-Sky.pdf) asks what those waves can tell an observer. [The clock proof](papers/clock-control-2026-12-20/ORDER.md) gives two routes to a four-coefficient law on the stable grid. [The quantum calculation](papers/clock-control-2026-12-20/Quanta.md) exposes two failures of exact locality. [The 83-event comparison](papers/clock-control-2026-12-20/DISPERSION.md) is compatible with zero dispersion. A physical grid requires additional assumptions. [Three clocks](papers/clock-control-2026-12-20/Shift.md) allow the sign to change. [One orientation across the sky](papers/clock-control-2026-12-20/ORIENTATION.md) tests the four-clock example with joint event records. [The reader](papers/clock-control-2026-12-20/Reader.md) shows why a meter can forget a signal by reporting it.

[One local pulse](papers/clock-control-2026-12-20/One-Local-Pulse.pdf) asks whether the proposed law can actually move a localized change through the web. [The proof](papers/clock-control-2026-12-20/Pulse.md) eliminates the extra shift if a nonzero free response remains localized in the designated ticks. [Different clock slices](papers/clock-control-2026-12-20/FreeCircuit.md) can evade the circuit argument. [Four consecutive readings](papers/clock-control-2026-12-20/Meter.md) can test the shift even with a delayed instrument under explicit measurement conditions.

[The return route](papers/clock-control-2026-12-20/The-Return-Route.pdf) compares opposite directions without synchronizing the stations. [The tensor proof](papers/clock-control-2026-12-20/Relay.md) removes the extra shift under a microscopic reciprocity condition. [A finite filter test](papers/clock-control-2026-12-20/Ray.md) and [three wave patterns](papers/clock-control-2026-12-20/Array.md) check what bounded detectors can recover. Physical coupling remains open.

[Quiet detectors](papers/clock-control-2026-12-20/Quiet.md) gives two quantum constructions that agree on every weak response in the six spatial channels. Opposite planes in a twelve-cell period have different idle correlations. If gradient controls are physically invisible even in the fluctuations, the stated wave response requires correlations over arbitrarily many cells. [Exact comparison](papers/clock-control-2026-12-20/Quiet.txt) · [Quantum walk algebra](papers/clock-control-2026-12-20/Walk.lean)

[Before the pulse](papers/clock-control-2026-12-20/Before-the-Pulse.pdf) asks what a detector can learn with the drive off. A [silent control](papers/clock-control-2026-12-20/LocalTensor.md) restricts [preparation depth](papers/clock-control-2026-12-20/Range.md) and [constrained systems](papers/clock-control-2026-12-20/Sector.md). [Passive models](papers/clock-control-2026-12-20/Passive.md) pay a growing energy cost. [Finite sampling](papers/clock-control-2026-12-20/Sampled.md) and [ten numbers](papers/clock-control-2026-12-20/Witness.md) give conditional tests for hidden frequencies and entanglement. All values are model predictions.

[What the sensor keeps](papers/clock-control-2026-12-20/What-the-Sensor-Keeps.pdf) explains when local registers can reproduce a [filtered wave response](papers/clock-control-2026-12-20/Curl.md) and why requiring the same raw sensor changes the answer. A [tidal detector](papers/clock-control-2026-12-20/Tides.md) needs a timing check. [Noisy measurements](papers/clock-control-2026-12-20/Tolerance.md) test local preparations. [Local constraints](papers/clock-control-2026-12-20/QuietSpace.md) extend the proof beyond stabilizer codes. The numerical examples are predictions in the specified model.

[Two meters](papers/clock-control-2026-12-20/Two-Meters.pdf) sets a sharp limit on what an outside observer can guess. It starts with two control measurements that [bound a joint Bell score](papers/clock-control-2026-12-20/Pair.md). Follow the [moving material](papers/clock-control-2026-12-20/Actuator.md), the [record left in radiation](papers/clock-control-2026-12-20/Radiate.md) and the [noise floor for bounded local probes](papers/clock-control-2026-12-20/Soft.md). The calculations assume a quantum channel. A working gravitational switch remains open.

[When the meter returns](papers/clock-control-2026-12-20/When-the-Meter-Returns.pdf) compares the controls with [11,628 recorded silicon outcomes](papers/clock-control-2026-12-20/Observed.md). A [reversible source](papers/clock-control-2026-12-20/Stores.md) can reset. A separate [finite clock](papers/clock-control-2026-12-20/EchoClock.md) entangles the memories. In the linear tidal model the [duration threshold](papers/clock-control-2026-12-20/Window.md) and [energy test](papers/clock-control-2026-12-20/Reserve.md) give further checks. [Two internal clocks](papers/clock-control-2026-12-20/Drive.md) can pay for a single run in an effective model. The silicon data test the control relation only.

[What a meter keeps](papers/clock-control-2026-12-20/What-a-Meter-Keeps.pdf) asks how much a single reading can reveal. [A record limit and 16 additional silicon circuits](papers/clock-control-2026-12-20/ParityRead.md) show how to subtract the response already present with definite inputs. Compare a [lower clock budget](papers/clock-control-2026-12-20/ClockCost.md), [positive material sources](papers/clock-control-2026-12-20/Mass.md), [energy transfer](papers/clock-control-2026-12-20/BalanceSheet.md) and [two recoiling devices](papers/clock-control-2026-12-20/Recoil.md). The last model includes the mass of each clock. Its instantaneous attraction still needs a causal replacement.

[One axis is not enough](papers/clock-control-2026-12-20/One-Axis-Is-Not-Enough.pdf) shows why [two finite instruments exchanging one scalar wave](papers/clock-control-2026-12-20/CausalMeter.md) can mimic the one-axis experiment. [Turn one instrument](papers/clock-control-2026-12-20/Polarize.md) or [move matter spherically](papers/clock-control-2026-12-20/Charge.md) to separate the predictions. The [Cassini comparison](papers/clock-control-2026-12-20/LightTest.md) connects the solar delay to a local noise ratio under a universal linear coupling. [A compact control](papers/clock-control-2026-12-20/TensorChoice.md) and [progressively weaker pulses](papers/clock-control-2026-12-20/Sweep.md) identify the assumptions needed to select the tensor law.

[Did the clock run?](papers/clock-control-2026-12-20/Did-the-Clock-Run.pdf) explains when a [quiet detector](papers/clock-control-2026-12-20/ReturnTest.md) proves that its switch moved. A [proposed two-part test](papers/clock-control-2026-12-20/LiveTest.md) checks one scalar alternative. [Four settings](papers/clock-control-2026-12-20/FiniteNull.md) put a limit on unwanted wave components in a band. The [elastic source](papers/clock-control-2026-12-20/Fixture.md) and [distant receiver](papers/clock-control-2026-12-20/Outside.md) show how the stress and delayed response would work in classical models.

[A signal from inside](papers/clock-control-2026-12-20/A-Signal-From-Inside.pdf) follows [local oscillators](papers/clock-control-2026-12-20/LocalSignal.md) that lose energy to a wave and a [pressure receiver](papers/clock-control-2026-12-20/PressurePort.md) that keeps one bit. Compare the limits on [sharing one clock](papers/clock-control-2026-12-20/SharedClock.md), [recoil](papers/clock-control-2026-12-20/FreeCenter.md) and [moving bound masses](papers/clock-control-2026-12-20/RadialMatter.md). [What a lifetime can test](papers/clock-control-2026-12-20/LineTest.md) connects emission to exchange and checks the scale against germanium and hydrogen.

[Clocks that weigh](papers/clock-control-2026-12-20/Clocks-That-Weigh.pdf) starts from [what two readers can measure](papers/clock-control-2026-12-20/ClockInterval.md) and [who triggers the switches](papers/clock-control-2026-12-20/Onboard.md). Compare [a moving source](papers/clock-control-2026-12-20/Mobile.md) and [its mass background](papers/clock-control-2026-12-20/Background.md) with [a body in its own field](papers/clock-control-2026-12-20/MetricBody.md). [Two shells](papers/clock-control-2026-12-20/TwoShell.md) show how a gravitational model can transmit a record and still fail a known test of light.

[Where the reference goes](papers/clock-control-2026-12-20/Where-the-Reference-Goes.pdf) shows why [a sealed clock](papers/clock-control-2026-12-20/Sealed.md) can lose the signal and what [a travelling reference](papers/clock-control-2026-12-20/Reference.md) would cost. [Einstein and scalar gravity](papers/clock-control-2026-12-20/TensorBody.md) lead to a [radial stability bound](papers/clock-control-2026-12-20/RadialEnergy.md) and [three linked readings](papers/clock-control-2026-12-20/MixedSignal.md). [Eleven circuits](papers/clock-control-2026-12-20/Operational.md) test how much a short record can tell us about a shared clock.

[What the pulses measure](papers/clock-control-2026-12-20/What-the-Pulses-Measure.pdf) follows [two balanced routes](papers/clock-control-2026-12-20/Diamond.md) from conserved counts to a curvature reading. [When movers agree](papers/clock-control-2026-12-20/MoversAgree.md) gives a criterion without a supplied inner product and an example that fails at wider openings. [A receiver that reacts](papers/clock-control-2026-12-20/Reciprocal.md), [a quantum switch](papers/clock-control-2026-12-20/Collision.md) and [a falling clock](papers/clock-control-2026-12-20/Radar.md) lead to [three linked predictions](papers/clock-control-2026-12-20/CrossRead.md) in a conditional spherical model. No experimental result is claimed.

[What the split reveals](papers/clock-control-2026-12-20/What-the-Split-Reveals.pdf) starts with a [failure of the implication from positivity](papers/clock-control-2026-12-20/LawPaths.md). [Changing the forward shares](papers/clock-control-2026-12-20/Shear.md) tests the three-step paths. A [four-direction comparison](papers/clock-control-2026-12-20/FourWays.md) and [charge transfers](papers/clock-control-2026-12-20/ChargeRoutes.md) select two couplings under an extra cancellation condition. [Timed motion](papers/clock-control-2026-12-20/Inertial.md) gives a second route with physical premises. [Matched launches](papers/clock-control-2026-12-20/OpenTest.md) compare regions fairly in a simulated experiment.

[When matter sets the ruler](papers/clock-control-2026-12-20/When-Matter-Sets-the-Ruler.pdf) asks whether every moving observer can [reverse a recoil](papers/clock-control-2026-12-20/Reversal.md). With the stated elastic collisions, smooth full momentum surfaces and bounded speeds, that test selects a common relativistic cone. A separate smooth calibration across collisions removes the local phase difference. [Finite circuits](papers/clock-control-2026-12-20/InsideRig.md) can still disagree with all controls inside. [Balanced paths](papers/clock-control-2026-12-20/Realize.md), [whole particles](papers/clock-control-2026-12-20/OnShell.md) and [hidden clock offsets](papers/clock-control-2026-12-20/HiddenMass.md) distinguish exact from approximate tests. [Satellite data](papers/clock-control-2026-12-20/Measured.md) constrain a narrower material comparison. [Atomic clocks](papers/clock-control-2026-12-20/Drift.md) can test the predicted constancy of mass ratios under a changing load. The route from clocks alone to field dynamics remains open.

[What pays for the field?](papers/clock-control-2026-12-20/What-Pays-for-the-Field.pdf) follows a [conditional derivation of the coupled Einstein and Maxwell equations](papers/clock-control-2026-12-20/JointLaw.md). It assumes a local source law with specified derivative orders, one charge, [mechanical access](papers/clock-control-2026-12-20/MatterInput.md) and [light tests](papers/clock-control-2026-12-20/MatterLight.md) over an open set. The [error calculation](papers/clock-control-2026-12-20/FieldError.md) distinguishes a missing direction from a poor measurement. Compare [nonlinear optics](papers/clock-control-2026-12-20/ConeLight.md), [light crossing a tide](papers/clock-control-2026-12-20/MixedWave.md), [pulsar timing](papers/clock-control-2026-12-20/BoundStars.md) and [two skies with the same curvature](papers/clock-control-2026-12-20/TwoSkies.md). The premises and constants still need physical explanation.

[What a sky can tell us](papers/clock-control-2026-12-20/What-a-Sky-Can-Tell-Us.pdf) asks when an expansion history determines a gravity law. [A pause in curvature](papers/clock-control-2026-12-20/SkyPause.md) fixes the normalized law in the specified matter model. [Wave amplitudes](papers/clock-control-2026-12-20/SkyWaves.md) offer another route. [Six DESI measurements](papers/clock-control-2026-12-20/SixRates.md) and [one neutron-star merger](papers/clock-control-2026-12-20/SirenData.md) show the present limits. Compare [a crossing of waves](papers/clock-control-2026-12-20/TideHistory.md), [memory in a reversible web](papers/clock-control-2026-12-20/HiddenMode.md), [available collisions](papers/clock-control-2026-12-20/TransferAccess.md) and [a new test of the gravity response](papers/clock-control-2026-12-20/WorkAccess.md). The [area correction](papers/clock-control-2026-12-20/AreaNotice.md) and [loop calculation](papers/clock-control-2026-12-20/AreaRuns.md) record why signs matter. [Preparation time](papers/clock-control-2026-12-20/AreaDepth.md) bounds how quickly those signs can hide entanglement.

## New working papers · 18–20 December 2026

[**Browse 21 papers and notes**](papers/records-2026-12-20/README.md) · [Findings and corrections](papers/records-2026-12-20/FINDINGS.md) · [Reproduce the checks](papers/records-2026-12-20/CHECKS.md)

For offline reading, extract the repository and open [the reading room](papers/records-2026-12-20/READ.html) in a browser.

On [archived qubit readings](experiments/2026-12-19-measurements/reset/README.md), keeping both inputs helped a forecast slightly. Compressing them to the selected bit lost that advantage. In a [separate wave model](papers/records-2026-12-20/13-seven/README.md), seven complete spectra can decide whether two speed limits coincide. The step to gravity requires a further physical rule about which changes in matter leave a geometric reading unchanged.

## Start with two observers

Two listening posts receive exactly the same echoes at every tick in a finite model. Each can reach nine places in two steps. Six links leave one neighbourhood and four leave the other. What extra measurement would let the observers tell the difference?

[**Try the experiment**](https://thantiklermcirony.github.io/bounded-observer/echo.html) · [Read the argument and run the checks](observatory/echo/README.md) · [Inspect the exchange proof](proofs/echo/README.md)

The example needs a coordinated operation across the network. It shows what becomes knowable when the observer gains that ability. It leaves the physical interpretation open.

## Choose your route

| I want to understand | Start here |
|---|---|
| My own place in the argument | [Three-page introduction](site/intro.pdf), [six steps from access to prediction](https://thantiklermcirony.github.io/bounded-observer/perspective.html) and [the essays](philosophy/editions/2026-10-13/reading-guide.md) |
| The mathematical foundations | [Assumptions and limits](docs/assumptions.md) and [the current map](papers/from-inside-2026-12-17/THE_FOREST.md) |
| Which statements Lean checks | [Search the proofs](https://thantiklermcirony.github.io/bounded-observer/proofs.html) or [browse the source directory](proofs/README.md) |
| Which predictions passed or failed | [Search the evidence](https://thantiklermcirony.github.io/bounded-observer/claims.html) or [read the register](docs/claims.md) |
| Where to find the laboratories and applications | [Nine extensions](https://thantiklermcirony.github.io/bounded-observer/labs.html#extensions) and [the Observatory catalogue](observatory/README.md) |
| Where to find the papers and their corrections | [Reading order](https://thantiklermcirony.github.io/bounded-observer/papers.html) and [dated corrections](papers/from-inside-2026-12-17/CORRECTIONS.md) |

## What does one more reading buy?

The [18 December experiments](experiments/2026-12-18-records/README.md) ask whether a record is missing a useful distinction. On one qubit the order of circuits predicted much of the variation between jobs. In a cell, the time of an extra reading mattered. A pooled result about human judgement hid a failure within individuals. Read the [four-page qubit paper](experiments/2026-12-18-records/Qubit_81_Witness_Audit.pdf), inspect the [biology results](experiments/2026-12-18-records/biofinal/README.md) or try to break the [two new predictions](experiments/2026-12-18-records/TESTS.md).

## Where the work stands

**Records.** The [One Law](papers/one-law-2026-12-17/README.md) characterises finite matrix traces under its algebraic and positivity assumptions. An observer’s probabilities require further conditions. The [earlier positive-record approach](papers/library-2026-10-12/papers/capstone.md) has different premises.

**Motion.** Models on a specified network can relate a disturbance to distance. The [continuum result](papers/return-2026-12-24/R101/Cone/README.md) asks what extra control would force a common signal cone. A finite record alone leaves many laws of motion possible.

**Gravity.** A conditional first-order equation near a rest state depends on an additional agreement between two measurements. The critical open task is to predict the body’s response and the boundary response independently in the same system. [What remains open](papers/from-inside-2026-12-17/WHAT_IS_LEFT.md)

The [proof index](proofs/README.md) covers **23,943 public theorems and lemmas across 2,245 Lean files** and lists 19 private helpers separately. The [new studies](proofs/signal.md) link each Lean source to its saved report. Several statements can support a single result. The [R78–R101 verification guide](papers/return-2026-12-24/CHECKS.md) separates the local checks from the main Lean workflows.

This is a research programme awaiting independent review. A theorem checks an implication. Nature still has to meet its assumptions. The [register](registry/claims.json) separates **P** proved under stated conditions, **D** derivation awaiting review, **H** testable hypothesis and **F** failed extension. It covers selected claims. Failures retain their names.

## Research record

[Daniel John Murray](https://github.com/thantiklermcirony) · Independent researcher, Melbourne, Australia · [ORCID](https://orcid.org/0009-0005-1794-5945)

Murray set the questions and the framework. Claude assisted with the original proofs, code, figures and manuscripts. OpenAI Codex assisted with the later research, manuscripts, code, formal proofs, audit and presentation. The author is responsible for the claims.

</details>

[Edition and history](docs/edition.md) · [Contribute](CONTRIBUTING.md) · [Verify or update](PUBLISH.md) · [Cite](CITATION.cff) · [Code licence](LICENSE) · [Text and figures](LICENSE-CONTENT) · [Third-party sources](papers/one-law-2026-12-17/NOTICE.md)

</details>
