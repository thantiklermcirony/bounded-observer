# What can a finite observer tell apart?

**Daniel John Murray · Bounded Observer R439 · 30 December 2026 · Research draft for review**

[Plain-language overview](../Where-we-stand-R439.md) · [Interactive example](index.html) · [Replay](../R439-replay.txt) · [Earlier study](../Draft-R438/README.md)

Suppose a qubit appears to experience fresh noise at each visit. Could one private memory, evolving reversibly, imitate those events for an observer who lives inside the experiment? Two independently variable limits matter. How much can the observer keep? How fine a difference in probability must the device reproduce?

## A concrete separation

In a synthetic experiment with 17 visits, a single table of 1,742 signs gives a probability error of **at most 0.104479** for every two-path Pauli test described below. A larger examiner that stores the complete record obtains a probability difference of **0.986755** to six decimals on the same device. The first number is a bound on all the small examiner's allowed readings, obtained by enumerating all 131,071 nonempty subsets. The second comes from comparing the distributions of whole error words.

[Read the experiment](Exact.md) · [Run it](offsets.py) · [See the output](offsets.txt)

## Reading order

| Question | What follows under the stated conditions |
|---|---|
| [What identifies the laboratory?](Room.md) | Five exact residual tests on words identify a matrix algebra, leaving a precisely sized private factor. |
| [How much memory is necessary?](Main.md) | For a preannounced catalogue of closed laboratories, the smaller of the noise entropy and storage rate sets the pure private rate. An initial mixture changes the answer in a calculable way. |
| [Can one lab force that rate?](Witness.md) | Reversible permutations and a Bell pair fill a bounded record. A final support measurement tests a proposed replacement. |
| [How can a smaller device suffice?](Haar.md) | Randomly oriented projections give one fixed device working for all listed laboratories and all inputs. A bad assumption about a swapped register is exposed and repaired in the proof. |
| [What happens with abundant laboratory storage?](Scripts.md) | Two lists of likely noise sequences share one register. [The binary case](Blocks.md) shows exactly when a third partial visit works and when it fails. |
| [What if readings are exact?](Exact.md) | A persistent path qubit suffices for complete process comparisons across settings. Fixed accuracy drastically lowers the memory cost in the phase example. |
| [Where does precision become decisive?](Precision.md) | Halving the error every two visits already forces the full pure rate. A clock-free device attains an exact finite equality. |
| [What was known?](Context.md) | Earlier work includes coherent tomography, pure dilation memory and random-unitary histories. No priority claim is made. |

## What is checked

* [Collision](Collision.lean) · [Report](Collision-log.txt). Five finite weighted counting and projection results. [Calculation](bins.py) · [Output](bins.txt).
* [Entropy](Entropy.lean) · [Report](Entropy-log.txt). Nine scalar statements about weights above and below a threshold.
* [Interference](Interference.lean) · [Report](Interference-log.txt). Thirteen statements about sandwich maps, spanning families and multilinear extension. [Path reconstruction](pairs.py) · [Output](pairs.txt).
* [Precision](Precision.lean) · [Report](Precision-log.txt). Seven scalar results on averaged overlaps and entropy. [Reflection circuits](precision.py) · [Output](precision.txt).
* [Haar averages](haar.py) · [Output](haar.txt). Seeded checks of moments, marginal bounds and analysis cuts. [Script visits](blocks.py) · [Output](blocks.txt). [Exact private ring](ring.py) · [Output](ring.txt).

The 34 named statements cover parts of the argument. The full operator constructions, physical interpretation and asymptotic optimality theorems are written proofs for review. The simulations concern specified finite systems. They give no measurement of a natural source of noise.

Run `python -B verify.py --numeric` with Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2. Add `--lean PATH_TO_PREPARED_FORMAL` with the built [One Law environment](https://github.com/thantiklermcirony/bounded-observer/tree/813471b14a834754a7b7d99a76dc447299d975b3/papers/one-law-2026-12-17/formal). Keep earlier studies and receipts alongside this directory. [Verifier](verify.py) · [Checksums](SHA256SUMS.txt).
