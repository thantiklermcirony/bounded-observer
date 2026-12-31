# Is a single stable description enough?

**Daniel John Murray · Bounded Observer R548 · 1 January 2027 · Research draft**

[Guide](README.md) · [General mixture proof](Mixture.md) · [Finite group proof](Occupations.md) · [Formal decision test](Archive.lean)

Two observers may agree on every reading they take, yet still be wrong to use a single fixed setting to explain the results. The issue is whether a collection of records can be split into genuinely different accounts with the same rules. In this model that question has an exact answer.

## 1. What the readers already share

A bag is a collection of closed path labels, with repetitions. The order within each path matters. The readers agree on associative joining, an idle path, an operation reversing a path and the same real score $S(A)$ for each bag $A$. Reversal of a whole bag preserves its score. The empty score is one. Appending an idle loop multiplies the score by $d\ge2$.

They compare any two equally long lists of journeys with permuted endings. Counting every ordered pair, including self-pairs, the total score within the lists must be at least the total across them. This must hold at every finite size. [The exact cycle rule](Mixture.md) spells out how to turn two journeys into a bag. These are assumptions about records and experiments. They are stronger than being able to store a finite string.

Write $r(A)=S(A)/d^{|A|}$. In the main setting ask just one more thing of each path. Put it beside itself, reversing the second copy half the time. The average must be the square of its separate reading,

```math
 \tfrac12[r(\{g,g\})+r(\{g,g^*\})]=r(\{g\})^2.
 \tag{1}
```

The comparison between lists always uses $S$, before this normalization. The number of cycles need not remain fixed across a list.

## 2. What a failure of fixed composition means

By the [mixture theorem](Mixture.md), $d$ is an integer and the table has a unique decomposition into distinct real tables

```math
 r(A)=\sum_t w_t r_t(A),\qquad
 r_t(A)=\mathrm{Re}\,\prod_{g\in A}\frac{\mathrm{Tr}\,T_t(g)}d.
```

Each $T_t$ is a size-$`d`$ complex matrix representation respecting the idle path, joining and adjoint. The positive weights sum to one. The real singleton scores coincide. A representation and its entrywise conjugate give the same real table. Combining indistinguishable copies is essential. Neither a preferred decomposition of the hardware nor a physical random switch follows from this mathematical mixture.

In the following statement, **extreme** means that there is no decomposition into a nontrivial weighted average of two different allowed tables at the same $d$ and with those same singleton values. Holding the singleton values fixed makes the class convex. Conditioning on a hidden cause in an actual experiment would require additional evidence.

**Theorem.** The following properties are equivalent under the preceding premises.

1. The table is extreme.
2. One fixed matrix trace model suffices.
3. Every two-entry bag $Y$ passes its own reversal check, $\tfrac12[r(Y+Y)+r(Y+\bar Y)]=r(Y)^2$.
4. Random reversal of a packet of any size restores the product against every background.

**Proof.** A table with more than one component splits off one component. A one-component table cannot split by uniqueness, since both tables of the proposed split have their own positive decompositions. Within each component, averaging over reversal takes the real part of the packet before multiplication. Hence

```math
 \tfrac12[r(X+Y)+r(X+\bar Y)]-r(X)r(Y)
 =\mathrm{Cov}_w(r_t(X),r_t(Y)).
 \tag{2}
```

One component gives property 4, which implies property 3. Property 3 forces zero variance for each pair, so every positive-weight component has identical pair readings. Writing each normalized trace as $a_g+i b_{tg}$, those readings are $a_g a_h-b_{tg}b_{th}$. Equality of all the products $b_{tg}b_{th}$ gives one common vector up to its global sign. Thus the real products agree on all bags and the decomposition has one table. This proves the equivalence.

There is a stronger formulation for a group of reversible paths with $`g^*=g^{-1}`$. **Fix only the idle total $d\ge2$**, require the whole-bag symmetry and comparison rule of section 1, and drop (1). Each path is unitary in the algebraic sense $`g^*g=1`$, so the bounded-shift argument in [the general proof](Mixture.md) applies. Every allowed table has a unique regular probability measure on real trace tables, possibly continuous. It is extreme precisely when one trace table suffices. To see this, split a nonconstant score coordinate at a threshold with positive probability on each side. If no such coordinate exists, every coordinate is constant on the support by continuity, so the real table there is unique. Conversely the uniqueness of the symmetrized distribution precludes splitting a single table. The same reasoning works in the class with the stated finite exponential growth condition.

This trades the two reversal identities for a meaningful extra premise about the source. Irreducibility of the **score table as an average** is distinct from irreducibility of the matrices. An observer with limited access could have every reason to use a pooled table. Nothing in finite capacity alone makes that table extreme.

## 3. One four-loop reading decides the remaining ambiguity

Return to (1) and choose a menu of $m$ labels, with known normalized singleton readings $a_i$. Every active component has normalized trace $a_i+i b_{ti}$ on that menu. Denote expectation over its weights by $E$. Read

