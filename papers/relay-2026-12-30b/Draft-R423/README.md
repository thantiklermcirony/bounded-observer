# One marked particle, one visible bit

**Daniel John Murray · The Bounded Observer · R423 · 30 December 2026 · Research for review**

[Overview](../Where-we-stand-R423.md) · [The open question in R422](../Where-we-stand-R422.md) · [Replay](../R423-replay.txt)

A line of particles cannot pass one another. Mark the fifth particle from the right. Whenever it crosses a particular gate, in either direction, flip a light. The light now tells a visitor whether at least five particles are on the far side. This keeps working in a quantum superposition, with the light correlated to the alternatives.

## The main argument

1. [Which question fits?](Record.md) The mark is a physical way to choose in advance which distinction a record will keep. Change when the question is selected and the minimum record can change.
2. [How fast?](Flow.md) A single qubit receives a signal with a range of possible values. Only that term changes, linearly. Moving particles turn it into a reliable binary answer elsewhere. The optimal waiting time in the stated model grows as distance plus the logarithm of inverse error. [Paths](Paths.md) and [signal interpolation](../Draft-R422/Bands.md) supply the two lower bounds. [Current](Current.md) supplies the uniform transport estimate.
3. [How many visitors?](Readers.md) Any finite sequence of ideal copies in the promised interval has the same asymptotic time requirement. Copying and storing the answers are external resources in this statement.
4. [How small?](Certificate.md) A separate calculation certifies below 1% error for **one** arrival on a particular 105-position line. It covers two continuous signal ranges and a continuous time interval in the specified model.

## What happens under other constraints?

* [Distance](Distance.md) extends the exact switch of [R422](../Draft-R422/Chain.md) and explains the difference between a bandwidth cap and a local strength bound.
* [Budget](Budget.md) and [Port](Port.md) match the much slower cost when a single excitation must remain or leave at its launch site. [Memory](Memory.md) shows why simply increasing the rank of a uniformly loaded register does not help.
* [Spin](Spin.md), [Relay](Relay.md) and [Wall](Wall.md) give successive devices using a chosen ready state, distance and small local dimensions. Flow also limits the number of interactions at every site. The comparison involves different preparations and readings. Each section states the resources it uses.

## Evidence and replay

| Question | Calculation | Transcript |
|---|---|---|
| Exact switch | [reach.py](reach.py) | [902 comparisons](reach.txt) |
| Survival and memory | [budget.py](budget.py) | [Integral checks](budget.txt) |
| Weak first link | [port.py](port.py) | [Finite example](port.txt) |
| Selected ready state | [spin.py](spin.py) | [Full states](spin.txt) |
| Relay | [relay.py](relay.py) | [Comparisons](relay.txt) |
| Small components | [wall.py](wall.py) | [Restricted sector](wall.txt) |
| Transport | [current.py](current.py) | [Uniform estimate checks](current.txt) |
| Mark and flag | [flow.py](flow.py) | [648 comparisons](flow.txt) |
| Repeated visits | [readers.py](readers.py) | [432 schedules](readers.txt) |
| 105 positions | [certificate.py](certificate.py) | [7,930 grid nodes](certificate.txt) |

[Rank.lean](Rank.lean) checks eight logic steps including the exact mark rule in both directions and the need to distinguish different future answers. [Log](Rank-log.txt). [Delay.lean](Delay.lean) checks seven scalar implications for survival, the tails and the time and reading budgets. [Log](Delay-log.txt). [Cert.lean](Cert.lean) checks twelve steps for error propagation, integer bounds and the final interpolation margin. [Log](Cert-log.txt).

The operator, transport, interpolation and measurement arguments are written proofs for review. The computer-assisted example uses a separate integer verifier inside the calculation. Lean does not check the Python, the full proofs or physical assumptions. No data from a physical device were used.

Use `python -B verify.py --numeric` with Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2. Add `--lean PATH_TO_PREPARED_FORMAL` to recompile the three files in the built [One Law environment](https://github.com/thantiklermcirony/bounded-observer/tree/813471b14a834754a7b7d99a76dc447299d975b3/papers/one-law-2026-12-17/formal). Keep the earlier studies, overview and replay receipt next to this folder. [Verifier](verify.py) · [Checksums](SHA256SUMS.txt).
