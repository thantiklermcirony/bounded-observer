# How much of the past must still be present?

[Essay](../What-remains.md) · [Lean](Observer.lean) · [Proof log](Lean-log.txt) · [Finite enumeration](check.py) · [Results](results.txt) · [Where the information goes](../Location/README.md)

Imagine that two people can see exactly the same board. Both say “continue”. Tomorrow a setback might make one stop while the other carries on. Today's statement plus the board cannot support an exact model of both responses. How much more must a model keep?

## What the question specifies

Let $H$ be the nonempty set of possible histories, $I$ the inputs we can supply, $X$ the part of the state available to read again, and $O$ the answer. The lab specifies an outside reading $x(h)$, current answer $a(h)$ and deterministic transition $T(h,i)$. We require a transition for each permitted input at each history. Changes in available inputs can be modelled with a distinguished invalid answer if its meaning is specified.

For a finite sequence $w$ of inputs, let $T_w h$ be the resulting history, with the empty sequence leaving it unchanged. The complete response table is

$$
F_h(w)=(x(T_w h),a(T_w h)).
$$

It includes the visible consequences of the intervention. At reading $x$, form $`C_x=\{F_h:x(h)=x\}`$. Histories with identical tables are equivalent for this task.

A realization stores a label $m(h)$ in an alphabet $M$. A readout of $(x(h),m(h))$ gives $a(h)$ exactly. One update function of the same pair and the input must return both the next public reading and the next private label. The actual machine need only update one step at a time.

## Necessary and sufficient

**Observer.memory_iff** states that such a realization exists exactly when each $C_x$ admits an injection into $M$. In the finite case **Observer.count_iff** gives the least number of labels, when the maximum exists,

$$
N=\max_x |C_x|,\qquad b=\lceil\log_2 N\rceil .
$$

The second expression counts fixed-length binary storage. It is an interpretation of the finite cardinality result. It does not measure thermodynamic cost, expected code length or time.

*Lower bound.* If two histories have the same public reading and label, their answers agree. The update gives the same pair after every input. Induction gives identical response tables. At a fixed reading the model therefore needs a different label for each different table.

*Construction.* Number the tables separately at each public reading. Decode each used pair to any representative of its table. Its answer gives the required output. Move the representative one step and encode the resulting table at its new reading. This works because equality of complete tables persists on taking the same first input. Give unused pairs arbitrary defaults. The construction permits unrestricted functions and a correct initial label. Physical formation of that label, computability, noise, entropy disposal and attainable interventions are separate issues.

In a [small exhaustive check](results.txt), direct search over all codes and iterative partition refinement agree for all 1,728 labelled three-history labs with one input and binary readings and answers. In 144 of them even a binary answer and binary reading require three private labels.

## What counts as evidence about a person?

**Observer.identified** gives a separate criterion. A property $q(h)$ can be recovered from the complete table if and only if it is constant on every class with the same table. Necessity follows by substitution. For sufficiency, assign to each table the value of a representative. This is identification within a specified model. Competing models can be compared by putting their histories in one disjoint union with common inputs and observables.

Consider two histories that answer every permitted test alike. Assign an extra unseen marker that differs between them. The marker cannot be recovered from those tests. An additional intervention making it affect an answer can change this verdict. Whether any particular pair of humans could differ in felt experience while agreeing on every physical test is a substantive further question. The theorem neither supplies such a pair nor rules one out.

**Observer.exposedContrary** treats a different failure. A device reads an announced binary prediction $p$ and outputs $1-p$. The law gives its response to either announcement. There is no announcement equal to that response. This example requires access to the forecast, a contrary response and exact agreement on each trial. It says nothing against probabilistic calibration, conditional prediction, private forecasts or models in which a person welcomes the forecast.

## Scope and ancestry

The construction uses the established idea of identifying pasts by what they allow us to predict. Related approaches include [computational mechanics](https://arxiv.org/abs/cond-mat/9907176) and [predictive representations of state](https://proceedings.neurips.cc/paper_files/paper/2001/file/1e4d36177d71bbb3558e43af9577d70e-Paper.pdf). This note isolates the private alphabet conditional on a re-readable public state for deterministic controlled systems. No historical priority claim is made. For probability laws one must specify the observation process, the allowed prediction errors and the state update after observing a random result. The current proof cannot be applied unchanged to a noisy person or quantum instrument.
