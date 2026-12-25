# Equilibrium by rebuilding the parts

**R167 · Convergence with noncommuting conserved quantities**

[Overview](README.md) · [Exact chain example](Chain.md) · [Formal scalar argument](Rate.lean) · [Numerical replay](rebuild.py) · [Results](rebuild.txt)

A repeated reversible step on a finite system can recur forever. An observer can nevertheless run a repeatable experiment that approaches a unique equilibrium. What must the observer do, and how much of the motion can that equilibrium remember?

Here the observer keeps the individual outputs of a collision and prepares a new input with those same individual states but without their joint correlations. The result converges to the maximum-entropy state matching every conserved additive expectation, including when the conserved operators do not commute with one another. The strongest result uses **no returning fraction of the initial preparation**. The proof below gives the entropy accounting. The [uniform positivity proof](Interior.md) supplies the global bound it needs. We also give the exact rate when an experiment deliberately mixes in a decreasing fraction of the original preparation.

## 1. Experiment and theorem

Use a finite tensor product of dimension $D$ with known or [separately identified](Access.md) parts. The real space $\mathcal A$ consists of Hermitian sums of one-part terms, including scalars. The inner product here is $\mathrm{Tr}(AB)$ and $`\|\cdot\|_F`$ is the unnormalized Frobenius norm. Fix finitely many unitaries $U_i$, positive probabilities $w_i$ summing to one, and $U_0=I$. Define

```math
T(X)=\sum_i w_i U_i X U_i^\dagger,\qquad
\Pi X=\bigotimes_j X_j,\qquad
\mathcal C=\{A\in\mathcal A:[A,U_i]=0\ \text{for every }i\},
```

where $X_j$ is the reduced state on part $j$. Each part of $\Pi X$ can be taken from a different independent run. This nonlinear operation on the density matrix is a rule for constructing a new ensemble. Its implementation consumes independent inputs. In a direct tree of preparations the number can grow exponentially with the depth. [A separate finite experiment](Cycle.md) avoids repeated preparation by paying for a controller and averaging over a cycle.

Let $P$ be a full-rank product state. Starting at $X_0=P$, take $t=n+1$ and form

$$
Y=X_{n+1}=\Pi\left(\frac{t}{t+1}T(X_n)+\frac1{t+1}P\right).
\tag{1}
$$

Randomize the entire input selection independently in the separate runs before keeping each part. The term with $P$ returns some of the original preparation to the experiment. No thermal bath or target temperature enters (1). Independent repetitions, mixing weights, the idle branch, a partition and selection of outputs are input.

**Main theorem, unassisted.** Use $X_{n+1}=\Pi T(X_n)$ from the first step. For every full-rank product start, the [interior theorem](Interior.md) bounds each local eigenvalue below by a common $\epsilon>0$. For $l$ sites and the gap $\lambda$ in Section 3, equations (3) and (4) with $m=\epsilon^l$ then yield

$$
d_n\le d_0(1+2w_0\lambda\epsilon^l)^{-n}.
$$

Here use (4) before capping its coefficient at one and the unassisted accounting in Section 2. The target $\sigma$ and deficit $d_n$ are defined next. The proof of positivity uses a finite family of linear inequalities. It depends only on the update rule and the input minimum, avoiding any assumption of convergence.

**Companion theorem for (1).** Let $\sigma$ maximize entropy at the initial expectations of $\mathcal C$. Then $\sigma$ is unique, full rank and product. It commutes with every $U_i$. With natural logarithms, $d_n=D_{\rm rel}(X_n\Vert\sigma)$ satisfies

$$
d_n\le d_0\min\left(1,\frac{4}{b^2(n+1)^2}\right)
$$

for the strictly positive $b$ below. If $P\ne\sigma$, the product $(n+1)^2d_n$ tends to a strictly positive finite constant. After a finite burn-in the original preparation can be withdrawn and convergence is then at least geometric. Thus a lasting difference between the limiting states from two full-rank product preparations occurs **exactly when some additive conserved mean differs**, for the same parts and positive-weight moves.

