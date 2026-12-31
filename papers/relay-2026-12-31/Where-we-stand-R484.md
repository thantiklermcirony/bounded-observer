# When does a journey leave room for a quantum memory?

**Daniel John Murray · Bounded Observer · 31 December 2026 · R484 research draft**

[Try the two devices](Draft-R484/Memory.html) · [Read the paper](Draft-R484/Main.md) · [Check the proofs](Draft-R484/Kernels.md) · [Study guide](Draft-R484/README.md)

Imagine two sealed boxes. Each contains two switches and has two buttons on the outside. In the first box each button acts on its own switch. In the second box both buttons act on one switch, leaving the other completely alone. Quantum switches have a phase as well as a position, and the order of the two actions can matter.

Now imagine that you can send in pairs and ask one very specific question about how similar their journeys were. **Every such pair score agrees between the two boxes, for every pair of journeys of any length.** The first box can keep four classical labels distinct. Only the second can shelter a whole quantum bit, including its relationships with another system. [See the two matrices](Draft-R484/Every-pair.md).

The way out is to keep one carrier from a previous comparison, refresh its partner, and compare them again. The first comparison changes what the second can reveal. With exact averages, two carriers at a time can diagnose every protected memory size in this class of finite devices. This works even for [some irreversible noise](Draft-R484/Noise.md). We give a specific case where it breaks.

## One number connects three questions

Under independent complete averaging of the specified motions, the same quantity that [R483](Where-we-stand-R483.md) found for transmitting an order comparison between laboratories tells us whether the box can protect a qubit. It also decides whether two observers with three carriers each can guarantee correlations above a Bell inequality's classical limit after every carrier has undergone its own unreported sequence.

| Under the specified controls | Separate parts | One part untouched |
|---|---:|---:|
| Lasting comparison signal | 0 | 1/20 |
| Largest quantum memory dimension | 1 | 2 |
| Guaranteed Bell violation | Impossible | [Explicit score 2.55 against a limit of 2](Draft-R484/Access.md) |

The second experiment succeeds in preparing its test state on 15 of every 4,096 attempts on average. Success is announced before either observer chooses what to measure. The numbers come from a calculation. Nobody has measured those boxes in a laboratory for this study.

**Time can mislead us.** The [interactive example](Draft-R484/Memory.html) starts with both signals at one. After three random steps the first falls to 0.0375, below the 0.05 minimum for a lasting qubit in this four-level experiment. An experimental decision would need an error bound. An apparently high reading can persist for arbitrarily long finite times even if it eventually disappears.

## What came from the anonymous project?

[The comparison with constantterm/gln](Draft-R483/Langlands.md) suggested two useful ideas. First, ask whether agreement on all observations of one kind forces agreement globally. Here it fails for every pair score. Giving the reader access to how comparisons compose changes the answer. With enough temporary carriers a [stronger result](Draft-R484/Orientation.md) identifies all fixed motions up to individual phases, a common change of basis and reversing the complex convention everywhere together.

Second, separate the questions from the proofs. Two additional programs checked [eight explicit targets](Draft-R484/Kernels.md). One also caught an intentionally changed answer. The broader experimental results still need human scrutiny.

## Where the programme now stands

This step connects the observer's ability to measure, remember and communicate under a common model. It determines which different descriptions of a fixed device can be told apart. It does not say which device, interaction or spacetime nature must supply. The next issue is whether a carrier that also changes its environment can hide a memory in a way this test misses. The three-level failure gives a concrete place to start.
