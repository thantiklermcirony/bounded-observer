# How much of the past must survive?

**Daniel John Murray · Bounded Observer R535 · Mathematical draft for review**  
[Lean components](Tag.lean) · [Counting and circuit checks](tags.py) · [Transcript](tags.txt)

A writer sees two digits, sends one bit, then a reader has to give back one of the two digits. A device allowed to rewrite its memory after learning the question can create a misleading return signal. What is the smallest protected record that prevents this in the comparison of R534?

There are 256 deterministic programmes in one round. **Twelve distinguishable records suffice. Eleven cannot protect the exact ceiling**, even if one uses overlapping pure quantum states to store the record. For several rounds, the time at which the observer writes matters dramatically.

## 1. What is being protected

A question bank $z$ is a complete list of input and probe pairs. Its positive reference weights $\mu_z$ sum to one. A programme $t$ is a deterministic causal tree. Each round can depend on all earlier questions and responses. At each node the writer chooses one bit for each of four inputs. The reader gives an answer for each message and probe. No other live route is permitted. Include all prior correlated information in the initial label. For every possible $z,t$ specify a score amplitude $0\le g_{zt}\le1$. The R534 ceiling with perfect undo is

$$
B=\max_t\sum_z\mu_z g_{zt}^2.
$$

The launch can be any superposition of orthogonal labels $z,t$, with amplitudes $x_{zt}$ of total squared norm one. Arbitrary extra work can be included by adding copies of a programme. There is no requirement that $z$ have marginal $\mu$ at launch. The final comparison projects the arms onto the vector with components $\sqrt{\mu_z}$.

Suppose a protected register retains a unit vector $e_{zt}$, called a tag. The gain is applied with programme labels still orthogonal. After scoring, on each arm let an arbitrary contraction $V_z$ act on **all** unprotected work, with a common output space, without changing the tag or mixing arms. No inverse is required. The unnormalized accepted history is

```math
Ax=\sum_{z,t}\sqrt{\mu_z}\,g_{zt} x_{zt} (V_z|t\rangle)\otimes e_{zt}.
```

Additional passive systems are harmless. For a return with discarded records keep them in the output of the contraction. The comparison counts absolute probability $`\|Ax\|^2`$. Soundness means it never exceeds $B$. A protected register can destroy all interference by recording the question itself. To exclude such vacuous protection we specify which optimal programmes must remain capable of reaching $B$ when used alone. No claim is made about a storage price without this specification.

**What the hardware must supply.** One implementation accepts an explicit eight-bit rule at each node, writes the index of its designated six-hit cover, and executes that very rule. A fixed finite lookup on a computational basis can be performed coherently into a clean register. This requires a trusted interface, available blank levels, isolation of the register and a faithful score. It does not read an unknown machine's private algorithm. A machine allowed to declare any rule and execute another can write a constant record and defeat the test. For a clean two-level implementation any record that is constant on all banks leaves the R534 signal unchanged. Requiring an opaque quantum device to supply a classical counterfactual table would change the experiment.

## 2. A criterion for ordinary records

Group components by an orthogonal tag $l$. Put $h_{zl}=\max_{t:e_{zt}=l}g_{zt}$, with zero for no entries. The exact worst return, taking the supremum over launches and contractions, is

$$
\boxed{\quad\max_l\sum_z\mu_z h_{zl}^2.\quad}
$$

In each sector, the contribution of arm $z$ has norm at most $\sqrt{\mu_z}h_{zl}r_{lz}$ where $r_{lz}^2$ is the incoming mass in that sector and arm. Orthogonality before the contraction is essential. Sum amplitudes over arms using the triangle inequality and Cauchy–Schwarz. Then sum squared norms over sectors. [Tag.protectedReturn](Tag.lean) verifies this upper step. For equality choose one maximizing sector, one maximizing programme in it for each available arm, and rotate its work to a common output. Take amplitudes proportional to $\sqrt{\mu_z}h_{zl}$, using any launch if all gains vanish.

