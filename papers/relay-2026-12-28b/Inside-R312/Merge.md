# What does a cell have to remember?

**Daniel John Murray · Bounded Observer · R312 · A conditional classification and a memory bound**

[Experiment](index.html) · [Guide](README.md) · [Light model](Light.md) · [Calculation](group.py) · [Output](group.txt) · [Grouping algebra](Grouping.lean) · [Record algebra](Record.lean)

Suppose two neighbouring regions can tell you how fast their clocks run and how long their rulers are. Can you put the two reports together, discard the original data, and still get the response of a larger region right?

In the fixed lattice model below, **a positive coefficient in the static Einstein ratio is incompatible with a particular kind of two-number summary**. It would leave a measurable trace of which neighbours were grouped first. A third quantity repairs the summary. For one discrete example we can count exactly how many different values the extra record must distinguish.

This is an implication within a model. An elementary cell may have a preferred physical construction. Its energy need not be invariant under arbitrary regrouping of the measurements. This additional requirement is the premise being tested.

## 1. The class of reports

Use the free lattice light calculation in [Light](Light.md), including the same homogeneous subtraction and the same flat electric and magnetic energies. A vertex reports a positive lapse $N$ and length factor $a$. The multiplier of an energy term is the final reported lapse divided by the final reported length. A link combines two vertices. A square face combines two pairs of vertices and then combines the two summaries. Each merge of equal-count blocks uses the same operation

$$
 ((N_1,a),(N_2,b))\longmapsto
 (w(a,b)N_1+[1-w(a,b)]N_2,\ L(a,b)).
$$

Assume $`0<w<1`$, $w(a,b)+w(b,a)=1$, and $w$ is unchanged by common positive rescaling of the lengths. The length mean $L$ is positive, symmetric, homogeneous of degree one and $L(a,a)=a$. Both functions are twice continuously differentiable. Length does not depend on lapse. No other state or access to the discarded cells is allowed.

The lapse assumption is substantial. It says that two independently calibrated changes of clock rate add linearly in the reported clock and a common change is transmitted unchanged. Both rates are measured with the same time unit. A nonlinear clock law, internal phases, a retained response weight, or a fixed preferred pairing could evade this result.

## 2. Two local numbers

Define $r,s$ by

$$
 \log\frac{w(a,b)}{1-w(a,b)}=r\log(a/b)+o(\log^2(a/b)),\qquad
 L(1+x,1-x)=1+(s-1)x^2/2+o(x^2).
$$

The first expansion follows because the log odds are odd in the log ratio. Homogeneity and symmetry give the second. The two derivatives suffice even if neither function is a power law. For example, $w=a^r/(a^r+b^r)$ and the power mean $L=M_s$ have these expansions, using the geometric mean at $s=0$.

For small $P=N-1$ and $Q=1-a$, with means over the vertices of one block, the reported lapse and length through second order are

```math
 N_* =1+\bar P-r\,\mathrm{cov}(P,Q)+o(2),\qquad
 a_* =1-\bar Q+\tfrac{s-1}{2}\mathrm{var}(Q)+o(2).
```

Here $o(2)$ denotes terms smaller than the squared common amplitude as it tends to zero. The formulas follow by Taylor expansion for a pair. They hold for the four vertices too. The inner merges supply the mean of the within-pair covariances, while the outer merge supplies the covariance of the pair means. Their sum is the covariance of all four. The same decomposition holds for variance.

Consequently $`N_*/a_*`$ has exactly the second variation used in [Light §2](Light.md). With $e_\infty>0$ the flat energy per site in the infinite-size limit, the mixed slope is $B=-e_\infty(r+1)/8$ and the squeeze-square slope is $-e_\infty(s+1)/16$. The clock-square slope vanishes. Thus in the sign convention of that calculation

$$
 \beta=8B/e_\infty=-(r+1),\qquad
 \text{required squeeze ratio}\quad\Longleftrightarrow\quad e=s+r+2=0 .
$$

