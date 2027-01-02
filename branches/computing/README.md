# Computing · Which parts of the past still matter?

**[3 January · External checks and decisions](2027-01-03.md)** · 53 public contributions across 44 external repositories. See the independent read tests, the two merges and the Graphiti port.

**[2 January · Live contribution register](2027-01-02.md)** · 50 open requests in 42 repositories include two new fmdtools fixes. RxPY merged the sequence comparison change. Graphiti adopted the temporal fix through a port. [Run the SMCPy example](weight_recovery.py) with Python 3.11 or later.

**[How the same predictions select different winners](pooled-ranking-2027-01-01/README.md)** · Two-worker XGBoost test, a silent ranking reversal in scikit-learn, an adaptive pooled evaluator and the exact memory needed for future scores. [Earlier numerical studies](range-2027-01-01/README.md).

**[Earlier contributions and independent checks](Contributions.md)** · See the report that led to a merged fix, two public replications, and the status of 40 proposals across 35 repositories.

**[Five tests with executable examples](five-tests/README.md)** · Start with the sharp bound on changes to rare-token probabilities, then check the NASA estimator and the streaming and variance studies.

## 31 December 2026 · Applied results at R500

When can the same visible record hide different answers? Four implementations give different ways of testing that question. These are public proposals. The maintainers decide whether to accept them. A passing software test provides evidence about the program under test.

