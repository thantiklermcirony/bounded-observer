# Can one more example reveal an entire AUC histogram?

**Daniel John Murray · Bounded Observer computing branch · Research note, 1 January 2027**

[Lean proof](Rank.lean) · [Compiler report](Rank-log.txt) · [Rational checks](radius.py) · [Results](radius.txt) · [Earlier argument](https://github.com/thantiklermcirony/bounded-observer/blob/35b98fb545806a6e49170ee5facd69454a10de0a/branches/computing/range-2027-01-01/RECORD.md)

Imagine two classifiers whose AUC is identical. An evaluator keeps only this score and the two class totals. Can it update the score exactly on receipt of one further labelled example?

**To guarantee every such update, the retained state must distinguish every pair of class histograms.** This holds even if the evaluator never reports the original AUC. It also holds for a specified range of approximation errors. A single update in isolation need not identify the histograms. The demand is for correct answers to all alternative single updates from the same state.

## Model and result

There are $K$ ordered score levels, $P>0$ unweighted positives and $N>0$ unweighted negatives. The class totals are fixed. A tie earns half a win. The retained state is the only source of information about previous rows. A deterministic decoder takes the state, a score level and a class. It reports the ROC AUC after appending that row. No access to earlier examples is allowed during decoding.

For exact answers the minimum number of distinct states at these totals is

$$
M=\binom{K+P-1}{P}\binom{K+N-1}{N}.
$$

Any fixed-length representation of $b$ bits must satisfy $2^b\ge M$. The same lower bound holds if the absolute error on every one-row query is strictly below

```math
r=\frac{1}{4\max\{(P+1)N,P(N+1)\}}.
```

The score alphabet need only be finite and totally ordered. Signed zero counts as one level when numerical equality is used. With 63,487 finite numerical binary16 levels and 500,000 examples of each class, the bound is **572,379 bits**, and $r=1/1{,}000{,}002{,}000{,}000$. The [integer calculation](radius.py) evaluates the binomial coefficients directly. This lower bound concerns the number of distinguishable states. Dense arrays, individual count widths and peak working memory are separate implementation choices.

## Why the current answer can be omitted

Write $W(p,n)$ for twice the wins of positive histogram $p$ against negative histogram $n$. The kernel awards 2 for a positive beating a negative, 1 for a tie and 0 otherwise. AUC is $W/(2PN)$. Let $d_n(i)$ be the increase in $W$ after one positive at level $i$, and $e_p(j)$ after one negative at level $j$.

Suppose $(p,n)$ and $(q,m)$ have identical one-row answers. The denominators agree for each query. Put $c=W(p,n)-W(q,m)$. Every positive query implies $d_n(i)-d_m(i)=-c$. Every negative query implies $e_p(j)-e_q(j)=-c$. Split the difference at the mixed histogram $(p,m)$. Bilinearity gives

$$
c=\sum_i p_i[d_n(i)-d_m(i)]+\sum_j m_j[e_p(j)-e_q(j)]=-(P+N)c.
$$

Hence $c=0$. From the bottom upwards, $`d_n(i)=2\sum_{j<i} n_j+n_i`$ determines the negative counts. From the top downwards, $e_p(j)=2\sum_{i>j} p_i+p_j$ determines the positive counts. Thus the histograms coincide. The earlier argument used a separate current score to obtain $c=0$.

An order-sensitive algorithm also obeys the lower bound. Select one canonical history per histogram pair and apply the theorem to its retained state. Conversely, storing the two multisets suffices. Their number is $M$ by stars and bars.

The [Lean file](Rank.lean) proves the two update formulas, the mixed-histogram argument in natural numbers, the rational AUC result, the injectivity and cardinality bounds, and exact sufficiency. The corresponding theorems include **recover**, **one_more**, **state_inj**, **needed**, **bits** and **enough**.

## How much error changes the conclusion?

For a given query let $D$ be its new denominator, either $2(P+1)N$ or $2P(N+1)$. An answer $a$ with $|Da-W|<1/2$ identifies at most one integer $W$. Thus the previous proof applies. This is the scaled rational condition in **near_inj** and **near_bits**. The common radius above suffices. Lean also checks **midpoint**, a counterexample to the weak inequality at two levels and $P=N=1$. Place the whole sample at either level. Both histories accept the same positive-query answers $3/8,5/8$ and negative-query answers $5/8,3/8$ when error $1/8$ is allowed.

**Sharpness for every $K\ge3$ and all positive totals, by hand.** Pick three successive levels 1, 2 and 3. If $P\ge N$, put all negatives at 3 and all positives at 1. In a second history move one positive to 2. Both histories have zero current wins and identical positive-query answers. The negative-query numerators differ by exactly one at 1 and 2 and agree elsewhere. The maximum answer difference is $1/[2P(N+1)]=2r$. If $N\ge P$, put all positives at 3, all negatives at 1, and move one negative to 2. The current wins remain maximal, and the only changed queries append positives at levels 1 and 2. Again the maximum difference is $2r$. In both cases a common state can report the midpoint for every query with error at most $r$. Other histograms can retain distinct states. This refutes forced injectivity at equality for this one-update task. It makes no claim about all later updates.

The [independent check](radius.py) enumerates six small cases using the direct pairwise definition and exact rational arithmetic. It finds all 400 one-row signatures distinct for $K=4,P=N=3$, with half the minimum maximum discrepancy equal to $1/48$.

## Reproduction and scope

Lean 4.37.0-rc2, Mathlib commit 6ab08a033f29692d52a38863426c26b85ddbd89e. In a prepared Lake project with that version and dependency, run the following commands with the files in the project root.

~~~text
lake env lean -DwarningAsError=true Rank.lean
python -B radius.py
~~~

All 19 theorem reports list only propext, Classical.choice and Quot.sound. This study does not verify the Python ranking implementation, establish its numerical error, certify finite hardware, or claim novelty. The statement excludes arbitrary approximation, average precision alone, probabilistic guarantees with a chance of failure, and a terminal score with no future updates. It supplies a mathematical test of exactly which distinctions a running measurement must preserve.
