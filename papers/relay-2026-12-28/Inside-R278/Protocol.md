# A test with a retained record

[Guide](README.md) · [Settings](Every.md) · [Threshold calculation](Optimum.md)

**Question.** Can one device exceed the bound while obeying the stated access conditions? This would challenge the model or its implementation assumptions. It would not distinguish Bounded Observer from ordinary finite quantum mechanics. The latter is the mathematical setting of this deduction.

## Freeze the interface

Choose a preparation of the two signal qubits and auxiliary registers. Freeze the late decoder before validation. Isolate the newest signal, the setting generator, the early pointer and every copy of either label from that decoder. Its inputs are the earlier partner and the declared auxiliaries. It must return an answer unconditionally, including after unsuccessful internal operations. Arrange equal timings and a common input format. Audit classical side channels, drift and any discarded trial categories. Measurement, isolation and source errors must be independently bounded before interpreting a violation.

## Collect four frequencies

Use independent preparations. Assign each trial to one of four predeclared classes. In the last two choose settings uniformly within the class by a fresh random choice independent of the source.

| Class | Procedure | Record |
|---|---|---|
| Initial | Measure the standard pair directly | Frequency of the standard outcome $p$ |
| Untouched | Omit the early reading, then decode and test | Frequency $F_0$ |
| Aligned | Use one of five aligned projective readings, then decode and test | Mean pass probability $F_A$ |
| Crossed | Use one of ten crossed projective readings, then decode and test | Mean pass probability $F_C$ |

Check that the early record is made and retained on the last two classes. Keep per-setting results as well. The theory bounds the **smaller of the two means**. For any fixed decoder its true worst setting can be worse. The [fifteen-setting argument](Every.md) makes the averaged test sufficient for an upper bound over all decoders and provides a specific construction meeting it.

## A conservative rejection rule

If class $j$ has $n_j$ independent trials, use radii $r_j=\sqrt{\log(8/\alpha)/(2n_j)}$ on the four frequencies, clipped to the probability interval. By the two-sided bounded Bernoulli concentration inequality and the union bound, these cover simultaneously with probability at least $1-\alpha$. For example 100,000 trials per class and $\alpha=0.05$ give a radius about 0.00504 before systematic errors. Expand for justified systematic error budgets. Do not assume perfect omission after a finite run with no failure.

For the upper end of the allowed model fit, solve the **unreduced positive-matrix test** in [free.py](free.py) with the observed interval on $p$ in place of equality, the lower confidence endpoint for the untouched score, and one constraint per **group mean** in place of individual setting constraints. These are linear inequalities in the tester. Section 1 of [the proof](Every.md) shows that optimizing the smaller mean has the same optimum as optimizing the minimum across the fifteen. For a formal rejection use a verified dual upper bound with a numerical margin, or use the analytic unrestricted ceiling of one half, which holds regardless of $p$ and $F_0$. A solver reporting infeasibility by itself is insufficient.

Reject the specified model only if the lower confidence limits of **both** mean passes exceed its verified upper bound. A failure to reject leaves open many models. Biological, cosmological and gravitational conclusions require separate evidence.

## A sharper bound that can be checked with integers

[finite.py](finite.py) implements a conservative one-sided alternative at a joint 95% level. Run it with the four success counts over totals in table order. These are synthetic examples.

~~~console
python -B finite.py 95000/100000 100000/100000 90000/100000 30000/100000
python -B finite.py 95000/100000 100000/100000 90000/100000 40000/100000
~~~

The one-sided radius $\sqrt{11/(5n_j)}$ uses $\log(80)<4.4$. Let $p_-,f_-$ be the resulting lower limits for the first two rates. For $p_-\ge1/2$ put $r=\sqrt{1-p_-}$ and $L=4\sqrt{p_-(1-p_-)}/3+\sqrt{1-f_-}$. The crossed **nonidentity** mean obeys

$$
 C\le (L+rv)^2/3+r^2(4/15-3v^2/5),\qquad
 v=\min(2/3,5L/(4r)).
$$

Take $v=0$ if $r=0$. Indeed, in [the reduction](Every.md), decompose $k$ along $s$ and its orthogonal unit vector. The parallel coefficient has magnitude at most one and the other is $4\sqrt{p(1-p)}/3$. Thus $`\|(I-H)^{1/2}k\|\le L`$. Positivity of $J$ bounds its cross term by Cauchy–Schwarz, giving the displayed quadratic for the actual $v=\sqrt{2J_{33}/3}$. Its maximum on the allowed interval occurs at the displayed clipped vertex. At fixed $v$ the expression increases with both nonnegative upper estimates $L,r$. The code rounds roots upward and performs the final comparison with exact rational numbers.

Use the smaller of $(1+3C_{\rm upper})/4$ and one half for the common guarantee. With the example counts this bound is about 0.31958. Only the second synthetic test crosses it. The code assumes independent trials and no unaccounted systematic error. The independence and calibrated-access assumptions require physical checks.

## Which physical constraints might change the answer?

For nondegenerate qubits with the same positive energy gap and no work reservoir, projections mixing the empty and doubly occupied states need not commute with total energy. A controllable phase reference, the ability to store a pointer and time to perform the recovery are consequential resources. Restricting the earlier choices can increase the guarantee. Restricting the available decoders can lower it. The calculation does not establish that either observer has arbitrary operations at an actual horizon.
