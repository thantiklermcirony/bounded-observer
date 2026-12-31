# Why enough memory can still be too far away

**Daniel John Murray · The Bounded Observer · 30 December 2026 · R457 research draft**

Imagine a line of fair random switches. You want a machine to turn them into a new row in which each switch shows high three quarters of the time and the switches are independent. The machine has private memory. Each step lets neighbours interact.

Checking the percentage of highs can miss the real problem. A long row gives you many chances to see a short patch with an unusual number of highs. A machine that has too little memory within reach of each patch cannot make those patches occur often enough, however cleverly its memory was entangled at the start.

## Three numbers for the same target

| Time allowed | Private bits per output | What we know |
|---|---:|---|
| No time limit | 0.188722 | Minimum approached with vanishing whole-row error |
| One layer per doubling of the row length | At least 0.359113, rounded | Lower bound, optimum open |
| Depth growing more slowly than the number of doublings | 0.584963 | Minimum approached with exact whole-row output |

![The memory and time bounds](Draft-R457/Time.svg)

These are asymptotic rates. More generally, at the unrestricted memory minimum, any law with unequal positive probabilities needs depth growing **faster than the logarithm of the length** to avoid nearly total failure. A version also holds for continuous interactions of bounded strength. For a bond joining two qubits we have the exact instantaneous maximum for growth of the largest local eigenvalue on a logarithmic scale.

## A test you can state before seeing the answers

With 100000 input qubits, 20000 private qubits and two layers, choose 238 suitable patches by layout. [Count patches with exactly 52 highs out of 60](Draft-R457/Challenge.md). The target gives at least one hit over 94.9% of the time. The machine gives a hit under 7% of the time.

A [stronger test](Draft-R457/Guard.md) uses 5882 separate regions and reads 13 answers from each region it retains. For this budget the sum of the two classification error probabilities can be bounded by $e^{-214.365}$. The calculation needs the layout. It also needs the independent mixed inputs, a fixed nearest-neighbour circuit and exact accounting of all spare sites. This is a mathematical exclusion, with no measured data.

## What this adds to the programme

[R455](Where-we-stand-R455.md) asks who pays for a biased record. [R456](Where-we-stand-R456.md) asks how the energy store is connected. Here the issue is whether the useful parts can reach the record in time, even when energy is free. The matching construction assumes supplied timing and exact gates. The next question is whether one autonomous local device can attain the energy and memory limits at the same time, and what time that would take.

We assumed quantum mechanics and a line of contacts. Deriving either from observation is still open. The [study guide](Draft-R457/README.md) separates 26 Lean statements and six synthetic checks from the full written proofs. See [replay](R457-replay.txt) and the [six-study guide](R452-R457.md).
