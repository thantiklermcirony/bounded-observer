# A visible field can determine both wave operators

**Daniel John Murray · The Bounded Observer · R214 · Analytical result**

[Guide](README.md)

Consider two interacting real fields. One is hidden. A local measurement of the other, including all derivatives through order four, gives one equation for their common dynamics. Over all realizable measurements there is exactly **one** linear dependence among 605 lifted columns. This remains true when both species have the same propagation cone.

There are two ways to use this fact. **604** suitably excited sites suffice for an unrestricted linear solve after normalization. With the original parameter structure retained, **20** generic sites suffice for global identification at a fixed truth. These are counts of complete derivative records. They do not specify how accurately an instrument can obtain them.

## 1 · Observations and the hidden equation

Fix laboratory coordinates and calibrated field units. Take constant real symmetric contravariant matrices $A,B$ with $A^{00}=B^{00}=1$, negative definite spatial blocks and $A^{0i}=\alpha_i$, $B^{0i}=\beta_i$. Thus $\alpha,\beta$ are the negatives of the drift variables in R213. The model is

$$
 A:D^2u=-\lambda u v^2,\qquad B:D^2v=-\lambda u^2v,\qquad \lambda>0.
$$

Colons contract full matrices, counting both off-diagonal entries. On $u\ne0$ write $H=-A:D^2u/u$. Then $H=\lambda v^2$. Substituting the derivatives of this square gives

```math
 2H\,B:D^2 H-B(dH,dH)+4\lambda u^2 H^2=0. \tag{1}
```

Where $H>0$, (1) suffices locally too. Either continuous choice $v=\pm\sqrt{H/\lambda}$ solves both equations. Indeed the left side of (1) becomes $4\lambda^2v^3(B:D^2v+\lambda u^2v)$. The necessity of (1) extends to zeros of $v$.

Introduce the visible jet, meaning the field value and its derivatives at one event, in coordinates

$$
 p=du/u,\qquad M=-D^2u/u,\qquad T=-D^3u/u,\qquad U=-D^4u/u .
$$

The last three tensors are fully symmetric. Write $T_a=T_{\bullet\bullet a}$ and $U_{ab}=U_{\bullet\bullet ab}$. Direct differentiation gives

$$
 M_{,a}=T_a-Mp_a,\qquad
 M_{,ab}=U_{ab}-T_a p_b-T_b p_a+M M_{ab}+2M p_a p_b.
$$

Let $S$ be the ten-dimensional space of symmetric covariant two-tensors. In the lifted problem let $C^{ab}$ be ten arbitrary symmetric bilinear forms on $S$, symmetric also in $a,b$, and $L$ another such form. For the true triple $\theta=(A,B,\lambda)$ the coefficients $`\Phi(\theta)=(C_*,L_*)`$ are

```math
 C_*^{ab}(P,Q)=B^{ab}(A:P)(A:Q),\qquad
 L_*(P,Q)=\lambda(A:P)(A:Q).
```

The lift is linear in $55(10+1)=605$ coefficients. With repeated spacetime indices summed, its row evaluated on $(C,L)$ is

```math
\begin{aligned}
 \mathcal R(C,L)={}&2C^{ab}(M,U_{ab})-C^{ab}(T_a,T_b)
                  -2C^{ab}(M,T_a)p_b\\
 &+2C^{ab}(M,M)M_{ab}+3C^{ab}(M,M)p_a p_b
                  +4u^2L(M,M). \tag{2}
\end{aligned}
```

In particular $`\mathcal R(C_*,L_*)`$ is (1). The term with coefficient **3** comes from differentiating the visible denominator. It will identify the coefficients that the symmetric highest derivatives alone might miss.

## 2 · Which jets really occur?

Fix the true triple. Choose $u\ne0$, any $M$ with $A:M>0$, any $p,T$, and any symmetric $U$ satisfying (1). There is exactly one affine equation in $U$. Its coefficient of $U_{0000}$ is $2(A:M)$.

Every such choice occurs in a local solution. The prescribed four-jet of $u$ gives a two-jet for $H$, hence one for $v$ by the positive square root. The first field equation holds through derivative order two by construction. The second holds at order zero by (1). Prescribe on the time-zero slice the purely spatial derivatives and those with one time index from these jets. For $u,\partial_tu,v,\partial_tv$ the respective spatial orders needed are $4,3,2,1$.

Both equations solve for the second time derivative with coefficient one. The two-jets are therefore forced. Differentiating the first equation to orders one and two then forces the remaining visible jet. At each total order solve in increasing number of time indices, since a mixed principal term has fewer time indices than the solved term. No higher hidden derivatives enter. Polynomial Cauchy data with the specified traces give a local analytic solution by the Cauchy–Kovalevskaya theorem, applicable because this is an analytic system solved for the highest normal derivatives on a noncharacteristic slice.

