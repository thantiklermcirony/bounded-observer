# What should the Bounded Observer programme explain first?

**Daniel John Murray · Local research edition through R530 · 31 December 2026**  
[Four-page paper](R530-The-bounded-verifier.pdf) · [Technical guide](Draft-R530/README.md) · [Proof checks](R530-replay.txt) · [Calibration supplement](R530-calibration.md)

## Why the outside reading mattered

It offered a better standard for deciding what counts as progress. When the mathematics needs a fact, ask who could possess it, how it got there, which operation could reveal it, and which apparently different worlds would still give that observer the same answers.

I would put this question on the first page of the programme.

> How can observers who see only parts of a world establish which of their records refer to the same thing, and which parts of the story remain undecidable from those records?

This does not require taking a position on whether the unobserved world exists. It asks what accessible evidence would justify a particular statement about it. A solitary measurement can be correct. Agreement can still be mistaken. The inference gets stronger when we can specify a rival explanation, design a comparison it cannot pass, and account for the resources of everyone involved in the comparison.

## Three changes in what we can infer

**Agreement.** R529 starts with three signs. Vary which combinations the readers are asked to compare. In the finite quantum model their answers can force the existence of a whole shared word, and sometimes determine its distribution. Three individually fair switches can hide only one shared coin. They can even be pairwise independent and still contain just two independent bits. The right combined questions distinguish the cases.

**Persistence.** A word could be installed at the factory. R530 changes when the word is chosen. Prepare the readers, choose a fresh word, allow a write, remove the writer, then ask independent questions after a delay. The mathematics bounds the chance that all three readers could recover the actual word together. It applies at each complete local stage between writing and answering. The result depends on excluding every route around that stage. [The argument and exact failure cases](Draft-R530/Delay.md)

**The verifier.** Count the observer doing the checking. For a fresh 16-bit word, a verifier retaining just nine qubits can produce one uniformly random parity question together with the exact answer. That register has less than a 1% chance of recovering the whole word. Yet under the assumptions, perfect performance by the three readers forces each of them to be able to recover it. If the verifier must answer any question chosen externally after the delay, it too needs the full 16 qubits. [Construction](Draft-R530/Verifier.md)

This resolves a specific circularity. The person checking the readers does not need an equally complete copy. The verifier still needs access during writing, a trusted scoring operation and a question that remains unknown to the readers. A reader given the answer early can make a false history look perfect.

## Where the numbers come from

For a word of at least two bits, the exact minimum whole-qubit count for this verifier is half the word length rounded up, plus one. A classical verifier needs as many bits as the word. Every stored control or shared seed that survives the delay counts. The comparison is about capacity in a particular task. It does not predict manufacturing cost or human memory capacity.

At 16 bits, an eight-qubit verifier with exactly uniform questions for each word must get more than 14.713% wrong. Even if its average conditional mask distribution deviates from uniform by up to 1% in total variation, the bound still requires over 13.71% errors. The nine-qubit construction is a mathematical ideal. [All lengths and uniform bound](Draft-R530/Noise.md) · [Imperfect masks](R530-calibration.md)

The [separate reader test](Draft-R530/Delay-test.md) uses 1,200 attempts. At most five losses would be evidence against average joint recovery of 95% or less, with a false-rejection bound below 0.93% under the specified assumptions. This conclusion permits learning between attempts. It assumes valid challenges. Using an imperfect verifier requires a different threshold and a separately justified calibration budget.

## Which foundations did we earn?

| Starting question | Input still required | What the argument supplies |
|---|---|---|
| Is space assumed? | Distinct systems and restrictions on communication | A capacity bound independent of coordinates and distance |
| Is time assumed? | An order of preparation, writing and questioning | Recoverability at intervening stages, with an error bound for repeated readings |
| What distinguishes things? | Named participants and a finite vocabulary of possible inputs | How many locally distinguishable possibilities the data force |
| What makes this a shared fact? | A trusted, fresh intervention and access restrictions | A bound on simultaneous recovery of the same intervention |
| Where does quantum structure enter? | Finite quantum composition, states and local operations | A quantified difference between classical and quantum storage for the verifier |
| Is our universe selected? | The experimental setting itself | No unique dynamics, geometry, matter content, biology or subjective experience follows |

The test exposes a genuine choice of physics. An abstract device can obey no signalling and return three signs whose product is always right while every proper subset of answers is uniformly random. Such a table evades the local recovery conclusion outside the quantum model. This is a counterexample to deriving the conclusion from no signalling alone. It is not an observed feature of nature.

## The next decision

The most consequential remaining assumption here is the independence of the challenge from the readers. A pooled list of perfectly balanced questions can coexist with advance knowledge of every answer. Find the weakest physically auditable condition that rules this out, or prove which part cannot be established from inside a closed experiment. Then test that condition against a real implementation with deliberate leakage controls. That is the point where this branch meets the larger question about the origin of reliable facts.

These are paper deductions within an explicit model, partially formalized and checked on synthetic examples. There has been no laboratory run, independent human review or determination of publication priority for these results.
