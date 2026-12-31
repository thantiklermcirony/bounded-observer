# Six laboratories can check a shared past without trusting a separable source

**Daniel John Murray · R529 · Research proof for review · 31 December 2026**  
[Finite record theorem](Record.md) · [First checks](six.py) · [Transcript](six.txt)

See also the [four-site reduction](Four.md) and the [new scoring rule](Two.md). The geometry of the experiment, especially who can speak to whom, is part of the claim.

## Replace a premise by a comparison

Distribute **any** finite quantum state to six isolated laboratories, three called left and three right. A fresh fair source bit $F$ labels the two possible preparations. They may be mixed, entangled on both branches, unequal across the laboratories and of arbitrary finite dimension. Include all controller memory and accessible side channels in the local states. Ask a uniform edge of the six-edge experiment independently of the preparation. All left sites receive the same left question. All right sites receive the same right question. Each site reports one sign before any communication. The local binary instruments at each site are fixed across the two preparations. Do not announce the branch or scoring rule on a separate channel. Retain every attempt.

* On branch zero score all nine left-right pairs and take their mean.
* On branch one score only three fixed matching pairs and take their mean.

A pair wins if its signs have the required parity. Equivalently, after the answers choose a uniform pair on branch zero or a uniform matching pair on branch one. This last method produces one Bernoulli observation per run. Multiple pairs on the same preparation cannot be counted as independent trials.

There is **no supplied signal and memory split** in the primary claim. The record reader is the entire local laboratory before its question.

## Why the first comparison has a common ensemble

Fix the first right site. To describe its branch-zero correlations with the averaged left partner, imagine applying the three possible left questions once each to three *different* left laboratories, in a uniformly random permutation. The three binary outcomes exist together in this alternative measurement. They leave a subnormalized quantum state at the chosen right site for each permutation and outcome list. Averaging without inspecting the outcomes leaves exactly that site's marginal. For any one specified left question, discarding the other two answers gives the uniform average of that question at the three left sites. This follows from locality and the trace-preserving nonselective operations at the discarded sites. The mixed ensemble with each list's indicated local answer therefore supplies all three of the required conditional states simultaneously.

The alternative permutation need never be performed. In the actual protocol all left questions can be the same because the right-left pair marginals do not depend on the unused questions. This proof requires the tensor composition of isolated laboratories, fixed local actions and the distribution of questions independently of earlier states. No symmetry of the six systems or independence of their histories has been assumed. Repeat for every right lab. Reverse roles for every left lab. No joint assignment for the unperformed questions at a single site was used.

## Exact record theorem

In the notation of [R528](Record.md), let $J=(4+3\sqrt3)/2$, $K=G(1/2)$, $C=\sqrt{g/4+\sqrt3}/g$ for $g=2-\sqrt3$. Let $Y$ be twelve times the population win probability minus six. For each right laboratory $j$ define its score $Y_j$ from the average of its three partners on branch zero and its matching partner on branch one. The R528 argument applies because the branch-zero ensemble just constructed is sufficient, and the branch-one bound only uses a bipartite marginal. The effective partner may be different on each branch. It can be represented by a direct sum with a private branch label if desired. Then

$$
Y_j\le J,\qquad e_j^2\le C^2(J-Y_j),\qquad Y=\tfrac13\sum_j Y_j.
$$

Here $e_j$ is the error of an optimal guess of $F$ from that site's own input alone. The identical relations hold for left laboratories. Thus $Y=J$ forces all **six** local states to have orthogonal branch supports. Each site could read the bit with certainty. Local readout of all six at once preserves each conditional joint state. At arbitrary shortfall $\Delta=J-Y$, each error is at most $C\sqrt{3\Delta}$ and the mean squared error of all six is at most $C^2\Delta$. These constants are conservative. With preassigned orthogonal labels, an ordinary classical strategy at zero and three independent Bell strategies at one attain the maximum.

If even one lab has identical local states, the individual bound $Y_j\le K$ gives

$$
Y\le(2J+K)/3 .
$$

**Tightness.** Use Bob 1 as the blind lab. On branch zero share one fair sign across all six. Bob 1 gets that sign as a $Z$ eigenstate. His fixed triangle has the vertical longest chord from R528 at prior $1/2$. Each Alice gives the optimal three deterministic replies for this sign. The other two Bobs choose identical deterministic signs giving the extremal difference of two on the same pair, with the third sign chosen arbitrarily. Indeed in triangle order Alice's three replies to the cyclic differences are $(+,-,-)$ or their joint negation. Their signed sum for any Bob is twice the difference of the first two means with the indicated orientation. The three Alice choices therefore work for all the Bobs at once.

On branch one use three Bell pairs and the optimum replies to Bob 1's fixed triangle on its pair. Use the ideal trine on the other pairs. Give branch flags to the five informed laboratories. Bob 1's state is $I/2$ on both branches. His pair gets the sharp combined score $K$ and the other two achieve $J$. The labels are part of the prepared state, never a change of input instrument across branches.

## Two limits on the interpretation

