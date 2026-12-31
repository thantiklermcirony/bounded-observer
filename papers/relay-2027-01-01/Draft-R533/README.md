# Can a record make its own test?

**Daniel John Murray · Bounded Observer R533 · 1 January 2027 · Local research draft**  
AI-assisted mathematics and a secondary analysis of public single-ion measurements. Awaiting outside review.

What does a bounded observer have to control before a comparison means anything? R532 assumed a supply of independent questions. Here we construct one inside a specified model, then show how apparent success can arise from the choice of records that survive.

## Read by question

| Question | Result and evidence |
|---|---|
| Can one physical system generate a fair question that its returned state cannot predict? | [Switch](Switch.md) gives an exact ordered scan. In the model it can release a bit precisely outside the span of common definite answers. [From the One Law](Return.lean) · [Scan](Scan.lean) · [Controls](scan.txt) |
| How many readings buy a full test? | [Order](Order.md) gives an optimal rule for a fixed unknown pair. In a balanced sector 73 readings yield 54 bits with probability 65,531/65,536. [Proof](Order.lean) · [Deadlines](count.txt) |
| What supplies, stores and uses a question? | [Echo](Echo.md) tests a pair of operations. [Capacity](Capacity.md) accounts for reversible storage. [Local](Local.md) handles four ordered reads of one carrier. [Choice](Choice.md) connects the pieces and charges failures. [Scalar checks](Meter.lean) |
| Does exact fairness hold in a public experiment? | [Ion](Ion.md) reports the miss in 153,120 changed triples and both failed zero-change controls. [Plan](Ion-plan.md) · [Recount](second.txt) |
| Does one identical answer erase earlier distinctions? | [Memory](Memory.md) finds four response patterns in 32,248 triples. The fixed classical model requires four states for those summaries. [Geometry](Memory.lean) · [Exact check](exact.txt) |
| Can ordinary memory imitate the apparent advantage? | [Seed](Seed.md) gives a one-bit explanation of eight measured frequencies. The sharp retention threshold for all 16 **ideal** cells is 9/11. [Components](Seed.lean) · [Constructions](frontier.txt) · [Independent counts](seed_verify.txt) |

## Proof boundary

A positive law for complex combinations of histories with exchange is a real assumption. The source needs realizable operations, an order of questions and protected records. No spatial coordinates are needed for the scan. The application uses the supplied instrument labels and projection model. Neither boundedness alone nor these data select the laws of nature. This archive did not implement our proposed source.

The 43 Lean results cover specific algebraic statements, including the scan criterion, ordered paths, two comparison tests on marked histories, eight affine memory inequalities through a counting argument and selected scalar bounds. Read their exact hypotheses. The operator estimates in the companion notes, universality argument, storage constructions, statistical reasoning and interpretation require human review. The eight numerical transcripts include deterministic examples and exact finite certificates. Six further transcripts use **one** external dataset.

## Reproduce the observations

Download the original [ETH archive](https://tiqi.ethz.ch/publications-and-awards/public-datasets.html) as [ExpDataYuOh.csv.zip](https://ethz.ch/content/dam/ethz/special-interest/phys/quantum-electronics/tiqi-dam/documents/Datasets/ExpDataYuOh.csv.zip) **outside this directory**. The archive is not distributed here. Run

~~~text
python -B observations.py PATH_TO_ExpDataYuOh.csv.zip
~~~

[observations.py](observations.py) checks the raw digest and plan digests, then reproduces [primary](ion.txt), [independent](second.txt), [memory](memory.txt), [exact](exact.txt), [shared seed](seed.txt) and [recount](seed_verify.txt) transcripts. The latter two analyses were planned after earlier results. The checks do not contact the internet. Preserve LF line endings and do not use optimized Python.

## Commands

From a trusted copy of this directory, run

~~~text
python -B verify.py --numeric
python -B verify.py --numeric --lean PATH_TO_FORMAL --compare
~~~

Recorded numerical environment used Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2. Results rounded near a numerical boundary may vary with platform. The full command uses the built [formal project](https://github.com/thantiklermcirony/bounded-observer/tree/main/papers/one-law-2026-12-17/formal) with Lean 4.37.0-rc2, Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e and both comparison executables. Return imports InsideKernel.Law and uses its representation theorem. The other sources use Mathlib.

The checker verifies digests, rebuilds source files with warnings as errors, compares reports and checks solutions against [the exported questions](Questions.in) via con-leche and con-ron. Only the separate question export fills empty proof positions. The negative control changes the conclusion of Memory.atLeastFour. The comparator must reject the mismatched statement.

[Verification script](verify.py) · [Manifest](SHA256SUMS.txt)
