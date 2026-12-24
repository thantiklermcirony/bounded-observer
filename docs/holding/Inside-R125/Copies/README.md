[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R125/Copies/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# Four readers can agree on every test. The fifth changes the answer.

**Daniel John Murray · Bounded Observer R125 · 25 December 2026 · Ongoing research**

[Overview](../README.md) · [Interactive guide](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R125/index.html) · [Two complementary questions](Joint.md) · [General threshold](Threshold.md) · [Preparation cost](Cost.md) · [Same gravitational history](../Root/Correlations.md) · [Lean](../../../../papers/records-2026-12-25/Inside-R125/Copies/Vote.lean) · [Exact replay](../../../../papers/records-2026-12-25/Inside-R125/Copies/frontier.py)

## 1. A concrete question

A device writes one fair binary sign to sixteen memories. Each reader gets the right answer with probability $3/4$ for either sign. In calibration each group of four passes **every** check of statistical independence. In particular all sixteen possible patterns in each group have the correct probabilities. Can the majority of the sixteen be right every time?

**Yes.** Change just the size of the calibration group to five, and the answer becomes **no**. With five-way independence the probability of failing to get a strictly correct majority is at least $1/9360$. The ordinary independent calculation gives about $`2.713\%`$. A tie counts as failure. Every stated bound below is attainable.

These are properties of a joint distribution over preparations repeated across trials. Four observations cannot establish exact independence experimentally. We first solve what would follow even if the entire four-reader law were known without error.

## 2. One measurement, several information boundaries

Use the degenerate logical states $(|01\rangle\pm|10\rangle)/\sqrt2$ of a matched pair. Each spin separately has state $I/2$. The logical sign can be read by exchange within one total excitation. A calibrated phase rotation changes this convention to the imaginary exchange used in the preceding clock work. We assume the sign is prepared faithfully. Each binary pointer is energetically degenerate.

Given a word $e$ of initial pointer errors, the positive sign leaves the word alone and the negative sign complements it. This is one unitary, controlled on orthogonal source states. It preserves the source eigenstates and commutes with the bare energy. It never learns which readers will later meet. Its bare energy symmetry alone supplies no clock, work reservoir, or gate time. See [spatial delivery](../Transit/README.md) and [the gravitating version](../Root/README.md) for two dynamical implementations and their separate assumptions.

Let $X_i=1$ mean pointer $i$ agrees with the sign, and $H=\sum_i X_i$. The initial word is drawn independently of the source, with $e_i=1-X_i$. A **size $t$ test** requires the conditional joint law of every subset of up to $t$ correctness bits to equal independent Bernoulli trials with specified accuracy $p$. It does not require independence of the raw unconditional outputs, which share the sign. For a diagonal initial memory the test also fixes its full reduced density matrices on such subsets.

In a fully completed write with no extra register, the off-diagonal block between source signs is proportional to $\rho_E X^{\otimes n}$, with $X$ here the bit-flip matrix and $\rho_E$ the initial diagonal word state. It vanishes on tracing out any one pointer, regardless of the classical correlations in the word. With joint access to all systems the writer can be inverted. A single local bit can even be completely blind while its removal destroys the locally available interference. Three questions therefore need separate answers.

* which input observable the interaction distinguishes,
* how reliably individual readers can infer its value,
* how much of the original coherence remains available to an observer with a particular set of records.

This argument uses unitary quantum mechanics and the probability rule. A missing off-diagonal block in a reduced state does not settle why a particular outcome occurs.

## 3. Reduce the question to one integer

Any joint law can be averaged over permutations. This preserves majority performance and every exact size $t$ test. Conditional on $H=h$ the averaged law is uniform over all $\binom nh$ strings with $h$ correct readings. Conversely any proposed count law can be realized by preparing a diagonal mixture of just those words.

Write $`(x)_k=x(x-1)\cdots(x-k+1)`$ with $`(x)_0=1`$. A specified $k$-set is all correct with probability $`\mathbb E(H)_k/(n)_k`$. Inclusion and exclusion recover all other patterns. Thus the tests through size $t$ amount, for the averaged law, to matching **every polynomial of degree at most $t$** to $H_0\sim{\rm Binomial}(n,p)$. The same moment conditions are necessary for general laws, by averaging over subsets.

## 4. The exact transition at sixteen

Set $n=16$, $p=3/4$ and impose the size four test. Let $e=\Pr(H\le8)$ and $d$ be the mean excess probability of all five being correct over $(3/4)^5$, averaged over uniformly chosen five-sets. The first four ordinary moments are $12,147,3669/2,186261/8$. The fifth is $2400531/8+524160d$ since $`(16)_5=524160`$.

Consider
$$
 A(x)=(x-9)(x-12)(x-13)(x-14)(x-15),\qquad
 B(x)=(x-9)(x-12)(x-13)(x-15)(x-16).
$$
Each adjacent pair of factors has nonnegative product on the integer lattice. Hence both polynomials are nonnegative on successful counts and bounded below by their values at zero otherwise. On taking expectations,
$$
 294840 e\ge 63/2-524160d,\qquad
 336960 e\ge 135/4-524160d. \tag{1}
$$
Both inequalities and the following witnesses are [checked in Lean](../../../../papers/records-2026-12-25/Inside-R125/Copies/Vote.lean) given the moment statement. The passage between physical tests and moments is the counting argument above.

| Count $H$ | Exact through five | Intermediate | Always a majority |
|---:|---:|---:|---:|
| 0 | 1/9360 | 1/18720 | 0 |
| 9 | 521/2880 | 107/576 | 85/448 |
| 12 | 7/12 | 49/96 | 15/32 |
| 13 | 21/832 | 147/832 | 15/64 |
| 14 | 9/80 | 0 | 0 |
| 15 | 47/480 | 61/480 | 3/32 |
| 16 | 0 | 0 | 3/224 |
| All other counts | 0 | 0 | 0 |
| $d$ | 0 | 1/33280 | 3/46592 |

Columns are probability laws on counts. The first saturates the first inequality, the second both, and the last the second. Under exact four-way agreement, deviations of probabilities of individual patterns on a fixed five-set must alternate with the parity of the number of errors, by summing over each one-bit extension. Thus their total variation distance from product is 16 times the absolute all-correct deviation on that set. If no five-set may exceed distance $\epsilon$, we have $d\le\epsilon/16$. The three witnesses are symmetric. Mixing adjacent columns interpolates the entire optimal boundary,

```math
 \boxed{e_{\min}(\epsilon)=\max\!\left(0,\frac{63/2-32760\epsilon}{294840},
 \frac{135/4-32760\epsilon}{336960}\right).} \tag{2}
```

The change of slope is at $\epsilon=1/2080$. A guaranteed majority needs and suffices to allow $\epsilon=3/2912$. This last number is just over a tenth of one percentage point. In particular tests of all lower-order probabilities alone cannot resolve the distinction. The exact boundary assumes the first four tests are exact.

## 5. A small test that can actually be run

Use eight readers. Select $H=5,6,8$ with respective probabilities $1/2,1/4,1/4$, then draw a uniform subset of size $H$. Every reader is three quarters reliable and all 28 pairs have the product law. The majority never fails. For any three readers the all-correct probability is $(10/2+20/4+56/4)/56=3/7$, compared with $27/64$ for independent errors. An even easier check uses **unanimity**. The probability all eight are correct is $1/4$ versus $(3/4)^8\simeq0.1001$. A record of all eight signs without the known preparation also allows an all-equal test, with product probability $(3/4)^8+(1/4)^8$.

Prepare either of the two error sources independently on each shot. Use the same gates in both arms. Freeze masks, sign calibration, treatment of loss and shot count before examining the outcomes. Under ideal operation, declare the correlated arm when at least 175 of 1,000 fresh trials are unanimous. The separate one-sided Hoeffding error bounds are below $1.6\times10^{-5}$ under each specified law. A common-mode sign flip leaves unanimity invariant and can spoil the majority guarantee. Record the input sign as well. A device with correlated shots or a finite delivery error needs its own uncertainty budget.

This is a proposed control experiment. It distinguishes two admissible preparations within standard quantum mechanics. The predictions do not establish that a naturally occurring collection of observers uses either law.

[General threshold](Threshold.md) · [Work and preparation](Cost.md) · [Exact table checks](../../../../papers/records-2026-12-25/Inside-R125/Copies/frontier.txt) · [Lean reports](../../../../papers/records-2026-12-25/Inside-R125/Copies/Vote-log.txt)