If $\mathcal C=\mathcal A$, every one-part observable is preserved so $X_n=P=\sigma$. Take that case separately.

## 2. Exact accounting

The allowed states form a compact convex set containing $P$. A singular maximizer is excluded by mixing a fraction $\epsilon$ of $P$ into it. Each eigenvalue emerging from zero lies between $\epsilon\lambda_{\min}(P)$ and $O(\epsilon)$, and the other eigenvalues change by $O(\epsilon)$. The entropy gain on the kernel dominates. At the full-rank maximizer the derivative of entropy vanishes in all directions orthogonal to $\mathcal C$. Hence $\log\sigma\in\mathcal C$ since $I\in\mathcal C$. Its exponential factors over the parts, irrespective of whether different conserved operators commute. For any feasible $X$,

```math
d(X)=D_{\rm rel}(X\Vert\sigma)
=\mathrm{Tr}\, X(\log X-\log\sigma)=S(\sigma)-S(X).
```

Nonnegativity and strict equality at $\sigma$ give uniqueness. Taking marginals preserves all additive expectations, and every branch preserves those of $\mathcal C$. Thus (1) stays feasible. If the sole traceless line is spanned by $Q$, then $\sigma\propto e^{-\theta Q}$. Its mean strictly decreases with $\theta$ because the derivative is minus the variance. There is no requirement that $\theta$ be positive for an arbitrarily chosen orientation of $Q$.

Set $X=X_n$, $d'=d(Y)$, and

$$
G=\sum_i w_i D_{\rm rel}(U_i X U_i^\dagger\Vert Y),\qquad
e=d_0-D_{\rm rel}(P\Vert Y).
$$

Since $\log Y$ is additive, it has the same expectation before and after rebuilding. Expanding the relative entropies gives

```math
(t+1)d'=t\,d_n-tG+e.
\tag{2}
```

In particular $d_n\le d_0$ by induction. The unassisted step $Y=\Pi T(X)$ gives $d'=d_n-G$. Equality there requires $U_i X U_i^\dagger=Y$ for every $i$, including the idle branch, so $X=Y$.

## 3. The interior estimate

