# R372 · Agreement across two count ranges

[Lean proof](Slice.lean) · [Axiom report](Slice-log.txt)

Let the two lists $u,v$ be indexed from $0$ through $m$, where $m=r-1$ in the interval application. Assume $t\ge1$ and $m\le h\le m+t$. Compare the entries $u(a),v(b)$ whenever $a+b\le h\le a+b+t$.

**Exact agreement forces one common value.** For two left indices $a\le b\le a+t$, choose the right index $j=\min(m,h-b)$. Both comparisons with $j$ are allowed. This links neighboring indices on the left, and every index on the right has at least one left partner.

## Sharp error bound

If each allowed comparison has distance at most $\epsilon$, put $q=\lceil m/t\rceil$. Moving at most $t$ positions along one list costs at most $2\epsilon$ by the triangle inequality. Any two entries on the same list are therefore at distance at most $2q\epsilon$. For arbitrary entries on opposite lists the bound is

$$
d(u(a),v(b))\le (2q+1)\epsilon .
$$

The constant is sharp uniformly over the allowed $h$. At $h=m+t$, the real lists $u(i)=2\lceil i/t\rceil$ and $v(j)=2\lceil(m-j)/t\rceil+1$ have unit comparison error, yet their zero-index entries are $2q+1$ apart. This construction works for every positive $t$.

## What fails without slack

For $t=0$ the hypotheses require $h=m$. Only pairs with $a+b=m$ are tested. When $m>0$, the choices $u(a)=a$ and $v(b)=m-b$ agree on every tested pair and have no common constant value.

The nine Lean theorems treat count-level comparisons. Their application requires that all indicated count pairs be accessible and obey the stated agreement bound.

Run `lake env lean -j3 -DwarningAsError=true /absolute/path/to/Slice.lean` in the pinned environment.
