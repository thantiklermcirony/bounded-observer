# R510 · A reference every record can share

**Bounded Observer · Daniel John Murray · Ongoing research · 31 December 2026**

Can records about the world supply their own standard of comparison? Under explicit conditions on how a device treats repeated inputs, **yes**. There is exactly one normalized record that gives the same average sign against every input. It is also the one with the lowest self-comparison. The same assumptions force a Jordan algebra, a structure that includes both finite classical and quantum models.

1. [Proof from records](Faces.md) derives the algebra, the reference and a lower bound of one half on the probability of a plus for independent preparations.
2. [Ways to fail](Rivals.md) shows why agreeing on identical letters is insufficient. It includes a system with distinct records but an indefinite comparison form.
3. [Counting levels and combining two copies](Levels.md) uses further assumptions to identify complex matrices. Read the explicit conditions before applying it.
4. [Proof ledger](Kernels.md) maps 27 Lean statements to their scope. The core algebra and reference are formalized. The complete physical interpretation is open.

## Reproduce

From this directory in a trusted copy, with Python assertions enabled, run

```text
python -B verify.py
python -B verify.py --numeric
python -B verify.py --numeric --lean PATH_TO_PREPARED_FORMAL --compare
```

The first command checks the manifest, local document links and axiom reports. The second also repeats [rivals.py](rivals.py) and [reference.py](reference.py) with exact fractions, checking the [first](rivals.txt) and [second](reference.txt) transcripts. These use the Python standard library. Local tests used Python 3.11.9.

The third also rebuilds the proof with warnings treated as errors, checks con-leche and con-ron against the listed targets and runs an altered-target control. It needs the prepared [formal environment](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/relay-2026-12-31/Draft-R452/README.md) with Lean 4.37.0-rc2, Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e, leanexport and both kernel comparison executables. No InsideKernel theorem is imported here. Compilers and libraries are external dependencies.

The research goal is a single physical account of observers and their world. This result reduces the assumptions in the comparison branch. It does not select physical interactions, clocks, spacetime, cosmology or the experience of the observer. No device was run.
