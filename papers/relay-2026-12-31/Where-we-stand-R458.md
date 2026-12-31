# What can observation tell us about the shape of the world?

**Daniel John Murray · The Bounded Observer · R458 · 30 December 2026 · Local research draft**

Suppose you see every answer a device gives, but you cannot look inside it. How much can you deduce about what connects to what?

We tried a simple case. Start with independent, completely random qubits. Ask a reversible device for independent readings with a 75% chance of high. Give it the smallest long-run memory budget that can achieve that task, about 0.189 private bits per reading. Allow any two sites to meet. Even the private memory can start entangled from end to end.

## The answer in this model

In a long enough run, **at least 81.13% of the inputs must have paths to more sites than any fixed cutoff**, to the quoted precision. Paths include private sites. They describe possible influence through the schedule. A gate may use less of that opportunity. The result applies to each fixed cutoff in the large-system limit, even if the whole-word error stays appreciable but bounded away from one.

Why that fraction? The entropy of a 75–25 answer is 0.811278 bits. [The proof](Draft-R458/Main.md) shows that the entropy also counts the minimum share needing growing reach. [A construction](Draft-R458/Route.md) leaves the other 18.87% of the inputs alone until a final swap. The two answers meet.

![Reach fraction and four networks](Draft-R458/Reach.svg)

## What the readings hide

Without a time limit a chain, a star, a grid and a complete network can realize the same final quantum state, given suitable controls. Even perfect final measurements cannot identify the underlying network in that setting. In a small separate routing test all 64 basis inputs agreed after every operation. The chain used 27 contacts and the fully connected network used five in the chosen implementations.

A time limit changes the question. For [one mathematical example](Draft-R458/Example.md), give a billion fair inputs 188850000 private qubits. Count whether there are at least **749895323 highs**. The independent target almost always passes. Every circuit with three layers of disjoint pair gates has a chance of passing below one in a billion, even when every pair can meet. With the same storage and no depth limit a reversible construction gets within 0.000019 of the target in total variation. This comparison comes from inequalities, with no billion-qubit simulation.

## What remains

The count still assumes quantum mechanics, a fixed division into physical sites, pairwise contacts and reversible evolution. These results constrain the spread required of such contacts. They leave many possible spaces. The next discriminating observation would record when a known intervention becomes detectable at other sites. That asks for more information than a list of final answers contains.

[Study and checks](Draft-R458/README.md) · [19 Lean statements](Draft-R458/Reach.lean) · [Replay record](R458-replay.txt) · [Seven-study index](R452-R458.md)

The general quantum arguments are written proofs awaiting review. The Lean file proves the combinatorial contact bound and selected supporting estimates. No independent physical confirmation is claimed.
