# Can comparing records supply its own geometry?

**Daniel John Murray · Bounded Observer R514 · Research draft**

[Guide](README.md) · [Formal source](Inside.lean) · [Proof boundaries](Kernels.md) · [Noise and counterexamples](Scores.md) · [Many sites](Controls.md)

## 1. The operational claim

Compare two independent records. The device gives a sign and one reusable record. It has a fixed rule, with no further access to a preparation label or the prior history. Randomize input order. Records include the probability of obtaining them. Mixtures and the use of independent inputs are represented linearly and bilinearly respectively.

Assume a finite real space $V$ spanned by a closed generating cone $C$ of records. A weight $t$ is strictly positive on each nonzero record. A normalized input has weight one. There are symmetric bilinear maps $N,J$ such that the actual branches $(N\pm J)/2$ are positive on pairs from $C$, and $tN(x,y)=t(x)t(y)$. Ignoring the sign gives $N$. Multiplying by the sign in analysis gives $J$. The first sign mean for normalized inputs is $G(x,y)=tJ(x,y)$. We assume no positivity of this form in arbitrary directions.

Use the minimal space of distinctions for the specified experiment. Formally the only linear subspace of weight zero preserved by both products against every input is zero. Any such subspace could never affect a subsequent comparison history, by linearity and induction up its tree. Identifying histories indistinguishable in all continuations gives this property. Minimality need not hold on a laboratory carrier. Additional gates that can read a hidden distinction require enlarging or rechecking the comparison model.

Here are the **four tests**. All inputs below have weight one and are independently reproducible. Include all normalized records in the chosen model, including mixtures and available returns.

1. **Identical copies.** $G(x,x)>0$. Plus is more frequent than minus on independent copies of the same preparation.
2. **Same source versus different sources.** $G(x,x)+G(y,y)\ge 2G(x,y)$. Choose the source fairly. Comparing two preparations from that source must do at least as well on average as comparing different sources. Individual mixed records need not score highest with themselves.
3. **Rebracketing.** The expected product of two signs on three inputs is independent of which adjacent comparison is done first. Thus $G(J(x,y),z)=G(x,J(y,z))$.
4. **Reuse.** Compare $x,y$, ignore the first sign, and compare the survivor with an independent fresh copy of $x$. As a control, replace the survivor by a fair random choice of a fresh $x$ or $y$. The second sign has equal mean in those two experiments,
$$
G(N(x,y),x)=\tfrac12[G(x,x)+G(y,x)].
$$
Both orders of the source labels matter even though the device is symmetrized. The observer selects which source to repeat.

**Theorem.** The exact tests imply all of the following in the model.

* The average return is $N(x,y)=(t(y)x+t(x)y)/2$ on the entire linear space.
* $G$ is positive definite on every signed direction, including those of nonzero weight.
* The product $xy=J(x,y)$ satisfies $x^2(xy)=x(x^2y)$. The algebra is a finite-dimensional formally real Jordan algebra.
* All records in $C$ have nonnegative mutual comparison means. If there is a normalized preparation, a unique normalized neutral record $w$ has constant comparison mean against the whole base. It uniquely minimizes the self-mean.

The first three algebraic conclusions, nonnegative pairings and existence with strict minimality of the reference are joined in **Inside514.Device.recordLaw**. Formal reality follows immediately by applying $t$ to a sum of squares. The reference's uniqueness follows from strict minimality or the inherited R510 uniqueness lemma. The [source](Inside.lean) states the homogeneous tests on the cone, equivalent by rescaling, with the same-source test stated for equal weights.

The tests have at most three input slots each. The supply of possible inputs is a separate matter. The theorem places no bound on how many earlier records it took to prepare an input, on the number of settings, or on sampling error. A classical simplex with coordinatewise multiplication and the arithmetic return passes. This theorem alone cannot select complex quantum theory.

## 2. A repeated input reveals the whole average return

Write $B(x,y)=N(x,y)-(t(y)x+t(x)y)/2$ and $T(x,y,z)=G(B(x,y),z)$. This tensor is symmetric in its first two arguments. The fourth test gives $T(x,y,x)=0$ on the cone. Apply it with $x+z$ as the repeated preparation and subtract the two diagonal instances. We obtain
$$
T(x,y,z)=-T(z,y,x).
$$
A tensor symmetric in its first two slots and antisymmetric in its outer slots vanishes. Applying the symmetries successively to permute the three arguments returns the same entry with a minus sign. Extend by linearity.

Let $L$ consist of weight-zero vectors pairing to zero with all of $V$. By the third test $J(L,V)\subseteq L$. By $T=0$ all values of $B$ belong to $L$, so $N(L,V)\subseteq L$ too. Minimality gives $L=0$, proving arithmetic return. In particular $t(x)x\pm x^2$ are available on $C$ by positivity of the branches. This is the R510 condition that had to be stipulated for signed returns.

