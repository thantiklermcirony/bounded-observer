# Testing the internal reference without assuming fairness

**R529 · Prospective test for [the two-reader protocol](Two.md)**  
[Script](unknown.py) · [Calculations](unknown.txt)

A third isolated observer receives one fixed reference question per fresh copy of the joint state. It reports a bit $F$ without communicating that answer to either reader. Supply the other two readers with the independent edge questions from the new two-reader test. Count every attempt. The reference's own answer may be biased. Assume independent, identically distributed trials including the reference, the same local instruments, and independence of question generation. These assumptions include the absence of trial-to-trial leakage or changing shared controllers outside the repeated state.

Write $L=1$ on a loss and zero on a win. For $s=6-3\sqrt3$, $g=6+3\sqrt3-6\sqrt2$ and $b=\Pr(F=1)$, the population deficit is $\Delta=12\mathbb E[L]-sb$. If at least one local laboratory has identical conditional states, that laboratory's error is $\min(b,1-b)$. Thus

$$
12\mathbb E[L]\ge sb+g\min(b,1-b).
$$

The null therefore lies in the union of two half-spaces. This leads to a test without estimating the prior from a separate dataset.

## Precommitted test

For each row below, multiply its per-trial factors across the fixed number of trials. Each factor is

$$
1+\lambda(c(1-F)+dF-12L).
$$

| Row | $c$ | $d$ | $\lambda$ |
|---|---:|---:|---:|
| 1 | 0 | $s+g$ | $1/12$ |
| 2 | $g$ | $s$ | $1/15$ |
| 3 | 0 | 2 | $0.06$ |

All factors are nonnegative. Under a null implying $12\mathbb E[L]\ge c(1-b)+db$, the corresponding row has expected factor at most one. Independence preserves this expectation upper bound for its product. Choose one of the following tests and fix the sample size before collecting data. Require **both named products** to be at least 100 at the prescribed fixed endpoint. If the null is true, Markov's inequality applied to whichever row is valid bounds the false rejection probability by 1%. This argument needs no estimate of the prior.

* **Blindness alone, rows 1 and 2.** When $b\le1/2$ under the blind null the first row is valid. When $b\ge1/2$ the second is valid.
* **Blindness or a classical local model, rows 2 and 3.** The best classical conditional scores of six and four give $12\mathbb E[L]\ge 2b$, so the third row covers every classical local model. It also covers blindness for $b\le1/2$, since then $12\mathbb E[L]\ge (s+g)b\ge 2b$. The second row covers blindness for $b\ge1/2$.

One branch-zero loss makes the first product zero. Requiring it in the combined test would sacrifice power under noise without improving the stated error guarantee. The [combined trial](Trial.md) reports it as a diagnostic only. A single branch occurring exclusively carries no bit to discover. The test itself cannot establish isolation or setting independence.

**Example power.** Under ideal fair-source performance branch zero has no loss, while branch one loses with probability $s/12$. With $n$ attempts the number $k$ of branch-one outcomes is binomial $(n,1/2)$. Given $k$, the loss count is binomial $(k,s/12)$. The [code](unknown.py) computes the largest allowed loss count for each product and sums the resulting tails. For 180 rounds the blindness-only test has 95.16% power. For 600 rounds the combined test has 96.86% power. These powers are specific to the ideal fair alternative. No trials were collected.

**Interpretation.** Under the independent trial model rejection of either null would indicate some information about the reference in each conditional local state. It would not establish perfect records, or the number of distinct shared facts. Applying a separate test to each of many questions requires familywise error control or an explicit intersection test for the joint claim.
