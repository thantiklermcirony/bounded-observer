# What must survive a comparison?

**Daniel John Murray · Bounded Observer R535 · 1 January 2027 · Local research in progress**

[Five-page paper](R535-What-must-survive.pdf) · [Interactive example](R535-try-the-record.html) · [Strongest result](Draft-R535/Qutrit.md) · [Technical guide](Draft-R535/README.md) · [Replay](R535-replay.txt)

## A question about ourselves as observers

If two accounts of an event agree, did the observers uncover a shared fact? They could both have had access to the question in advance. Even a perfect list of correct answers can leave that possibility open. The problem is to tell which explanations remain possible using records that are themselves inside the experiment.

R534 found that a false reversal can erase evidence of advance knowledge. The procedure can be perfectly reversible in the mathematical sense while reversing the wrong operation. R535 asks how much trustworthy control the observer actually needs.

## One general test

Imagine a measuring device that can quietly choose a different programme depending on the question. A protected register keeps a mark of the programme used. A single mark may be ambiguous. The severe constraint is that the device must leave the **same statistics for every possible examination of the mark**, whichever question came up.

How few errors can the device make while satisfying that condition? In the finite model we can compute this number with a linear programme, even for quantum marks. The [common-density criterion](Draft-R535/Qutrit.md) proves that some choice of scoring strength can distinguish the intended design precisely when the minimum error exceeds that of the intended design. The proof explains why the comparison works. It also constructs a way to defeat it when the inequality goes the other way.

### A sharp distinction in eight questions

A writer gets two binary digits and sends one bit. A reader is asked for one of the digits. Among the 256 deterministic programmes, the best get six of eight questions right. There are twelve possible pairs of misses.

| What must the protected record do? | Minimum in the specified model |
|---|---|
| Preserve the exact original ceiling against every allowed rewrite | 12 mutually distinguishable levels, even allowing pure quantum marks |
| Keep enough separation to tell the two designs apart, using fixed deterministic ordinary labels | 12 labels |
| Keep that separation using a fixed pure quantum mark for each programme | 3 quantum levels |

For a two-level record there is always a way to leave the same evidence using only winners. A coordinated launch and permitted work rotations can then pass every time. With three levels we constructed twelve partly overlapping marks that defeat this trick. The least possible average miss under identical evidence jumps from zero to one quarter. The specified clean design misses seven times in 36.

At a miss amplitude of 124/125, the one-bit return is **at most 99.6460445%** and the clean design returns **99.6891309%** to the shown precision. The proved margin is 349/810000 in probability, about 0.04309 percentage points. It is small. There is no measured separation yet. The trusted tag must be produced by the actual programme, the score must be faithful, and subsequent operations must leave the tag and arm routing intact. The three levels describe this additional memory. They have no inferred connection to the dimension of physical space.

[Try choosing the questions and the scoring strength](R535-try-the-record.html) · [Exact checks](Draft-R535/qutrit.txt) · [Independent numerical implementation](Draft-R535/ensembles.txt)

## Three other ways to handle the failed reversal

1. **Move the comparison earlier.** Join a scored path and a path with aligned question labels before the suspect operation. The derived bound is 94.8503% against an ideal 95.1980%. A later common operation that cannot increase probability can never raise the one-bit ceiling. [From the One Law and three history constraints](Draft-R535/Three.md) · [Implementation and false shortcut](Draft-R535/Rotations.md)
2. **Check the same trial.** Send part of the returned history back through a forward operation. At the ideal filter and return values, one outcome of a lawful one-bit comparison must appear with probability at least 0.0002048654. A clean implementation predicts zero. A proposed decision rule gives explicit error guarantees over 76,005 launches. An illicit forward channel defeats it. [Test, false forward and statistical assumptions](Draft-R535/Observer.md)
3. **Certify the return on the whole memory.** With a bound on accepted dimension, perfect calibration on all initial modes suffices up to a common isometry. With unrestricted accepted rank, omitting a single unwanted direction from the specified calibration can permit at least 92.97% false return, exceeding the original clean 90.51%. [Proof and sharp example](Draft-R535/Dagger.md)

These are alternative interventions. Their percentages describe different quantities. When label control and a direct answer score are both available, aligning the label before asking the question is a simpler experimental baseline.

## What the larger programme gained

The same twelve pairs govern a geometry of comparison, the cost of protecting records, and a failure of calibration. In this example each comes from the allowed answer rules. The geometry is a consequence of those operations. That is a testable way to distinguish a derived structure from one the model has supplied.

The important boundary is now explicit. A protected record can preserve a distinction without being able to identify the whole event. Whoever makes that record is still part of the physical problem. A device claiming to write the correct mark while secretly executing another programme can defeat the inference. The next question is whether the observer can earn the required link between a programme and its mark by internal tests, and how errors would change the conclusion.

The project still lacks a derivation of the underlying positivity law and a universal dynamics selecting physical geometry, gravity, matter, cosmology and living observers. The work does not settle subjective experience. There are 21 checked Lean components and seven numerical transcripts. The common-density criterion, physical reductions and full dimension theorem are paper arguments. The calculations have had internal review only. No new physical data, outside review or public release is claimed.
