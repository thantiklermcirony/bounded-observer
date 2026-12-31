# Exactly how many tracks must the two probes touch?

**Daniel John Murray · The Bounded Observer · R461 · Written proof for review**

[Finite theorem](Main.md) · [Arithmetic check](width.py) · [Output](width.txt)

## The sharp answer

Take the assumptions of [Main](Main.md). For a floor $`0<b\le1`$, define
$$
 d=\lfloor1/b\rfloor,\qquad M=\lceil1/b\rceil.
$$
The **least universal maximum width** of each of the two disjoint identical filters that forces the $d$-level conclusion is $M$. The supply requirement for those tests is $N\ge2M$. For the lower bound consider supplies $N>d$, so the fully alternating component can exceed the proposed dimension. This statement concerns the specified randomized swap comparisons. Other protocols may use different resources.

| Required signal | Levels guaranteed | Width per block | Tracks needed |
|---|---:|---:|---:|
| 0.251 | 3 | 4 | 8 |
| 0.250 | 4 | 4 | 8 |
| 0.249 | 4 | 5 | 10 |

There are two separate thresholds. The dimension rounds down. The cost of establishing it rounds up. This counts simultaneous tracks, without bounding the number of possible filters, success probability or number of repetitions. The hypothesis refers to every filter up to this width.

## 1. The exact reciprocal case saves one track on each side

When $M=d+1$ sufficiency is [Main](Main.md). It remains to prove sufficiency at $b=1/d$ using width $d$. Use independent choices between a filter $V$ of relative weight one and a different filter $U$ of weight $t$, identically on the two blocks. A common rescaling to ensure legal success effects cancels.

Let $P_j$ be the alternating projection on $j$ tracks. Take $V=P_d B$ on a block, where $B$ is any product of local histories. Take $U$ to apply an arbitrary local $C$ at a block's output slot, leaving the rest idle. Write $p$ for double $V$ success, $s$ for $V,U$ success, $r$ for double $U$ success, before rescaling. Define

```math
 e=F((B\otimes C)^*P_{d+1}(B\otimes C)).
```

The extra slot is the output of the second block. Put $a=1/d$. By the signed coset recursion,
$$
 P_d S_{1,d+1}P_d=aP_d-(1+a)P_{d+1}.
$$
Indeed, the $d$ compressed transpositions are identical by internal alternating symmetry, and subtracting their sum from $P_d$ gives $(d+1)P_{d+1}$.

The double $V$ numerator is therefore at most $ap$, the mixed numerator is exactly $as-(1+a)e$ in either order by relabelling, and the double $U$ numerator is at most $r$. The floor $a$ implies
$$
 2t(1+a)e\le (1-a)r t^2 .
$$
Thus $e=0$. This holds for every product history, even when two $V$ branches never succeed together. We have derived the [signed cutoff](Rare.md) using just two blocks of width $d$.

In any finite algebra component with total cost greater than $d$, place the rows of highest cost first. If any row costs at least two, the first crossing occurs in at most $d$ selected slots. Indeed, if it is not the first row, the preceding cost is at least the new number of rows. Thus the original counting filter already excludes that component. When all occupied rows cost one, the signed capacity equals the total cost by the column argument in [Rare](Rare.md), so the new cutoff excludes it. The passage to bounded algebras uses only a width-one filter before the finite cell step. This proves sufficiency also for $d=1$.

## 2. No smaller width works

Let $D=M-1$ and suppose $D\ge1$. Then $b<1/D$. Use just the scalar local algebra, so filters are linear combinations of permutations, allowing random lists. Take a mixture of two invariant laws on $N$ tracks.

* With weight $1-w$ launch independent maximally mixed $D$-level carriers.
* With weight $w>0$ use the sign character on every permutation. This is also realized by the completely antisymmetric state on $N$ levels.

The second law assigns weight one to $P_{d+1}$, impossible for any $d$-level model. Thus the mixture violates the target conclusion for any positive $w$.

For a filter of width $m\le D$ denote its single success on the first law by $u$ and on the sign law by $v$. Because the input is maximally mixed and permutations commute with every simultaneous unitary, each reduced output of the first law is scalar. Its double success is $u^2$ and swap numerator $u^2/D$. In the sign law the filter acts by scalars on the sign representation, so the corresponding numbers are $v^2$ and $-v^2$. On the first law the alternating subspace of the block alone contributes
$$
 A_m v,\qquad A_m=\binom Dm/D^m
$$
to $u$, hence $u\ge A_m v$. The sequence $A_m$ decreases to $A_D=D^{-D}$. Equality in the estimate is attained by choosing just the alternating projection on the block. Therefore, when $N\ge2D$, the **exact minimum** over all these filters is
$$
 q_{\min}=\frac{(1-w)A_D^2/D-w}{(1-w)A_D^2+w}.
$$
For smaller supplies the same expression is a lower bound, since some widths are unavailable. In particular any

```math
 0<w\le \frac{(1/D-b)A_D^2}{1+b+(1/D-b)A_D^2}
```

passes every available test of width at most $D$. This includes all possible disjoint tests if $`d<N<2M`$. If $M=1$ there is no positive smaller width and without any tests the sign character on $N\ge2$ is already a counterexample. This proves sharpness.

For $b=0.249$, tests on four tracks per block can miss a sign admixture of roughly $1.22\cdot10^{-8}$ at the boundary. The jump in required width is exact even though the hidden component can be extremely small. At $b=0.25$ no such positive admixture into the four-level maximally mixed reference passes.

## 3. What a slightly lower reading still bounds

For contractions $B,C$, suppose instead the signal is at least $a-\epsilon$ in the mixed test of section 1. Then at each measured $t>0$
$$
 (1+a)e\le \epsilon s+\frac{\epsilon p+(1-a+\epsilon)rt^2}{2t}.
$$
With all positive $t$ allowed, replace the last term by $\sqrt{\epsilon p(1-a+\epsilon)r}$ by minimization, including limits at zero or infinity. A single measurement can use $p,s,r\le1$ and $t=\sqrt{\epsilon/(1-a+\epsilon)}$ for $\epsilon>0$. If double $V$ success is zero, the optimized residual is only $\epsilon s$. A noisy floor bounds the weight of the forbidden sign on **each tested history**. This estimate alone gives no uniform distance to a small-dimensional representation for an unrestricted alphabet.