Write $`R=\log Y-\mathrm{proj}_{\mathcal C}\log Y`$ and $`r=\|R\|_F`$. For trace-zero Hermitian differences $H$ one has $`\|H\|_F\le\|H\|_1/\sqrt2`$ by splitting the signs of the spectrum. Quantum Pinsker gives $`D_{\rm rel}(A\Vert B)\ge\|A-B\|_1^2/2\ge\|A-B\|_F^2`$ for states. Equivalently the Frobenius bound follows directly from strong convexity on traceless directions. For relative-entropy bounds see [Audenaert and Eisert](https://arxiv.org/abs/quant-ph/0503218).

Conservation gives

```math
d'=\mathrm{Tr}(Y-\sigma)R-D_{\rm rel}(\sigma\Vert Y)
\le r^2/4,\qquad
e=\mathrm{Tr}(P-\sigma)R-D_{\rm rel}(\sigma\Vert Y)
\le\sqrt{d_0}\,r.
\tag{3}
```

The first uses $zr-z^2\le r^2/4$ with $`z=\|Y-\sigma\|_F`$.

Let $`p_*=\min_j\lambda_{\min}(P_j)>0`$ and let

```math
\lambda=\min_{\substack{A\in\mathcal A,\ A\perp\mathcal C\\\|A\|_F=1}}
\sum_i w_i\|[U_i,A]\|_F^2>0.
```

This is positive by compactness and the definition of $\mathcal C$. It is the first positive generalized eigenvalue in [Access](Access.md) using these weights. The choice between normalized and ordinary trace cancels in this quotient.

If $e>-2d'$, then $`-\mathrm{Tr}\,P\log Y<S(\sigma)+2d_0`$. Each local contribution is at least $`-p_*\log\lambda_{\min}(Y_j)`$. Summing and using the product form gives

```math
\lambda_{\min}(Y)\ \ge\ m=\exp[-(S(\sigma)+2d_0)/p_*].
```

Any known lower bound for $m$ suffices, for example $`D^{-3/p_*}`$. Put $b=\min(1,mw_0\lambda/2)$. We claim $G\ge b r^2$ in this branch.

For $H_i=U_i^\dagger\log(Y)U_i$, write $\bar H=\sum_i w_iH_i$, $`Z=\mathrm{Tr}\,\exp\bar H`$. Then

$$
G=D_{\rm rel}(X\Vert e^{\bar H}/Z)-\log Z\ge1-Z .
$$

On eigenvalues at least $\log m$, the scalar exponential is $m$-strongly convex. For Hermitian $A,B$ in this range apply the scalar tangent inequality to each eigenvalue pair with weight the squared overlap of their eigenvectors. Summation gives

```math
\mathrm{Tr}\, e^A\ge
\mathrm{Tr}\, e^B+\mathrm{Tr}\, e^B(A-B)+\frac m2\|A-B\|_F^2.
```

Average this with $A=H_i,B=\bar H$. The linear term cancels and each $`\mathrm{Tr}\,e^{H_i}=1`$. In the pairwise formula for variance retain only pairs with the idle branch. The result is

```math
G\ge\frac m2\sum_iw_i\|H_i-\bar H\|_F^2
\ge\frac{mw_0}{2}\sum_i w_i\|H_i-H_0\|_F^2
\ge b r^2 .
\tag{4}
```

For the last inequality subtract the commuting part of $\log Y$. This proof also applies whenever a lower bound on $\lambda_{\min}(Y)$ is independently supplied.

## 4. Convergence and withdrawing the seed

First suppose $bt<1$. Since $b\le1$ we have $b(t+1)\le2$, so $d'\le d_0$ suffices. Now suppose $bt\ge1$. If $e\le-2d'$, then $(t+3)d'\le t d_n$. The same inequality follows in the interior when $r\ge2\sqrt{d_0}/(bt)$, since

$$
e-tG\le\sqrt{d_0}r-tbr^2\le-tbr^2/2\le-2d'.
$$

Thus the inverse-square bound is preserved because $(t+1)^2\le t(t+3)$. Otherwise $d'\le r^2/4\le d_0/(bt)^2$ suffices. This proves the stated bound by induction.


Apply the same local bound to $`-\mathrm{Tr}\,P\log\sigma=S(\sigma)\le\log D`$. Thus $`s=D^{-1/p_*}\le\lambda_{\min}(\sigma)`$. Choose any $N$ with the proven bound on $d_N$ at most $s^2/8$. From this point use $Y=\Pi T(X)$ alone. Then $d'\le d_n$ and $`\|Y-\sigma\|_F\le\sqrt{d'}<s/2`$, so $Y\ge(s/2)I$. Equations (3) and (4) give

$$
d_{N+k}\le d_N(1+w_0\lambda s)^{-k}.
$$

The global constants can be exceedingly conservative. The one-step interior estimate also works with certified lower spectral bounds at the actual iterates.

[Rate.lean](Rate.lean) checks a scalar version of the induction under slightly looser residual inequalities. The entropy and matrix arguments here are written proofs. See [formal scope](Checks.md).

## 5. Sharp coefficient for the continuing schedule

The exponent two is exact whenever $P\ne\sigma$ and the initial fraction continues indefinitely. On traceless Hermitian perturbations let

```math
JZ=D\Pi_\sigma(Z)=\sum_j Z_j\otimes\sigma_{-j},\qquad
\|Z\|_*^2=\mathrm{Tr}(Z^\dagger Z\sigma^{-1}),
```

with factors put back in site order. Take the real part of the corresponding inner product. The residual $Z-JZ$ has zero marginals, and $(JZ)\sigma^{-1}$ is an additive complex matrix. Thus $J$ is an orthogonal projection for this inner product. Each conjugation is isometric since it preserves $\sigma$.

On $V=\mathcal C^\perp$ in the original trace pairing, $M=JT$ maps $V$ into itself and contracts strictly in the starred norm. Equality would require all conjugates of $Z$ to coincide by the equality case for a convex combination of equal-length vectors. The idle term makes each equal to $Z$. Equality also requires $JZ=Z$. Then $Z\sigma^{-1}$ is an additive matrix commuting with every move. Its Hermitian real and imaginary parts belong to $\mathcal C$, hence $`\mathrm{Tr}\,Z(Z\sigma^{-1})=0`$ and $Z=0$. Compactness gives a uniform factor below one.

Set $z_n=(n+1)(X_n-\sigma)$. It is bounded by Section 4 and norm equivalence. The product map is polynomial, so expansion of (1) gives

$$
z_{n+1}=Mz_n+J(P-\sigma)+O(1/(n+1)).
$$

Iteration of the strict contraction with a vanishing remainder gives $`z_n\to Z_*=(I-M)^{-1}J(P-\sigma)`$ on $V$. This vector is nonzero since distinct products have distinct marginals. Taylor expansion of relative entropy at a positive state gives

```math
\lim_{n\to\infty}(n+1)^2 d_n
=\tfrac12\mathrm{Tr}\left[Z_*D\log_\sigma(Z_*)\right]>0.
```

Indeed the trace-zero first variation vanishes and differentiating the integral for the matrix logarithm yields $D\log_\sigma(H)=\int_0^\infty(\sigma+uI)^{-1}H(\sigma+uI)^{-1}du$. The integrand in the quadratic form is a squared Frobenius norm after conjugating $H$ by the inverse square root. The [replay](rebuild.txt) compares the coefficient computed by linearization with the observed scaled deficit. For the two chains it predicts 7.738393 and 8.144871. The step-2000 estimates are 7.735814 and 8.141883.

## 6. Support, failures and a sufficient condition without reseeding

For a singular input $\rho$ start at $\Pi\rho$ and apply the unassisted step. Local supports are nested because the idle branch has positive weight. There are at most $`\sum_j(\dim\mathcal H_j-\mathrm{rank}\,\rho_j)`$ strict increases of their rank sum. At the first plateau the output of every positive-weight branch lies inside the same product support. Indeed a zero probability for any complementary local projector is zero for each positive summand. Each unitary therefore maps that support onto itself. Restrict to it and restart (1) with the current product as $P$. Recompute $\mathcal C$ in this sector. New conserved quantities can appear.

Dropping this qualification is false. On two bits take idle, separate diagonal sign flips and basis transpositions connecting just the three states other than $00$. The full common commutant is spanned by $I$ and the projector onto $00$. Only the scalar line is additive. Globally the maximum is $I/4$, yet the pure $00$ state never moves.

For the unassisted step, entropy is nondecreasing even at singular states. Concavity under mixing and subadditivity under rebuilding give this directly. Equality requires every branch equal by strict concavity, and a product output before rebuilding. Thus equality at a product input requires a common fixed state. By continuity the entropy gain vanishes at every accumulation point. A full-rank fixed product has commuting additive logarithm and hence equals $\sigma$ at the prescribed means. Consequently if there is a full-rank feasible state and **every singular fixed product at these means has entropy below some attained entropy**, the unassisted iteration converges to $\sigma$. The same interior estimate gives a geometric tail. [The chain](Chain.md) excludes all singular products of positive entropy by its interaction rules.

## 7. Relation to existing work

Quantum collision invariants, entropy production and linearization have direct precedents in the [quantum Kac model of Carlen, Carvalho and Loss](https://arxiv.org/abs/1804.10280). Recombination with preserved marginals has a classical literature including [Caputo and Sinclair](https://arxiv.org/abs/1609.06897). The generalized Gibbs form with noncommuting charges is also established in other settings, including [Yunger Halpern and collaborators](https://arxiv.org/abs/1512.01189). The claim here concerns a specified discrete preparation rule, the rate for that rule and how to test what its equilibrium fails to identify. No priority claim is required.
