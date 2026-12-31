# How accurate must the six readings be?

**R516 · Written theorem for review · No bound on the dimension of the apparatus**

[Exact theorem and assumptions](Six.md) · [Coefficient checks](motion.py) · [Numerical transcript](motion.txt) · [Guide](README.md)

## Statement

Keep the device laws of Section 1 of the exact theorem in each environment. Only the **21 pooled means** have error. Let their largest absolute deviation from the displayed target be $\delta\le1$. For every fixed finite protocol using these sources, independent preparations within one context, classical choices, mixtures and the two comparison branches, the following estimates hold.

* The root mean square over contexts of the conditional probability error for an outcome is $O(\sqrt\delta)$.
* The total variation distance between the **pooled** outcome law and the target law is $O(\delta)$.

Constants can depend on the protocol and the fixed table. They are independent of hidden dimension and the context distribution. The orders are asymptotic. No useful sample size for a long protocol follows without tracking constants. The statement concerns unconditioned transcripts, including rare outcomes at their actual weights. Postselection on a rare event can amplify error. A context law changing with the choice of experiment invalidates the inference.

The proof has two parts. First control the error in the records, then exploit the symmetry of three comparisons to make the terms of first order in record error cancel on average. Throughout, $O_2(a)$ bounds the root mean square of the absolute value or the per-context $G$ norm by a fixed constant times $a$. All coefficients in linear combinations below are deterministic. Write $\eta=\sqrt\delta$.

## 1. A common support without an ambient dimension cap

