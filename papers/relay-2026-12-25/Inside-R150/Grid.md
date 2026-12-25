# How many pulse comparisons expose a moving laboratory?

[Main study](README.md) · [Scope](Checks.md)

**R150 · Conditional derivation [D] · Finite records**

[Exact checks](grid.py) · [Transcript](grid.txt)

A laboratory in motion can assign different gains to different parts of its clock. Can those choices make three distinct pulse speeds agree between the laboratories? In a two-by-three example, checking four carefully chosen pulses forces at least one reading to miss its assigned slope by **100% or more**. The percentage refers to a ratio of coordinate increments. It is not a fractional speed error.

## 1. Which coincidences are needed?

Let both laboratories use the same endpoint speeds $`c_L<0<c_R`$ and test the same assigned interior speed $`c_L<c<c_R`$. Use

$$
u=x-c_Lt,\qquad v=c_Rt-x,\qquad
s=\frac{c_R-c}{c-c_L},\qquad s_0=-\frac{c_R}{c_L}.
$$

Use the corresponding primed coordinates for B. An endpoint pulse at speed $c_L$ keeps $u$ fixed. If the same pulse connects the same marked events for B with that assigned speed, their $u'$ values coincide. The other endpoint does the same for $v'$. Require enough such links to connect each tested column and each tested row, and consistent time order along them. On these vertices the labels therefore separate as $u'=f(u)$ and $v'=g(v)$ with increasing maps. Only the tested coincidences are used. Missing links, inconsistent clocks or changing pulse identifications invalidate this step.

Compare two events on B's rest trajectory. A assigns them $(0,0)$ and $(n\delta,ms\delta)$ for positive integers $n,m$ and $\delta>0$. Their B increments $U',V'$ satisfy $V'=s_0U'$. On the rectangle take horizontal steps $\delta$ and vertical steps $s\delta$. Write $a_i>0$ for B's horizontal increments, $b_j>0$ for the vertical ones, so $\sum_i a_i=U'$ and $\sum_j b_j=V'$. Test a subset $E$ of the $nm$ rising cell diagonals. Each is an interior pulse for A. Its relative slope in B is

$$
R_{ij}=\frac{b_j}{s a_i},\qquad D=\max_{(i,j)\in E}|R_{ij}-1|.
$$

Agreement means $R_{ij}=1$. The budget counts interior diagonal tests only. The endpoint links, identification of the two rest events, and preparation and readout of the pulses are additional requirements.

## 2. The sharp bound

Suppose there are nonnegative weights on the tested cells, with row sums $1/n$ and column sums $1/m$ in the index order $(i,j)$. They need not be physical sampling probabilities. Since the weighted sum of $a_i R_{ij}$ is $V'/(ms)$ and that of $a_i$ is $U'/n$, a positive weighted mean of the tested ratios equals

$$
Q=\frac{nV'}{msU'}=\frac{n s_0}{ms}.
$$

Consequently $D\ge |Q-1|$. The least possible $D$ over all positive gains with the stated totals is **exactly** $|Q-1|$. Uniform increments attain it on every cell. This extremizer is compatible even with an exactly straight trajectory between the two events. If $r=ms/n$ and A sees B move at constant speed $w$, then $r=(c_R-w)/(w-c_L)$. Thus $Q=s_0/r$ and exact agreement here forces $w=0$. For arbitrary motion only the displacement of the marked interval is tested.

**Why the weights matter.** With only the two marked events constraining the totals and $Q\ne1$, the sharp bound survives precisely on supports admitting such weights. To see necessity, if a set of rows $S$ has neighbours $N$ with $|N|/m<|S|/n$, let

$$
p_i=1_S(i)-|S|/n,\qquad q_j=1_N(j)-|N|/m .
$$

Both lists sum to zero and $q_j>p_i$ on every tested cell. Multiply the uniform increments by $1+\epsilon p_i$ and $1+\epsilon q_j$, respectively. For small positive $\epsilon$ every ratio increases, helping when $Q<1$. Small negative $\epsilon$ helps when $Q>1$. All increments remain positive and the totals stay fixed. The worst error strictly improves. Extra intermediate trajectory markers could prevent this perturbation.

