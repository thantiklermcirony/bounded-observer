# How one destructive comparison constrains an entire record table

**Daniel John Murray · Bounded Observer R552 · 1 January 2027 · Local research edition**

[Guide](README.md) · [Lean](Archive.lean) · [Formal targets](Questions.in) · [Finite limits](Depth.md) · [Detector settings](Masks.md)

Take a list of possible journeys. Compare every journey with every other one, including itself. Add those numbers. Ask only that the sum never come out negative. There are no negative repetitions, no complex weights and no second list to subtract.

On its own this is weak. Even half a level of a system passes it. But suppose that somewhere in the same system, combining two alternatives scores less than the sum of their separate scores. A simple way to sort longer lists then forces all signed comparisons to be nonnegative as well. With the R547 rules for joining and reversing records, this gives one finite complex matrix representation for the entire table.

The conclusion describes traces of operations. It leaves the physical origin of the operations, the chance rule for outcomes, space, time and specific dynamics open.

## 1. The records we assume

Use a set of letters $M$ with associative composition, idle $1$ and an echo $`*`$ satisfying $`(ab)^*=b^*a^*`$ and $`(a^*)^*=a`$. Echo need not undo a move. A bag is an unordered finite list of words with repetitions allowed. Let $S(X)$ be a real score for each bag, $X+Y$ their union with multiplicity and $\bar Y$ the bag of echoed words.

**Short reversal.** Require $S(\varnothing)=1$. For any background $X$ and a packet $Y$ of one or two words, require

$$
 S(X+Y)+S(X+\bar Y)=2S(X)S(Y).
$$

Both words of a pair are reversed by the same coin. These are exact conditions on the scores. They express a form of stability across contexts. They need testing. The [earlier proof](Relative.lean) extends the identity to arbitrary finite packets.

**Journeys.** A journey $i$ of order $k$ specifies a word $a_i(t)$ for each slot and a permutation $\sigma_i$ of the endpoints. To compare $i$ with $j$, follow the cycles of $\sigma_j\sigma_i^{-1}$. At $t$ the letter is $`a_i(\sigma_i^{-1}t)^*a_j(\sigma_i^{-1}t)`$. Start each cycle at its largest slot and multiply in cycle order. The resulting bag $B_{ij}$ has one word per cycle. Its echo is $B_{ji}$. Put $H_{ij}=S(B_{ij})$. Reversal makes $H$ symmetric.

**Ordinary lists.** For every list at every finite order require

$$
 \sum_{i,j} H_{ij}\ge0.
$$

An entry may be repeated. Equivalently $Q(c)=\sum_{i,j}c_ic_jH_{ij}\ge0$ for all nonnegative integer counts. The [lemma list_iff](Archive.lean) proves this equivalence. List length, traveller order, word length and the number of experimental trials are four distinct resources. Multiplying a count by two adds another alternative to a comparison. Repeating an independent experimental shot twice does not create its cross terms.

**One observed inequality.** Suppose either of these holds somewhere in the same table.

* One comparison $X=B_{ij}$ has $S(X)<0$. Equivalently the two-entry list scores less than the sum of its two one-entry scores.
* One comparison $X$ has $`S(X+X)<S(X)^2`$. This can be visible while both scores are positive. Two copies in the same bag are required. Applying the word twice in sequence gives a different observation.

No spatial coordinates, probability amplitude or starting dimension appears in these tests. The rules supply stable labels, composition, echo, the specified exchange structure and scores for arbitrarily large finite comparisons. They do not follow from having finite memory alone.

## 2. The representation theorem

**Under either observed inequality, short reversal and the ordinary list condition together are equivalent to** the existence of a natural number $d$ and complex $d$-by-$`d`$ matrices $T(g)$ such that

```math
 T(1)=I,\qquad T(gh)=T(g)T(h),\qquad T(g^*)=T(g)^\dagger,\qquad
 S(X)=\mathrm{Re}\,\prod_{g\in X}\mathrm{Tr}\,T(g).
```

The dimension is forced by the idle score $`d=S(\{1\})`$. The observed inequality is a premise of this equivalence. Some perfectly good trace models have no destructive comparison. Nothing here identifies a preferred orientation for all imaginary signs.

The [Lean theorem unsigned_reconstruction](Archive.lean) imports the [R547 reconstruction](Relative.lean) and its [R546 dependency](Base.lean). It proves the implications in both directions. In particular the statement is about the original cycle construction and one common representation. A separate positive matrix fit to every list would be insufficient.

