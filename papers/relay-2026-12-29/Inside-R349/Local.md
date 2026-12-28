# One detector and two flips predict a global change

**R349 · Exact inverse theorem under a band assumption**  
[Study guide](README.md) · [Wave model and tree identity](Web.md) · [Calculation](local_web.py) · [Results](local_web.txt)

Prepare a signal on bond $e$. Wait two ticks. Reverse the sign at $f$. Wait three. Reverse the sign at $g$. Wait two. Ask one question at $e$.

**Did the signal come back?**

On the two four-site layouts in [Web](Web.md), the chance is about **8% for a star and 71% for a triangle**. This predicts whether doubling the weights of all three marked bonds will increase the weighted tree sum from 16 to 50 or to 49. The apparatus never compares a pair of histories, prepares a superposition of input labels, measures a complex number or changes a bond weight during this test.

The larger result below uses only this type of question, with varied delays. The number of flips per trial stays at two or less even if many more bonds are to be changed.

## 1. A seven-tick experiment

Use the unit complete graph on four sites, with one scalar field, unaltered site rates, tick duration $h=\pi/6$ and arbitrary common tick phase. The marked bonds $e,f,g$ are either $(01,02,03)$ or $(01,02,12)$. For waits $a,b,c$ the measured probability is

$$
p_{abc}=|\langle e|U^c R_g U^b R_f U^a|e\rangle|^2,
\qquad R_f=I-2|f\rangle\langle f|.
$$

In the notation of [Web](Web.md) write $d_t=1-\cos(\pi t/3)$ and $s=\Pi_{ef}\Pi_{fg}\Pi_{ge}$. The bond block after $t$ ticks, with the common phase removed, is $I-d_t\Pi$. Here $\Pi_{ee}=1/2$, all three pair magnitudes are $1/4$, and $s$ is $+1/64$ for a star and $-1/64$ for a triangle. Expanding the two flips gives the real amplitude

```math
A_{abc}=1-\frac{d_{a+b+c}}2
-\frac{d_a d_{b+c}+d_c d_{a+b}}8-4d_a d_b d_c\,s,
\qquad p_{abc}=A_{abc}^2.
```

| Waits | Star | Triangle |
|---|---:|---:|
| 1, 1, 1 | 625/16384 | 529/16384 |
| 2, 2, 3 | 0 | 81/256 |
| 2, 3, 2 | 81/1024 | 729/1024 |

For waits $2,3,2$ the amplitude $9/16-18s$ is positive in either case. Substitution into the doubling ratio $99/32+2s$ gives

