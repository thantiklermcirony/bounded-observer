# When can an observer combine routes while leaving an old record alone?

**Daniel John Murray · Working note after R551 · 1 January 2027 · Written argument for review**

[Calculation](pool.py) · [Output](pool.txt)

Suppose a sealed notebook rules out one of three possible routes. If we compare two routes, there is a notebook entry compatible with both. With all three routes there is no entry compatible with all of them. Does that prevent making the joint comparison even when an observer can manipulate every other part of the route register?

In the task below it prevents a specific physical operation. We require a **single successful outcome that leaves the data in an exact prescribed superposition**. Piecing together a number from separate pair experiments is a different task. In particular, if all pair scores are known on the same preparation, one can calculate the pooled quadratic score in R551 without physically producing that superposition.

## The task

Take $m$ alternatives with equal initial amplitudes. On each alternative $i$ let $z_i$ be the data and $\eta_i$ a fixed unit tag carried by the accessible register $A$ and the protected register $R$. The input is

$$
 m^{-1/2}\sum_i |i\rangle|\eta_i\rangle_{AR}|z_i\rangle.
$$

All spaces are finite. The observer has arbitrary coherent control of the label and $A$. The observer cannot act on $R$ or the data. All inaccessible purifying systems must be counted in $R$. Choose nonzero complex coefficients $c_i$ with $\sum_i |c_i|^2=1$. We ask for an instrument with a signalled success outcome that, for **every** choice of the data, leaves the unnormalized density matrix

```math
 \lambda\,\left|\sum_i c_i z_i\right\rangle\left\langle\sum_i c_i z_i\right|.
```

The success probability is $`\lambda\|\sum_i c_i z_i\|^2`$. The coefficient $\lambda$ is the probability for orthonormal data, which are included among the test inputs. The operation may depend on the tags and weights. No action is taken on the protected register, although conditioning on success may change its distribution. This distinction is essential.

## Result

Write $T_i$ for the coefficient matrix of the tag, with rows on $A$ and columns on $R$. Then $D_i=T_i^\dagger T_i$ is the transpose of the density matrix on $R$ in the chosen basis. Let $S$ be the intersection of the ranges of all $D_i$, and choose an isometric inclusion $B$ of that subspace. Use a superscript $+$ for the Moore–Penrose inverse. The largest coefficient is zero if $`S=\{0\}`$. Otherwise it is

```math
 M=\sum_i |c_i|^2 B^\dagger D_i^+ B,\qquad
 \boxed{\lambda_{\max}=\frac1m\mathrm{Tr}\, M^{-1}} .
```

Invert **after** restricting the weighted inverse sum to the common support. Simply inverting on the union of the supports would predict success even for perfectly distinguishable routes.

### Proof

Retain the successful instrument's ancillary systems, so its successful branch is a single contraction $V=[V_1\ \ldots\ V_m]$ from label and $A$ to some output space. Testing on orthogonal data fixes the Gram matrix of the outgoing tags to have rank one when $\lambda>0$. Thus for a common unit tag of coefficient matrix $X$ we must have

```math
 V_i T_i=\sqrt{m\lambda}\,c_i X,\qquad\mathrm{Tr}(X^\dagger X)=1.
```

This identity also suffices for arbitrary data. In particular $X$ vanishes on every $\ker T_i$, so $X=Y B^\dagger$ with $\mathrm{Tr}(Y^\dagger Y)=1$. If the support is zero this is impossible.

For fixed $X$ the least possible $VV^\dagger$ in the positive matrix order is obtained by $`V_i=\sqrt{m\lambda}\,c_i X T_i^+`$. Each other solution adds a map on the orthogonal complement of the range of $T_i$. Its cross terms with the minimum solution vanish, leaving a positive contribution. The minimum is $`m\lambda\, Y M Y^\dagger`$, since $T_i^+(T_i^+)^\dagger=D_i^+$.

The contraction condition is equivalent to $`m\lambda\, Y^\dagger Y\le M^{-1}`$ by taking the norm of $Y M^{1/2}$ and using its adjoint. Taking traces gives the bound. Choose $`Y^\dagger Y=M^{-1}/\mathrm{Tr}\,M^{-1}`$ and the minimum solution to attain it. Adding a failure branch with effect $I-V^\dagger V$ realizes the operation.

The full-rank formula uses a weighted matrix harmonic mean. The support restriction is related to [Anderson and Duffin on parallel addition](https://www.sciencedirect.com/science/article/pii/0022247X69902005) and [shorted operators](https://epubs.siam.org/doi/10.1137/0120053). See also [quantum erasure with limited access](https://arxiv.org/abs/1410.2313) on optimizing visibility. The task here specifies one exact output for arbitrary inputs. No priority claim is intended.

## Consequences

* Identical protected states give $\lambda_{\max}=1/m$. Two different pure protected states have disjoint one-dimensional supports, even when nearly parallel, so exact success has coefficient zero. This conclusion concerns exact recovery. High approximate visibility is compatible with this failure.
* For two equally weighted routes and protected distributions $(1-e,e)$ and $(e,1-e)$, the coefficient is $2e(1-e)$ if the observer controls the remaining purification. The purity and access assumptions matter.
* For $m$ possible routes take the protected state conditional on route $i$ to be uniform on all notebook entries except $i$. For a fresh equal preparation on any $k$ of the routes, the intersection has dimension $m-k$. The exact coefficient is $(m-k)/(k(m-1))$. Every proper subset works. With three routes each pair has coefficient $1/4$ and all three have zero. Restricting an original $m$-route launch to $k$ routes would additionally cost the selection probability $k/m$.

The [script](pool.py) checks the attaining contraction and a violated block inequality for a 0.1% increase in the same attained coefficient matrix, along with 63 subset calculations and 120 complex examples. The general upper bound rests on the written proof. No Lean check or physical data are claimed for this note.

## What this leaves open

The R551 inconsistency is logical. Here the complete model is lawful and the obstruction concerns one operation an observer can perform. Even in this case a stable observer with access to all pair experiments could estimate the pooled score. The next question is how to bound the cost of that estimation and test the stability of the apparatus without presuming all pairs came from one preparation. A failure of exact pooling alone would not invalidate the R551 inference.
