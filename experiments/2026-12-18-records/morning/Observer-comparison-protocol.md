# Does the observer principle explain more with less?

**Draft study protocol · 18 December 2026 · Version 0.1**  
[The Bounded Observer, snapshot e88b434](https://github.com/thantiklermcirony/bounded-observer/tree/e88b4347f8107620b2e68c9223461f5ca2646c16) · Exploratory work and a proposed test. No study has been registered or run on human participants.

The scientific question is whether one account of the observer forces relationships across domains that are costly for the strongest conventional accounts to recover. There is also a human question. Does learning that account help people recognise a hidden assumption, anticipate the limits of their knowledge, and apply the insight in an unfamiliar setting?

## 1. A first test of connectedness

I took all 15 theorem names printed in [section 3 of The Forest](https://github.com/thantiklermcirony/bounded-observer/blob/e88b4347f8107620b2e68c9223461f5ca2646c16/papers/from-inside-2026-12-17/THE_FOREST.md) and traced the local references in the [released Lean dependency table](https://github.com/thantiklermcirony/bounded-observer/blob/e88b4347f8107620b2e68c9223461f5ca2646c16/papers/from-inside-2026-12-17/living-map/theorems.tsv). A link from X to Y means the statement or proof of X refers to Y. I started each search at the named result and looked for the definition `InsideKernel.Reconstruction.Law`.

- **14 of 15** are linked if references can be traversed in either direction. A later theorem that uses two results can connect them.
- **4 of 15** reach that definition following references in their recorded direction. All four mention it in their statement, counting implicit section arguments.
- **5 of 15** reach a broader set consisting of the definition, `QuantumWeb` or `RecordWeb`. The added case is the result on preservation of the interval.

| Result and formal source | Either direction | Towards Law | Relevant structure or extra premise |
|---|---|---|---|
| [Matrix reconstruction](https://github.com/thantiklermcirony/bounded-observer/blob/e88b4347f8107620b2e68c9223461f5ca2646c16/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean#L257) | Yes | Yes | Complex weights, reversal, copy permutations and cycle products. |
| [Born probabilities](https://github.com/thantiklermcirony/bounded-observer/blob/e88b4347f8107620b2e68c9223461f5ca2646c16/papers/one-law-2026-12-17/formal/InsideKernel/Skeleton.lean#L325) | Yes | Yes | A rank-one certainty and constraints on the probability assignment. |
| [Trivial clock of the whole](https://github.com/thantiklermcirony/bounded-observer/blob/e88b4347f8107620b2e68c9223461f5ca2646c16/papers/one-law-2026-12-17/formal/InsideKernel/Skeleton.lean#L486) | Yes | Yes | A specified modular evolution for a tracial system. |
| [Recorded facts](https://github.com/thantiklermcirony/bounded-observer/blob/e88b4347f8107620b2e68c9223461f5ca2646c16/papers/one-law-2026-12-17/formal/InsideKernel/Everyday.lean#L28) | No | No | Copies agree on the state and their marks satisfy commutation conditions. |
| [Resolution of the present](https://github.com/thantiklermcirony/bounded-observer/blob/e88b4347f8107620b2e68c9223461f5ca2646c16/papers/from-inside-2026-12-17/formal/FromInside/Moment.lean#L33) | Yes | No | Distinguishing every distinct pair of echo times in an interval. |
| [Nested time intervals](https://github.com/thantiklermcirony/bounded-observer/blob/e88b4347f8107620b2e68c9223461f5ca2646c16/papers/from-inside-2026-12-17/formal/FromInside/Nested.lean#L137) | Yes | No | A specified matrix evolution built from two intervals. |
| [Accessible region](https://github.com/thantiklermcirony/bounded-observer/blob/e88b4347f8107620b2e68c9223461f5ca2646c16/papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L1268) | Yes | No | A history of paired interactions and generic unitary gates. |
| [Causal ordering](https://github.com/thantiklermcirony/bounded-observer/blob/e88b4347f8107620b2e68c9223461f5ca2646c16/papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L1340) | Yes | No | A directed history of meetings and local operations. |
| [Recovering distance](https://github.com/thantiklermcirony/bounded-observer/blob/e88b4347f8107620b2e68c9223461f5ca2646c16/papers/from-inside-2026-12-17/formal/FromInside/AnyShape.lean#L632) | Yes | No | A graph and equality between accessible and neighbourhood operator algebras. |
| [Preserving the interval](https://github.com/thantiklermcirony/bounded-observer/blob/e88b4347f8107620b2e68c9223461f5ca2646c16/papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L186) | Yes | No | Finite matrix records, two-dimensional sites, a frame and a preservation condition. |
| [Time by echoes](https://github.com/thantiklermcirony/bounded-observer/blob/e88b4347f8107620b2e68c9223461f5ca2646c16/papers/from-inside-2026-12-17/formal/FromInside/OwnTime.lean#L376) | Yes | No | A common positive scale-covariant one-way function for both observers. |
| [Moving clock approximation](https://github.com/thantiklermcirony/bounded-observer/blob/e88b4347f8107620b2e68c9223461f5ca2646c16/papers/from-inside-2026-12-17/formal/FromInside/AllRound.lean#L435) | Yes | No | A particular lattice evolution and bounds on the wave parameters. |
| [Two bodies moving as one](https://github.com/thantiklermcirony/bounded-observer/blob/e88b4347f8107620b2e68c9223461f5ca2646c16/papers/from-inside-2026-12-17/formal/FromInside/TwoBodies.lean#L581) | Yes | No | A specific dispersion relation and a permitted parameter range. |
| [Paths and a distant interaction](https://github.com/thantiklermcirony/bounded-observer/blob/e88b4347f8107620b2e68c9223461f5ca2646c16/papers/from-inside-2026-12-17/formal/FromInside/FromAfar.lean#L89) | Yes | No | The inverse of a specified matrix operator. |
| [First-order gravity](https://github.com/thantiklermcirony/bounded-observer/blob/e88b4347f8107620b2e68c9223461f5ca2646c16/papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L840) | Yes | Yes | Geometry, transport and equivalence to an additional area condition. |

**What this counts.** A reference can be redundant. A missing path can reflect a general theorem that applies to many theories, a reformulation, or a missing link in the export. It cannot establish logical independence. The [exporter](https://github.com/thantiklermcirony/bounded-observer/blob/e88b4347f8107620b2e68c9223461f5ca2646c16/papers/from-inside-2026-12-17/living-map/MapAll.lean) records selected project-local names. The [snapshot](https://github.com/thantiklermcirony/bounded-observer/blob/e88b4347f8107620b2e68c9223461f5ca2646c16/papers/from-inside-2026-12-17/living-map/README.md) predates the final NoOutside file. I used the raw fifth column, retained references to other listed names and checked reachability again after folding compiler-generated names. The 14 and 4 counts were stable. No local proof rebuild was involved.

**What should come next.** Replace this mechanical count with an expert audit of minimal sufficient premises. For every headline result ask for a proof, an example showing the opposite under weaker premises, or a precise statement of what remains undecided. A later theorem that supplies the missing premise earns credit. A proof with that premise missing from its references is a clue to investigate. The project has already performed the stronger test for [one common speed](https://github.com/thantiklermcirony/bounded-observer/blob/e88b4347f8107620b2e68c9223461f5ca2646c16/papers/from-inside-2026-12-17/formal/FromInside/Closed.lean#L823-L832) and [the area condition for gravity](https://github.com/thantiklermcirony/bounded-observer/blob/e88b4347f8107620b2e68c9223461f5ca2646c16/papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L1492-L1505).

## 2. A worked test of explanatory reach

### Two clocks and an unknown return journey

Two observers begin together. A sends a signal at time s. B receives and immediately returns it at B’s time a·s. A receives it at time r = ab·s. The one-way rules are positive and scale with time. A's two timestamps determine the product ab. For every positive value of a, the choice b = r/(as) gives the same round trip.

For s = 1 and r = 9, the pairs (3, 3), (1.5, 6) and (6, 1.5) all fit. B’s reading is 3, 1.5 or 6 respectively. **Reciprocity** in matched clock units adds a = b, which forces B’s time to be √(sr) = 3. That is the mathematical content of [the project’s reciprocal-clock theorem](https://github.com/thantiklermcirony/bounded-observer/blob/e88b4347f8107620b2e68c9223461f5ca2646c16/papers/from-inside-2026-12-17/formal/FromInside/OwnTime.lean#L368-L379). These are deliberately simplified models. Clock calibration, the origin, delay and motion must be specified for a physical comparison.

**Why this is valuable.** The observer can infer a quantity that is invariant across compatible models and can identify the exact additional assumption needed to infer the rest. That is a substantive account of what someone inside a system can know. The same question arises for a second observer who has a different record.

**Hidden variants for development.** Vary the clock rates independently, introduce delays, or hide a calibration measurement. Require a numerical prediction when identified and two incompatible witness models when it is not. Include cases where conventional relativity already supplies reciprocity. These examples are public practice material. A separate group must build unseen evaluation cases.

### One invariant in several disciplines

For positive A and B define u = (A - B)/(A + B) and v = 2√(AB)/(A + B). Then u² + v² = 1. A ratio of 9 to 1 gives 0.8 and 0.6. [Murray’s example](https://github.com/thantiklermcirony/bounded-observer/blob/e88b4347f8107620b2e68c9223461f5ca2646c16/papers/one-law-2026-12-17/THE_ONE_LAW.md#L345-L378) connects speed and proper-time fraction with local bias and entanglement of a pure pair of qubits. Compare [Chin and Lee](https://arxiv.org/abs/1407.2492) and [polarisation optics](https://arxiv.org/abs/physics/9707016).

A shared invariant can be exact and valuable without identifying a shared physical cause. Award compression credit for using one derivation across contexts. Award additional predictive credit only if a mapping fixed independently of the outcome predicts a new measurement, including the conditions under which it breaks. A separate fit of the two weights in every context costs information.

## 3. Three ways to evaluate a unification

### A. How much has to be supplied?

Freeze the minimal starting rules in mathematical form. If the intended three premises differ from [the opening of the paper](https://github.com/thantiklermcirony/bounded-observer/blob/e88b4347f8107620b2e68c9223461f5ca2646c16/papers/one-law-2026-12-17/THE_ONE_LAW.md), specify the exact version before evaluation. Keep operational verbs, mathematical assumptions and physical identifications in separate columns. List what each view is allowed to start with.

Use a common formal language, background library, accuracy tolerance, and coding scheme. Compare the framework with a strong combined conventional account and with separate specialist solutions. Let both sides reuse previous results. Conventional accounts may use [relational quantum mechanics](https://arxiv.org/abs/quant-ph/9609002), operational relativity, statistical mechanics and information theory. Repeat with and without the specifically observer-centred rules while holding the remaining resources fixed.

Count the bits for the common rules once, then all added premises, interpretations identifying symbols with measurements, fitted parameters, exceptions and residual answers needed to recover the same outcomes. Under a predeclared decodable code, report

**Bits saved = total cost of conventional account − total cost of observer account.**

If an answer is simply stored, charge for storing it. If a primitive hides an entire field equation, charge for defining it. Require equal coverage or encode the missing targets literally. Allow both sides to optimise for the same time. Repeat under multiple defensible coding languages and report how the ranking changes. This is a practical [minimum description length](https://arxiv.org/abs/math/0406077) comparison, sensitive to the code. Counting words, axioms or lines of Lean alone cannot establish an advantage.

### B. How often can rival frameworks do as well?

Define a finite grammar of possible axioms and mappings, including matched variations of positivity, copying, observer partitions and how interactions compose. Bound formal length, compute and number of attempts. Collapse provably equivalent descriptions. Publish the generator and its sampling weights. Select the best system from each search with the same resources and selection rules. Score on hidden problem families. Report the full distribution of achievable coverage and cost, including the frequency of equally compact successful alternatives under each generator.

The original framework was developed with knowledge of the familiar targets. Its retrospective rank in this artificial contest alone has no calibrated significance. A fair test must cover the selection process, including the [look-elsewhere effect](https://arxiv.org/abs/1005.1891). No unique distribution exists over all possible theories.

The project’s [small-world census](https://github.com/thantiklermcirony/bounded-observer/blob/e88b4347f8107620b2e68c9223461f5ca2646c16/papers/one-law-2026-12-17/THE_ONE_LAW.md#L124-L137) illustrates denominator sensitivity. Under its restricted enumeration, 3,025 of 726,335 cases pass, about 0.416%. Conditional on passing the one-copy test, 3,025 of 4,730 pass, about 64%. The cases have at most five operations and restricted integer loop values. The denominator counts model instances under one rule. It says little about the rarity of inventing the rule.

### C. Does the framework help people solve hard new problems?

**Proposed primary test.** Use independently recruited matched pairs of teams. Pair by prior relevant training before randomisation. Randomly give one team the conventional resources plus the observer framework, and the other identical conventional resources plus an equally long, expert-written conventional synthesis. Match total study time, tools, worked examples and test time. Avoid revealing which method organisers favour. Use separate teams with no shared answers. No outcome data exist yet.

**Development and evaluation.** Publish the familiar [24 paradoxes](https://github.com/thantiklermcirony/bounded-observer/blob/e88b4347f8107620b2e68c9223461f5ca2646c16/papers/from-inside-2026-12-17/THE_CLOSED_MAP.md#4-the-paradoxes) as development material. Use independent constructors to produce new problems involving modified assumptions, plausible false analogies, unresolved cases, and consequences that both accounts already explain. Seal a balanced question bank and answer key before allocating teams. Group dependent variations. Have rival specialists challenge the key before locking it.

Each pair receives the same hidden packet within the pair. Each packet contains equal numbers of cases in three areas.

| Area | Criterion for credit | Example for practice |
|---|---|---|
| Paradoxes | Identify the incompatible premises, show the contradiction or countermodel, preserve the observations, then solve a variant where a premise changes. | Distinguish a predetermined local answer list in GHZ from absolute observed events in [Wigner’s friend](https://arxiv.org/abs/1907.05607). |
| Cross-field transfer | Commit a mapping and prediction before seeing target data, and correctly reject a tempting invalid analogy. | Distinguish Lorentz geometry in polarisation coordinates from actual time measured by a moving clock. |
| Human observers | State what an individual can infer, what another could know, and what new measurement would resolve the ambiguity. Predict or correctly withhold a conclusion on a new case. | Construct two hidden histories with the same memory record and different causes. Identify the single additional observation that distinguishes them. |

Use one binary score per case, with all conditions required. A correct claim of underdetermination needs a witness pair or an accepted impossibility proof. “Unresolved” alone earns nothing. Two independent judges blinded to assignment score anonymised answers. A third blinded judge resolves disagreements. Publish agreement and the reasons for disagreements. Keep disputed philosophical value and any participant ratings of insight as separate outcomes. A rating can establish that an explanation helps people, even when there is no scientific consensus on the ultimate answer.

**Primary endpoint.** Give the three areas equal weight in the team total. An advantage means a greater fixed total. Count each matched team pair once. Ties remain visible and are omitted from the sign test. Record all failures, exclusions, absences and protocol deviations. Before launch, choose sample size via power analysis for a meaningful win probability and expected tie rate, fix the stopping rule and missing-data treatment, and register one direction of advantage. Adjust separate confirmatory claims for multiple testing. Retain a new independent replication set.

Under the sharp null that assignment has no effect, each non-tied pair has a fair random sign from independent assignment. For n decisive pairs and w observer wins, compute the [exact one-sided sign test](https://itl.nist.gov/div898/software/dataplot/refman1/auxillar/signtest.htm) by summing binomial probabilities from w through n with probability 1/2. Convert to [one-sided normal significance](https://arxiv.org/abs/1007.1727) using Z = Φ⁻¹(1 - p). Report win, loss and tie counts, score differences, uncertainty, and cost per solution alongside Z. Fixed tasks support inference about the participating teams on those tasks. Generalisation to other fields requires new task families and replication.

**What the experiment establishes.** A win supports the added value of this way of thinking. Physical confirmation needs a further comparison of different observational predictions. For a given dataset for which two fully specified accounts assign identical probabilities, the likelihood ratio is exactly one. No repetition of that dataset type can separate those accounts.

## 4. An exploratory calibration check

I used the three Edinburgh rows transcribed in the [project’s colour analysis](https://github.com/thantiklermcirony/bounded-observer/blob/e88b4347f8107620b2e68c9223461f5ca2646c16/papers/one-law-2026-12-17/patterns/leaps.py#L18-L30). The score is the smallest singular value of the matrix after normalising each row to unit length. Small values show three colour matches are nearly linearly dependent. With the project’s transcription the score is 0.01339152. I enumerated two precisely specified sets of possibilities.

| Reference set | As small or smaller | One-sided Gaussian equivalent |
|---|---:|---:|
| Independently permute colour labels in every row, fixing row one by overall symmetry | 1 of 14,400 | 3.81σ |
| Keep each colour on its original side and keep missing entries fixed. Permute amounts within each side. | 1 of 144 | 2.46σ |

The ranks agree when the second row’s final coefficient is changed from 0.33 to 0.32 or 0.34 as a sensitivity check. See the [historical scan](https://www.jimworthey.com/archive/Maxwell_1855_OCRtext.pdf#page=4). These are illustrative rank transformations under equally weighted reference sets. The experimental design need not make those assignments equally plausible. The target rank was selected and the example is retrospective. [Conventional colour science](https://www.ncbi.nlm.nih.gov/books/NBK217816/) expects structure too. Neither value is a sigma score for the theory.

## 5. Reproduction notes

For the graph check, download the [exported TSV](https://github.com/thantiklermcirony/bounded-observer/blob/e88b4347f8107620b2e68c9223461f5ca2646c16/papers/from-inside-2026-12-17/living-map/theorems.tsv) and the [Forest document](https://github.com/thantiklermcirony/bounded-observer/blob/e88b4347f8107620b2e68c9223461f5ca2646c16/papers/from-inside-2026-12-17/THE_FOREST.md) from the linked snapshot into the same folder. The following Python uses the files as data only.

```python
import re
from pathlib import Path

forest = Path('THE_FOREST.md').read_text(encoding='utf-8')
section = forest.split('## 3.')[1].split('## 4.')[0]
names = re.findall(chr(96) + '([^' + chr(96) + ']+)' + chr(96), section)
rows = [s.split('\t') for s in Path('theorems.tsv').read_text(encoding='utf-8').splitlines()]
local = {r[0] for r in rows}
direct = {r[0]: set(r[4].split(',')) & local for r in rows}
both = {n: set(d) for n, d in direct.items()}
for n, ds in direct.items():
    for d in ds:
        both[d].add(n)

def reachable(start, graph):
    todo, seen = [start], set()
    while todo:
        n = todo.pop()
        if n not in seen:
            seen.add(n)
            todo.extend(graph[n] - seen)
    return seen

prefix = 'InsideKernel.Reconstruction.'
law = prefix + 'Law'
broader = {law, prefix + 'RecordWeb', prefix + 'QuantumWeb'}
connected = reachable(law, both)
for key in names:
    n, = (name for name in local if name.endswith('.' + key))
    parents = reachable(n, direct)
    print(key, n in connected, law in parents, bool(broader & parents))
```

For the two colour reference sets, use Python with NumPy.

```python
from itertools import permutations, product
from statistics import NormalDist
import numpy as np

x = np.array([[.37,.27,.36,-.28,0], [0,.55,.12,-.37,.33],
              [.59,-.21,.41,0,-.39]])
x /= np.linalg.norm(x, axis=1)[:,None]
def score(m):
    return np.linalg.svd(m, compute_uv=False)[...,-1]
def same_side(row):
    return [v for v in permutations(row) if np.array_equal(np.sign(v),np.sign(row))]
for pool in [([x[0]],permutations(x[1]),permutations(x[2])),
             tuple(same_side(row) for row in x)]:
    values = score(np.array(list(product(*pool))))
    k = int(np.sum(values <= score(x) + 1e-11))
    print(k, len(values), -NormalDist().inv_cdf(k / len(values)))
```