If no such deficit occurs, weights exist. Give each row $m$ identical copies and each column $n$ copies and allow matches only on tested pairs. Any subset of row copies touches at least its own size in column copies by the assumed inequalities. For completeness, if a largest matching left a row copy unused, follow alternating paths from it, using unmatched links out and matched links back. Reaching an unused column copy would enlarge the matching. Otherwise every reached column copy has a distinct reached matched row copy, in addition to the initial unused one. The reached row copies would have too few neighbours. Thus a full matching exists. Divide the pair counts by $nm$.

## 3. Minimum number and what it certifies

To force just the exact aggregate identity $V'/m=sU'/n$ whenever all tested ratios equal one, view the support as a bipartite graph on the $n+m$ increment labels. Within each connected component all values $a_i,b_j/s$ are equal. The aggregate identity holds for arbitrary positive component values precisely if every component contains equal fractions of the two sets of labels. Include isolated vertices. They fail this condition. Exact aggregate agreement is weaker than the sharp quantitative bound. For instance, a connected three-by-three graph with two rows linked only to the first column and the third row linked to every column has exact agreement but a neighbour deficit.

Let $d=\gcd(n,m)$. Each balanced component needs at least $n/d$ rows and $m/d$ columns. There can be at most $d$ components, requiring at least **$n+m-d$** edges. This minimum certifies even the sharp bound. Partition the unit interval into $n$ equal parts and again into $m$ equal parts. Use each positive intersection length as a cell weight. The two subdivisions share $d-1$ interior cuts, so their union gives exactly $n+m-d$ positive pieces. The interval is a counting device. No spatial metric is used in this construction.

The minimum for rejecting a chosen drift can be smaller than the minimum for enforcing the aggregate identity. Additional rest markers or clock constraints also change the counting problem.

## 4. Four pulses and a smaller test

Take $c_L=-4/3$, $c_R=4/3$, $c=2/3$, $n=2$, $m=3$ and $\delta=1$. Then $s=1/3$, $s_0=1$ and A's rest-event coordinates for B differ by $(2,1)$. The implied speed is $4/9$. The nonzero weights in sixths are

| Horizontal increment | First vertical | Second vertical | Third vertical |
|---|---:|---:|---:|
| First | 2 | 1 | 0 |
| Second | 0 | 1 | 2 |

The mean ratio $Q=2$ forces at least one tested ratio to reach 2. No increasing regraduation can reduce the largest proportional error below one.

For this particular drift the three cells $(1,1),(1,2),(2,3)$ suffice to disprove perfect agreement. Indeed

$$
3(a_1+a_2)=\sum_j b_j/s\le (1+D)(2a_1+a_2),
$$

so $D>1/2$. The bound is an infimum. Let $a_1=k,a_2=1$ and give all three tested cells the common ratio $3(k+1)/(2k+1)$. As $k$ grows their errors tend to $1/2$. These three tests do not force agreement of the aggregate for arbitrary clocks.

## 5. When the grid does not fit

Suppose the trajectory slope $r>0$ has $r/s$ irrational. Use the same horizontal extent $n\delta$ and vertical counts $m_-=\lfloor nr/s\rfloor$, $m_+=m_-+1$, choosing $n$ large enough that $m_->0$. Compare the final rest event to both bracketing vertices on the same column, requiring observed endpoint links and strict order. The two B vertical totals then satisfy

```math
V'_-<s_0 U'<V'_+ .
```

For $`r<s_0`$, use the upper grid with $`m_+s/n<s_0`$. Its overlap test forces $D>ns_0/(m_+s)-1$. For $r>s_0$, use the lower grid with $m_-s/n>s_0$, giving $D>1-ns_0/(m_-s)$. The respective bounds tend to $|s_0/r-1|$. Any nonzero difference can therefore be exposed on some finite grid under the stated availability assumptions. The argument uses order without assuming continuity of either clock. A finite experiment still needs bounds on timing, missed coincidences and slope errors.