The ratio means the squeeze-square slope equals $-B/2$, including the simultaneous zero case. These are the two scalar controls only. No other component of a gravitational equation is inferred.

## 3. A four-cell test

Give four cells lengths $1+x,1-x,1,1$. Form reports in the orders $A=((1,2),(3,4))$ and $B'=((1,3),(2,4))$. Write $p_j$ for the derivative of the final lapse with respect to the lapse of cell $j$. These are positive weights. Form

```math
 D=\lim_{x\to0}\frac1{x^2}
 \log\frac{(p_1/p_3)_A}{(p_1/p_3)_{B'}}.
```

The same contrast can be read from derivatives of the final clock-to-length ratio because the length cancels within each pair of readings. In tree $B'$ the two leaves are siblings. Their weight ratio is just the odds for the two lengths. In tree $A$ their ratio also depends on the weight assigned to their two parent blocks. For the power weights the quotient inside the logarithm is exactly

$$
 \frac{2 L(1+x,1-x)^r}{(1+x)^r+(1-x)^r}.
$$

For general smooth weights it differs by $o(x^2)$ by the odd log-odds expansion. Expansion of the logarithm gives

$$
 \boxed{D=\tfrac12r(s-r)=-(1+\beta)(\beta+e/2).}
$$

One can use a single clock pattern for the same limiting test. Choose $N_1=1+u$, $N_3=1-u$ and $N_2=N_4=1$, $0<|u|<1$. The two final lapses differ by $u D x^2/4+o(x^2)$ for fixed $u$. Indeed the leaf weights agree through first order across trees, each starts at $1/4$, and the logarithm above picks out four times the difference of their contrasts to second order. When $u$ also scales as $x$, this effect is third order. The quadratic energy calculation alone cannot see the order of merging.

**Test.** If the measured lapse and length are independent of the grouping, $D=0$. At the required ratio this permits only $\beta=0$ or $\beta=-1$. Positive $\beta$ requires $D=-\beta(1+\beta)<0$. With $|D|\le\delta$, $|e|\le\eta$ and $\beta\ge0$ one has

$$
 (1+\beta)(\beta-\eta/2)\le\delta,\qquad \beta\le\delta+\eta/2 .
$$

These are bounds on limiting derivatives. Applying them at a single finite contrast needs a bound on the neglected terms. At $r=-3,s=1$ the mixed coefficient is positive, $\beta=2$, and $D=-6$. Replacing a block by two reported numbers and merging again will therefore change some readings.

## 4. The exact classification

Suppose both reported numbers are unchanged for any pairing of any four cells. Any chosen pair can be made siblings, so the ratio of their final weights must be $R(a,b)=w(a,b)/(1-w(a,b))$. Ratios in a single four-cell experiment must satisfy $R(a,b)R(b,c)=R(a,c)$. Scale invariance gives $R(a,b)=f(a/b)$, with $f$ continuous and multiplicative. Taking logarithms gives a continuous additive function on the line, hence $R=(a/b)^r$.

If $r\ne0$, sum the two sibling weights in each group. Their ratio at the top merge must be the ratio of the sums of the individual powers. Comparing with a second group of two unit lengths gives $2L(a,b)^r=a^r+b^r$. Thus the length mean is $M_r$.

For completeness, when $r=0$ the clock weights are uniform. The length operation must still satisfy

$$
 L(L(a,b),L(c,d))=L(L(a,c),L(b,d)).
$$

Differentiate in $c$ and $d$ at $c=a,d=b$. At equal inputs the first partials are $1/2$ and $L_{22}(h,h)=(s-1)/(4h)$ by the definition of $s$ and homogeneity. The result is $L_{12}=(1-s)L_1L_2/L$. Hence $L^s$ for $s\ne0$, or $\log L$ for $s=0$, has zero mixed partial. It separates as a sum of one-variable functions. Symmetry and the diagonal value give $L=M_s$ globally. Conversely both families regroup exactly by addition of their respective sums.

