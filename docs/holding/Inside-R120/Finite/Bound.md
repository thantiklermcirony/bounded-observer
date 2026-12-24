[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R120/Finite/Bound.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# The hidden-square test and its entropy cost

[Experiment](README.md) · [Construction](Build.md) · [Checks](../../../../papers/records-2026-12-25/Inside-R120/Finite/check.py)

Take $K=\lfloor\sqrt N\rfloor$, $w_k=(1-k/(K+1))^2/k$ and $W_K=\sum_{k=1}^K w_k=H_K-3K/(2(K+1))$ where $H_K$ is the harmonic number. Define
$$
 z=\sum_{k=1}^K w_k v(k),\qquad
 C_D=\frac{\pi}{2D}\sum_{j=1}^D\left|\cot\frac{(2j-1)\pi}{2D}\right|.
$$
For one fixed terminal pointer,
$$
 \boxed{ z\le C_D,\qquad C_T\ge z-1-\log z\quad\text{if }z>1. }
$$
These bounds apply to the weighted mean. Uniform contrast $\eta$ implies $z\ge\eta W_K$. Since $C_D=\log D+O(1)$ and $W_K=\log K+O(1)$, the two lower bounds in the [theorem](README.md) follow. For the first asymptotic, pair angles across $\pi/2$ and replace $\cot u$ on $(0,\pi/2]$ by $1/u$ with bounded error.

## 1. Turn a weighted experiment into an ordering of energies

Work in an eigenbasis of $T$, writing $t_i$ for its entries with repetitions. The diagonal blocks of $\rho$ can be diagonalized in their own eigenspaces. For a strict order of the basis vectors define the skew-Hermitian matrix
$$
 B_{ij}=\rho_{ij}\mathrm{sign}(\mathrm{rank}(i)-\mathrm{rank}(j)).
$$
The sign on the diagonal is zero. We first show

```math
 z\le\frac{\pi}{2}\max_{\rm orders}\|B\|_1. \tag{1}
```

Here the norm is the sum of singular values. The order is a mathematical bound, never passed to the reader.

The weighted half-difference of pointer states has entries

```math
 -i\,\rho_{ij}\sum_{k=1}^K w_k\sin(k(t_i-t_j)).
```

On the circle the function $h(\theta)=(\pi-\theta)/2$ for $0<\theta<2\pi$ has sine coefficients $1/k$ by integration. Independently perturb each $t_i$ by an angle with probability density
$$
 F_{K+1}(u)=\frac1{K+1}\left|\sum_{l=0}^K e^{ilu}\right|^2
$$
relative to $du/(2\pi)$. Its $`k`$th Fourier coefficient is $`(1-|k|/(K+1))_+`$. For $i\ne j$ averaging $h$ at the difference of perturbed angles gives exactly the finite weighted sine sum. Now cut the circle uniformly and order the perturbed angles in the positive direction from the cut. For oriented difference $\theta$ the mean sign of the order is $1-\theta/\pi$. Ties have probability zero. Thus the half-difference is the average of $-i\pi B/2$. Its trace against the same Hermitian contraction $M$ is bounded by (1). This averaging step would fail for a different $M$ at each $k$.

## 2. Count the coherent areas

For this step purify the register and permit measurement on its purification, giving an upper bound. A pure state has just one occupied direction per distinct area. Its amplitudes can be taken as $\sqrt{p_i}$ in that basis. For an order of these directions,

```math
 \det(I+tB)=\sum_{l\ {\rm even}} e_l(p)\,t^l ,
```

where $e_l$ is the elementary symmetric polynomial in the weights. In fact each principal minor is the product of its weights times the determinant of the corresponding unweighted ordered sign matrix. The latter determinant is zero for odd size and one for even size. To verify the even case, eliminate the leading two by two block with entries $0,-1,1,0$. It has determinant one and the off-diagonal coupling to the rest has identical rows, so its Schur correction vanishes. Continue by pairs.

Each $e_l$ is largest at uniform weights. Averaging two entries keeps their sum fixed and increases their product, and all coefficients of the product are nonnegative. Repeatedly averaging a maximum and a minimum converges to uniform weights, since the decrease in the sum of squares is half the squared range.

For any skew-Hermitian $B$,

```math
 \int_0^\infty\log|\det(I+tB)|\,\frac{dt}{t^2}
     =\frac\pi2\|B\|_1 . \tag{2}
```

Diagonalize and integrate $\log(1+t^2\lambda^2)/2$ against $dt/t^2$ by parts for each eigenvalue $i\lambda$. Thus the uniform law bounds every order and choice of weights. Its determinant is $((1+t/D)^D+(1-t/D)^D)/2$. Taking the roots gives singular values $|\cot((2j-1)\pi/(2D))|/D$, including the zero singular value for odd $D$. Equation (1) proves the first bound. The estimate maximizes an intermediate matrix norm. Equality for an arbitrary finite placement menu is not required.

## 3. Count coherence even in mixed states

Return to the original $\rho$, including all accessible degenerate labels. No purification is used in this step. In the chosen basis the diagonal entries $p_i$ are the eigenvalues of the dephased state. For any strict order, $\rho+B$ is triangular in that order, with diagonal $p_i$. Put $C=I+t\rho$. Define
$$
 R(t)=\log|\det(C+tB)|-\log\det C
      =\sum_i\log(1+t p_i)-\sum_i\log(1+t\lambda_i),
$$
where $\lambda_i$ are the eigenvalues of $\rho$. Integration by parts and $\sum p_i=\sum\lambda_i=1$ give

```math
 \int_0^\infty R(t)\,\frac{dt}{t^2}
       =\sum_i\lambda_i\log\lambda_i-\sum_i p_i\log p_i=C_T . \tag{3}
```

Zero eigenvalues contribute zero. This identity is why a mere count of classical control labels can overstate the available resource.

For any $\delta>0$ replace each eigenvalue of $C$ above $1+\delta$ by $1+\delta$, giving $C_0$. Increasing a positive definite $A$ in positive semidefinite order can only increase $\log|\det(A+tB)|$. Along $A+sH$ with $H\ge0$ the derivative is the trace of $H$ times the Hermitian part of $(A+sH+tB)^{-1}$. That Hermitian part is $`X^{-*}(A+sH)X^{-1}`$ for $X=A+sH+tB$, and is positive. Hence
$$
 R(t)\ge\log|\det(I+t C_0^{-1/2}BC_0^{-1/2})|
            -\log\det(C C_0^{-1}).
$$
Each singular value of $C_0^{-1/2}BC_0^{-1/2}$ is at least the corresponding singular value of $B$ divided by $1+\delta$. Indeed multiplying back on each side by $C_0^{1/2}$ increases a singular value by at most that factor in total, by the best low-rank approximation characterization. Both matrices are skew-Hermitian. The first term therefore dominates $\log|\det(I+tB/(1+\delta))|$.

For each positive eigenvalue $\lambda$ the integral of its penalty is
$$
 \int_{\delta/\lambda}^{\infty}
     \log\left(\frac{1+t\lambda}{1+\delta}\right)\frac{dt}{t^2}
      =\lambda\log(1+1/\delta).
$$
These sum to $\log(1+1/\delta)$. Equations (2) and (3) prove

```math
 C_T\ge\frac{\pi\|B\|_1}{2(1+\delta)}-\log(1+1/\delta)
      \ge\frac{z}{1+\delta}-\log(1+1/\delta)
```

when $B$ is a maximizing order in (1). Take $\delta=1/(z-1)$ for $z>1$. A mixed classical register with unrestricted extra dimensions cannot bypass this lower bound.

## 4. What changes when energy selects the terminal effect

Let the register have $D$ occupied areas. For any integer $L\ge2$ with $L^{D-1}\le K$, apply the pigeonhole argument to $0,\ldots,L^{D-1}$ times the vector $`((t_j-t_1)/\pi)_{j>1}`$ modulo one, using $L$ equal bins on each axis. A difference $1\le k\le K$ gives

```math
 \left\|e^{-2ik(T-t_1I)}-I\right\|\le 2\pi/L
```

on the occupied subspace. Even with an arbitrary energy-indexed terminal effect the contrast at $n=k^2$ is at most $2\pi/L$ by trace distance. Choose a fixed $L>2\pi/\eta$ to obtain the logarithmic lower bound on $D_{\rm res}$. The matching construction in [Build.md](Build.md) uses the extra access explicitly.

For context, the exact order of magnitude of triangular Schur truncation in finite dimension belongs to a broader literature on [Schur multipliers](https://arxiv.org/abs/math/0506073). The derivations here give the specific finite probability certificate and entropy inequality from the detector model. No priority claim is made.
