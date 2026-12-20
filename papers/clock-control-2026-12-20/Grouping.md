# Would grouping records remove a one-tick delay?

**Resolution supplement to [the moving boundary study](FRONTS.md)** · [Exact check](grouping.py) · [Results](grouping.txt)

Consider a single unwrapped prepared jump in the integer layer label $r$. Choose the phase so the second plateau starts at $r=0$. This can also be tested on periodic bands whose other jump lies beyond every window used below. Microscopic histories are the synchronized two-copy ones. The right and left plateaus and the transition can each be read without a geometric distance.

After subtracting the calibrated uniform law at each site, let $D(r)$ be one entry of the residual. Finite windows force $D=0$ outside a finite strip. For fading memory $D$ tends to zero on both ends. Conservation alone allows nonzero $D$ tangent to a front.

**A sufficient extra premise.** Take one fixed grouping factor $q\ge2$. Require that the same response on the grouped aligned step, in the same calibrated units, agree with the mean of the $q$ fine readings in each layer. The grouped step has the same plateau labels and the same jump index. With a scale-independent rule on these profiles the residual must satisfy

$$
D(r)=q^{-1}\sum_{j=0}^{q-1}D(qr+j) .
$$

Iterate $n$ times. The right side becomes the mean on $q^n$ consecutive layers starting at $q^n r$. For any fixed $r$ it goes to zero because the residual tends to zero at both ends. More explicitly, after any finite strip has been removed its complement contributes at most the tail supremum. The strip itself contributes at most its fixed total absolute residual divided by $q^n$. Hence $D(r)=0$ everywhere on a single front. This works for every measured component and allows nonlinear response rules.

**A finite test.** For residual supported on at most $W$ layers, let $B$ be its maximum magnitude. If the grouping discrepancy is at most $\delta$ for every layer, iterating the averaging inequality gives

$$
B\le n\delta+Wq^{-n}B .
$$

Choose the least positive $n$ with $q^n\ge2W$. Then $B\le 2n\delta$. For a strip within $[-R,R]$ and a finite test, the recursion from that strip uses only descendant positions between $-q^n R$ and $q^n(R+1)-1$. Keep the opposite front farther away than this interval plus the window. Finer and coarser data have to come from identical preparations at the stated resolution. A physical clock mismatch must be checked separately.

**Sharp bound for a known radius.** If the residual is supported in $[-R,R-1]$ for $R\ge1$, put $`A D(r)=q^{-1}\sum_{j<q,\ j\ge0}D(qr+j)`$ and $b=D-AD$. The averaging operation maps the support interval into itself, so $b$ has the same support bound. Iterating gives $D=\sum_{n\ge0}A^n b$ since $A^n D$ tends to zero. Every descendant block lies entirely on one side of the jump. It intersects the supported part on that side in at most $\min(q^n,R)$ places. For $`q^m\le R<q^{m+1}`$,

```math
\|D\|_\infty\le \|b\|_\infty\sum_{n\ge0}\min(1,R/q^n)
=\|b\|_\infty\left(m+1+\frac{R}{(q-1)q^m}\right).
```

Take $b=1$ on $0,\ldots,R-1$ and zero elsewhere. The series converges uniformly and gives a residual supported on this same interval. At layer zero each term attains its bound. Thus the constant is sharp for the stated scalar inequality. The [rational check](grouping.py) constructs 903 extremal examples for factors 2 through 8 and radii 1 through 129. Grouping pairs with $R=8$ allows up to five times the grouping error. This computation specifies no physical averaging apparatus.

**Why it is a real premise.** A one-tick delay across a unit step has residual $-1$ at layer 0 and zero elsewhere. The grouped residual at the crossing is $-1/q$. Its discrepancy is $1-1/q$. Both delayed and immediate rules are conserved and reversible as shifts of histories. They therefore prove that conservation and reversibility alone cannot justify grouping. A delay set by a physical time can span different numbers of ticks at different resolutions. A measurement apparatus may also reset, alias a moving boundary or keep a running maximum instead of a mean.

**Check of the existing definition.** In [Edges.reads and Edges.doubt](../from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean), the average is over outcomes at one place and for one mover. That sum does not identify a grouped mean across several layers with a separate coarser measurement. The two timing constructions still pass the conservation test. The missing assumption is a physical identification across resolutions. Agreement about which events occurred does not imply the displayed equality. The result is specific to isolated steps and leaves general fields, scale selection, clock synchronization and the connection to physical geometry open.

## Where an average follows from the observer premises

The [October readout assumptions](../library-2026-10-12/papers/paper1.md) include additive collection of independent raw records and a positive linear normalizer. For pooled records of amounts $m_j>0$ with the same calibrated linear count, the resulting reading is $\sum_j m_j y_j/\sum_j m_j$. If all amounts are equal at rest and all rest readings agree, even the first variation is the arithmetic mean of the separate variations. The derivatives of the normalized weights sum to zero.

For the released logarithmic clock, choose a layer uniformly and retain the layer label alongside the outcome. The joint probability is $p_{j,i}/q$. Substituting this and the reference probabilities into the clock adds the constant $\log q$ to the mean of the individual clocks. Its first change is exactly the mean. Dropping the label before evaluating the logarithm is a different experiment.

These protocols pool fine records. Neither protocol guarantees that a new coarse preparation measures that same quantity. See [the finite transport obstruction](RESOLUTION.md) and [grouping a conserved table](Coarse.md).
