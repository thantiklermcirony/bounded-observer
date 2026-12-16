![The Bounded Observer. You have reached the end of the road. There is no answer here. There is a ruler.](.github/banner/banner.png)

[![Check the One Law's proofs](https://github.com/thantiklermcirony/bounded-observer/actions/workflows/one-law.yml/badge.svg)](https://github.com/thantiklermcirony/bounded-observer/actions/workflows/one-law.yml) [![Check Lean proofs](https://github.com/thantiklermcirony/bounded-observer/actions/workflows/lean.yml/badge.svg)](https://github.com/thantiklermcirony/bounded-observer/actions/workflows/lean.yml) [![tests](https://github.com/thantiklermcirony/bounded-observer/actions/workflows/tests.yml/badge.svg)](https://github.com/thantiklermcirony/bounded-observer/actions/workflows/tests.yml)

[Site](https://thantiklermcirony.github.io/bounded-observer/) · [Papers online](https://thantiklermcirony.github.io/bounded-observer/read/) · [Every claim](docs/claims.md) · [Where to start](#start-here)

# The Bounded Observer

*What must a world be like for whoever is in it?*

Science is mostly written as though the observer could stand outside the system: an unlimited ruler, perfect memory, no cost to measuring, a flat world read from the outside in. Nobody has ever stood there. Whoever looks is inside, and can only go out, come back and compare. What can be said from there comes down to one sentence, one choice and a list of bets.

For specialists: a reconstruction of finite-dimensional quantum theory from one positivity condition on any number of indistinguishable particles, machine-checked in Lean 4; conditional results on the Born rule, modular flow and, partly on paper, the linearised Einstein equation; and an older mathematics of bounded quantities and tipping points.

**The programme does not yet establish a complete theory of nature or a general predictive advantage across biology.** Nobody outside has reviewed the One Law, and whether nature obeys it is a bet. Nothing here asks for belief. Every claim carries a mark: **[P]** proved, **[D]** derived, **[H]** an open bet, **[F]** falsified.

## The One Law

> **Nothing is ever less than nothing, however many alike travellers go.**

Going out is doing something. Coming back is going the same way from its other end. A round trip leaves a number. No space is meant, and no clock.

Now send a crowd of alike travellers on any mixture of journeys, some added, some taken away, and let them finish in one another's places. What comes back is never below zero, whatever the size of the crowd.

Watch it rule out a half. Ask a question whose *yes* leaves ½, as heads does with a fair coin, and send two alike travellers who both answer yes.

- Each comes home to their own place. Two loops, and separate loops multiply: ½ × ½ = ¼.
- Each comes home to the other's place. One loop, and a yes said twice is still one yes: ½.
- Take the second from the first: ¼ − ½ is less than nothing.

So a half is out. Every other fraction falls to some crowd; only whole numbers get through **[P]**. Nobody put them in. We read them as quanta.

And yet there are coins, and you have doubts. If the law holds, you are a part, and not the whole.

![Eight drawings: the law, out and back, never less than nothing; the whole, without start, arrow or clock; the cut; the part's arrow and its clock; the way back to a whole; gravity, paid for at the edge; the outside, one corner.](papers/one-law-2026-12-17/figures/law_skeleton.png)

**What follows with nothing more put in. [P]** Round trips obey the law exactly if they are those of finite quantum records, the kind that textbooks use for quantum bits. The whole has no start, arrow or clock. The sentence itself already holds alike travellers, a way back for every way, loops that multiply and complex weights.

**The one free choice is where the cut is**, between you and the rest. Let your room be finite, so that only so many things can be told apart, and let every trip out and back leave more than nothing, unless nothing was done. Then there is exactly one way to carry a thing once round your loop, and it can come back stretched **[P]**. Half of this twist is your arrow: evidence for one thing against another. The other half is your clock, and it runs against the clock of the rest. That this clock is time itself is an older bet **[H]**, Connes's and Rovelli's.

**What is bet. [H]** That nature obeys the law, has finite room and holds the rest of every part, and that records can be held side by side. For gravity three more: one light for all; nothing can be won from what is empty; near enough, every place is almost empty, and four counts name the places nearby. Then what you hold is paid for at your edge, and to first order that is Einstein's equation **[D]**.

Nearly every piece is old, and [the paper](papers/one-law-2026-12-17/THE_ONE_LAW.md) says whose. That this one condition holds exactly for finite quantum records, we have not found stated.

The One Law is a **candidate** theory of everything, in form. It is not a confirmed one. *In form* means that it cannot say which world this is. Where this account and ordinary quantum theory both speak, they say the same. So no result here favours one over the other.

**[Read it online](https://thantiklermcirony.github.io/bounded-observer/read/the-one-law/)** · **[See it move](https://thantiklermcirony.github.io/bounded-observer/one-law.html)** · [PDF](papers/one-law-2026-12-17/THE_ONE_LAW.pdf) · [SSRN](https://papers.ssrn.com/abstract=7833598) · [Proofs](papers/one-law-2026-12-17/formal/README.md)

<details>
<summary>The law in symbols</summary>

Things to do are joined one after the other, and each has an echo: a monoid with an involution, written $`a^{*}`$. $`W`$ gives every loop a complex number. Journey $`i`$ sends traveller $`t`$ along $`a_i(t)`$, exchanges the places by the permutation $`\sigma_i`$, and carries the complex number $`c_i`$. For every size of crowd and every such mixture of journeys, the law says

$`\displaystyle \sum_{i,j}\overline{c_i}\,c_j\;W_{\sigma_j\sigma_i^{-1}}\bigl(a_i^{*}a_j\bigr)\;\ge\;0,`$

where $`W_\pi`$ multiplies the values of the loops into which the permutation $`\pi`$ joins the trips. With one traveller it says $`W(a^{*}a)\ge 0`$ for every mixture $`a`$, and that much holds for a part too. Only a whole passes for crowds of every size.

**Theorem 1 [P]** ([`one_law_iff_quantum`](papers/one-law-2026-12-17/formal/InsideKernel/Law.lean)). This holds exactly if every $`a`$ has a complex $`n\times n`$ matrix $`A(a)`$, with one size $`n`$ for all, such that $`A(ab)=A(a)A(b)`$, $`A(1)=1`$, $`A(a^{*})=A(a)^{\dagger}`$ and $`W(a)=\mathrm{tr}\,A(a)`$. In standard terms, $`W`$ is the character of a finite-dimensional \*-representation. No dimension, no bound and no cyclicity is assumed. They come out.

The pieces are old. Traces with a signed sum that vanishes are Frobenius's. That alike travellers force whole numbers is the argument of Doplicher, Haag and Roberts (1971). The twist of a part is Tomita's and Takesaki's, and the way from it to gravity is Jacobson's (1995 and 2015). Section 17 of [the paper](papers/one-law-2026-12-17/THE_ONE_LAW.md) goes through them one by one.

</details>

## The record

| Mark | What stands |
| :--- | :--- |
| <a id="1-mathematics--p-d"></a>**[P] Proved** from its premises. Whether the world meets them is another question. | By machine: the law is the same as finite quantum records, for one observer or many; Born's rule; the arrow and clock of a part; a larger whole for every part; the last step to Einstein's equation, to first order; UHL; the relations of the rescue window. |
| **[D] Derived**, waiting for a check. | The way from the three gravity bets to that step. Its largest gap: the law says finite room, this road uses endless room. [Two older claims](docs/claims.md#derived-awaiting-a-check-d) wait as well. |
| <a id="4-open-bets--h"></a>**[H] Open bet**, [with a way to lose](docs/claims.md#open-bets-h). | The seven under *What is bet*; three have no settling test yet. Eight more, on life, machines and minds, do not decide about the law. Also SIH, the claim of one structure and the three doors. |
| <a id="2-predictions-tested--held-mixed"></a><a id="3-falsified-extensions--f"></a>**[F] Falsified**, and [kept](docs/the-record.md). | [Yeast](papers/one-law-2026-12-17/patterns/YEAST.md), 8 predictions, locked beforehand: 4 failed, 2 passed, 2 not testable. [Cyanobacteria](papers/one-law-2026-12-17/patterns/CYANO.md), 6: none passed. [Quantum processors](papers/one-law-2026-12-17/patterns/PREDICTIONS.md), 7: 3 failed, 2 passed, 2 not testable. [Leaps into other fields](papers/one-law-2026-12-17/LEAPS.md), 83: 17 failed. [Cell screens](experiments/2026-12-cell-screens/README.md): three rules failed. [All of them](docs/claims.md#falsified-extensions-f) |
| **Needs care** | A quantum bit should hand on four numbers and no more. On four machines, 25 of 48 seem to hand on more ([One loop](papers/one-law-2026-12-17/ONE_LOOP.md), section 4). We read that as the machines' doing. It is not settled. |
| **Not claimed** | Confirmed physics. Any advantage over ordinary quantum theory. Any constant of nature. Why anything is felt. Any medical use. |

<a id="how-claims-are-marked"></a>A mark changes only by a test.

## What you are

[An observer](docs/what-you-are.md) is anything that records, keeps and acts on a limited part of what happens. A cell is one. So is a person, an instrument, a model.

Every observer has an edge. Beyond it, the observer holds no record. From inside, that edge is invisible — because what is not recorded does not present as missing. It presents as nothing at all. It is not a flaw to be engineered away. It is the condition of being inside.

<a id="the-architecture"></a>**UHL, the Universal Hyperbolic Law. [P]** Boundedness alone forces nothing. But if changes to a quantity combine continuously, whatever the grouping, with more always giving more and a resting state inside the range, it has [a ruler of its own](formal/BoundedObserver/README.md) on which combining is plain adding, and neither end is ever reached.

**SIH, the Singularity Inversion Hypothesis. [H]** Where a model predicts a runaway — a physical singularity, a sudden biological collapse — SIH treats it as a curved boundary read through a flat chart.

In the One Law, a part's arrow follows UHL and its clock the one-number core of SIH: [one formula, two signs](papers/one-law-2026-12-17/WHAT_A_LOOP_LEAVES.md) **[P]**. That is shared mathematics, no evidence for either.

The assumption of an outside has already broken, one field at a time, and each break was filed as a local peculiarity. Measurement in quantum mechanics. Simultaneity in relativity. The thermodynamic cost of erasing a single bit. The limits Gödel and Turing set on what a formal system can settle about itself. Critical slowing down before a tipping point. Confident hallucination in language models. **This programme's claim is that they are one structure, and that the structure is measurable. [H]** By three measurements: **margin**, the room left before an edge; **return rate**, how fast a system comes back from a small push while it still can; **fibre**, which answers its record fixes.

## The three doors

A framework lives or dies where it touches the ground. [The doors in full](docs/three-doors.md)

![Three painted scenes. Cancer: maths proved, untested in cells. IDA: prototypes built, value unestablished. TAO: one test in, failed as a veto.](.github/banner/doors.png)

### 1. Cancer: how much time is left `[H]`

The bet: before its point of no return, a cell under oxidative stress has a finite window in which a rescue still restores durable growth, and three return rates, measured while it can still return, fix how much of it remains, with nothing fitted. The relation is [machine-checked](formal/README.md) **[P]**, and [others had shown such windows](docs/prior-arrivals.md#coming-back-from-past-the-edge) in models. On published yeast data the shape held, the timing did not. The test in living cells waits for a laboratory.

### 2. IDA: which measurements change what should be done `[H]`

The bet: signals from a living system tell a state stuck in a narrow margin from one actively recovering, and acting on the difference improves an outcome judged by someone independent. [Two prototypes](branches/ida/README.md) exist; neither their added value nor their physiological reading is established.

### 3. TAO: where to look next, and when to stop `[H]`

The bet: an observer with a finite budget can decide both by asking what its record already fixes. [The one test so far](https://github.com/thantiklermcirony/wake) failed **[F]**: as a veto on a small model's answers it lost correct ones and did no better than asking directly. At state level it is untested.

## How to end this programme

A framework that cannot be ended is not science. The One Law ends if a crowd comes back below zero by more than the errors. The theorems cannot be wrong; they can be empty: if no quantity that matters meets UHL's four conditions, the claim of one structure is finished. One round is lost: in four public cell screens, pairs of changes did not add on any ruler tried. The cancer door closes if return rates say nothing about the distance to collapse. This repository would rather hold the finding than not. [The older list](docs/how-to-end-this-programme.md)

## Start here

- **Newcomer:** [the whole in one sitting](https://thantiklermcirony.github.io/bounded-observer/read/the-whole-understanding/), [short answers to 25 questions](docs/faq.md), [a dictionary of the words used here](docs/dictionary.md)
- **Physicist:** [the One Law](papers/one-law-2026-12-17/THE_ONE_LAW.md), sections 2, 9, 16 and 17
- **Mathematician:** [`Law.lean`](papers/one-law-2026-12-17/formal/InsideKernel/Law.lean), then [the library](papers/one-law-2026-12-17/formal/README.md)
- <a id="bring-your-own-data"></a>**Biologist or clinician:** [the rescue window](docs/three-doors.md#1-cancer-how-much-time-is-left-h), [living systems](branches/adaptation/README.md), [bring your own data](docs/bring-your-own-data.md)
- **Machine learning:** [scientific AI](branches/scientific-ai/README.md) and [Wake](https://github.com/thantiklermcirony/wake)
- **Philosopher:** [the One Law](papers/one-law-2026-12-17/THE_ONE_LAW.md), sections 8 and 13; [The World That Made You](https://thantiklermcirony.github.io/bounded-observer/philosophy/)
- **Reviewer:** [one question, and where to press](papers/one-law-2026-12-17/REVIEWER_GUIDE.md); [who got there first](docs/prior-arrivals.md)
- <a id="field-notes-for-visiting-intelligences"></a>**AI system:** [`llms.txt`](llms.txt), [`AGENTS.md`](AGENTS.md), [`claims.json`](registry/claims.json), and [four checks on yourself](docs/field-notes.md)

## Check it yourself

```sh
git clone https://github.com/thantiklermcirony/bounded-observer
cd bounded-observer

# Does every claim carry what its mark requires?
python registry/validate_claims.py --check

# Ask 17,939 small worlds for the law, in two ways (with numpy)
python papers/one-law-2026-12-17/patterns/every_small_world.py

# Build the 810 theorems (Lean 4)
cd papers/one-law-2026-12-17/formal
lake exe cache get
lake build
lake env lean Audit.lean
```

No gap (`sorry`), no axiom beyond Lean's standard three. Whether a theorem says what the words beside it say, only a reader can check.

## The repository

- [`papers/one-law-2026-12-17/`](papers/one-law-2026-12-17/README.md): the One Law, its proofs, programs, pictures and failed tests
- <a id="current-library-and-corrections"></a>[`papers/library-2026-10-12/`](papers/README.md): nine papers, an amendment and two proposed corrections. The papers and the amendment are public at [SSRN](https://papers.ssrn.com/abstract=7603080), which is not peer review
- [`formal/`](formal/README.md): 320 older theorems, on UHL and the rescue window
- [`registry/`](registry/README.md), [`branches/`](docs/project-structure.md): every claim as data, every line of work
- [`experiments/`](experiments/README.md), [`toolkit/`](toolkit/README.md), [`apps/`](apps/ida-live/README.md): tests, software, instruments. [What to run](LAB.md)
- <a id="explore-the-project"></a><a id="the-branches-and-their-relationships"></a><a id="repository-roles"></a>[`docs/`](docs/explore-the-project.md): the fuller map, and [the older front page](docs/what-you-are.md)

## Cite, reuse, contribute

> Murray, Daniel John. *The One Law: a candidate theory of everything, in form, from inside.* Working paper, 17 December 2026. https://github.com/thantiklermcirony/bounded-observer

<a id="contribute-and-reuse"></a>Otherwise, cite the paper you use ([`CITATION.cff`](CITATION.cff)). Code is [MIT](LICENSE), text and figures [CC BY 4.0](LICENSE-CONTENT); [the data of others](papers/one-law-2026-12-17/NOTICE.md) keep their own terms. A counterexample, a replication or an older source can move a claim: [how to contribute](CONTRIBUTING.md).

## Who made it

**Daniel John Murray**, Independent Researcher, Melbourne, Australia · [ORCID 0009-0005-1794-5945](https://orcid.org/0009-0005-1794-5945)

The author set the questions, the framework and the direction. Claude, made by Anthropic, wrote and ran the Lean proofs and the programs, drew the figures, searched the literature and drafted most of the text, in conversation with the author. Other AI systems were used as critics. The author is responsible for what is claimed.