| Project | Lost distinction | Check and status at submission |
|---|---|---|
| [netCDF-C #3517](https://github.com/Unidata/netcdf-c/pull/3517) | A short variable on a longer shared dimension needs missing values in the correct columns of every row. | Two-row regression and 81 selected serial tests. Submitted for review. |
| [QuSpin #781](https://github.com/QuSpin/QuSpin/pull/781) | The number of states in a batch differs from the dimension of each reduced matrix. | Dense reference and solver selection checks. Submitted for review. |
| [fsspec #2708](https://github.com/fsspec/filesystem_spec/pull/2708) | A short nonempty read need not indicate the end of a stream. | In a local synthetic test, 7,732 discrepancies in 15,000 capped reads fell to zero. Submitted for review. |
| [TensorCircuit-NG #318](https://github.com/tensorcircuit/tensorcircuit-ng/pull/318) | Different letter cases can identify the same measurement bin. Counts must add. | Focused tests only. Draft pending full checks. |

Code, checks and contribution text were prepared with OpenAI Codex. [ClickHouse driver #538](https://github.com/mymarilyn/clickhouse-driver/pull/538) remains a draft after focused live-server checks found and corrected two missing-time cases. The counts further down describe earlier dated snapshots.


A moving average should forget a number once it leaves the window. A scheduler should remember a running job when a worker changes capacity. **The next question decides which history has to survive.**

[Run the two examples](memory.py) · [R42 · What a fresh experiment cannot tell you](../../papers/measure-2026-12-24/R42/README.md) · [R326 · Can two readings share a history?](../../papers/relay-2026-12-28b/R326.md) · [Branch contract](../../docs/branch-contract.md)

## When is the right number the wrong check?

A threshold stored on 32 equally spaced midpoints gets every survival probability in a 12-visit example right to within **1.5625 percentage points**. Ask instead whether the first warning came at any of six specified visits. The error is now **11.04 points**. The test below finds the strongest binary question without enumerating every word. An independent enumeration checks it in this small case.

[Read the proof](Warning.md) · [Exact arithmetic](warning.py) · [Why the warning time is visible](../../papers/relay-2026-12-30b/Draft-R444/Main.md) · [Change the memory budget](https://thantiklermcirony.github.io/bounded-observer/records/Draft-R444/index.html)

    python -B branches/computing/warning.py

The test concerns a proposed approximation to a model. The exact construction in R444 keeps the correct interval masses. For software, start by listing all the answers a caller can extract from a record. If it includes the first failure time, testing just the success probability at each step can miss the largest error.

## How many small tests can miss a large discrepancy?

One device reads a circular list. Another makes 17 independent fair choices. Check the sign product on every nonempty subset of visits. Across all **131,071 checks**, the largest difference of expected signs is about 0.10448. Yet the probability of seeing a whole sequence on the list differs by **0.98676**. The list has only 1,742 possible starting points for 131,072 possible words. A membership test sees what small errors in individual averages can conceal.

The largest sign bias is an upper bound on the probability gap in a two-path experiment. We can now give the exact answer. The best two-path test separates the devices by **5.22 percentage points**. Keeping the complete sequence gives **98.68 points**. Both figures follow from integer counts.

[Exact two-path proof](PathTest.md) · [Check every setting](pair.py)

    python -B branches/computing/pair.py

[Read the experiment](../../papers/relay-2026-12-30b/Draft-R439/Exact.md) · [Inspect the table calculation](../../papers/relay-2026-12-30b/Draft-R439/offsets.py) · [Expected output](../../papers/relay-2026-12-30b/Draft-R439/offsets.txt) · [What precision costs](../../papers/relay-2026-12-30b/Draft-R439/Precision.md)

    python -B papers/relay-2026-12-30b/Draft-R439/offsets.py

The example uses synthetic data. Every subset average together, known exactly, would determine the entire distribution. The problem is how errors in those answers combine. In software, specify the decision a user actually makes, then check that decision against a calculation on the original data. In the two-path quantum model, the same sign products bound the probability error of a whole family of experiments.

## Can every short test pass and the next one fail?

Suppose an instrument or a program produces a stream of zeros and ones. Zero means no warning. Two possible implementations can agree on the probabilities of **every** short sequence, including the ones with warnings, and still differ over longer runs. We can calculate exactly how far apart the predictions can be for a stationary stream.

[Read the construction](../../papers/relay-2026-12-30b/Draft-R437/Envelope.md) · [Run the checks](../../papers/relay-2026-12-30b/Draft-R437/extremes.py) · [See the counts](../../papers/relay-2026-12-30b/Draft-R437/extremes.txt)

That is a reason to vary the next question in a test suite. It also explains why the physical observer asks which [new operations](../../papers/relay-2026-12-30b/Draft-R437/Residual.md) could expose a difference. The mathematical guarantee applies only under its stated assumptions. A software repair still needs an independent reference and tests for its actual contract.

## What can one check tell you?

A regression test can flag a change before anyone knows which line caused it. Imagine summing two counters. One increases by one and the other decreases by one. The total stays the same. Now give each counter an independent random weight before you add them. You can put a number on how often a mistake would still slip through.

[Try the exact calculation](../../papers/relay-2026-12-30b/Draft-R435/label.py) · [Expected results](../../papers/relay-2026-12-30b/Draft-R435/label.txt) · [Why the weights work](../../papers/relay-2026-12-30b/Draft-R435/Label.md)

    python -B papers/relay-2026-12-30b/Draft-R435/label.py

For two different binary strings fixed independently of uniform random weights, one weighted sum modulo 21 matches by chance with probability 1/21. The test tells you nothing about a change that never reaches its inputs. [Try a detector at a blind time](https://thantiklermcirony.github.io/bounded-observer/records/Draft-R434/index.html) to see how the distinction matters.

[The physical question](../../papers/relay-2026-12-30b/Draft-R435/Window.md) is what it costs to prepare that kind of comparison inside a finite quantum system. The software example supplies a decision rule. The physical interpretation requires its own assumptions and evidence.

## Could the strongest signal hide the error?

A test suite can repeat its most sensitive-looking check and still miss the fault. [Two laws for three spins](../../papers/relay-2026-12-30b/Draft-R431/Triangle.md) agree on the largest coupling entry in each link's laboratory coordinates. Every initial one-spin rate and curvature agrees too. A different direction gives **29 versus 20**. [Check the exact calculation](../../papers/relay-2026-12-30b/Draft-R431/triangle.py) or [see the values](../../papers/relay-2026-12-30b/Draft-R431/triangle.txt).

Use this idea when testing a program.

1. Fix the question and an independent way to compute its answer.
2. Construct two histories that pass the existing checks. Change a detail that should affect the answer. Find the first comparison that separates them.
3. Change a detail the contract says should be irrelevant. Verify that the answer stays fixed, including after the next update.
4. Measure the separation against rounding or measurement error. [In a separate example](../../papers/relay-2026-12-30b/Draft-R431/Tolerances.md), one chosen projection reveals a change over 4,000 times larger than either of two other projections at the indicated perturbation of 0.1.

The common result is a way to design a test. A local reproduction, a proposed patch and an accepted change each require different evidence. The software cases cannot validate the physical model.

## Which test could tell two explanations apart?

A useful software test starts with two histories a saved result treats as identical. Name a later query on which the correct answers differ. That pair tells you exactly what the record failed to retain. A second test runs the argument in reverse. Change something the answer should ignore and check that the result stays fixed.

[The same method in a quantum model](../../papers/relay-2026-12-30b/Draft-R427/Normalizer.md) gives two systems agreeing on all 343 triples of a seven-symbol alphabet. The next comparison changes from +1 to −1. [Run the example](../../papers/relay-2026-12-30b/Draft-R427/rebuild.py) or [read the output](../../papers/relay-2026-12-30b/Draft-R427/rebuild.txt). The shared method is to find the shortest experiment that restores a lost distinction. A software fix establishes a fact about that implementation. Physical claims need their own tests.

## What changes if the question comes later?

Suppose a process tracks a count from zero to a million. For one threshold chosen in advance a downstream reader needs one bit. If a future visitor can choose any threshold and has access only to the saved result, the record must distinguish 1,000,001 cases. The underlying process may still require much more memory than the result it displays.

[One marked particle](../../papers/relay-2026-12-30b/Draft-R423/Record.md) implements this distinction in a quantum model. The order of the particles is the hidden memory. The mark encodes the question. A flag at a gate carries the answer. [The time bound](../../papers/relay-2026-12-30b/Draft-R423/Flow.md) accounts for making that answer physically available. [Eight Lean statements](../../papers/relay-2026-12-30b/Draft-R423/Rank.lean) check the binary update and the logic of distinct future answers.

## What must the next reader be able to check?

A test for a stored record has three parts. Identify the next permitted question. Find two histories which the summary makes identical. Check whether that question needs different answers. If it does, the summary has lost information that matters.

The same test works on the [original pointer](../../papers/relay-2026-12-30b/Draft-R420/Pointer.md). Two stopping mechanisms give exactly the same output state for its original preparation. A second preparation reveals [a difference of 1/12](../../papers/relay-2026-12-30b/Draft-R421/Tilt.md). Then ask whether the answer will still be available when the visitor arrives. [The reading window](../../papers/relay-2026-12-30b/Draft-R421/Window.md) gives an exact boundary in a finite quantum model. The software and quantum examples share a question about information. Each has its own proof and tests.

## What can one bit remember?

Store a connection between two of three towns. Only afterwards do you learn which endpoint the reader stands at. Which town is at the other end? There are six possible questions. Even the best one-bit table gets only five right. With four towns in a ring one bit works perfectly.

    python -B papers/relay-2026-12-30b/Draft-R419/route.py

This standard-library check tries every small encoder and decoder. [Try the ring](https://thantiklermcirony.github.io/bounded-observer/records/Draft-R419/index.html) and change from returning a label to preserving a coherent state. [The calculation](../../papers/relay-2026-12-30b/Draft-R419/Cycles.md) gives both limits for every ring size. [The nine-state test](../../papers/relay-2026-12-30b/Draft-R419/Game.md) shows what happens when one device must answer all three visitors. These are self-contained research examples. The external software proposals below have separate evidence.

## Try the failure first

From the repository root, run this standard-library demonstration with Python 3.11 or later.

```sh
python branches/computing/memory.py
```

| Question | What changes | Failure reproduced in the model | Reference check |
|---|---|---|---|
| What is the mean of the last three values, 3, 4 and 5? | Replace two earlier zeros with two copies of 10¹⁹. | A running sum rounded to 53 significant binary digits gives 4 in one history and 0 in the other. | Keeping the active window and an exact integer sum gives 4 both times. All 432 prefix comparisons pass. |
| How many units of resource A are still booked? | Update capacity and add a resource while the same tasks remain active. | Clearing the usage counters loses reservations in 16 of 19 cases. | Preserve existing counters and initialize new ones. All 19 cases match a separate list of tasks through the final release. |

The script models the failure mechanisms behind [Bottleneck #646](https://github.com/pydata/bottleneck/pull/646) and [Dask Distributed #9466](https://github.com/dask/distributed/pull/9466). It simulates rounding with integer and rational arithmetic. Its exact window and reservation ledger are small reference implementations. The upstream projects use their own algorithms and test suites.

## One calculation that reaches into physics

Take two logs of six timestamps. Every gap occurs equally often in both. Append one event and their reports differ. The before and after totals reveal the entire log. In the worked example, making that one operation available raises the exact fixed storage requirement from 12 to 13 bits.

Read the timestamps as energies instead. The same ambiguity survives every ordinary return test. A sign reversal midway through the wait exposes it. The [software demonstration](../../papers/relay-2026-12-30b/Draft-R417/History.md) and [clock calculation](../../papers/relay-2026-12-30b/Draft-R417/Echo.md) show what changes when the observer gains a new operation. The exact clock example is a proposed test between two finite systems.

From the repository root, run the two standard-library programs with Python 3.11.

    python -B papers/relay-2026-12-30b/Draft-R417/history.py
    python -B papers/relay-2026-12-30b/Draft-R417/echo.py

[Which clock can actually do the test?](../../papers/relay-2026-12-30b/Draft-R417/Machine.md) · [Twenty-eight studies and their checks](../../papers/relay-2026-12-30b/README.md)

## What can be proved from the question alone?

Let `R(h)` be the record kept after history `h`. Fix a set of future commands, including an immediate query. For each command sequence `u`, specify the correct answer `D(h,u)`. Include a rejection outcome if a command is invalid.

**[P] A deterministic reader can answer from the record exactly when every pair of histories with the same record gives the same answer to every permitted sequence.** Necessity follows because the reader gets the same input. For sufficiency, assign each reachable record the common answer for each sequence. This familiar factorization criterion establishes existence. Runtime and storage costs need separate arguments.

A sharp memory count follows for exact means over a full window of width `w` with `q` possible values including zero. Allow a reading now and after every append. Multiply each mean by `w` to get the active sum. Append zero repeatedly. Subtracting successive sums recovers each departed value in order, with final sum zero. All `q^w` ordered windows therefore require distinct states. Keeping the ordered window attains the bound. With values 0, 1 and 2 at width three, there are **seven current means and 27 distinguishable histories**. The script enumerates them.

The reservation example allows only count queries and valid updates to a pool of interchangeable units. At a fixed capacity `c`, the `c+1` possible counts already give different answers and suffice for that task. Checking which named task may release a reservation would require further information. Both models count update steps. The window width normalizes the mean, while the ledger reports counts directly.

[R42](../../papers/measure-2026-12-24/R42/README.md) shows how an intervening operation with retained memory can distinguish two quantum devices that agree on every fresh, uninterrupted experiment in its model. Here the practical transfer is a test design. Hold the requested answer fixed and vary irrelevant history. Then hold the summary fixed and vary the next operation. A single disagreement with the specified reference defeats the proposed summary. These software examples give no physical confirmation of the quantum model or the wider theory.

## Computational Sufficiency · what can software safely forget?

Run `python branches/computing/distinguish.py` from the repository root. The [checker](distinguish.py) takes two states, a reading and named operations. It tries the shortest command sequences first. Give it counts 1 and 2 and the question “is this key present?”. With insertions alone they agree. Permit deletion and the checker returns a single instruction, `delete`. Starting at 2 and 3 takes two deletions. The current answer alone cannot distinguish these cases.

Try a different memory policy. If a threshold is 1 and two deletions remain, store 0, 1, 2 or “3 and above”. Reduce the cap when spending a deletion. The script compares this policy with a small reference machine, across thresholds 1 through 5 and deletion budgets 0 through 5. It checks **7,590 state pairs and 16,445 updates or merges**. The remaining budget is supplied separately. Capped merges use the same cap. Deletion with no allowance is outside the contract. The reference treats it as a self-loop to complete the finite graph. The reference graph counts up to 22. Agreement here is a finite software check. Changing the question to “how many?” immediately breaks the four-state example.

The search implements classical [state distinguishability](https://www.cs.ucdavis.edu/~rogaway/classes/220/winter06/minimize.pdf). It requires a finite reachable graph, deterministic operations and a complete definition of visible outputs, including any observable error. An empty sequence means the current answers already differ. No separating sequence means the reachable pair graph was exhausted.

| Use in a real program | Regression or saving to check |
|---|---|
| Keep a distinction | [aiocache #1109](https://github.com/aio-libs/aiocache/pull/1109) fetches distinct keys once and restores the requested order, repetitions and misses. |
| Discard a distinction | [SHAP #5504](https://github.com/shap/shap/pull/5504) omits inactive features from error history and restores zeros at their original positions. In a two-output test with 6,000 features, two varying and 500 permutations, this array fell from 96 MB to 32 KB. |
| Test the boundary | [Hist #824](https://github.com/scikit-hep/hist/pull/824) carries the small probability in the tail directly. Rounding its complement to one had turned a finite upper limit into infinity. |

These are local checks on proposed changes. The dated submission ledger below remains a snapshot of its stated time.

## A correction arriving after the summary

Suppose a log has three named entries, each worth 0, 1 or 2. It currently answers only “what is the total?”. There are seven possible answers. The histories (0, 0, 1) and (0, 1, 0) both give 1. Now clear the middle entry. The first log gives 1 and the second gives 0.

**One allowed correction changes the minimum record from seven states to 27.** With no edits allowed, totals suffice. With an edit allowed at any named entry, record the total and the totals after independently clearing each entry in separate trials. Subtraction recovers every original value. Any two different histories must therefore be distinguishable by the current reading or by one edit. Storing the entries suffices. For n named entries with q possible values from 0 to q−1, the same argument gives n(q−1)+1 and qⁿ states respectively. These counts describe distinguishable histories. A particular byte encoding can take more space.

Run `python -B branches/computing/revisions.py`. The [test](revisions.py) groups every input by its serialized record, searches every colliding pair for a shortest distinguishing continuation and checks independent reconstruction. It also checks that retrying a replacement is harmless and that edits to different positions commute. The four finite cases use up to six slots. A command specifies a position and its new value. The finite alphabet, fixed positions and absence of any other history store are assumptions.

The same question connects this example with [the exchange studies](../../papers/relay-2026-12-30/Draft-R411/README.md). Which further comparisons would make a proposed record inadequate? In the ledger a single edit can do it. The quantum comparison has additional requirements, including a reversal operation, complex readings and positivity. A successful software regression supplies evidence about its own implementation.

## Can the summary keep itself up to date?

Suppose a device must report a number now. Then it receives either “advance” or “reset” and reports a number again. The stage is visible. The device can keep only one code between operations. It must discard the incoming command after updating that code.

| Starting history | Now | After advance | After reset |
|---|---:|---:|---:|
| A | 0 | 7 | 0 |
| B | 0 | 13 | 0 |
| C | 20 | 20 | 0 |

Give the device **two codes** and allow an absolute error of four units. Is that enough?

* **If it can consult the original history at each stage, yes.** Initially group A with B and give C its own code. This even lets the initial decoder answer a hypothetical advance with 10 for A or B. At the last stage group 0 with 7 and 13 with 20. Read out 3.5 and 16.5. The largest error is 3.5.
* **If it has to update from its own code, no.** A and B must share a code to leave one for C. After the same advance they still share a code. It must cover both 7 and 13. To stay within four it cannot also cover either 0 or 20. The other code cannot cover both extremes.
* **Three codes suffice.** At the end use 0, 10 and 20 as the readings. There is still only one advance operation. Nothing was gained by waiting longer or increasing the accuracy of arithmetic.

[Run the exhaustive check](carry.py) with `python branches/computing/carry.py`. For two codes, the smallest achievable worst error rises from **3.5 to 6.5** when updates must use only the old code and the command. Every fixed group of target values has optimal decoder at the midpoint of its extremes. This lets the script test all assignments exactly without searching real numbers. If the command remains visible to the final reader, it can use a different decoder and the obstruction can disappear.

This is a small example of the programme's wider question. A record that answers each comparison in isolation can fail when the same observer has to carry it through the comparison. A physical implementation must also supply the reference and the clock. See [a test of retained memory in physics](../../papers/measure-2026-12-24/R42/README.md) and [the full programme](../../docs/programme-overview.md). A software calculation tests the stated information constraint only.

## Follow-up check · 08:00 AEDT on 30 December 2026

The 25 submissions in the earlier snapshot below and four further drafts gave **29 open proposals across 25 outside repositories**. Of these, 16 were drafts. None had merged at the check. These are statuses of the tracked proposals, excluding comments on other people's contributions. The four additions are listed here once.

| Further proposal | What to check |
|---|---|
| [clickhouse-driver #538](https://github.com/mymarilyn/clickhouse-driver/pull/538) | Does a timezone-aware instant survive a NumPy DataFrame insert? |
| [pytest-reportlog #130](https://github.com/pytest-dev/pytest-reportlog/pull/130) | Will a non-finite test property break a JSON Lines reader? |
| [python-lz4 #363](https://github.com/python-lz4/python-lz4/pull/363) | When a writer accepts only part of a block, are the remaining bytes retained? |
| [sktime #12637](https://github.com/sktime/sktime/pull/12637) | Do interval columns survive the forecast interface when using arch 9? |

Two responses concern **other contributors’ work**. A contributor to [Joblib #1868](https://github.com/joblib/joblib/pull/1868) [added a regression](https://github.com/joblib/joblib/commit/9b986bc99c4e7ecbf08e3f877c822b3053e6cb3f) in which doubling two distinct scalar arrays must give 2 and 4. A [DuckDB contributor](https://github.com/duckdb/duckdb/issues/30738#issuecomment-8195426790) said they would include both suggested filter predicates in regression tests. These establish different stages of follow-up, with no claim of a released fix.

## Public proposals · 30 December 2026

At 07:16 AEDT, [the public GitHub search](https://github.com/search?type=pullrequests&q=is%3Apr+author%3Athantiklermcirony+is%3Apublic+-user%3Athantiklermcirony+created%3A2026-12-22T13%3A00%3A00Z..2026-12-29T20%3A16%3A49Z) returned **25 open pull requests across 21 outside repositories** for 23–30 December in Melbourne. Thirteen were standard submissions and twelve were drafts. None had merged. The search is live. The table records the dated check and excludes issue comments, earlier submissions and the author's own repositories.

All 25 descriptions disclose AI involvement. **Draft** marks submissions awaiting human review, including four explicitly labelled unsupervised by Dask projects. **Open** marks the other proposals. Neither status establishes endorsement. Test results below come from the linked submissions. They cover different environments, including partial builds and simulations. Review discussions, contribution agreements, CI and any eventual adoption belong to the individual projects.

### When should past work affect the next answer?

| Proposal | Test and reported result | Scope and credit |
|---|---|---|
| [Bottleneck #646](https://github.com/pydata/bottleneck/pull/646) · Open | Remove large values from a rolling window. Four regressions pass after adapting block sums to floating means. | The [moving-sum approach](https://github.com/pydata/bottleneck/pull/629) predates this work. Local timings show a slowdown. Overflow inside the current window remains possible. |
| [Dask Distributed #9466](https://github.com/dask/distributed/pull/9466) · Draft | Hold a reservation while varying capacity. Three scheduler cases preserve it through the update and clear it on release. | A narrow accounting step toward [#9108](https://github.com/dask/distributed/issues/9108). Admission policy remains separate. |
| [StatsForecast #1401](https://github.com/Nixtla/statsforecast/pull/1401) · Open | Replace the series after fitting. Twelve cases catch stale forecasts or indexing errors. Invalidating the old fit makes prediction require a refit. | Extends [earlier cache invalidation](https://github.com/Nixtla/statsforecast/pull/1319). Tested with current core code and released dependencies. |
| [NumExpr #592](https://github.com/pydata/numexpr/pull/592) · Open | Prefill the output with a marker and check every value after successive parallel jobs. Let the initiating thread reset the work marker once. | The [reporter's compiler diagnosis](https://github.com/pydata/numexpr/issues/591) concerns Windows. Both versions passed the Linux stress check, leaving the affected compiler unverified. |
| [Transformers #52451](https://github.com/huggingface/transformers/pull/52451) · Open | Feed a DeepSeek-V4 fixture the same prefix together and in cached chunks. Forwarding the deterministic flag to the stable sorter removed two differing token choices. | Follows the [prior tie analysis](https://github.com/huggingface/transformers/pull/51202#issuecomment-7259054092). Direct model calls on CPU only. Production incidence is unknown. |
| [Grafana Mimir #17891](https://github.com/grafana/mimir/pull/17891) · Open, documentation | Compare mixed sample groups with sharding and result caching bypassed. A query fixture matched unsharded values and warnings across six layouts. | Diagnostic guidance for [#11056](https://github.com/grafana/mimir/issues/11056). The engine issue remains. No live-cluster run. |

### Which distinctions must survive numerical conversion?

| Proposal | Test and reported result | Scope and credit |
|---|---|---|
| [Qibo #2181](https://github.com/qiboteam/qibo/pull/2181) · Open | On state 1, measuring Z, −Z and 2Z should give −1, +1 and −2. Correcting each parity before applying its coefficient recovers all three. | Uses [van den Berg et al.](https://arxiv.org/abs/2012.09738) and addresses [#2179](https://github.com/qiboteam/qibo/issues/2179). Simulator tests with a single terminal measurement. |
| [TorchMetrics #3866](https://github.com/Lightning-AI/torchmetrics/pull/3866) · Open | Swap memory layouts between classes of identical logits. On an affected CPU, AUROC changed between 0 and 1. Making the sigmoid input contiguous restored 0.5. | [Reproducer](https://github.com/Lightning-AI/torchmetrics/issues/3865). Hardware sensitive, potentially one extra copy. No GPU or distributed test. |
| [TorchMetrics #3873](https://github.com/Lightning-AI/torchmetrics/pull/3873) · Open | Permute tied labels and count one inversion among 268,435,456 pairs. Integer pair counting retains the rare error and matches all 216 enumerated three-label cases. | Follows [#3519](https://github.com/Lightning-AI/torchmetrics/issues/3519). A tie counts as an error for this loss. CPU checks only. |
| [Evaluate #958](https://github.com/huggingface/evaluate/pull/958) · Open | Lowercase a dotted capital İ before fixing the string width. An expanding character can otherwise erase the next letter or let another answer affect the score. Four regressions pass. | Credits the [related evaluation fix](https://github.com/EleutherAI/lm-evaluation-harness/pull/4624). A separate NumPy output-format test still fails on one version. |
| [tidypredict #451](https://github.com/tidymodels/tidypredict/pull/451) · Draft | Compare translated split decisions with an actual float32 cast just beside a tie. Correct double spacing removed 50,202 disagreements in 1,005,560 targeted probes. | Refines the existing midpoint method. WebR helper tests retained overflow warnings. Extreme overflow handling remains outside scope. |
| [BoTorch #3642](https://github.com/meta-pytorch/botorch/pull/3642) · Open | Improve the sum across restarts while damaging the best candidate. Keeping each better starting point safeguards the maximum in the specified fallback. | Implements the [reporter's suggestion](https://github.com/meta-pytorch/botorch/issues/3570) for independent deterministic, unconstrained batches without fixed features. Costs another evaluation. |

### Where does each value belong?

| Proposal | Test and reported result | Scope and credit |
|---|---|---|
| [OQuPy #175](https://github.com/tempoCollaboration/OQuPy/pull/175) · Open | Repeat, omit and permute tensor axes. Sparse index assignment matched the earlier loop on 3,584 additional inputs and layouts. | Addresses the [general helper request](https://github.com/tempoCollaboration/OQuPy/issues/128). Timing applies to the helper alone. |
| [PyWavelets #931](https://github.com/PyWavelets/pywt/pull/931) · Open, demo | Add all contributions reflected onto a boundary sample. The adjoint passes 320 inner-product checks and 32 dense transpose comparisons. | [Requested example](https://github.com/PyWavelets/pywt/issues/472) using the established [Folberth–Becker principle](https://doi.org/10.1109/MSP.2016.2594277). Standalone demo with no API change. |
| [h5py #3084](https://github.com/h5py/h5py/pull/3084) · Open | A repeated two-value block with stride three visits 1, 2, 4, 5, 7, 8. Preserving the block geometry matched NumPy in 1,435 broadcast assignments. | Builds on the [earlier geometry discussion](https://github.com/h5py/h5py/issues/1561). Tested Python selection files with an existing compiled extension. |
| [Dask #13002](https://github.com/dask/dask/pull/13002) · Draft, warning | Pass a partitioned table by keyword. Four cases check the warning that each callback gets the full collection. | Follows [#8308](https://github.com/dask/dask/issues/8308). Preserves current values. Alignment and serialization remain separate issues. |
| [Dask #13003](https://github.com/dask/dask/pull/13003) · Draft | Apply a 2 × 3 Boolean selector to a 2 × 3 × 4 array. Compare all trailing entries with NumPy across layouts. All 32 new checks pass. | Scalar assignment with ordinary arrays and intermediate mask rank. Masked arrays are excluded. |
| [Dask #13004](https://github.com/dask/dask/pull/13004) · Draft | Select no entries and check whether missing values stay hidden. All 51 new cases pass using a mask-preserving assignment path. | Full-rank Boolean scalar assignment with NumPy-backed masks. Related reports cover [mask preservation](https://github.com/dask/dask/issues/9759) and [hardened masks](https://github.com/dask/dask/issues/9026). |

### What should survive a change of batch, storage or precision?

| Proposal | Test and reported result | Scope and credit |
|---|---|---|
| [DiskCache #417](https://github.com/grantjenks/python-diskcache/pull/417) · Draft | Cache a NaN and check it survives a second read. Four reported failures before the change, 183 tests passed after. | Built-in float NaNs. Older NULLs cannot be interpreted retrospectively. |
| [Streamz #512](https://github.com/python-streamz/streamz/pull/512) · Draft | The same ordered stream ends at 100 or 110 when batched differently. The proposed endpoint rule matched 12,096 prefix checks against pandas. | Nanosecond timestamp windows. See [earlier discussion](https://github.com/python-streamz/streamz/issues/360). |
| [Streamz #513](https://github.com/python-streamz/streamz/pull/513) · Draft | Compare retained history after many batches. One expanding-sum checkpoint fell from just over 4 MB to 701 bytes. | The accumulator suffices for that operation. Categories and explicit history requests need separate treatment. |
| [SHAP #5504](https://github.com/shap/shap/pull/5504) · Draft | Keep permutation errors for varying features and restore zeros elsewhere. The reported example reduced history from 96 MB to 32 KB. | [Example #5503](https://github.com/shap/shap/issues/5503). Constant rows are outside this change. |
| [Hist #824](https://github.com/scikit-hep/hist/pull/824) · Draft | At the largest double below one, a rounded probability can erase a positive tail. Direct tail evaluation passed all 23 reported interval tests. | Analytic zero-event and zero-success comparisons. The weighted empty-bin convention is unchanged. |
| [Graphite #2936](https://github.com/graphite-project/graphite-web/pull/2936) · Draft | Check the spread of two nearby large numbers and a flat window after a spike. The proposed changes passed 389 function tests. | Recovery from cancellation uses a heuristic threshold. |
| [aiocache #1109](https://github.com/aio-libs/aiocache/pull/1109) · Draft | Request the same key twice with a missing key between. Check order and decoding. The draft reports 315 isolated unit tests passed. | The in-memory checks still need confirmation against a live service. |

## Eleven further contributions in existing discussions

These are public comments on work already in progress. They include counterexamples, calculations and alternative implementations. They are counted separately from the 25 pull requests above. The links lead to the original discussions, where the version, test and earlier contributors can be checked.

| Public discussion | Question the contribution addresses |
|---|---|
| [joblib/joblib #1868](https://github.com/joblib/joblib/pull/1868#issuecomment-8165343738) | Do zero-dimensional arrays with different values remain distinct in the cache? |
| [shap/shap #5203](https://github.com/shap/shap/pull/5203#issuecomment-8165372629) | Do grouped explanations conserve the contributions of repeated feature names? |
| [duckdb/duckdb #30706](https://github.com/duckdb/duckdb/issues/30706#issuecomment-8165911392) | Do permutations of three join roles keep the same projected answers? |
| [microsoft/onnxruntime #34926](https://github.com/microsoft/onnxruntime/issues/34926#issuecomment-8192729784) | How far can the probabilities move if a scale is applied on the other side of a bias term? The example uses a sharp bound from [Cohen and Fausti](https://arxiv.org/abs/2309.02413). |
| [openxla/xla #56267](https://github.com/openxla/xla/issues/56267#issuecomment-8192955690) | Does rounding a constant agree with rounding a runtime input across all finite binary16 patterns? |
| [duckdb/duckdb #30738](https://github.com/duckdb/duckdb/issues/30738#issuecomment-8194509080) | Can a filter include a row which its predicate excludes? |
| [cvxpy/cvxpy #3837](https://github.com/cvxpy/cvxpy/pull/3837#issuecomment-8182083785) | Can one batched reduction preserve the contraction axis and all output positions? |
| [facebookresearch/faiss #6005](https://github.com/facebookresearch/faiss/pull/6005#issuecomment-8182548018) | Can the best individual ratios determine the best aggregate ratio after the denominators are discarded? |
| [scikit-hep/boost-histogram #1225](https://github.com/scikit-hep/boost-histogram/issues/1225#issuecomment-8183129299) | Can two identical stored bin summaries require different merged means? |
| [h5py/h5py #2536](https://github.com/h5py/h5py/issues/2536#issuecomment-8183242132) | When can a regularly spaced index list be represented by a single selection? |
| [grafana/mimir #11056](https://github.com/grafana/mimir/issues/11056#issuecomment-8139730041) | Can the same values and warning require opposite alert decisions after aggregation? |

The histogram and alert examples make a particularly strong test. Exhibit two histories with the same retained record and different required answers. Any procedure receiving only that record gives the same answer on both, so it must fail on at least one. To repair it, identify what was lost at the point of aggregation and check the proposed extra information against a fresh example.

## How to challenge a result

Choose a linked proposal, pin its base and proposed revisions, and run the same regression on both in the reported environment. Change one factor such as stride, window length or partition count and compare with a separate reference. Record any disagreement, including a failure to reproduce the original defect. For a speed claim, measure the same workload and account for extra copying and storage.

[Project map](../../docs/project-structure.md) · [Scientific AI and retained evidence](../scientific-ai/README.md) · [Programme overview](../../docs/programme-overview.md)