Consequently two optimal profiles that differ anywhere cannot use the same fixed ordinary record. Their pointwise maximum would increase the mean. The next argument shows what replaces this rule for nonorthogonal tags.

## 3. Why overlapping records fail at exact equality

**Theorem.** For any selected family of optimal programmes with pairwise distinct squared gain profiles, soundness and preservation of each selected optimum require at least as many dimensions of protected pure records as there are members of the family. Preservation means that for each member there is a launch supported on that programme alone and a choice of allowed contractions attaining $B$.

First, for one programme the triangle and Cauchy–Schwarz bounds give

```math
\|Ax\|\le\sum_z\sqrt{\mu_z}g_{zt}|x_{zt}|\le\sqrt B .
```

At equality, amplitudes have absolute values proportional to $\sqrt{\mu_z}g_{zt}$. The output simple tensors at every positive gain must be parallel. In particular $e_{zt}$ has a single direction $e_t$ on that support. The phases can be absorbed into the controlled work operations. Tags at zero gain have no effect. This proves the reduction even for tags varying with the question. A tag fixed in advance for an optimal programme automatically permits equality.

Now take two programmes $s,t$ and choose phases so $w=|\langle e_s,e_t\rangle|$ is their real overlap. Test the adjoint of $A$ on the unit output

$$
y=(|s\rangle e_s+|t\rangle e_t)/\sqrt2 .
$$

Restrict the input to these two programmes. Identity work operations give $`\|A^\dagger y\|^2=B`$ on this restriction. At a question where the squared gains differ, order them $a>b\ge0$. Rotate just these two work directions into $(1,r)$ and $(-r,1)$, respectively, divided by $\sqrt{1+r^2}$. The change in the squared adjoint norm on this question is

$$
\frac{\mu_z}{2(1+r^2)}
\left[a(1+rw)^2+b(1-rw)^2-(a+b)(1+r^2)\right]
=\frac{\mu_z}{2(1+r^2)}
\left[2(a-b)wr-(a+b)(1-w^2)r^2\right].
$$

Choosing $r=(a-b)w/(a+b)$ makes this positive whenever $w>0$. This gives an actual violating launch by normalizing the restricted adjoint vector. No unphysical inverse is needed to realize the rotation. Therefore the selected records must be pairwise orthogonal. [Tag.profitable, Tag.minimum and Tag.sequenceFloor](Tag.lean) check the scalar inequality, the implication for inner products and the rank bound from the two-mode constraints. The operator construction and the equality reduction are paper arguments.

