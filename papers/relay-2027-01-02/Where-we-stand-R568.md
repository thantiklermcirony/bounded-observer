# Identical observations, different access

**Bounded Observer R568 · 2 January 2027 · Local research edition**  
[Proof](Draft-R568/Reference.md) · [Checks](R568-replay.txt) · [Paper on the original test](Draft-R567/paper/Order.pdf) · [How the other readers contributed](Draft-R567/README.md)

A reader looks at a register and asks two questions. Asking them in opposite orders can leave different marks. How accurately could a machine write down both answers in a single record?

[The previous result](Where-we-stand-R567.md) gave an error law for a reader with just the registers in the experiment. This follow-up tests the most important qualification. **Who else holds a record, and can the reader use it?**

Give the reader a second quantum register prepared in a particular entangled state with the first. Every statistic of the original register, including its sensitivity to order, stays exactly the same. Yet on this preparation the reader can measure one quantity on the original and the corresponding second quantity on its partner. The two output dials commute and the two marginal errors are zero.

It is tempting to conclude that the first register must have had two simultaneous classical values. The mathematics shows why that inference would fail. Apply one extra operation to the first register before asking the second question. The mismatch now exposes exactly the sensitivity to order we started with.

## A way to test the difference

Prepare either of two carefully chosen joint states, giving the machine no label. Each register by itself looks the same in both preparations. Ask the **same device** to handle both. A remaining order effect puts a positive lower bound on its error. In the family from R567, requiring vanishing error on these two preparations recovers the same condition that gave Gaussian statistics and locality in the specified field reconstruction.

If the reference is instead uniformly scrambled over a complete list of shifts and phases, and the label is unavailable, the original cost returns exactly. In the specific mixture studied here, replacing a fraction $\lambda$ of matched inputs with independent ones multiplies the best joint error by approximately $\sqrt\lambda$ in the large-system limit. The note gives upper and lower bounds at finite size.

## What this changes

The observer's boundary has a concrete meaning in this calculation. A description of the target alone cannot tell us what an observer can jointly record. We must specify accessible correlations and which changes of preparation the apparatus must tolerate.

The next problem is to derive those access conditions and their lifetime from the system's own dynamics. A prepared auxiliary register is a resource we supplied. This result does not derive spacetime or matter from observation, establish a physical theory of everything, or report a laboratory experiment.
