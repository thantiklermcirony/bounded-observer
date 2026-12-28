# When must local comparisons behave like triangle angles?

**Daniel John Murray · The Bounded Observer · R332 · Mathematical paper for review**

[Guide](README.md) · [Two-family proof](Two.md) · [Insertion](Insert.md) · [Tests](Test.md) · [Prior work](Prior.md)

## 1. Changing the resolution

An instrument reports a unit total divided among several sites. Its positive inputs can be recalibrated together. Two observers want to subdivide the report by adding another site. Can each old site still receive exactly its original share after the new reports are added together?

Here is one precise version. It imposes a strong transfer rule for sensitivities. Under that rule **the number of sites in one report, their shares and the response to subdivision are fixed up to a common power calibration**. This supplies a conditional explanation for the angle formula used in R331.

## 2. The assumptions

Let $n\ge2$ be fixed. Readings $r_i>0$ can vary independently on the whole positive orthant.

1. **Shares.** A report assigns nonnegative $C^2$ shares $p_i(r)$ summing to one. Relabeling sites relabels the shares. A common rescaling of the readings changes no share.
2. **Comparable responses.** For $i\ne j$ there are positive functions with

$$
\partial_{r_j}p_i=s(r_j)\frac{F(r)}{L(r_i,r_j)} .
$$

The sensitivity of the input has one scale $s$. One factor $F$ is common to the whole report. Each pair has a symmetric calibration $L$, the same function in all reports. Take $F,L$ continuously differentiable on their positive domains. We do not specify functional forms, boundary values or degrees of homogeneity.

3. **Unchanged old shares under refinement.** For each report some positive new reading $d$ works as follows. Form $n$ new reports of the same size by replacing each old reading in turn by $d$. Each old site keeps its old reading wherever present. Sum its shares across the $n-1$ reports that contain it. This sum must equal its original share.

The third condition chooses a specific way to subdivide. Since each new report has unit total, the new site receives $n-1$ in all. No report has a freely adjustable weight. Preserving every old share is stronger than preserving the aggregate.

The second condition is testable. After setting the input scale, the ratio of sensitivities on two links in the same report compares the calibrations of just those links. Along a closed sequence of such comparisons the product must be one. Conversely, on a connected collection of links, path independence permits calibration by transport from a reference link. Reciprocity and consistent values for equal endpoint readings must be checked as well. Positivity of squared amplitudes by itself places no such restriction on three adjustable responses.

## 3. Result

**Theorem.** These conditions hold exactly for $n=3$ and the family below, with $\sigma>0$. In calibrated readings $a=r_1^\sigma,b=r_2^\sigma,c=r_3^\sigma$, set

$$
\rho=\sqrt{\frac{abc}{a+b+c}},\qquad
p_1=\frac{2}{\pi}\arctan\frac{\rho}{a}
$$

and cycle the labels. The pair calibration is proportional to $a+b$. The input sensitivity is proportional to $1/r$. The inserted calibrated reading $d^\sigma$ is unique.

One can interpret $\pi p_i$ as the angles of an ordinary Euclidean triangle with pair lengths $a+b,b+c,c+a$. The hypotheses made no reference to angles, a plane, a circle or a distance function. They did specify an unrestricted continuous family, positive differential responses, their factorization and a particular way to refine. These are extra premises beyond the programme's finite return rule. Three sites in one comparison give no count of spatial dimensions.

## 4. Proof

### A. The input scale

Write $x_i=\log r_i$, $J_{ij}=\partial_{x_j}p_i$ and $z_i=r_i s(r_i)$. By scale invariance each row sums to zero. By conservation each column sums to zero. Subtract the two at index $i$. Since $F$ is common and $L$ symmetric,

$$
\sum_{j\ne i}\frac{z_j-z_i}{L(r_i,r_j)}=0 .
$$

Take $i$ at a maximum. Every summand must vanish. Arbitrary readings force one constant $z$ on the positive line. Absorb it into $F$. Hence $J_{ij}=F/L_{ij}$ off the diagonal, symmetric and positive. Each share strictly decreases in its own reading and strictly increases in every other reading. A nonnegative share is strictly positive at every finite positive input.

For $n=2$, preserving site 1 requires $d=r_2$ by strict increase. Preserving site 2 requires $d=r_1$. Unequal readings exclude this case.

### B. A power calibration is forced, including its sign

For $n\ge3$ simultaneous scaling by $t$ preserves $J$. Hence $L(ta,tb)/L(a,b)$ is the same for all pairs in a report. Chaining triples sharing a pair shows that this factor depends only on $t$. It is continuous and multiplicative, so equals $t^\sigma$ for some real $\sigma$. The same degree holds for $F$.

For distinct $i,j,k$, equality of mixed partials of $p_i$ gives

$$
\frac{\partial_{x_k} F}{L_{ij}}=\frac{\partial_{x_j} F}{L_{ik}} .
$$

All log-coordinate partials of $F$ have the same sign or all vanish. Their sum is $\sigma F$. If $\sigma\le0$, increasing any third reading can only reduce or preserve the response of site $i$ to site $j$.

