# What does a shared reference cost?

**Daniel John Murray · Bounded Observer R549 · 1 January 2027 · Written result for review**

[Exact checks](reference.py) · [Output](reference.txt)

Suppose two laboratories each have internally consistent records. One also says it can put the same quarter-turn reference in front of any operation the other performs. That offer sounds like a convenience. It can change what counts as a consistent description.

**A single table fits the first laboratory if and only if its records can be extended to include a perfect reference while preserving the weaker mixture rules.** One additional observable detects exactly what that proposal costs. Its departure from the perfect reading bounds the fraction of the table that could still be different. The bound below is sharp.

## 1. What we assume

Use the R548 setting. Paths compose associatively with an identity and an order-reversing involution. Real bag scores $S$ have empty value one, are invariant under reversing all entries, and an idle label multiplies a score by $d\ge2$. Use the R547 comparison of equal-length lists at all orders with their based cycle words. Require for every label $g$ that the average score of $`\{g,g\}`$ and $`\{g,g^*\}`$ is $`S(\{g\})^2`$. This includes composite labels. Write $r(A)=S(A)/d^{|A|}$. List comparisons use $S$.

We rely on the **written** R548 mixture theorem for the following input. The score of a bag is the weighted mean of

```math
 r_t(A)=\mathrm{Re}\,\prod_{g\in A}z_t(g),\qquad
 z_t(g)=d^{-1}\mathrm{Tr}\,T_t(g)
```

for unital star representations $T_t$ of integer size $d$. The real numbers $`a_g=\mathrm{Re}\,z_t(g)`$ are common to all positive-weight components. Distinct real tables have unique weights. One may conjugate the entire representation of each component independently. All the calculations below are conditional on this mixture statement and can also be read directly for finite mixtures satisfying these conditions.

An extension preserves every old score and the old operations and adds a unitary label $q$ with $`q^*q=qq^*=1`$. It includes the joined words $qg$ for every old label and satisfies the same weaker rules on the larger collection. A perfect reference has one observable property,

```math
 r(\{q,q\})=-1 .
```

This is a pair of **separate** loops. A reading of the single joined word $q^2$ would be insufficient.

## 2. Exact equivalence

If one fixed trace model suffices, take the product of the old label monoid with the cyclic group of order four and represent its generator by $iI$. This works even if the old labels were not unitary.

Conversely a unitary normalized trace has modulus at most one. Its square has real part at least minus one. Equality in the average forces equality in every positive-weight term. Thus $z_t(q)=\pm i$ and $T_t(q)=\pm i I$ since equality in the trace bound forces all eigenvalues to coincide. Conjugate each component as needed to make its sign positive. For **every** label $g$,

```math
 \mathrm{Im}\,z_t(g)=-\mathrm{Re}\,z_t(qg)=-a_{qg}.
```

The right side is shared across components. All their complex traces agree in this convention, so all real bag scores come from one fixed table. In fact

```math
 r(A)=\mathrm{Re}\,\prod_{g\in A}(a_g-i a_{qg}).
```

The reference does not establish an absolute imaginary orientation. Reversing the convention everywhere leaves the observations unchanged.

A failure to extend can occur even when two reports agree on every shared label. Take the first laboratory's generator $x$ on $C_4$ to be $i I_2$ or $\mathrm{diag}(i,-i)$ with equal probability, shared within each launch. The single scores of all powers agree. The normalized pair $`\{x,x\}`$ has score $-1/2$. Four copies score $1/2$, whereas the fixed product formula would require $1/4$. In fact the pair already excludes a fixed two-level model here. The reading for $x^2$ forces the two eigenvalues of $x$ to be drawn from $`\{i,-i\}`$, so the only fixed pair scores are zero and minus one. The second laboratory has the perfect reference alone. They agree on the idle label at two levels. Each report satisfies the weaker laws. No common extension under those laws exists. The mixed word $qx$ would expose different real single scores. Simply using a perfect reference in a separate laboratory would not do this.

In both settings of the first laboratory $x^2=-I$, so a check of the joined word $x^2$ alone would falsely certify the proposed reference.

## 3. A sharp price for a nearly perfect reference

Put

```math
 \epsilon=1+r(\{q,q\}),\qquad
 \Delta_d=1-(1-2/d)^2=\frac{4(d-1)}{d^2}.
```

**Theorem.** If $\epsilon<\Delta_d/2$, one real table has weight at least $1-\epsilon/\Delta_d$. This holds also after restricting the table to any subcollection, since restriction may merge components. For each $d\ge2$ and each $\epsilon$ in the stated range equality is attainable.

**Proof of separation.** Orient the components individually so $`b_t=\mathrm{Im}\,z_t(q)\ge0`$. Write $e_t=1+\mathrm{Re}(z_t(q)^2)=1+a_q^2-b_t^2$. Thus $\epsilon=E[e_t]$.

Take two different real component tables. The corresponding representations $U,V$ have the same real trace on every label. As in R548, $U\oplus\bar U$ and $V\oplus\bar V$ therefore have the same complex character and are unitarily equivalent. Here is the needed argument. Equal complex traces preserve Hilbert–Schmidt inner products of images by evaluation on $`g^*h`$. Thus the linear correspondence is well defined on their spans and respects product, star and trace. Each finite-dimensional matrix algebra splits into full matrix blocks. Traces of minimal projections fix their multiplicities.

