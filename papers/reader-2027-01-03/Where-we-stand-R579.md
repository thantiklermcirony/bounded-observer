# Which question did the instrument answer?

**Daniel John Murray · Bounded Observer R579 · 2 January 2027 · Local review**

[Try the three examples offline](R579-experiment.html) · [Research and proofs](Draft-R579/README.md) · [Agent 3 assessment](Draft-R579/Review.md) · [Reproduction report](R579-replay.txt) · [Earlier work](Where-we-stand-R578.md)

Imagine two instruments with a green light. They both start each pair of tests by flashing green. After that, one looks at the button you press now. The other remembers which button you pressed last.

If you always press each button once, in either order, **the two instruments can give exactly the same answer every time**. You could keep the entire history and repeat the experiment a million times. There would still be no way to tell which instrument was on your desk.

Now press the same button twice. The instruments disagree immediately.

## What Agent 3's proposal changes

Agent 3 proposed an automated way to check quantum experiments. We tested what the observer could really establish from the proposed readings and found two distinct ways to lose the answer.

1. **The experiment can forbid the decisive question.** In the two-button example, a device that ignores the current setting crosses the proposed paired comparison threshold with probability 94.49% within 32 randomly ordered pairs. The detected difference is real. It comes from the order. We designed a [different comparison](Draft-R579/Fresh.md) that makes a fresh choice for every attempt and includes lost readings conservatively.
2. **The observer can throw away the decisive part of the record.** In 64 pairs, the same totals of 40 and 28 positive readings permit evidence scores of 129.746 and 0.130. The threshold is 100. One additional integer per block, the number of disagreements, [recovers the exact score](Draft-R579/Paired.md) at that boundary. The missing information cannot be reconstructed from the totals alone.

Both new readers run on ordinary Python. We also replayed ideal simulations from the archived circuit files. The earlier proposed six-gate standard still has unresolved calibration and execution checks. [The review](Draft-R579/Review.md) preserves both simulator logs and replaces the headline speed comparison with a matched calculation. No hardware was used.

## Why this belongs in the main theory

Imagine a translator who can keep a small notebook while changing one kind of moving signal into another. How long could a difference between their laws of motion be hidden in the notebook?

The [contact proof](Draft-R579/Contact.md) shows that if the translator conserves the specified directional quantities, keeps the same finite memory and repeatedly succeeds in delivering a two-state signal, the incoming active part must follow the receiving speed law. The incoming part can be much more complicated. It need not start with a quadratic speed law. The proof also finds an exception. The sender may carry no directional signal at all while the converter supplies convincing-looking signs.

We built that exception explicitly. A three-state memory produces readings that look exactly like fair coins taken individually. In one preparation, successive pairs always cancel. The [new whole-run test](Draft-R579/Totals.md) can look for that difference **without opening the notebook**. With at most three memory states, seven predeclared runs of 64 signs all adding to zero have probability at most 0.49% in the specified active-only model. The test relies on jointly independent inputs, conservation, valid signs and a correct memory limit. A violation calls those assumptions into question too.

A [second calculation](Draft-R579/Memory.md) counts the cost of hiding a specified change in a three-level record. Moving half of the probability to the centre while restoring the reference energy distribution takes at least one bit of memory per independently spaced setting under the stated gap condition. At eight settings, 256 levels are necessary and sufficient. This is an exact resource cost for a particular task.

## What remains open

The results tell us when a finite observer can distinguish two explanations and when successful exchange implies common motion. They do not establish that every observer in nature must support that exchange. The [earlier two-speed example](R578-Exchange/Exchange.md) still works for limited tasks at rest. A separate [recoil argument](Draft-R579/Recoil.md) needs a condition on allowed energy transitions at unbounded scales. Neither route currently derives a universal dynamics or establishes a complete theory of nature.

The next experiment should deliberately introduce a known delayed response, then compare obligatory switches, repeated settings and fresh choices at equal cost. The next physics calculation should try to build the required converter on a web already known to support unequal propagation speeds. A failed attempt is informative only once we identify precisely which conservation, access or preparation requirement fails.