## 3. How ordinary lists recover subtraction

Take one proposed signed test with integer coefficients $c$. These are variables in the proof. The tests the observer is required to perform use only ordinary multiplicities. Write

$$
 x=Q(|c|),\qquad y=Q(c).
$$

For any such pair $x\ge0$ and $x+y\ge0$ since $|c|+c$ and $|c|-c$ are nonnegative counts and their two scores add to $2(x+y)$.

Now append a second list on a disjoint block of slots. The score of a pair of product journeys is $S(B_{ij}+C_{uv})$. This step preserves the order and the starting point of every cycle. It is checked in **joined**, using the R547 character construction. Interchanging $u,v$ echoes just the second bag. Averaging the two terms and using reversal therefore gives

$$
 Q_{12}(c\otimes b)=Q_1(c)Q_2(b).
$$

The formula applies to these summed scores. It does not require individual real scores on separate bags to multiply.

Let the destructive pair have comparison $h<0$ and sum of individual scores $t$. Its all-plus score $p=t+2h$ and difference score $q=t-2h$ satisfy $`0\le p<q`$. Use $n$ copies of the pair, each on new slots. Product lists then have unsigned and signed scores $xp^n$ and $yq^n$. Divide their entries into two ordinary lists according to the sign of the original count times the parity of the binary choices. The sum of the two ordinary scores is

$$
 \frac{xp^n+yq^n}{2}\ge0,\qquad
 \boxed{y\ge-x(p/q)^n.}
$$

This is **finite_bound**. The displayed inference at depth $n$ only uses those particular lists and the product identities through that depth. The premise of the Lean lemma supplies all such lists. Since $p/q<1$, a negative $y$ would contradict an ordinary list at some finite depth. In the exact dark case $p=0$ one copy suffices. We obtain all signed tests, and in particular the balanced ones required by R547. Conversely the matrix model supplies the full positive form and short reversal.

**What is gained?** Two-way signed comparison has ceased to be an independent postulate in this setting. **What is spent?** The observer must be able to combine the proposed journeys and copies of the reference, sort alternatives before scoring and preserve the reversal identities. For a system with a fixed resource ceiling the finite inequality is the warranted conclusion.

## 4. How two positive readings can force a negative cross term

Suppose $D(X,X)=S(X)^2-S(X+X)>0$, where $D(U,V)=S(U)S(V)-S(U+V)$. The R547 reversal algebra gives a multiplicative character

$$
 F(Y)=S(Y)+\frac{D(Y,X)}{i\sqrt{D(X,X)}}.
$$

Its real part is $S(Y)$ and $F(X)$ has nonzero imaginary part. A complex number whose every positive integral power has nonnegative real part must itself be nonnegative real. This is **powers_real** in the dependency. Thus some power of $F(X)$ has negative real part. Repeating the corresponding comparison on separate blocks realizes that power, as checked in **seen_power** and **dip**. Complex numbers here occur in a proof of a statement about real inputs.

For example the element $(4+3i)/5$ gives the real readings $4/5$, $7/25$, $-44/125$ on one, two and three copies. The first two already certify the condition. These numbers are [synthetic](depth.txt). In an experiment normalization must be common across repetitions or scale multiplicatively.

## 5. Where the theorem stops

Under short reversal there is a precise alternative. Ordinary lists pass exactly when either every individual comparison is nonnegative or there is a finite trace representation. The classes can overlap. The [counterexample half_fails](Archive.lean) assigns $S(X)=(1/2)^{|X|}$. It passes short reversal and every ordinary list. Its idle would require a half-integer dimension. For an example with integer idle and fixed destructive contrast that defeats any *fixed finite* order, see [Depth.md](Depth.md).

The distinction between entrywise positivity and positive semidefiniteness under composition has direct precedents. [Boës and Navascués](https://arxiv.org/abs/1609.09723) give late failures and composition tests. [Dowker and Wilkes, Theorem 4](https://arxiv.org/pdf/2011.06120#page=19) give the dichotomy for tensor-closed classes of decoherence functionals. Here the data are unordered real scores on based cycles. We prove factorization of summed comparisons from reversal, then continue to the single finite trace model. The [mask paper](Masks.md) studies a different route using probabilities of detector clicks. No priority claim follows from this comparison.

The proof makes no assertion that every physical observer can realize these list operations. [Pooling](Pool.md), [approximate recovery](Fidelity.md) and [estimation](Sampling.md) study what changes when memory is protected. Only the abstract reconstruction and the indicated supporting results are formalized. No physical trial is reported.