On the ratio line the only possibilities are therefore $(-1,-1)$ and $(0,-2)$. The former averages the ratio. The latter uses the ordinary average lapse and a negative-power length mean and gives the opposite sign to positive $B$. The global classification requires the grouping law for all inputs. The local obstruction in §3 needs much less.

## 5. What the third record is worth

For power rules with known counts, let a block transmit its weighted lapse $`N_*=\overline{N a^r}/W`$, mean length $`a_*=M_s(a)`$ and **one additional quantity**

$$
 W=\overline{a^r}.
$$

When merging, average $W$, $`WN_*`$ and $`a_*^s`$ by block sizes, using $`\log a_*`$ at $s=0$. Divide the merged second quantity by the first to get the lapse, and undo the length transform. The resulting reports are independent of every subdivision. A single real field suffices. With unrestricted lengths its exact storage may require unbounded precision.

Here is a finite statement with a sharp cost. Choose $r=-3,s=1$, allow exactly three possible lengths $1-x,1,1+x$ for fixed known $`0<x<1`$, and suppose each block count $n$ is known. The two **prescribed** visible numbers are exact. Require a deterministic summary with no access to the originals that supports all later joins with other valid blocks. The smallest possible worst-case number of labels alongside those numbers is

$$
 \boxed{\lfloor n/2\rfloor+1.}
$$

**Necessity.** Take $j$ matched pairs of a long and a short cell, with all remaining cells ordinary and all lapses one. Every block has mean length and weighted lapse both exactly one. Put

$$
 \alpha=\big[(1-x)^{-3}+(1+x)^{-3}-2\big]/n>0.
$$

Strict convexity gives the sign. The hidden weight is $W_j=1+j\alpha$. Join each candidate to the same second block of $n$ unit lengths with lapse two. The final length is one. The final lapse is

$$
 F_j=1+\frac{1}{2+j\alpha}.
$$

These values are all different. A summary that identifies any two cases has to give the same answer to this common continuation and will be wrong in at least one case.

**Sufficiency.** Let $p,m$ count long and short cells. The visible mean determines $`d=p-m=n(a_*-1)/x`$. Transmit just $j=\min(p,m)$. Recover $p=j+\max(d,0)$ and $m=j+\max(-d,0)$. The remaining count is $n-p-m$. These determine $W$, so the weighted clock sum follows. Counts add across joins, allowing a new label to be formed at every step. The label never exceeds $\lfloor n/2\rfloor$ for a block of size $n$.

At $n=16$ the answer is nine labels, or four bits of fixed-length binary storage. That cost is **in addition to** the exact visible summaries and known count. For $x=1/4$, the common continuation produces 1.50000000 for the all-ordinary block and about 1.40963709 for eight balanced pairs.

**Finite accuracy.** Adjacent responses differ by $\alpha/[(2+j\alpha)(2+(j+1)\alpha)]$. For $n\ge2$ the minimum occurs at $j=\lfloor n/2\rfloor-1$. If the total allowed absolute error is less than half that minimum, the continuations still distinguish every case. At larger errors the exact lower bound need not apply. This is a guarantee for that test given exact preparation. It does not automatically cover noise in the reported input length, which is used to recover an integer.

## 6. What this links

The two blocks in the experiment have the same present report and a different future response. This is the same operational question that appears in the programme's work on records. What must survive now so an observer can answer a later question? Here the answer enters a specified physical coupling and can be counted without assuming a neural or biological mechanism.

The arguments do not select the three-length alphabet, a preferred sign, a coupling to nature, or a universal memory budget. Other degrees of freedom can carry the missing record. A fixed elementary geometry can also prescribe one pairing. Even the positive example still needs independent tests of shear, changes of coordinates and dynamics.

[Grouping.lean](Grouping.lean) checks algebraic relations, bounds and finite tree weights. [Record.lean](Record.lean) checks the cardinality argument, counting and spacing. The smooth classification, its connection to [the light response](Light.md) and the experimental interpretation are paper arguments. [The replay](group.txt) includes non-power perturbations, all 24 orderings and all 47,904 count triples for sizes one through 64. No measurement of a physical field was made.