Consequently the multiplicity of each self-conjugate irreducible in the two original representations agrees. For each nonreal pair of irreducibles of size $h_j$ the total multiplicity $m_j$ is fixed, and the allocation to the first member is an integer $n_{tj}$ between zero and $m_j$. Self-conjugate terms contribute zero imaginary trace. If $u_j$ is the imaginary trace of $q$ on the first member, $|u_j|\le h_j$ and

$$
 db_t=\sum_j(2n_{tj}-m_j)u_j.
$$

Distinct tables differ in at least one allocation even after orienting. For two integers $v,w$ in $[0,m]$, $|v+w-m|\le m-|v-w|$. Hence

$$
 d(b_t+b_s)
 \le 2\sum_j h_j(m_j-|n_{tj}-n_{sj}|)
 \le 2(d-1).
$$

With $0\le b_t,b_s\le1$, the maximum sum of their squares under this bound is $1+(1-2/d)^2$, by moving mass to the larger entry until it reaches one or the other vanishes. Hence $e_t+e_s\ge\Delta_d$.

**From separation to weight.** Pick a component with minimum defect $e_0\le\epsilon$. Let $p$ be the weight elsewhere. Then

$$
 \epsilon\ge e_0+p(\Delta_d-2e_0),\qquad
 p\le\frac{\epsilon-e_0}{\Delta_d-2e_0}\le\frac{\epsilon}{\Delta_d}.
$$

The last inequality uses $2\epsilon<\Delta_d$ and $e_0\ge0$. In particular a single actual component predicts **every** normalized bag of unitary labels to absolute error at most $2\epsilon/\Delta_d$, regardless of length, since all these scores are between minus one and one. The dominant table need not be identified by the pair reading alone.

**Sharpness.** Use $C_4$ with generator $q$. With probability $1-p$ take $i I_d$. Otherwise replace exactly one diagonal $i$ by $-i$. Real traces of all powers agree, the two real tables differ, and their defects are zero and $\Delta_d$. Thus $p=\epsilon/\Delta_d$ attains equality. If the reference must be an extra distinct label, use two copies of $C_4$ in direct product with the two generators acting by the same matrix. The restriction to the original generator still attains equality.

At eight levels $\Delta_8=7/16$. A **true** normalized pair reading of $-0.99$ would therefore leave at most $4/175$ of the weight outside a single table. This is an implication for an example value. No instrument has supplied that reading here.

## 4. The first laboratory can set a limit on the second

The observer can test whether a proposed calibration is compatible with the old records using a repeated unitary label $x$. Put $`Y=\{x,x\}`$ and form

$
 V=\tfrac12[r(Y+Y)+r(Y+\bar Y)]-r(Y)^2.
$

By within-component multiplication and joint reversal this is the variance of the component scores $`r_t(Y)=a_x^2-(\mathrm{Im}\,z_t(x))^2`$. These lie in a common interval of length at most one. Thus $0\le V\le1/4$ and

$
 1+r(\{q,q\})\ \ge\ \Delta_d\,\frac{1-\sqrt{1-4V}}{2}.
$

The second assertion is automatic if the defect is at least $\Delta_d/2$. Otherwise at least $1-p$ of the weight is at a single value, with $p=\epsilon/\Delta_d<1/2$. Translate the interval to $[0,1]$. For a fixed remaining distribution the variance is convex in the location of the dominant value, so the maximum occurs at an endpoint. Reflect that endpoint to zero. Now the mean $m$ is at most $p$ and the second moment at most $m$. Thus $V\le m(1-m)\le p(1-p)$, as required.

**Two levels give an exact test.** The equal mixture in section 2 has $V=1/4$. Any reference compatible with this record must satisfy $`r(\{q,q\})\ge-1/2`$. The bound is achieved by letting $q$ act like $x$. More generally for the two-level example with minority weight $p$ in the balanced diagonal setting, $V=p(1-p)$ and the bound is attained for all $0\le p\le1/2$. This gives a continuum of sharp cases.

The first laboratory can therefore rule out some claims about a reference it has never used. The restriction concerns joint use under the same rules. A device elsewhere could still have a perfect stand-alone score.

## 5. What would count as evidence?

Choose the reference independently of the held-out records. Check the actual pair on two separate targets within one launch. Check also the joined words with the same device. If the pair experiment supplies an upper confidence bound on $\epsilon$, use that upper end throughout, with selection and calibration errors included. Do not extrapolate outside the supported hypotheses. For a target upper bound $p_0<1/2$ on the minority weight, require that upper end to be at most $p_0\Delta_d$.

The test cannot turn a finite sample into proof that the comparison rules hold universally. Nor does it explain how a finite observer obtains such an operation. A shared phase reference might be deliberately engineered or might be impossible to use jointly with all the labels of interest. The equivalence locates the assumption in a form where an experiment can challenge it.

*Written mathematics, conditional on the R548 decomposition. The calculation checks finite instances. This is a local draft with no claim of empirical confirmation or priority.*