```math
 D_{ij}=a_i a_j-r(\{i,j\})=E[b_i b_j].
```

Start with the $m$ diagonals. If all vanish, all components agree on the menu. Otherwise choose a pivot $p$ with largest diagonal $M=D_{pp}>0$. Obtain its remaining $m-1$ cross entries. For each $i$ compute

$$
 R_i=D_{ii}-D_{ip}^2/M=E[(b_i-D_{ip}b_p/M)^2].
$$

If any $R_i$ is positive the table needs more than one real component on this menu. If all are zero only the size of the common direction may still fluctuate. Read **four copies of the pivot together** and compute

```math
 V=r(4\{p\})-a_p^4+6a_p^2M-M^2=E[(b_p^2-M)^2].
```

The right equality follows by expanding the fourth power. Negative values of true $R_i$ or $V$ contradict the premises. All zero means one fixed table on this menu. Indeed $b_{ti}b_{tj}=D_{ip}D_{jp}/M$ at every active setting. Conversely a common table passes every test. The formal proof of this finite probability calculation is [Inside548.test_fixed](Archive.lean), with the zero-pivot case in all_zero. It takes the mixture as input.

This needs at most **$2m$ additional exact scores** including the one four-loop score. A complete statement about the whole system requires a menu that separates the allowed imaginary coordinates up to global sign. In the [finite group setting](Modes.md), if there are $q$ nonreal irreducible pairs at positive total multiplicity, choose $q$ group elements on which the $q$ imaginary character columns have full rank. Such a selection exists by character orthogonality. The imaginary vector on these elements determines all the signed multiplicity differences by a linear inverse. With no such pairs the table is automatically fixed. The complete singleton table and the group structure are needed for this choice.

For example, at $d=8$ the number of candidate real tables can reach 128. In that example all weights may require 127 further scalar bag scores in the worst case, yet deciding whether one table suffices takes at most 16 with this construction. It would be a mistake to equate the cost of testing stability with the cost of identifying every source.

## 4. How close to a fixed account?

Assume $M>0$ as the zero case is already exact. For unitary labels the normalized traces lie in the unit disk. There is a bound even when the exact checks do not vanish. Put $c_i=D_{ip}/M$ and

$$
 L=\sum_i\left(R_i+c_i^2 V/M\right).
$$

Choose the global sign of each component so its pivot is nonnegative. Its mean squared distance to the vector $c\sqrt M$ can be bounded in terms of $L$. The squared error in coordinate $i$ has expectation

$$
 R_i+2c_i E[(b_i-c_i b_p)(b_p-\sqrt M)]+c_i^2 E[(b_p-\sqrt M)^2].
$$

The middle term need not vanish after sign alignment. A safe bound is obtained by the triangle inequality. Specifically the root mean square distance is at most

$$
 B=\sqrt{\sum_i R_i}+\sqrt{V\sum_i c_i^2/M}\le\sqrt{2L}
$$

because $(b_p-\sqrt M)^2\le (b_p^2-M)^2/M$. At least one actual component is within $B$ of the reference vector. The mean distance to that component is then at most $2B$. Telescoping products of numbers of modulus at most one bounds the absolute difference between the pooled score of any $k$-entry bag from this menu and that same component's score by $\min(2,2kB)$. This argument only uses one sign choice per component. It applies to exact population scores. With sampled data one must first propagate simultaneous measurement bounds, especially if $M$ might be near zero.

## 5. A boundary case worth retaining

At $d=1$ even the diagonal singleton checks need not suffice. On $C_3\times C_3$ with inversion, score a bag by its product, assigning one at the identity and $-1/2$ elsewhere. This satisfies (1) since nonidentity elements have order three. At every order the comparison kernel is $3/2$ times the indicator of equal journey products minus $1/2$ times the all-ones matrix. On zero-sum lists the second term cancels. Yet the singleton scores sum to $-3$. A dimension-one character sums to zero or nine, ruling out a probability mixture. This example fails the stronger single-loop rule against arbitrary backgrounds. Take two independent generators and the left side of that rule is $-1/2$ while its right side is $1/4$.

[The exact script](pivot.py) checks this example and 3,303 mixtures of one to three settings on six levels. [Transcript](pivot.txt). These are generated calculations. No laboratory outcomes or specific mechanism for a hidden setting are inferred.

## Related work

[Hirai and Hirai, Theorem 12](https://projecteuclid.org/journals/journal-of-mathematics-of-kyoto-university/volume-45/issue-3/Characters-of-wreath-products-of-finite-groups-with-the-infinite/10.1215/kjm/1250281973.pdf) link extremality and factorization over disjoint supports for normalized positive definite class functions on the infinite wreath product with a finite group. Here we use real scores on bags and initially allow based cycle words. Even a fixed account can fail to multiply as real scores. For example two traces equal to the imaginary unit have product with real part minus one. Equation (2) concerns an average over a joint reversal. The connection deserves comparison before any claim of novelty.