Use the canonical square cone of each finite Jordan algebra as an auxiliary order, with ambient unit $1$. R510 gives positivity against squares, so every physical record is positive in this order. A normalized record $p$ obeys $p-p^2\ge0$ by the minus return, so its spectrum lies in $[0,1]$. Also $0\le L_p\le I$ in the inner product order since $G(x,L_p x)=G(p,x^2)$ and the same test works on $1-p$. In particular, $`\|L_p\|\le1`$ and $`\|p\|_G\le1`$. For the spectral and order facts see [Barnum, Graydon and Wilce](https://arxiv.org/pdf/1606.09331#page=13). No equality of the physical and canonical cones is needed.

Set $d_i=1-G(p_i,p_i)\ge0$. Then $\mathbb E d_i\le\delta$ and $p_i-p_i^2$ is a physical record of weight $d_i$, so its norm is at most $d_i$. For $i=1,4$ let $q_i$ be the spectral projector of $p_i$ for eigenvalues above $1/2$. Scalar inequalities on $[0,1]$ give
$$
t(q_i)\le1+2d_i,\qquad G(1-q_i,p_i)\le2d_i.
$$

Let $z$ be the support idempotent of $q_1+q_4$. Then $q_i\le z$ and $t(z)\le t(q_1)+t(q_4)$. For detail, the positive summands are orthogonal to $1-z$ in $G$. Since $L_{1-z}$ is positive and $q_i^2=q_i$, each is in its kernel. Thus $zq_i=q_i$ and $z-q_i$ is an idempotent. In the subalgebra with unit $z$ this sum dominates a positive multiple of $z$ unless zero, so multiplication by the sum is invertible there. The support inequality of Section 3 of [Six](Six.md) applies to the two idempotents. Equivalently, work in the span of the face of their sum in the canonical cone, where the unit is $z$. For zero sum the bound is immediate.

Consequently $`\mathbb E\,t(z)\le2+4\delta`$ and the missing amounts $\ell_i=1-G(z,p_i)$ are in $[0,1]$, with $\ell_i\le2d_i$ for $i=1,4$.

## 2. The signed center

For a fixed coefficient list $a$, put $p(a)=\sum a_i p_i$ and write $P(a)$ for the corresponding ideal linear combination. If $P(a)=0$, then $`\mathbb E\|p(a)\|^2\le\|a\|_1^2\delta`$ by the pooled table. The key is to avoid applying Cauchy–Schwarz directly to a missing weight against the ambient unit.

Write $b,c$ for the left and right weights of the crossing in Six divided by 585. Use
$$
a=(2/3,-1/6,-2/9,13/18,0,0)+b-c.
$$
Its sum is one, its ideal direction zero, and its only positive coefficients are 1 and 4. This is an analysis of recorded means. No implementation of negative probabilities is required. Expand the squared distance to $z$. Since $`\mathbb E\|p(a)\|^2\le 1/2+\|a\|_1^2\delta`$,

```math
\mathbb E\|2p(a)-z\|^2+
4\sum_{i\ne1,4}|a_i|\,\mathbb E\ell_i
\ \le\
(4+4\|a\|_1^2+8(a_1+a_4))\,\delta .
```

All four coefficients on the left are nonzero. Thus every $\mathbb E\ell_i=O(\delta)$, and $e_0=2w$ for the **positive** center mixture of Six satisfies $e_0-z=O_2(\eta)$ by the ideal null relation $w-p(a)$.

## 3. Products in variable dimension

Since $I-L_z$ is a positive contraction,

```math
\|(I-L_z)p_i\|^2\le G(1-z,p_i^2)\le\ell_i .
```

All fixed linear combinations of the six records have uniformly bounded norm and multiplication operator norm by the sum of absolute coefficients. This also holds for $z$ since $t(z)\le6$. Hence $e_0^2-e_0$ and $e_0p_i-p_i$ are $O_2(\eta)$. Set $v_i=2p_i-e_0$. Expansion gives $v_i^2-e_0=O_2(\eta)$. Every ideal linear relation among the $v_i$ is accurate to $O_2(\eta)$ by the pooled table. Squaring a relation preserves this order of error by the operator bounds. The three square expansions in Six now give $v_jv_k=O_2(\eta)$ for $`1\le j<k\le3`$ since their triangular system has fixed nonzero diagonal.

In the ideal spin factor define a linear embedding candidate $T$ by mapping the unit to $e_0$ and the three directions to $v_1,v_2,v_3$. It preserves trace exactly. For each fixed ideal $x,y$,

```math
Tx\,Ty-T(xy)=O_2(\eta),\qquad p_i-TP_i=O_2(\eta)
```

where $P_i$ are the six ideal preparations. Also $G(e_0,p_i)=1+O_2(\eta)$ using $\ell_i^2\le\ell_i$. This extends to fixed linear combinations. To control $G(Tx,Ty)$ write

```math
G(Tx,Ty)=G(e_0,Tx\,Ty)+G((I-L_{e_0})Tx,Ty).
```

The second term is $O_2(\eta)$ and the first differs from the ideal trace of $xy$ by $O_2(\eta)$. This step avoids estimating trace error by the norm of the ambient unit, which could be arbitrarily large.

By induction on a fixed transcript tree, its actual unnormalized output $X$ and ideal output $x$ obey
$$
X-Tx=O_2(\eta),\qquad t(X)-\mathrm{tr}(x)=O_2(\eta).
$$
For products telescope using the bounded multiplication operators of actual subnormalized records and fixed linear combinations. Use the trace formula $t(XY)=G(X,Y)$ and the preceding Gram estimate. Arithmetic returns use the two weight estimates. Weight of a branch is its probability, proving the first claim.

## 4. Why the pooled error is smaller

Define $C(X,Y,Z)=G(XY,Z)$, symmetric in all three slots. We claim every pooled triple of source records has ideal value up to $O(\delta)$.

First, whenever a slot is an ideal null relation $r=p(a)$ with $P(a)=0$, its triple is $O(\delta)$ in expectation. Indeed the product of the other two sources is a fixed linear combination of the six up to $O_2(\eta)$ by Section 3. Against the combination use the pooled table. Against the error use Cauchy–Schwarz with $r=O_2(\eta)$. This argument extends by linearity to fixed combinations.

Thus replace every source in pooled triples, at cost $O(\delta)$, by its ideal coordinates in the first four source records. Those four are an affine basis. Write $D$ for the symmetric tensor of pooled minus ideal triple values on that basis. Every repeated-index entry is $O(\delta)$ since $p_i-p_i^2$ has expected weight at most $\delta$ and the pooled pair error is at most $\delta$. The fifth source has coordinates
$$
r=(1,-6/5,-8/15,26/15).
$$
So $D(r,r,e_j)=O(\delta)$ for each of the four coordinate vectors $e_j$, using the repeated-fifth-source test and the replacements just proved. Only four square-free components remain. Write $d_k$ for the component omitting index $k$. Multiplying each equation by $r_j/(2\prod_i r_i)$ gives
$$
\sum_{k\ne j}d_k=O(\delta).
$$
The coefficient matrix has eigenvalues $3,-1,-1,-1$, proving the claim. Here the repeated-source test is an algebraic consequence of self saturation to accuracy $\delta$. No measured triples were added.

## 5. Propagation to any fixed transcript

Strengthen the induction of Section 3. Write $A=X-Tx$ and $\alpha=t(A)$. Along with their root mean square bounds, maintain
$$
|\mathbb E\alpha|=O(\delta),\qquad |\mathbb E G(A,p_i)|=O(\delta)\quad(1\le i\le6).
$$
At the leaves use the pooled pair table and exact weights. For two subtrees use $A,\alpha$ and $B,\beta$ for their errors. Expand $XY-T(xy)$.

* The term $`Tx\,Ty-T(xy)`$ has the two mean bounds by the pooled pair and triple calculations.
* For $`A\,Ty`$, weight is $G(A,Ty)$. Against $p_i$ use $`G(A,Ty\,p_i)`$ and replace the second argument by a fixed combination of sources up to $O_2(\eta)$. This uses the inductive bounds and Cauchy–Schwarz. The other linear term is identical with the inputs exchanged.
* The product $AB$ has weight $G(A,B)$. Its pairing with $p_i$ is $G(A,L_{p_i}B)$. Both have absolute expectation $O(\delta)$ by the contraction bound and Cauchy–Schwarz.

For the arithmetic return expand $t(X)Y-\mathrm{tr}(x)Ty$. The term $\alpha Ty$ against $p_i$ uses $G(Ty,p_i)$ equal to a constant up to $O_2(\eta)$ by Section 3. The term $\alpha B$ uses Cauchy–Schwarz, as does $\alpha\beta$ in its weight. The term proportional to $B$ uses induction. Repeat for the exchanged term. This proves the two mean bounds on both branches. Finite adaptive protocols can be expanded into finitely many fixed transcripts with the chosen operations along each path. Sum the absolute pooled weight errors and divide by two for total variation.

The pooled order is optimal in general. Mix an ideal device with probability $1-\delta$ and an allowed device with all six labels identical and pure with probability $\delta$. The largest pooled mean discrepancy is $25\delta/26$ and the plus probability of pair 1,4 moves by $25\delta/52$. The conditional RMS change has square-root order. The fixed-device laws matter throughout. Establishing stability under approximate versions of those laws remains open.

## 6. The rates hold for every fixed table in Section 6 of Six

The four-coordinate inversion above provides a short check on this particular example. A second argument removes the dimension restriction. Use the general table's positive center weights $a$ and crossing distributions $b,c$ with $b$ on the two anchors. In Section 2 use the signed center $a+\lambda(b-c)$ with fixed $\lambda$ large enough for strict negativity on the other labels. All estimates through Section 3 hold by solving the fixed spanning system of quadratic forms in place of the triangular expansions. For precision, choose a basis among the nominal directions and map those basis vectors to their corresponding $v_i$. Linear relations among these images have RMS errors $O(\eta)$, so the listed square equations control the full symmetric bilinear defect by a fixed left inverse.

It remains to recover the pooled triple estimate. The positive contraction $I-L_z$ gives
$$
|G((I-L_z)p_i,p_j)|\le\sqrt{\ell_i\ell_j}.
$$
Therefore $\mathbb E C(z,p_i,p_j)$ agrees with the ideal unit-slot value up to $O(\delta)$. Put $R=e_0-z$. We have $R=O_2(\eta)$ and $\mathbb E G(R,p_k)=O(\delta)$ by the table and the missing weights. Replace $p_i p_j$ by a fixed combination plus $O_2(\eta)$ to obtain $\mathbb E G(R,p_i p_j)=O(\delta)$. Hence the same unit-slot estimate holds with $e_0$.

Expand $C(v_i,v_i,p_k)$ using $v_i=2p_i-e_0$. The repeated-source and unit-slot estimates give the ideal expectation up to $O(\delta)$. Replace the $v_i$ by their fixed basis expansions using the ideal null relation argument of Section 4. The outer products of the nominal directions span the symmetric forms, so this determines every pair of direction slots at that accuracy. The unit slots were already controlled. This proves the general pooled triple estimate and Section 5 finishes the proof. Constants may deteriorate as tables approach a rank loss or a vanishing crossing coefficient.

## 7. A moving example

The [calculation](motion.txt) uses two opposite shears of the six directions with strengths $h,-h$, normalized back to unit length. It evaluates all 32 transcripts of a six-input comparison tree, with one repeated source. Halving $h$ from 0.01 to 0.005 reduced the largest pooled pair error from approximately $1.245\times10^{-5}$ to $3.112\times10^{-6}$. Pooled transcript TV fell by a factor of four while RMS conditional TV fell by a factor of two. This illustration uses ordinary qubit calculations. The argument above is the reason the error orders hold in the larger device class.
