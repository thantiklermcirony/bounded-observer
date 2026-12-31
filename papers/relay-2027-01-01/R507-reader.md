# Can the observer check its own comparison instrument?

**R507 · Supplement · 31 December 2026**  
[Overview](Where-we-stand-R507.md) · [Occupied dimension](Draft-R507/Occupied.md) · [Exact calculation](R507-reader.py) · [Transcript](R507-reader.txt)

There is a specific way for a small memory and a large memory to look identical. It survives every finite sequence of the original comparison trees. One extra operation breaks this equivalence, without providing a reference state of known purity.

## 1. A perfect imitation, including all reported signs

Assume an ideal projective Lüders swap whose true sign $s$ may be misreported. The reported sign $r$ equals $s$ with probability $(1+\eta)/2$ and equals $-s$ otherwise. The errors are independent, with the same $0<\eta\le1$ throughout. Keep one output and discard the other immediately. The retained state for report $r$, including the probability of this report, is

```math
\Phi^\eta_r(X,Y)=\frac{X\mathrm{Tr}\,Y+Y\mathrm{Tr}\,X+r\eta(XY+YX)}4.
```

This follows by expanding the two projectors $(I\pm S)/2$, taking the partial trace and mixing the two resulting branches with the report probabilities.

Let $D_q(X)=X\otimes I_q/q$ append an independent completely mixed factor of integer dimension $q$. Direct multiplication gives the **branch identity**

```math
\Phi^{q\eta}_r(D_q X,D_q Y)=D_q\Phi^\eta_r(X,Y),\qquad q\eta\le1.
```

The traces are equal. By induction this holds for every history of reported signs, even if those signs direct which independent inputs and which retained outputs are compared next. This conclusion covers procedures that combine disjoint subtrees, discard one output at each step, and have no additional operations on the hidden factor. It makes no claim about unrestricted joint interventions.

A three-level memory whose comparator misreports one time in four has $\eta=1/2$. A six-level memory with two identical populated blocks and a perfect comparator gives **the same reported histories**. The [twisted pair](Draft-R507/Mixed.md) forces protection in the first model under perfect state returns. In the second, erasure between blocks passes. Both models can return the preparations perfectly. The entire record of this comparison procedure is insufficient to decide which protection statement holds.

For a tree with $n_i$ leaves put $A_{ii}=\eta^{n_i-1}$. Its observed means and Gram entries obey
$$
b_{\rm obs}=Ab,\qquad G_{\rm obs}=\eta AGA .
$$
Rank survives, but the apparent level count is $k_{\rm app}=k/\eta$. Consequently $\lceil\sqrt r\rceil\le k\le\lfloor k_{\rm app}\rfloor$ for rank $r$. If the integer interval is a singleton, the occupied dimension is determined even without a separate calibration. If $k_{\rm app}$ is integral it can still be wrong as a count of occupied levels.

## 2. Read the same pair again

Keep **both** outputs of one comparison and immediately measure the same swap again. Its true sign repeats because the ideal projectors are orthogonal and idempotent. Two independent reporting errors then give
$$
\mathbb E[r_1r_2]=\eta^2.
$$
No known input state is needed. The small noisy model predicts $1/4$ and the larger ideal model predicts $1$. A report disagreement has probability $3/8$ versus zero. Under these two specified alternatives, seven independent pairs with no disagreement have probability $(5/8)^7<0.038$ in the small noisy model. Disagreement rules out the perfect model under the premises. Agreement alone cannot prove it.

The observer can now use $`k=\sqrt{\mathbb E[r_1r_2]}\,k_{\rm app}`$. With a valid interval $[l,u]$ for the mean product and $[a,b]$ for the nonnegative apparent count, intersect the integers between $a\sqrt{\max(0,l)}$ and $b\sqrt{\min(1,u)}$ with the lower bound from any certified rank. Near-singular Gram inversion can make $[a,b]$ wide. A confidence interval for the repeated product alone does not control that inversion.

## 3. Two kinds of reporting error

Allow distinct conditional report means $u=\mathbb E[r\mid s=+1]$ and $v=\mathbb E[r\mid s=-1]$, with $u>v$. Reports are conditionally independent with those same means. On one repeatable preparation of a pair, write $p$ for its unknown true plus probability. The product of the first $j$ reports has expectation
$$
m_j=p u^j+(1-p)v^j,\qquad m_0=1 .
$$
If $m_2-m_1^2>0$, both signs occur. Three reports identify
$$
s_1=u+v=\frac{m_3-m_1m_2}{m_2-m_1^2},\qquad
s_2=uv=s_1m_1-m_2 .
$$
Take the ordered roots of $z^2-s_1z+s_2=0$. Alternatively two preparations with distinct first means suffice using just two reports per pair. The line $m_2=s_1m_1-s_2$ determines both coefficients. On subsequent comparisons weight the report by $(2r-u-v)/(u-v)$ to restore the ideal sign in conditional expectation. Independence restores the ideal products by iterated expectation. The weights may amplify sampling error. For adaptive choices, recovering ideal history probabilities requires inverting the reporting channel at each fixed branch setting, with adequate coverage.

Two reports on only one unknown pair generally do not suffice. For example take $u=1/2,v=-1/2,p=1/2$ or $u=1/4,v=-1,p=4/5$. Both give $m_1=0,m_2=1/4$. The full two-report distributions coincide, while $m_3$ is zero versus $-3/16$. The true swap means are zero and $3/5$, both attainable on product inputs.

## 4. A check on the calibration model itself

With a fourth report the model predicts $m_4=s_1m_3-s_2m_2$. A failure beyond sampling error rejects at least one premise. A pass does not establish independence or a true swap. For example, a reader that sometimes stores its first wrong sign and simply repeats it can look perfectly repeatable. Replacing the physical comparator by a device that enacts another observable remains a separate ambiguity.

The added resource is the ability to retain both outputs and interrogate the same observable twice before disturbing it. The calculation removes the need for a known pure standard **within a specified error model**. Stable comparison dynamics, accurate storage of the reports and the ability to repeat the experiment remain inputs. This supplement is a written proof with a separate exact replay, outside the Lean targets.