In that case **every share is strictly below $2/n$**. Fix its own reading $r_i$. Replace every other reading by a common $R$ larger than all readings. This can only increase the share. Start instead with all readings at $r_i$, when every share is $1/n$, and raise the other $n-1$ inputs to $R$ one at a time. Each increment is at most the first by the third-input inequality, symmetry and integration. After the first increase the $n-1$ unraised sites have equal shares, each strictly less than $1/(n-1)$ since the raised site still has positive share. Thus the final share is strictly below

$$
1/n+(n-1)\big[1/(n-1)-1/n\big]=2/n .
$$

The new site would then collect strictly less than two over the $n$ new reports. It must collect $n-1\ge2$. Thus $\sigma>0$.

Use $a_i=r_i^\sigma$ from now on. The new $L$ and $F$ have degree one, with the constant $1/\sigma$ absorbed into $F$ when differentiating in $\log a_i$.

### C. No additive bias survives

Let $m$ be the infimum of any one share over all reports. It is the same for each site by relabeling. Refinement gives $m\ge(n-1)m$, so $m=0$. Scale any report to put all its other readings at least one, then reduce those others to one. The focal share can only fall. Thus the infimum along $(a,1,\ldots,1)$ is zero. Monotonicity and scaling by the largest other reading give $p_i\to0$ when its own reading tends to infinity at fixed other inputs.

### D. Why a report with four or more sites fails

All log-coordinate partials of $F$ are now strictly positive. Take distinct $i,j,k,l$. Applying the mixed-partial identity at $i$ and at $l$ gives

$$
\frac{L(a_i,a_k)}{L(a_i,a_j)}
=\frac{L(a_l,a_k)}{L(a_l,a_j)}.
$$

Every positive pair of rows of $L$ is proportional. Symmetry gives $L(a,b)=C h(a)h(b)$, and degree one on the diagonal gives $L(a,b)\propto\sqrt{ab}$. Write $v_i=a_i^{-1/2}$ and $W=\sum_i v_i$. The mixed partials and homogeneity force $\partial_{\log a_i}\log F=v_i/W$, hence $F\propto W^{-2}$. Direct differentiation gives the normalized solution $p_i=v_i/W$. Indeed the off-diagonal derivatives determine the diagonal ones by the row sum. Normalization and the zero limit in C remove any common factor and additive constants.

This rule fails refinement on every unequal list. Write $w=d^{-\sigma/2}$. Dividing the required identity at $i$ by $v_i$ gives

$$
1/W=\sum_{j\ne i}1/(W-v_j+w).
$$

Subtracting the equations at $i$ and $k$ forces $v_i=v_k$. This argument also excludes the same rule for triples.

### E. Three sites

For three sites the mixed-partial ratios give

$$
\nabla_{(\log a,\log b,\log c)}\log F
=\frac{(L(b,c),L(a,c),L(a,b))}{L(b,c)+L(a,c)+L(a,b)}.
$$

The [two-family calculation](Two.md) proves that the only positive symmetric degree-one links are proportional to $\sqrt{ab}$ or $a+b$ on the entire positive domain under this compatibility condition. It uses no boundary hypothesis. The preceding paragraph eliminates the first. For the second the gradient displayed above is exactly that of $\log\rho$. Thus $F$ is proportional to $\rho$. Direct differentiation gives

$$
\partial_{\log b}\big[2\arctan(\rho/a)\big]=\rho/(a+b).
$$

The three positive arctangents sum to $\pi/2$ because the three pair products of their tangents sum to one, making the cosine of the sum zero. Each arctangent lies strictly between zero and $\pi/2$. Taking own-reading limits removes the additive constants and summing fixes the coefficient $1/\pi$ for the doubled arctangents.

Finally a triangle of the three indicated pair lengths has semiperimeter $a+b+c$ and inradius $\rho$ by the area formula. Its tangent lengths at the three corners are $a,b,c$, so the half-angle tangents are precisely the three ratios above. [Insertion and its converse](Insert.md) prove existence and uniqueness of the required new reading. This completes the classification.

## 5. Shorter check if a boundary is available

For triples in the calibrated convention, suppose $L(a,0)=a$ by continuous extension. This extra condition permits an independent short route to the additive link. Let $c$ tend to zero in the first two components of the gradient in E. They tend uniformly on compact rectangles in $(\log a,\log b)$ to $(b,a)/(a+b+L(a,b))$. Every rectangle integral still vanishes, so the limiting curl is zero. Thus

$$
b(a+L-bL_b)=a(b+L-aL_a).
$$

Euler's identity $aL_a+bL_b=L$ reduces this to $ab(L_a-L_b)=0$. The link is constant along fixed sums. The boundary condition fixes it to $a+b$. This argument alone would not have ruled out a link vanishing at the boundary.

[Lean checks of the algebra](Share.lean) · [Further implications](Choice.lean) · [Limits and tests](Test.md)