**A quantitative caution.** For $w=1/11$ the chosen rotations on the least favourable single-round pair guarantee at least $0.8907525$, only slightly above $0.890625$. Violating the exact ceiling need not erase the experimental separation. The lower bound here is for exact soundness. The orthogonality phenomenon has a structural precedent in [Nielsen and Chuang on programmable gate arrays](https://arxiv.org/abs/quant-ph/9703032). Here the programmes give ordinary score profiles, and the tag never drives a gate. No priority claim is made.

## 4. Twelve records and the geometry of the game

For one trial, encode the input row and requested digit as $z=2i+j$ in lexicographic order, starting from zero. Use reference weights $1/8$. Each programme misses at least two questions. The twelve possible miss pairs of the best rules are

~~~
02   06   07   15   16   17   24   25   34   35   37   46
~~~

Every one of the 256 programmes misses **both** questions in at least one of these pairs. This stronger fact was checked by exact enumeration, including the 88 distinct hit profiles. Assign each programme the first contained pair. Its hits are a subset of the other six questions. For hit gain one and miss gain $3/4$ the ordinary record criterion gives exactly $B=57/64$. The necessity theorem applied to the twelve different optimal profiles proves minimality. A pair of optimal programmes assigned the **same** tag permits return at least $(7+(3/4)^2)/8=121/128$, above the clean $18769/20736$. If their lost pairs are disjoint it permits certainty.

These are the same twelve pairs that determine the equal comparison in R534 and detect a missing calibration direction in [Dagger](Dagger.md). Here they describe how much of a programme's identity needs to persist. The relation is derived from a finite response task. No dimension of ambient space is inferred.

## 5. Write during the experiment or commit at the start?

Let $n\ge1$ and use a nonconstant nondecreasing gain $g(k)\in[0,1]$ on the total number $k$ of hits. The reference bank is uniform over $8^n$ histories. A rule choosing its current strategy using earlier results has conditional success at most $3/4$ in this reference average. Backward induction then gives $B=\mathbb E[g(K)^2]$ with $K$ binomial of parameters $n,3/4$. Every tree using a six-hit rule at every step attains this value under perfect undo.

**Record each rule as it is used.** Write one of the twelve covering pairs just before each current question. For a given sequence of pairs the score on each bank is bounded by that for the corresponding fixed sequence of six-hit rules. Section 2 proves soundness for arbitrary feedback. Each fixed sequence reaches its original ceiling, since all its banks leave a constant tag. Different fixed sequences have different profiles. To see this, condition on any one of the questions, integrating over all others. The conditional mean squared gain increases strictly on a hit, because the remaining binomial has full support and at least one adjacent gain increases. The profile therefore reveals the optimal mask at every position. Section 3 gives the **sharp dimension $12^n$**, even for arbitrary pure tags preserving these fixed optima.

**Commit one tag to the entire tree in advance.** It must stay fixed across banks, so it preserves every optimal tree used alone. Replace each local rule by its cover at every prefix of the question bank, following the original implicit answer history in choosing that rule. This gives pointwise domination. Give each distinct covered score profile one tag. Every covered profile is optimal. Sections 2 and 3 prove the sharp dimension equals the number of such profiles.

At a prefix with $k$ hits and $m$ rounds remaining the suffix score is constant if $g(k)=g(k+m)$. Otherwise the conditional means of the hit and miss children differ strictly, revealing the current mask. All six hit subtrees and both miss subtrees can be specified independently. Thus the base-twelve logarithm of the number of profiles obeys

```math
E(m,k)=\begin{cases}
0 & g(k)=g(k+m),\\
1+6E(m-1,k+1)+2E(m-1,k) & \text{otherwise}.
\end{cases}
```

The upfront protected dimension is $12^{E(n,0)}$. Equivalently, sum $\binom{r}{k}6^k2^{r-k}$ over depths $`0\le r<n`$ and $0\le k\le r$ where $`g(k)<g(k+n-r)`$. These are exactly the prefixes where a decision can still change the score. This dimension is also necessary with general tags if all optimal covered feedback trees must individually remain able to attain the ceiling. When there is only one fixed policy the counting problem changes.

| Comparison | Protected levels written as needed | Protected levels fixed at start |
|---|---:|---:|
| One trial | 12 | 12 |
| At least one hit in two trials | 144 | 1,728 |
| Two hits in two trials | 144 | 35,831,808 |

In the R534 optimized 998-round example, gain increases strictly through hit count 782 and stays one thereafter. The [check](tags.py) independently recomputes that pivot, the 1% ceiling and the ideal power above 95%. Storing the sequence requires $\lceil998\log_2 12\rceil=3578$ binary digits under optimal packing. The upfront choice requires **between $10^{900}$ and $10^{901}$ binary digits**. That figure prices exact discrimination between arbitrary counterfactual trees, including differences on vanishingly rare banks. The figures concern the protected register alone. They exclude storage of the strategy itself, the question bank and all other work. A device with a small preset family of programmes, or an error allowance, can have very different costs.

**The price of writing later.** It protects the ceiling against all feedback trees but can suppress interference for an individual adaptive policy. For example, if the second mask distinguishes two groups of first questions, that extra record splits the pure return. The two budgets therefore answer different physical requirements. Recording every prior question would suppress returns even more, without preserving the fixed optima. None of these calculations proves that an isolated record exists in a particular device, that it is free to create, or that the universe chooses a particular memory size.
