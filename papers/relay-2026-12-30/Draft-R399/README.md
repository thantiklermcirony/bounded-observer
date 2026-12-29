# Can the observer tell whether a message got through?

**Daniel John Murray · Bounded Observer R399 · 30 December 2026 · Local research draft**

[Try the comparison](index.html) · [Whole programme](../Where-we-stand-R399.md) · [Previous study](../Draft-R398/README.md) · [Replay](verify.py)

One sender reads a sign twice. The chance the second reading agrees with the first can be identical in two devices at **every** time. At the same chosen distance and time one receiver can recover the bit with certainty while the other can only guess.

Nevertheless that return alone puts a precise ceiling on the possible message. For the stated tracial preparation, delivery through $d$ physical contacts requires at least $2d+1$ frequencies in the sign's autocorrelation, counting negative frequencies and any constant. If the visible frequency span is $W$, perfect delivery at time $T$ requires $WT\ge2\pi d$. At equality the complete return and decoding curves follow. The spin models and calculated comparisons below give limiting examples.

## Read in this order

1. [The message theorem](Message.md) explains the factor two and gives a device that attains it. [Direct computation](message.py) checks the [endpoint records](message.txt).
2. [The influence theorem](Reach.md) shows what a local signal can exclude even without an actual message, and how far a disturbance could reach. [Reconstruction](reach.py) checks [105 direct comparisons](reach.txt).
3. [Two-way communication](Relay.md) identifies a different generator from calibrated local tests and sends two bits past one another. [The computation](relay.py) includes [the finite timing error](relay.txt).
4. [What a perfect cube cannot do](Local.md) shows why reconstructing a graph of answers does not yet explain physical communication. [Matrix tests](local.py) check [the role of three-body terms](local.txt).

## Recovering a geometry of answers

| Question | Written argument | Calculation |
|---|---|---|
| Can interference hide a path? | [Paths](Paths.md) | [Repeated binary intervention](paths.py) and [log](paths.txt) |
| What do local clocks agree on? | [Common](Common.md) | [Unequal clocks](common.py) and [log](common.txt) |
| Does minimizing the required number of labels force binary addresses? | [Cube](Cube.md) | [Counterexamples to dropping the minimum](threshold.txt) |
| Can a second reading expose hidden modes? | [Threshold](Threshold.md) | [Signed and hidden networks](threshold.py) |
| What can one starting point certify? | [Readings](Readings.md) | [Collision test](readings.py) and [log](readings.txt) |

These applications use two different meanings of distance. One graph connects mutually exclusive outcomes. The other connects simultaneously existing subsystems. [Local](Local.md) states exactly when the two interpretations conflict. In [Common](Common.md) the span is the width of active energy lists in a launch sector. In [Message](Message.md) it is the full span of **differences** of energies visible in a sign's return. They must not be substituted for one another.

## Which parts have formal support?

| Lean file | Checked declarations | Scope |
|---|---:|---|
| [Twice](Twice.lean) | [3](Twice-log.txt) | Layer bound and matrix powers given the allowed change of a product word |
| [Local](Local.lean) | [5](Local-log.txt) | Commutator identities, remote commutation and coefficient constraints |
| [Gap](Gap.lean) | [5](Gap-log.txt) | Collision defect and exact cardinality from overlap and reach assumptions |

These 13 declarations support parts of the proofs. The operator reductions, spectral arguments, selection of a measurement and physical interpretations remain written mathematics. The calculations are synthetic. No external referee verdict, physical validation or complete theory of nature follows. Prior work is linked in the relevant studies.

## Replay

Extract the whole edition, keeping the sibling folders and the programme overview. From this folder run the following commands in a trusted environment.

```text
python -B verify.py
python -B verify.py --numeric
python -B verify.py --numeric --lean PATH_TO_FORMAL
```

[The verifier](verify.py) first checks [file digests](SHA256SUMS.txt), internal links and the declared Lean reports. The second command adds eight synthetic calculations with single-threaded numerical libraries. Each Python source has a same-name text log. The last command recompiles all three Lean files with warnings as errors and compares each named report. Each Lean file has a corresponding log with the suffix -log.txt.

The reference environment used Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2. Exact text comparisons may be sensitive to platforms and library builds. Use an already built checkout of the [formal project](https://github.com/thantiklermcirony/bounded-observer/tree/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/papers/one-law-2026-12-17/formal) at Lean 4.37.0-rc2 and Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e. The verifier checks the pins and kernel sources. No network fetch is part of the calculation.