1. The earlier two-lab counterexample can use three independent noisy Bell pairs on branch zero. It still gives four on the matched pairs but only $4/3$ on average across all pairs, since cross-pair correlations vanish. It fails this test.
2. General nonsignalling tables allow a different result. Give each laboratory a system whose local state is the three independent sign means in a cube. On branch zero use an equally weighted mixture of one optimal common deterministic assignment and its global sign reverse. On branch one give the three matched pairs independent boxes with uniform marginals and the prescribed parity on every edge, with uniform independent answers on the three unused pairs. Both branches have the same central local state everywhere. The sums are four and six, their respective algebraic optima in this model with the common-ensemble condition on branch zero. Mixing the boxes with independent noise also reproduces the quantum target score. This generalized probability model is not claimed to satisfy the project's founding law. It shows why finite menus and absence of communication alone cannot establish the quantum inference.

The protocol removes the branch-zero source restriction by changing what is compared, while explicitly keeping isolated quantum laboratories. It certifies local information about the preparation, without attributing that information to a separate memory, intentional copying, personal experience or any minimum age of the record. The bit and the access restrictions remain physical inputs.

## A finite archive with no late signal

There is an exact storage consequence when **all six input systems are written before anyone chooses which past event will be tested**. This changes the [earlier archive experiment](Archive.md), which supplied a fresh qubit pair after selecting an event.

Prepare an arbitrary joint state of the six stores conditional on an independent uniform $n$-bit word $X$, $n\ge1$. After writing choose an index $i$ independently, and use $F=X_i$ in the scoring rule above. Tell the sites the index and their question only. For each index allow its own fixed instruments. No later input may supply history-dependent information, an entangled resource, or a common controller omitted from the stores. Local independent ancillas are part of the choice of measurement. One question is asked per copy. Suppose every index attains $J$.

**Claim.** The exact minimum local Hilbert dimension at each site and the minimum total correlation in bits, across six sites, are respectively

$$
\boxed{d_{\min}=2^{n+1}-1,\qquad
\mathcal C_{\min}=5n+6(1-2^{-n}).}
$$

They can be attained together. Sixteen bits give 131,071 local dimensions per site, with total correlation at least 85.99990844 bits. Total correlation means the sum of the six local von Neumann entropies minus the joint entropy. These dimensions count mutually distinguishable local alternatives including quantum response resources. They are unrelated to the number of dimensions of physical space.

**Why the words cost separate space.** Apply the six-lab record argument at fixed index, averaging over the other bits. Distinct histories have orthogonal local supports on every site since they differ on some index. Positivity ensures that the support of each term of a mixture is contained in the support of that mixture. Thus the dimensions add across words. The argument needs no simultaneous measurement assumption.

**Why each nonzero word costs at least two dimensions per site.** For a word with $X_i=1$, each matched pair must achieve $3\sqrt3$ for index $i$. Indeed the branch-one mean is maximal over a positive average of bounded terms, so every word and every matched pair in it is maximal. A rank-one marginal would factor that site from everything else and could only reach four. Therefore every nonzero word requires local rank at least two, with rank at least one for the all-zero word. Summing gives $1+2(2^n-1)$.

**Why the extra correlation is six bits on a nonzero word.** The [chained Bell self-testing theorem of Šupić, Augusiak, Salavrakos and Acín, Theorem 3](https://arxiv.org/pdf/1511.09220#page=9) gives a local extraction of a pure maximally entangled qubit pair at exact saturation. Apply it to each matched pair for one index with value one, after local reflection dilations. For a mixed state purify with the other systems as spectators. The extraction uses the two families of local observables and independent local ancillas, leaving the spectator untouched. The extracted pure pair factors from everything else. Thus mutual information on each matched pair was at least two bits by data processing. Total correlation within the word is at least the sum of the three disjoint pair mutual informations, by subadditivity for the three pair blocks. This gives six bits.

Taking the uniform mixture of words adds exactly $n$ bits to each marginal entropy relative to its conditional average, and exactly $n$ bits to the joint entropy, by orthogonality. The net addition is $5n$. Only the zero word can avoid the other six bits. This gives the stated minimum.

**Achievability.** At each site provide a direct sum of a single line for zero and one two-dimensional block for every other word. Correlate the block labels perfectly. For nonzero words prepare three Bell pairs on the three matching blocks. Locally read the word block. If the queried bit is zero, ignore any Bell resource and play the same deterministic classical strategy at all sites on the same side. Otherwise use ideal matched-pair spins. This attains every score and both minima. Only one active pair per matched link per history is required, because only one index is tested. Repeating measurements on the same copy would be a different problem.

**The interpretation.** The readers need enough space for a common classical history *and* enough independent capacity within each active history for a response that cannot be implemented by local classical answers. The correlation floor implies the corresponding excess free energy in units of $k_{\rm B}T\ln2$ under the noninteracting equilibrium comparison of [Archive](Archive.md). That statement supplies no construction cost or replenishment law.

## Background and checks

The permutation argument is related to the [symmetric-extension construction of Terhal, Doherty and Schwab](https://arxiv.org/abs/quant-ph/0210053) and [shareability results of Masanes, Acín and Gisin](https://arxiv.org/abs/quant-ph/0508016). Here we physically separate the sites and average partners, retaining the actual conditional quantum state on the site being tested. The proposed joint use of this construction and the record bound needs independent review. No priority claim is made.

The accompanying code checks the one-blind strategy, permutation averaging on random six-qubit preparations, the direct-sum count and illustrative binomial tails. In the Bernoulli version a possible fixed design rejects the null that any whole site is blind at 176,366 wins in 200,000 independent attempts, for one fixed bit. This is a theoretical design assuming fresh fair preparations and settings with proper isolation. It does not certify exact simultaneous saturation for all words. No experiment or end-to-end formal verification is claimed.
