# The untested large triple sharpens the score bound

**R335 · Order and mean vectors** · [Guide](README.md) · [Six comparisons](Cycle.md) · [Lean](Anchor.lean) · [Axioms](Anchor-log.txt)

The six mixed settings omit LLL. Yet in a separated quantum realization the three large-setting measurements can be made together. Their comparisons must form a transitive order, with ties allowed. This gives a stricter universal ceiling on the six-setting game,

$$
W=\frac{1+Z-V}2\ \le\ \frac{1073}{1152}-\frac{\tau}{8}-\frac{5S_1}{32}
\ \le\ 0.931424 .
$$

Here $\tau$ is the mean L versus S pair tie probability. $S_1$ and $L_1$ denote mean probabilities of a tie of the lone S or lone L with **exactly one** of the two other sites. A triple tie contributes to neither. In particular $L_1\le2\tau$. The result does not assert attainability.

## The missing order

Use the comparison vectors and assumptions of [the six-cycle argument](Cycle.md), with signs zero for ties. For cyclic $(i,j,k)$ define

$$
U_{ij}=\mathrm{sgn}(L_i-S_j)\psi,\qquad
F_i=\mathrm{sgn}(L_j-L_k)\psi,\qquad
R_i=(U_{ji}-U_{ki})/2 .
$$

For triples of vectors use the average inner product $\langle X,Y\rangle=\frac13\sum_i\langle X_i,Y_i\rangle$, its norm, the vector mean $\bar X=\frac13\sum_i X_i$ and centred entries $`X'_i=X_i-\bar X`$. Thus $`\|X'\|^2=\|X\|^2-\|\bar X\|^2`$. Write $`w^2=\|\bar R\|^2`$.

In the joint setting with lone $S_i$, the signed half-difference defining $R_i$ equals the sign defining $F_i$ on a strict middle hit, half that sign on an exact-one tie involving $S_i$, and zero otherwise. Consequently

```math
\|R\|^2= Z+S_1/4,\qquad \langle F,R\rangle=Z+S_1/2 .
```

In the common large setting, the three cyclic signs have squares summing to three and sum $\pm1$ if distinct. On ties at most two are nonzero. Pointwise and hence on averaging,

```math
\|F\|^2-\frac78\|\bar F\|^2\le\frac{65}{72}.
```

Only joint settings with at most one measurement per site have entered. This use of LLL needs no prescribed distribution there.

Apply $`2\langle x,y\rangle\le k\|x\|^2+\|y\|^2/k`$ with $k=1$ on the centred parts of $F,R$ and $k=1/8$ on their means. Then

```math
2\langle F,R\rangle
\le\|F\|^2-\frac78\|\bar F\|^2+\|R\|^2+7w^2,
\qquad
Z+\frac34S_1\le\frac{65}{72}+7w^2 .
```

## The same mean in the six comparisons

At the large site put $m_i=(U_{ij}+U_{ik})/2$ and $e_i=(U_{ij}-U_{ik})/2$. The same half-difference count and the parallelogram identity give

```math
\|e\|^2=V+L_1/4,\qquad \|m\|^2+\|e\|^2=1-\tau .
```

Now $2R_i=m_j-m_k-e_j-e_k$, so $\bar R=-\bar e$ and $`2R'_i=m_j-m_k+e'_i`$. Let $D_i=m_j-m_k$. Expanding gives $`\|D\|^2=3\|m'\|^2\le3\|m\|^2`$. From $`\|D-7e'\|^2\ge0`$,

```math
7\|R'\|^2\le 2\|D\|^2+14\|e'\|^2 .
```

Substitution yields

$$
7(Z+S_1/4)\le6(1-\tau)+8(V+L_1/4)-7w^2 .
$$

Adding the two inequalities eliminates the mean. Using $L_1\le2\tau$ gives $8(Z-V)\le497/72-2\tau-5S_1/2$, proving the ceiling. The same common binning and limit as in [Cycle](Cycle.md) handle arbitrary real scores.

## A stronger boundary for strict rankings

For strict outcomes the argument also gives a pointwise improvement at high $Z$. Put

$$
w_0=\max\left(0,\frac{Z-\sqrt{8Z(1-Z)}}3\right).
$$

Then

$$
V\ge w_0^2+\frac14
\max\left(0,\sqrt{Z-w_0^2}-\sqrt{3(1-Z)}\right)^2 .
$$

Indeed $`\|F\|=1`$ and $`\|\bar F\|=1/3`$. In the triple space, the constant unit triple with each entry $3\bar F$ has inner product $1/3$ with $F$. Its component perpendicular to $F$ has norm $\sqrt8/3$. Since $R-ZF$ is perpendicular to $F$ with norm $\sqrt{Z(1-Z)}$, the projection of $R$ on this constant unit triple is at least $(Z-\sqrt{8Z(1-Z)})/3$. Hence $w\ge w_0$.

By the centred identity and triangle inequality,

$$
2\sqrt{Z-w^2}\le \sqrt{3(1-V)}+\sqrt{V-w^2}.
$$

Write $u=\sqrt{Z-w^2}$ and $b=\sqrt{V-w^2}$. If $b\ge 2u$ then $2b\ge u-\sqrt{3(1-Z)}$ immediately. Otherwise square $2u-b\le\sqrt{3(1-V)}$ and rearrange to $(u-2b)^2\le3(1-Z)$. This gives the displayed bound with $w$ in place of $w_0$. Its right side increases with $w^2$, as seen by expanding the square where positive. Replacing $w$ by $w_0$ proves the result.

At $Z=1$ this forces $V\ge1/3$. At $Z=0.96$ it forces $V>0.1156$. Below $Z=8/9$ the extra mean term vanishes. The remaining gap to the [Bell-pair construction](BellPair.md) at moderate $Z$ is open.

**Formal scope.** [Anchor.lean](Anchor.lean) proves the pointwise sign bound, the vector estimates and their scalar combination including ties. The assignment of these inner products to quantum statistics and the strict-ranking refinement are written arguments.
