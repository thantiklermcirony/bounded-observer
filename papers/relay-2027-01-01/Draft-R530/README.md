# Can an observer verify more than it remembers?

**Daniel John Murray · Bounded Observer R530 · 31 December 2026**  
Mathematical research in progress · Paper proofs, partial Lean coverage and proposed test

A spectator could watch three devices agree perfectly about yesterday even if all three had been loaded this morning. To distinguish a fresh record from an old script, make the choice after preparation, physically remove the writer, and issue independent questions after a delay. Then count the resources of the person doing the checking as well.

1. [What has to survive a delay?](Delay.md) A joint success bound, limits at each complete stage, repeated measurements, attaining examples and a model outside quantum theory.
2. [The bounded verifier](Verifier.md) A register that samples one question together with its answer needs exactly nine qubits for a 16-bit word in the stated model. Supplying the question externally changes the answer. Each ideal reader still needs 65,536 alternatives.
3. [The exact cost at every length](Noise.md) For n bits with n at least two, round half the word length up and add one qubit. With one fewer qubit at 16 bits, a verifier sampling the masks exactly uniformly for each word makes at least 14.713% errors.
4. [The proposed trial](Delay-test.md) A fixed 1,200-attempt study with a bound that allows strategies to vary with the past. It needs a trusted fresh source and audited isolation. No laboratory data have been collected.

## Proof inventory

| Source | Statements | What Lean checks |
|---|---:|---|
| [Delay](Delay.lean) | 5 | Pair, simultaneous and fourth-power inequalities on finite real arrays, two restricted sites and a dimension consequence. |
| [Cut](Cut.lean) | 6 | Trace summation given pointwise bounds, total cost, recovery threshold, conditional test-factor arithmetic, one-stage error arithmetic and saturation. |
| [Verifier](Verifier.lean) | 6 | Correct-sign probability, real frame identity, rank estimate given the projection identities, classical and strict dimension arithmetic and integer qubit count. |
| [Noise](Noise.lean) | 6 | Weighted summation, two error budgets, integer rounding, odd-length obstruction and the 16-bit error floor. |

**Remaining paper reasoning** includes turning finite quantum measurements into these arrays, channel factorization, the joint measurement and repeated-reading argument, the operator span and orthogonality step at equality, the choice of the encoding, and the sequential statistical proof. For example, Verifier.strict takes the consequence of saturation as an explicit premise. It does not verify the density-matrix argument that supplies it. Trace-norm estimates and compression of the rectangular construction are also on paper. The 23 statements do not formalize a complete physical theory.

## Checks with synthetic inputs

| Script | Output | What was checked |
|---|---|---|
| [delay](delay.py) | [Transcript](delay.txt) | 180 finite mixed states, a channel identity, exact ceilings and controls. |
| [verifier](verifier.py) | [Transcript](verifier.txt) | Preparation and effect compression, completeness, output probabilities and two noisy rank examples for two through eight bits at even lengths. |
| [noise](noise.py) | [Transcript](noise.txt) | 360 stress tests and explicit odd-length constructions through nine bits. |
| [delay_test](delay_test.py) | [Transcript](delay_test.txt) | Exact finite threshold, illustrative power, a 1,024-path adaptive tree and false positives under broken assumptions. |

The numerical examples use modest dimensions. The 16-bit statement is an analytic consequence of the general formulas. No experiment, device fabrication or implementation advantage is claimed.

## Commands

From a trusted copy of this directory, run

~~~text
python -B verify.py --numeric
python -B verify.py --numeric --lean PATH_TO_FORMAL --compare
~~~

Recorded numerical environment used Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2. Results rounded near a numerical boundary may vary with platform. The full command uses the built [formal project](https://github.com/thantiklermcirony/bounded-observer/tree/main/formal) with Lean 4.37.0-rc2, Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e and both comparison executables. The source modules import Mathlib. They do not assume a founding physical law.

The checker verifies digests, rebuilds source files with warnings as errors, compares reports and checks solutions against [the exported questions](Questions.in) via con-leche and con-ron. Only the separate question export fills empty proof positions. The negative control changes Delay.bottleneck by halving the right hand side. The comparator must reject the mismatched statement.

[Verification script](verify.py) · [Manifest](SHA256SUMS.txt)
