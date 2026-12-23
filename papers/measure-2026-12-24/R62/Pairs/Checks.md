# Spectral checks and a stable way to recover the vertical curvature

[Pair reconstruction](README.md) · [Replay](check.py) · [Output](results.txt)

Run `python check.py` with NumPy and SymPy. The test runs single threaded. We use the dimensions $k,s,N$ and ascending eigenvalues $\lambda$ of the [main argument](README.md).

## 1. Unknown common vertical curvature without a gap assumption

There is a direct stable alternative to recognizing exact multiplicities. When all vertical eigenvalues equal the same unknown $c$, set
$$
 p=2\lceil k/2\rceil,\qquad q=2\lfloor k/2\rfloor .
$$
Then for $k\ge4$,
$$
 \boxed{\quad c=\max(0,\lambda_{N-p-1})+\min(0,\lambda_{q+2}).\quad}
$$
The worst error is at most $2\delta$ for operator error $\delta$, even at $c=0$. For $k\ge6$ the simpler $c=\lambda_{2k+2}$ has error at most $\delta$.

**Reason.** On any real vector $v$ the Hermitian matrix $aa^T-iS$ has quadratic form $(a\cdot v)^2$. A positive complex subspace of dimension $d$ has real dimension $2d$ in ambient real dimension $2k$. It intersects the real hyperplane $v\in\mathbb R^k$, $a\cdot v=0$ trivially. Hence $2d+k-1\le2k$. A negative subspace must avoid the entire real $k$-plane. Doubling multiplicities gives at most $p$ positive and $q$ negative mixed eigenvalues.

When $c>0$ the compression has at most $p$ values above $c$, at least $s$ equal to $c$, and at most $q$ below zero. Since $s\ge p+2$ for $k\ge4$, the $`(p+1)`$st and $`(p+2)`$nd from the top both equal $c$. Interlacing pins the full $`(p+2)`$nd from the top at $c$ and leaves the $`(q+2)`$nd from below nonnegative. Reverse the roles for $c<0$. At zero both selected values are zero. For $k\ge6$ there are $2k$ mixed values and $s\ge2k+2$ copies of $c$, so compression positions $2k+1,2k+2$ are both $c$. The bounds follow by the min–max principle. The access requirements for these larger metrics in the main paper still apply.

## 2. Calibration error

For a continuous extension to arbitrary noisy ordered data write $r=\lfloor N/2\rfloor$ and use
$$
 D(\lambda,c)=\sum_i\lambda_i+(k-s)c+
 \sum_{j=1}^r [\min(0,\lambda_{2j}-c)+\max(0,\lambda_{N+1-2j}-c)].
$$
This agrees with $\kappa$ on exact data. Interlacing supplies the negative and positive parts of $\mu_j-c$ from the respective ends. Terms beyond $k$ vanish on compatible inputs. Keeping all $r$ terms specifies the convention outside the model.

For fixed $c$, the Lipschitz constant in maximum eigenvalue error is $N+r$. For odd $N$ the sum just selects the even entries minus $c$ per entry. For even $N$, regroup into consecutive ordered pairs $l\le u$, each contributing $\min(u-c,0)+\max(l-c,0)$. This is the projection of $c$ onto $[l,u]$ minus $c$. Moving both endpoints by at most $\delta$ changes it by at most $\delta$. The constant is attained by a positive scalar shift of zero data at $c=0$. The special four-direction formula in the main paper has a smaller constant when flat fibers are known.

Holding $\lambda$ fixed, increasing $c$ by $d>0$ lowers $D$ by between $\lfloor3s/2\rfloor d$ and $\lceil3s/2\rceil d$. Indeed for even $N$ at most one pair contains $c$ in its interior. Each pair contributes slope $-1$ outside and zero inside. For odd $N$ the slope of $D$ is exactly $-3s/2$. Integrating gives both bounds including ties. These error estimates combine by the triangle inequality when estimating $c$ from the noisy spectrum.

## 3. What is tested

In wedge order $12,1i,2i,ij$, the first Bianchi identity fixes the horizontal-to-vertical row to $2S_{ij}$. At $k=2$, let $M$ be the mixed block, $w$ its coupling column to the horizontal plane, $t=S_{12}$ and $Q(x)=x^2-mx-t^2$. SymPy checks $Q(M)=0$ and the full polynomial identity

```math
 \det(xI-\mathcal B)=Q(x)\left\{
 [(x-c)(x-\kappa+3m)-4t^2]Q(x)
 -(x-c)w^T[(x-m)I+M]w\right\}.
```

The 512 seeded examples include zero matrices, repeated skew blocks, close and exact ties, random orthogonal changes induced from tangent coordinates and arbitrary changes of wedge basis. The replay also tests unequal supplied vertical spectra, incorrect scalar calibrations and general symmetric perturbations. Ties in the floating-point count check use a tolerance for roundoff. That clustering is not a certified inverse for noisy arbitrary vertical spectra. These matrix tests do not establish geometric realizability of every input.