$$
\frac{\tau'}{\tau}=\frac{101}{32}-\frac{\sqrt{p_{232}}}{9}.
$$

This one-number formula requires the stated promise of two possible layouts. The exact probability gap $81/128$ is maximal for this two-flip protocol. Each lag has period six, so the rational calculation checks all 216 triples. One flip could never distinguish the two layouts since it involves just $e$ and one other bond. A relabeling of the four sites identifies either such pair.

As an illustration of sampling cost, suppose that the apparatus and the two hypotheses are exact and trials are independent. Choose the triangle for at least six returns in 16 trials. The binomial upper tail for the star is about 0.000977 and the lower tail for the triangle about 0.001080. These figures omit drift, loss and other model errors. They do not bound error in the general inverse problem.

## 2. General result and assumptions

Let $H$ be a finite real symmetric block matrix with zero diagonal blocks, and let $U=e^{i\phi}\exp(-ihH)$ with $h>0$ and **known** $h\lVert H\rVert<\pi/2$. Let $C(t)=\exp(-ithH)$. Only labels in one block are used. Its entries of $C(t)$ are real, symmetric and even in $t$, since the odd powers of $H$ vanish in that block. Define

$$
\mu(t)=C_{ee}(t),\qquad v_f(t)=C_{ef}(t).
$$

Call a label $f\ne e$ directly visible when $v_f$ is not identically zero. This condition concerns propagation without any control. It is testable by the procedure below.

**Theorem.** Prepare and detect only at $e$. Allow zero, one or two individual sign flips per trial on other labels, including two flips on the same label, at positive integer lags. Exact return probabilities for finitely many distinct programs identify the restriction of the zero-frequency projector $Z$ to $e$ and all directly visible marked labels, up to an independent choice of sign for each label. No bound on the device dimension is needed. Estimating those probabilities from individual outcomes is a separate statistical problem.

Consequently all signed cycle products of $Z$ are determined. For the scalar bond model, the same holds for $\Pi=I-Z_{\rm bonds}$. All principal minors are unchanged by label signs, so the determinant in [Web](Web.md) predicts the tree ratio for **any prescribed positive weight multipliers on this set**. Kinetic rates are held fixed. The bare site case also gives the site zero-mode weights when the detector and accessible labels lie in the site block.

## 3. Bare returns determine the frequencies visible at the detector

By spectral decomposition,

$$
\mu(t)=\sum_{\theta\in T}w_\theta e^{it\theta},
\qquad w_\theta>0,\qquad \sum_\theta w_\theta=1.
$$

The phases $T$ are distinct and contained in $(-\pi/2,\pi/2)$. They occur with equal weights at opposite signs. In particular $\mu(0)=1$ and $\mu(1)>0$. In the general one-detector problem the choice of phase per tick is free. This model supplies a convention through the positive bare one-tick amplitude.

The idle probability is $\mu(t)^2$. Its frequency set is $\Omega=T+T$ with positive weights given by convolution. All sums lie strictly between $-\pi$ and $\pi$, so they can be read as real numbers without wraparound. The first singular Toeplitz matrix of probabilities $`[p(v-u)]_{u,v=0}^K`$, using $p(-t)=p(t)$, identifies $K=|\Omega|$. Indeed this matrix is a Vandermonde Gram matrix with positive weights. Its first kernel polynomial vanishes exactly at $e^{i\omega}$ for $\omega\in\Omega$. Solving the Vandermonde system gives the weights.

The convolution square on the line has a unique positive finite square root here. Its least atom is twice the least original frequency and has weight equal to that original weight squared. After subtracting all ordered sums among the already recovered atoms, the least remaining atom must be the least original frequency plus the next unknown one. Its weight is twice the product of their weights. Repeat until exhausted. This determines $T$, the $w_\theta$ and $\mu$.

Write $k=|T|$. Every $v_f$ has frequencies in $T$, since the spectral projections invisible to $e$ have zero $e$ row. Any function with frequencies in $\Omega$ is fixed by its values on $1,\ldots,K$, by Vandermonde invertibility. The same statement holds in each variable on the square grid. Consequently products of two functions with frequencies in $T$ are identified as analytic functions of real lag, even though all experimental waits are integers.

## 4. One flip finds each visible contact up to sign

With one flip at $f$, the return is the square of

$$
L_f(a,c)=\mu(a+c)-2v_f(a)v_f(c).
$$

For fixed $c$ this is an amplitude with frequencies in $T$ as a function of $a$. On the grid $1\le a\le K$, its square therefore determines the entire squared function. Two analytic candidates with identical squares agree up to one overall sign, since the product of their sum and difference vanishes identically. If $\mu(c)\ne0$, then $L_f(0,c)=\mu(c)$ fixes that sign. This value at zero is inferred, so no simultaneous pulse and preparation are required.

Recover $v_f(a)v_f(c)$ by subtraction. Taking $a=c$ gives $v_f(c)^2$. If $v_f$ is nonzero, some $`c\in\{1,\ldots,K\}`$ has $\mu(c)v_f(c)\ne0$. Otherwise the product vanishes on the grid and hence identically, contradicting analyticity and $\mu(0)=1$. Choose such a $c$, set $v_f(c)>0$ as a basis convention and divide. This recovers the entire $v_f$ up to its one label sign. If the grid search fails, the label is invisible.

Whenever any other label is visible, $k\ge3$. For one frequency only zero is possible. For two, only a pair of opposite signs is possible. In either case the even function $v_f$ with $v_f(0)=0$ vanishes identically.

## 5. Two flips recover transfer between the contacts

Choose visible $f,g$, possibly equal, and fix an arbitrary positive middle lag $b$. The unknown is $m=C_{fg}(b)$ in the chosen sign conventions. For outer waits $a,c$ define the known quantities

$$
u=v_f(a)v_g(c),\qquad
D=\mu(a+b+c)-2v_f(a)v_f(b+c)-2v_g(c)v_g(a+b).
$$

The two-flip probability is $(D+4um)^2$. Subtract $D^2$ and solve the linear equations with columns $8uD$ and $16u^2$ for $m$ and $m^2$ on the $K$ by $K$ grid. The second value checks the first.

**Why the two columns are always independent.** The second column is nonzero. Dependence would give $u(D-\alpha u)=0$ on the grid for some scalar $\alpha$. This product has frequencies in $\Omega$ in each variable. Grid uniqueness and analyticity imply $D=\alpha u$ identically, since $u$ is nonzero on an open set. Rearranging would then give

$$
\mu(a+b+c)=v_f(a)[2v_f(b+c)+\alpha v_g(c)]
+2v_g(a+b)v_g(c).
$$

The right side as a matrix in $a,c$ has rank at most two. On $a,c=1,\ldots,k$ the left side factors as a square Vandermonde matrix, an invertible diagonal with entries $w_\theta e^{ib\theta}$ and the transpose of the Vandermonde matrix. Its rank is $k\ge3$. This contradiction proves independence, even when the transfer vanishes at the chosen middle lag.

The inner lag can now be varied independently of the outer grid. A mode absent at $e$ can contribute to $C_{fg}(b)$. For each $f$, use $g=f$ and the first singular Toeplitz matrix of $C_{ff}(b)$ to recover the polynomial with roots at exactly the phases visible to $f$. If phase one is absent, the $f$ row of $Z$ vanishes. Otherwise remove the factor $z-1$ and normalize the quotient at one. Applying this polynomial in $C(1)$ to $|f\rangle$ gives $Z|f\rangle$, since only frequency zero has phase one in the band. Taking components at $g$ needs only a finite linear combination of the recovered transfers and the known lag-zero identity. This proves the theorem.

## 6. A genuine failure of identification

On the complete four-site graph take $e=01$, with only the opposite bond $f=23$ available for flips. Give $f$ weight $y=1$ or $2$ and leave everything else at one. The incidence row of $e$ is orthogonal to that of $f$. The vertex Laplacian is the original one plus $(y-1)B_f^\top B_f$, so $B_e^\top$ keeps its eigenvalue four. Thus $C_{ee}(t)=(1+\cos(2ht))/2$ and $C_{ef}(t)=0$ for both weights. Every sequence of flips at $f$ leaves the signal unchanged. Both devices satisfy the band bound at $h=\pi/6$.

The tree sum is $8(1+y)$ because half the unit trees contain $f$. Doubling $f$ gives ratios **3/2 and 5/3**. Even unlimited observations of this kind cannot distinguish the answers. Extra intermediate contacts could change accessibility. The theorem requires direct visibility and makes no assertion of necessity when other contacts are available.

## Reproduce and scope

Run **python -B local_web.py** with Python 3.11 and NumPy. The script checks the two-layout probabilities, exact binomial tails and a frequency hidden at the detector on a modified four-site graph. It also recovers every principal minor on the marked sets of a nonuniform triangle and a five-site example. The learner receives a probability function and control labels. The simulation uses the full matrices separately to check the result.

The proof assumes finite coherent dynamics, real bipartite structure, the strict band bound and exact probabilities. Closely spaced modes, tiny overlaps and near singularity can make inversion unstable. The implementation uses a finite safety guard on the printed fixtures and enumerates candidate signs, with no scalability claim. These are synthetic checks of a paper proof. No experimental validation or Lean verification of this inverse theorem is claimed.