At finitely many distinct sites of the same slice the trace jets can be prescribed independently. Polynomial interpolation modulo powers of the distinct point ideals works because these ideals are pairwise comaximal. Equivalently, smooth local polynomials can be cut off in disjoint balls and evolved for a short common time by the local wave argument in R213. Thus a finite collection of rows can come from **one solution**.

## 3 · Exact kernel

**Theorem.** The common kernel of the rows (2) from all compatible visible jets with $uv\ne0$ is the line spanned by $\Phi(\theta)$.

Suppose $\mathcal R(C,L)$ vanishes on those jets. Fix $M$ with $A:M>0$. Write $P=\mathcal R(C,L)$ and $`P_*=\mathcal R(C_*,L_*)`$. Their coefficients of $U_{0000}$ depend only on $M$, and the true coefficient is nonzero. Take their ratio $r(M)$, candidate over true. Then $`P-r(M)P_*`$ is independent of $U_{0000}$. For every choice of all the other jet coordinates we can solve $`P_*=0`$ for that one entry. Section 2 gives $P=0$ there. Consequently

```math
 P=r(M)P_*
```

identically on the **unconstrained** remaining variables and also for every $U_{0000}$.

Set $`T=t\,\tau^{\otimes3}`$, where $\tau$ is the time covector. In $`P_*`$ the coefficient of $t^2$ is $-1$ by the two normalizations. In $P$ it is independent of $M$. Hence $r(M)$ is a single constant $r$. Subtract $`r(C_*,L_*)`$ from the candidate. Its new polynomial vanishes identically. The degree-two term in $p$ now gives

$$
 C^{ab}(M,M)p_a p_b=0
$$

for the new coefficients, for every $p$ and an open half-space of $M$. Polynomial continuation in $M$ and polarization in both arguments give $C=0$. The remainder gives $L=0$ by the same argument. This proof never varies entries of $T$ or $U$ in violation of their symmetries. No distinction between $A=B$ and $A\ne B$ was needed.

**Linear recovery.** The row span therefore has dimension exactly 604. Pick 604 independent rows. Put $P_0=\tau\otimes\tau$. The normalization $C^{00}(P_0,P_0)=1$ fixes the kernel vector uniquely, giving a square nonsingular solve. Then

$$
 A:Q=C^{00}(P_0,Q),\quad B^{ab}=C^{ab}(P_0,P_0),\quad
 \lambda=L(P_0,P_0).
$$

Thus $A$ and $B$ are labeled and no interchange ambiguity remains. The formulas are a left inverse to the normalized lift even before imposing definiteness. A measured rank below 604 may still suffice for structured recovery.

## 4 · Using the 19 physical parameters directly

Each normalized symmetric matrix has nine free entries. With the coupling this gives 19 parameters. In this section **generic** means outside the zero set of a nonzero real polynomial in the independently prescribed Cauchy jets, at sites with $uv\ne0$. The exceptional set may depend on the true parameters unless stated otherwise.

| Goal | Sufficient sites | Scope |
|---|---:|---|
| Full normalized linear solve | 604 | Fixed truth |
| Local uniqueness and full derivative rank | 19 | Fixed truth |
| Global uniqueness in the normalized model | 20 | Fixed truth |
| Global uniqueness and full derivative rank simultaneously for every truth | 39 | Common Cauchy data for both fields |

Here is a proof including why a continuum of false candidates can be excluded. A site has $d=35+20+10+4=69$ freely specifiable trace entries $z$ from §2. The PDE recursion is polynomial in $z$ and the true parameters $\theta$, since both time coefficients equal one. Clearing (2) by $u^4$ gives a polynomial row $R(\theta,z)$, unchanged in rank where $u\ne0$. [Eliminate.lean](Eliminate.lean) checks the scalar product and clearing identities. The rank and genericity arguments here are analytic and algebraic proofs on paper.

For the linear solve some 604-row minor is nonzero at one choice by §3, so that minor is a nonzero polynomial. For local recovery consider the derivative with respect to the trial triple $\eta$ of $R(\theta,z)\Phi(\eta)$ at $\eta=\theta$. If a direction $\xi$ were killed for all $z$, the kernel theorem would put $D\Phi_\theta[\xi]$ on the line through $\Phi(\theta)$. The derivative of the normalizing entry is zero, so the multiple is zero. Differentiating the left inverse in §3 gives $\xi=0$. Thus these derivative rows span the 19-dimensional dual. A nonzero minor and the inverse function theorem give the 19-site assertion. This does not rule out remote alternatives.

