# What if the memory is entangled from end to end?

[Main theorem](Main.md) · [Finite arithmetic](guard.py) · [Results](guard.txt) · [Lean](Speed.lean)

For circuits we can improve the main result. Some sites in a region reached by a gate are uniform inputs. We must count the memory actually there. Further, the same piece of memory should never be given to two tests if we want a probability bound **conditional on earlier readings**.

## Protecting the inputs

With $t$ layers form $K=\lfloor N/(b+2t)\rfloor$ consecutive groups of $b+2t$ ports each. Each region is the smallest interval from its first to its last port. Read only the middle $b$ outputs in each group. Each side has $t$ additional port sites, so the backwards support of the middle event projector stays inside its own region. The regions are disjoint. Write $m_j$ for the private **dimension** of region $j$.

For any previous record of positive probability on the other middle outputs and any set $E$ of words on the current middle outputs,

```math
 \Pr(Y_j\in E\mid\text{previous record})\le |E|\,m_j/d^b .
```

Indeed all the pulled-back record projectors have disjoint supports. Form the conditional launch state by applying the projectors for the previous record and normalizing. This does not touch the current region's input ports. They are still independently maximally mixed and independent of all remaining systems. The current private state may change arbitrarily. Its largest eigenvalue is still at most one. The normalized rank argument in [Boundary](Boundary.md) inside that region now gives the bound. Coarsening the previous records preserves it. No sequential feedback is required in the device. These are conditional probabilities of simultaneous outputs.

## A stronger asymptotic rate for circuits

If $\limsup t_N/\log N\le\tau<\infty$, a necessary condition for error bounded away from one is

```math
 \liminf R_N\ \ge\ R_*=\max_v\frac{L(v)}{1+2\tau I(v)}.
```

Use the laws and natural logarithms of [the main paper](Main.md). Below that rate on a subsequence with a strict gap the error tends to one along that subsequence.

To see this take $R'$ strictly between the subsequence rate bound and the displayed maximum. Choose $v$ and $c$ such that $cI(v)<1$ and $c(L(v)-R')>2\tau R'$. For $b=\lfloor c\log N\rfloor$, at least a positive fraction of the regions cost at most $(b+2t_N)R'$ in log dimension, since their total cost is at most $NR_N$. The ratio of the actual event bound to the ideal type mass in the main proof is now at most $`\exp\{2t_N R'-b(L(v_b)-R')\}`$, which vanishes. The ideal number of successes still diverges. This proves the claim.

For $\tau>0$ and nonuniform $p$ on the whole alphabet in the sense $p\ne(1/d,\ldots,1/d)$, $`R_*`$ is the unique positive solution of

```math
 R_* = D_{1+1/(2\tau R_*)}(p).
```

Indeed $\max_v[L(v)-2\tau R I(v)]-R$ is continuous, strictly decreasing and zero exactly at the maximum ratio. The variational calculation gives the formula. For the uniform law set $`R_*=0`$. At $\tau=0$ recover $D_\infty$. This is at least as strong as charging $2t_N\log q$ indiscriminately since $`R_*\le\log d\le\log q`$.

## Exact answer for a relaxation with conditional caps

Allow any classical law whose next-word probabilities, conditional on any positive history, are at most $c_j=\min(1,m_j/d^b)$ per word. Retain the independent target with full-support block law $P=p^{\otimes b}$. Define

```math
 U_j(y)=\min\{c_j,\gamma_j P(y)\},\qquad \sum_y U_j(y)=1.
```

A finite scale exists since $d^b c_j\ge1$. Any such scale gives the same vector. The closest law in total variation in this larger class is achieved by the product of the $U_j$.

**Proof.** For the score $S_j(y)=\log(P(y)/U_j(y))$ the lowest possible value is at least $-\log\gamma_j$. Any upper level set excluding a lowest-score word consists only of saturated entries, each already carrying $c_j$ under $U_j$. Therefore the conditional score is stochastically dominated by its distribution under $U_j$. Coupling one step at a time with independent uniforms and the respective conditional quantiles gives dominance for the sum of scores. Within equal scores one may draw the original word from its conditional law. This preserves the complete history.

The event $\sum_j S_j>0$ attains the total variation distance between the ideal product and the product of the $U_j$, since there the first density exceeds the second. Every allowed history-dependent law gives this event probability at most the product of the $U_j$ does. The product is feasible, proving the assertion. The quantum device need not realize it. The four-letter example in [the code](guard.py) checks a finite grid with feedback, finding maximal overlap $239/256$ in two blocks.

## A small exact certificate for a large separation

Let $d=q=2$, high probability $3/4$, $N=100000$, $n\le20000$ private qubits, $t=2$, $b=13$. There are $K=5882$ regions. Write $h_j=\log_2 m_j$, now in **qubits**. In each region with $h=0,1,2,3,4$ record whether at least $k=9,10,10,11,12$ of the 13 answers are high, respectively. Ignore more expensive regions. For the chosen event the conditional actual probability $x$ and the ideal probability $s$ satisfy
$$
 x\le r=2^{h-13}\sum_{i=k}^{13}\binom{13}i,\qquad
 s=4^{-13}\sum_{i=k}^{13}\binom{13}i3^i .
$$
In all five cases $`r<s`$. The binary affinity $F(x,s)=\sqrt{xs}+\sqrt{(1-x)(1-s)}$ increases up to $x=s$, so it is at most $F(r,s)$. Here is the complete set of local inequalities. Decimal losses are rounded down.

| Private qubits | Minimum highs | Loss $1-F(r,s)$ at least | Required loss |
|---:|---:|---:|---:|
| 0 | 9 | 0.25197771 | 0.13250 |
| 1 | 10 | 0.15348520 | 0.10425 |
| 2 | 10 | 0.08936857 | 0.07600 |
| 3 | 11 | 0.04775308 | 0.04775 |
| 4 | 12 | 0.01950176 | 0.01950 |

Thus the conditional loss is at least $a-c h$ with $a=53/400$, $c=113/4000$. For $h\ge5$ this is nonpositive and no measurement is needed. [Lean](Speed.lean) checks each inequality by rational tangents given the probability formulas, then checks the sum given the block count and total budget. [Python](guard.py) computes the fractions from the binomial sums and certifies the square roots from above by integer arithmetic.

The affinity of two distributions is the sum of square roots of their pointwise products. Sum over the last binary reading first. For each preceding history, the conditional affinity is at most $1-a+c h_j\le\exp(-a+c h_j)$. Zero-mass histories contribute zero. Repeat to the first reading. Coarsening can only increase overlap, and pointwise minima are bounded by geometric means. Hence

```math
 1-{\rm TV}\le\exp\{-Ka+c\sum_j h_j\}\le \exp(-42873/200)=\exp(-214.365).
```

This holds for every fixed layout with the given budget. It does not require one common test that works without knowing the layout. One implementable test for known $h_j$ compares the ideal binary product to the binary product of the caps $r_j$ on retained regions. The likelihood-ratio event is increasing in each hit, so its actual probability is at most its probability under the cap product by conditional dominance. Its sum of the two error probabilities is bounded by the same affinity estimate.

The [other finite cases](guard.txt) include $N=10000$, $n\le2000$, depth five and overlap at most $\exp(-8.61712)$. The coefficients and thresholds were selected analytically and by numerical search, then checked with rational arithmetic. These are mathematical limits on the stated devices. No apparatus or human data were used.
