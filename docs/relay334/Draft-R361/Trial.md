[R361 review draft](README.md) · [Reading guide](../README.md) · [Archived source](../../../papers/relay-2026-12-29/Draft-R361/Trial.md) · [Lean index](../../../proofs/relay334.md) · [Rebuild](../build.py)

# One test that counts every launch

**R361 · Prospective design · No measured data**

[Path inequality](Path.md) · [Protected intervention](Support.md) · [Autonomous comparison](ContactClock.md) · [Quantum memory between launches](Cost.md) · [Exact arithmetic](../../../papers/relay-2026-12-29/Draft-R361/path_check.py) · [Output](../../../papers/relay-2026-12-29/Draft-R361/path_check.txt)

Use two separated readers. At each launch follow one of the three modes from Path in each laboratory. Score both play trials and audits. Nothing is discarded. This converts the comparison of alternative runs into a single bounded statistic without dividing by noisy probabilities.

## What must be fixed

Use the null of [Path](Path.md) conditional on all prior history at each launch. Allow different devices, shared classical information, correlations with local memory and adaptation to past records. Require a separable commitment across labs and no later contact during the designated stage. Each component must support the same physical path comparison within that launch for all modes. The questions themselves need not be new or individually balanced.

The **reference** mode distribution in each lab is play with probability $3/8$, unread with probability $5/16$ and signed with probability $5/16$, independently across labs. For the null it suffices that the conditional joint experiment contain at least $19/20$ of this reference experiment as a mixture, with the remainder arbitrary. One sufficient case is that in each hidden product component each mode pair has probability at least $19/20$ times its reference probability and its execution is unchanged. This is a lower bound on every pair, stronger than merely having accurate marginal frequencies. The alternative error formulation below is separate.

## Score and decision

* When both labs play, set $X=1$ if the two answer bits fail the rule $a\oplus b=xy$ and zero otherwise.
* In every other case charge $1/2$ for each lab auditing and reporting its forbidden endpoint. Charge zero for a lab playing alone.
* Precommit to 48,000 launches. Any missing or invalid launch makes this protocol inconclusive. Reject the stipulated null if the sum of $X$ is at most **1,128**. No early stopping or choosing a favourable subset.

## Why it works

Conditional on the past, first consider the reference mode split. The two audit cases each have probability $5/16$ per lab. The formula uses locality so that the other lab's mode cannot alter a local audit probability. Therefore

$$
\mathbb E_0 X=\frac9{64}L+\frac5{16}D
\ \ge\ \frac9{64}(L+2D)\ \ge\ \frac9{320}.
$$

The last step uses [the mixed inequality](Path.md) with $m=20/101$, $r=99/101$. Its right side exceeds $1/5$ and $\lambda<4$. The actual mixture has nonnegative remainder score, so $\mathbb E[X\mid\text{past}]\ge171/6400=:\mu_0$. The [Lean file](../../../papers/relay-2026-12-29/Draft-R361/Path.lean) checks the scalar bound and the product-component step. A weaker sufficient condition is to bound the drop from the reference expectation by $9/6400$ per history, without a mixture assumption. These allowances cannot both be spent.

For $z>0$ and $0\le X\le1$, convexity gives $z^X\le1+(z-1)X$. Apply conditional expectations successively. With $z=7/8$ the false rejection probability is bounded by

$$
(1+(z-1)\mu_0)^{48000}/z^{1128}<0.000048 .
$$

For a separate power calculation use ideal independent mode draws and the ideal input at every launch with $D=0$, $q=1/\sqrt2$. Its mean is $(9/64)(1-1/\sqrt2)/2<103/5000=:\mu_1$. For this alternative, or any giving that upper mean bound for every history, take $z=8/7$. The chance of failing to reject is at most

$$
(1+(z-1)\mu_1)^{48000}/z^{1128}<0.000070 .
$$

The [certificate](../../../papers/relay-2026-12-29/Draft-R361/path_check.py) uses rational powers. The [full finite-tree proof](../../../papers/relay-2026-12-29/Draft-R361/Trial.lean) proves the first risk bound including its final numerical inequality. [Axiom report](../../../papers/relay-2026-12-29/Draft-R361/Trial-log.txt). The two estimates apply under different hypotheses. The power guarantee presumes a complete valid run. The false rejection guarantee is unconditional per precommitted run, including any inconclusive outcome as a non-rejection. Conditioning on file acceptance or repeating until success changes the question. Neither number gives the probability that a theory is true.

## What the result would mean

Rejecting would exclude a separable commitment together with the specified apparatus, calibration and isolation. It cannot tell which assumption failed. Independent tests of the path operations, absence of additional copying and the last contact remain necessary for a causal interpretation. The [replica](ContactClock.md) shows exactly how advance knowledge of the audit can defeat the inference. The [resource calculation](Support.md) gives a condition under which a physical mode selector supplies the required intervention from within the apparatus.

## What the Lean theorem assumes

In Trial361, an outcome tree has a finite branch alphabet at each node, with zero weights available for padding. A transition adds zero, one or two half-units. At each history the entry protectedMean says that the mean charge in ordinary units is bounded below by the contribution from a mixture of product path pairs and a nonnegative fault component. The good component has weight $a$ with $g(1-a)\le e$ and $20e\le g$ for positive gap $g$. This follows from the block-diagonal energy model of [Support](Support.md) or directly from the stipulated mixture with at least 95 percent good weight. In the latter case choose $g=1$ and $e=1-a$ as normalized witnesses of the weight condition. The mixture components may differ at every history.

The theorem imports [Path](../../../papers/relay-2026-12-29/Draft-R361/Path.lean) and [Reserve](../../../papers/relay-2026-12-29/Draft-R361/Reserve.lean), derives the conditional mean bound, and uses induction over the outcome tree with base $\sqrt{7/8}$ per half-unit. The event at a leaf is that the accumulated score is at most 2,256 half-units. The final inequality uses twenty-four blocks of 2,000 exponents for the arithmetic. No independence of successive launches is required. The Lean theorem does not validate the physical reduction to those node premises, the CSV, or the alternative power calculation.

## Reading a complete file

Run `python score.py FILE.csv` with the following literal header. Run without arguments for [synthetic checks](../../../papers/relay-2026-12-29/Draft-R361/score.txt). The [scorer](../../../papers/relay-2026-12-29/Draft-R361/score.py) expects trial numbers 1 to 48000 in order, modes P, U or S on each side and binary initial and final sides. The local question and answer are bits on a play and both -1 on an audit. All mixed modes are retained.

```csv
trial,left,right,x,y,a,b,initial_L,end_L,initial_R,end_R
```

Only the observed decision is computed from a file. The physical promises and prospective stopping agreement have to be established separately.