**Polynomial sampling lemma.** Suppose $P(a,z)$ is a real polynomial, $a$ has $k$ real coordinates and $z$ has $d$. Restrict attention to parameters $a$ for which $P(a,\cdot)$ is not identically zero. For $N>k$, generic blocks $z_1,\ldots,z_N$ admit no such $a$ with $P(a,z_i)=0$ at every site.

To see this, cover the allowed parameters by finitely many conditions $c(a)\ne0$ where $c$ runs over coefficients in $z$. For one such condition take the $Nd$ entries of the blocks as independent indeterminates over the reals. Work over their rational function field $K$. The equations $P(a,z_i)=0$ and $w c(a)=1$ generate the unit ideal in $K[a,w]$. Otherwise a maximal ideal above them gives a field containing $K$ with elements $a,w$ satisfying all equations. Over the subfield $\mathbb R(a)$ each block has a nonzero polynomial relation, hence contributes at most $d-1$ algebraically independent elements. The field generated by $a$ and all blocks has transcendence degree at most $`k+N(d-1)<Nd`$ over the reals. This contradicts inclusion of $K$. Clear the denominators in a representation of one in the ideal. The resulting nonzero polynomial in the blocks vanishes at any real solution with this coefficient nonzero. Multiply over the finite cover to prove the lemma.

For a fixed truth use

$$
 P(\eta,z)=R(\theta,z)\Phi(\eta).
$$

Every false normalized $\eta$ gives a nonzero polynomial in $z$, since otherwise §3 and normalization force $\Phi(\eta)=\Phi(\theta)$, hence $\eta=\theta$. Apply the lemma with $k=19$. For a common design allow both $\theta,\eta$ to vary, giving $k=38$. For derivative rank at every truth use $R(\theta,z)D\Phi_\theta[\xi]$ with $a=(\theta,\xi)$, again at most 38 coordinates. The same 39 generic sites work by multiplying the two exceptional polynomials.

This last statement concerns a single generic list of **both fields' initial trace jets** used across possible true parameters. The inversion itself uses only visible records. Even an alternative with different hidden initial data must obey (1) on the same visible records. There is no guarantee that an uncontrolled hidden field realizes a generic design. The counts are sufficient, with no claim that 20 or 39 is optimal.

The sites can lie in one connected region with $uv>0$. Choose generic data arbitrarily near positive constant traces with zero velocities. Interpolate the deviations by a fixed linear polynomial interpolation operator on a compact spatial ball containing all sites. The deviations are then uniformly small on the ball. Analytic local solutions agree on overlaps near the initial slice by Cauchy uniqueness, and a sufficiently short common time interval on a smaller ball preserves positivity.

For an analytic visible field on a connected domain containing the identifying sites, even exact knowledge on any nonempty open patch suffices for the same global parameter uniqueness. A candidate fitting the patch has vanishing cleared residual there. The residual is analytic in spacetime, so vanishes at every site by the identity theorem. This extension says nothing about stability of analytic continuation.

## 5 · What uniqueness means for an observer

At a fixed generic design of 20 sites let $r(\eta)$ be the vector of cleared residuals from the observed jets. On any compact admissible parameter set containing the truth there is a constant $c>0$ such that

```math
 \|r(\eta)\|\ge c\|\eta-\theta\|.
```

Near the truth this follows from the injective derivative and a first-order expansion. Away from it use compactness and global uniqueness. For the common 39-site design one $c$ works for all pairs on such a compact set. Otherwise a sequence of pairs with vanishing quotient would converge along a subsequence either to a distinct zero pair or to a common point with a unit direction killed by the trial derivative. The latter follows by integrating that continuous derivative along the shrinking segments. Both contradict §4. Any fixed coordinate norms suffice for this conditioning statement.

Thus if the residual map is perturbed uniformly by at most $\epsilon$ on the compact set, any candidate fitting the perturbed data within $\epsilon$ lies within $2\epsilon/c$ of the truth. This supplies no universal numerical value of $c$. Inferring fourth derivatives from noisy readings is a separate problem.

Once the parameters are identified, the visible field on a connected open region where $uv\ne0$ also fixes $v$ up to a common sign. No claim about sign continuation through zeros or recovery outside the observed region is needed. If $v$ is identically zero, $u$ solves the free equation and contains no information about $B$ or $\lambda$. And if the visible amplitude unit is unknown, scaling both fields by a common factor $a\ne0$ and replacing $\lambda$ by $\lambda/a^2$ changes that calibration. The theorem identifies the normalized dynamics within this model under excitation and calibration. It does not select the model itself.