The second test gives $G(v,v)\ge0$ for $t(v)=0$, since such a vector is a difference of two records of equal weight. This gives only a semidefinite form on that hyperplane. The next step is what upgrades it.

## 3. Why positivity extends beyond equal-weight differences

This is the main algebraic step. More generally take the signed face rule $rx\pm x^2\in C$ for some $r$ for every $x\in C$, positive self-readings on nonzero records, nonnegative squares on $\ker t$, triple invariance, and $L=0$. Arithmetic return is sufficient for the face rule.

For $x\in C$ let $U_x$ be the vectors dominated in both signs by positive multiples of $x$. It is the span of its smallest face. It is closed under products by R510's square and polarization argument, which uses no positive definiteness. The comparison form restricted to a nonzero face still has no weight-zero radical. Indeed a tangent direction of zero square pairs to zero with every tangent direction by applying nonnegativity along a line. If it is in the restricted radical, it also pairs to zero with $x$, which has positive weight. Thus it pairs to zero globally.

**Induct on face dimension.** The zero face is immediate. Write $U=U_x$, $x\ne0$. Suppose positive definiteness fails on $U$. Then there is a nonzero $d\in U$ with neither sign in $C$ and
$$
d a=-k a\quad(a\in U),\qquad k\ge0.
$$

* If $`G|_U`$ is singular, choose a nonzero radical vector $d$. Invariance puts $da$ in the radical and its weight is zero. Hence $da=0$. Neither sign of $d$ can be a record because its self-reading vanishes.
* Otherwise let $e\in U$ represent $`t|_U`$ under $`G|_U`$. Invariance makes it a unit on $U$. If $t(e)>0$, split $U$ into $\mathbb R e$ and the orthogonal weight-zero hyperplane. Tangent nonnegativity and nondegeneracy give positive definiteness, contrary to the supposition. So $t(e)\le0$. Set $d=-e$, $k=1$. Again both signs are excluded since $G(e,e)=t(e)\le0$.

Move from $x$ in the two directions until the last possible points
$$
y=x-sd,\qquad z=x+rd,\qquad r,s>0.
$$
Small steps are possible by domination. An unbounded ray would put its limiting direction in the closed cone after rescaling. The two new face spans $Y=U_y,Z=U_z$ are proper subspaces of $U$, and $d$ is outside each. Otherwise a further small step would be possible. By induction the restricted forms are positive definite.

At the point $z$, multiplication by $z$ has strictly positive quadratic form on $Z$. To see this, R510 applies **on the smaller face only**. Its unit $f$ is dominated by some $az$ with $a>0$. For any nonzero $u\in Z$, positivity against squares in that face gives
$$
aG(zu,u)=aG(z,u^2)\ge G(f,u^2)=G(u,u)>0.
$$
The formal proof uses the R510 decomposition into idempotents and positivity against squares. This use of the earlier result is licensed by the smaller induction case.

On all of $U$, $L_y=L_z+cI$ for $c=(r+s)k\ge0$, writing $L_y a=ya$. In particular $L_y$ preserves $Z$ and is injective there. It preserves $Y$ by product closure. Crucially,
$$
yz=y^2-cy\in Y,\qquad yz\in Z.
$$
Therefore $L_y$ preserves $Y\cap Z$ and acts onto it by finite dimension. Some element of that intersection maps to $yz$. Injectivity on $Z$ forces this element to be $z$. But $y,z\in Y$ now give $d=(z-y)/(s+r)\in Y$, a contradiction. This proves positive definiteness on every face and thus on $V$, by taking a record with maximal face dimension.

**A failed shortcut.** Injectivity and invariance on $Z$ alone do not give $z\in Y$. In coordinatewise multiplication take $Y$ spanned by $(1,1)$, $Z$ by $(1,0)$ and take these spanning vectors as $y,z$. The cross product misses $Y$. This counterexample is retained in Lean. The shift equation on $y$ provides the extra membership needed here.

The R510 theorem now applies to the entire space. Its descent makes fourth powers independent of bracketing. Linearizing that identity and subtracting the adjoint equation gives the Jordan identity. Its proof and the reference construction are in [Base510.lean](Base510.lean).

## 4. Scope relative to other reconstructions

There are other rigorous routes to Jordan systems. [Van de Wetering](https://arxiv.org/abs/1803.11139) studies continuous sequential products on order-unit spaces. [Homogeneity and pure transitivity](https://arxiv.org/abs/2306.00362) supply another starting point. Our product is a difference of two returns, so it need not be positive on arbitrary positive pairs. The present argument uses the sign experiments and the assumptions about their composition. No claim of priority is made.

The result replaces assumptions about unpreparable directions and face membership by a sufficient set of probability tests. Its reuse test is stronger than bare face membership. [Recovery](Recovery.md) treats a reversible change of convention. [Controls](Controls.md) treats the extra hypotheses for complex many-qubit structure. No part of the argument proves that every bounded observer in nature has access to these operations.
