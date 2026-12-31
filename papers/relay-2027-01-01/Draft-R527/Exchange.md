# Does the record carry information the readers actually use?

**Bounded Observer R527 · Randomized comparison**  
[Exact calculations](shuffle.py) · [Output](shuffle.txt) · [Formal inequality](Exchange.lean) · [Stronger source-specific test](Need.md)

## Replace the label without changing its frequency

A preparation has a classical identity $R$ and an associated classical record $F$. Use a hidden fair coin to choose one of two arms.

1. Pass the matching record to the readers.
2. Pass a fresh, independent draw from exactly the same record distribution.

The readers see the same type of record through the same interface in both arms. Keep the prompts, timing, selection of questions and handling of missing responses identical. Do not reveal the arm or use the original record through another pathway. The physical preparation must be insensitive to the switch. An independent redraw may accidentally match. Forcing a different value gives a different comparison.

Write $X$ for the joint law of $R,F$ and $Y$ for the product of its marginals. Assume a common conditional success probability $w(r,f)$ given the preparation and delivered record, including any averaging over questions, apparatus outputs and accompanying randomness. This assumption is substantive. For example, the preparation tagged as $r$ must have the same distribution of unobserved apparatus variables in both arms at fixed delivered $f$. Then $p=\sum X w$ and $q=\sum Y w$ are the matched and independent success rates.

## A sharp conclusion from two rates

Without a quantum assumption,

$$
I(R;F)\ge p\log_2(p/q)+(1-p)\log_2[(1-p)/(1-q)] .
$$

This is the standard data-processing inequality applied to the one-bit response. For completeness, for $x,y\ge0$ with $x>0$ implying $y>0$, and $a>0$, the log inequality gives $x\ln(x/y)\ge x\ln a+x-ay$. Weight by $w$ and sum with $a=p/q$, then by $1-w$ with $a=(1-p)/(1-q)$. The linear terms cancel. Use limiting values at the boundaries. [Exchange.observation](Exchange.lean) proves the interior inequality for arbitrary finite tables, including cells of mass zero, with natural logarithms.

Even this economical bound is sharp for rational $`0<q=h/m<1`$. Take two uniform $m$-valued labels. Select the $h$ cyclic offsets $0,\ldots,h-1$ as successes. Put total mass $p$ uniformly on the successful cells and $1-p$ uniformly on the others. Both marginals are uniform. The independent pairing succeeds with probability $q$. The likelihood ratio is constant on each class, giving equality. [Exact and numerical checks](shuffle.txt) include 1,624 such finite examples.

## Example and a prospective test

Use the fair source in [the two-reader task](Need.md). Deliver the same label to both readers. On label zero they always return plus one. On label one they use equal polar angles along the six-edge chain. The population sums for actual product and Bell inputs under these two strategies are

| Actual state | Constant | Equal angles |
|---|---:|---:|
| Product | 4 | 2.598076 |
| Bell | 4 | 5.196152 |

The forecast matched win rate is 88.3173% and the independent rate is 82.9046%. Their binary relative entropy is 0.01642 bits. This is a lower bound from a coarse response. The full source specification already says that the label and preparation share one bit.

Count a **matched win or an independent-arm loss** as a success. With a fresh hidden fair arm choice this has conditional probability $(1+p-q)/2$. Under $p\le q$ on each attempt it is bounded by a fair coin even with dependence on past history. Realize each new binary decision by thresholding a fresh uniform random variable to obtain the binomial upper tail. At **2,780 or more successes in 5,388 fixed raw attempts**, false rejection probability is at most 0.009910. The forecast power 0.95007 uses the specified independent ideal alternative.

A separate illustrative calculation uses 50,000 attempts with 26,000 such successes. The one-sided 99% Hoeffding lower limit on the gap under identical independent trials is $2(26000/50000)-1-\sqrt{2\ln(100)/50000}=0.02643$. The second derivative bound on binary relative entropy then gives at least 0.00201 bits. These are hypothetical counts only.

A useful record can improve a fixed policy even though the policy could be redesigned to ignore it. For example the independently tagged strategy scores 3.94856, below the pooled-state optimum 4.26542. To test whether **any** policy within that two-qubit class can reach a target without extra information, use the stronger controls in [the necessity paper](Need.md). At a fair source the separate no-information test rejects at 2,050 wins in 2,350 raw trials under the stated ideal conditions. These alternative designs have separate risk budgets.

A null result can mean that the chosen task ignores the record, or that either arm already has its own way to do the job. A positive result can reflect an arm-dependent change to the device unless the assignment is masked. This test alone cannot infer an observer's internal representation or a law of consciousness.
