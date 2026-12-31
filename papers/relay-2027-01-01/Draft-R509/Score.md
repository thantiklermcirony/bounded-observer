# One score for the comparison

The score is the minus rate on distinct labels minus the minus rate on matching labels. Once the average output has been checked, a score of $1/2$ on $m$ designated labels fixes both sign branches and certifies that those labels form an orthonormal basis. No label needs a separately stipulated zero rate.

## Model and checks

The input and retained output carriers all have the same complex Hilbert space $H$ of unknown dimension $d\le m$, with $m\ge2$. The fixed, memoryless device has positive real-linear branches $F_\pm$ from Hermitian operators on $H\otimes H$ to Hermitian operators on $H$. Their sum $N$ preserves trace. Positivity applies to all joint positive operators. Randomize the input order fairly and independently on every use. The symbols denote the resulting averaged maps. The only information passed between uses is the specified carrier. In particular the device has no access to the preparation labels or random choices.

Prepare $n=m^2$ unknown densities $\rho_i$ independently and reproducibly. Use the same preparation for a given label in either slot. Write

```math
p(X,Y)=\mathrm{Tr}\, F_-(X\otimes Y),\qquad
g(X,Y)=p(X,Y)-\tfrac12[p(X,X)+p(Y,Y)].
```

These are calculated from minus rates on states. Symmetry and bilinearity of $p$ give $g(X,Y)=-p(X-Y,X-Y)/2$.

1. **Spanning check.** Measure $T_{ij}=p(\rho_i,\rho_j)$. Require $c^\mathsf{T}Tc<0$ for every nonzero real $c$ with $\sum_i c_i=0$. This is an eigenvalue check on the measured table.
2. **Return check.** For a uniformly drawn ordered pair $i,j$ from all $n$ labels, including repeats, let $R_{ij}=N(\rho_i\otimes\rho_j)$ be the retained output with the sign ignored. Prepare $M_{ij}=(\rho_i+\rho_j)/2$ by a fair coin. Require the single average $`L=\mathbb E_{i,j}\,g(R_{ij},M_{ij})=0`$. Every copy in a rate comes from a fresh preparation conditional on the same $i,j$. For example, $p(R_{ij},R_{ij})$ uses two independent returns followed by a third comparison.
3. **Comparison score.** Designate the first $m$ labels. Require

```math
C=\frac{1}{m(m-1)}\sum_{\substack{i,j\le m\\i\ne j}}T_{ij}
-\frac1m\sum_{i\le m}T_{ii}=\frac12 .
```

This is the average of $g(\rho_i,\rho_j)$ over distinct designated labels. It uses the original table.

Then $d=m$, the $n$ densities span the Hermitian space, the first $m$ are projectors onto an orthonormal basis, and for all Hermitian $X,Y$,

```math
F_\pm(X\otimes Y)=\tfrac14\big[X\mathrm{Tr}\,Y+Y\mathrm{Tr}\,X\ \pm(XY+YX)\big].
```

Conversely these maps pass the checks with any spanning family whose designated labels form such a basis. The other labels need no prescribed phases or purities.

## Why one average checks the return

Any linear dependence among the densities has coefficients summing to zero by trace. It would give $c^\mathsf{T}Tc=0$. Hence the $n$ labels are independent, forcing $m^2=n\le d^2\le m^2$. The zero-sum combinations now cover the entire traceless space. Thus $g(X,Y)\ge0$ for any two densities, with equality exactly when $X=Y$. Every pair in $L$ has positive sampling weight, so $R_{ij}=M_{ij}$ for every pair. The product basis gives

```math
N(W)=\tfrac12(\mathrm{Tr}_1 W+\mathrm{Tr}_2 W).
```

For the ideal branches, $`p(X,Y)=(\mathrm{Tr}\,X\mathrm{Tr}\,Y-\mathrm{Tr}\,XY)/2`$, which verifies the strict sign on zero-sum combinations of any basis of densities.

There is also a direct estimate for imperfect returns. Let $\gamma>0$ be the minimum of $-c^\mathsf{T}Tc$ on unit zero-sum coefficient vectors. Writing $R_{ij}-M_{ij}=\sum_k c_k\rho_k$ gives $`\|R_{ij}-M_{ij}\|_1\le\sqrt n\,\|c\|_2`$ and $`2g(R_{ij},M_{ij})\ge\gamma\|c\|_2^2`$. Consequently

```math
\mathbb E_{i,j}\|R_{ij}-M_{ij}\|_1^2\le 2nL/\gamma.
```

This estimate uses the underlying probabilities. The comparison bound below assumes exact returns.

The strict sign matters for this particular average. If only full rank of $T$ is checked, the labels still span and the probes $`p(\,\cdot\,,\rho_k)`$ separate all Hermitian operators. In that case use the average of $[p(R_{ij},\rho_k)-p(M_{ij},\rho_k)]^2$ over all $i,j,k$ and require zero. Two independent trials of the rate difference at fixed $i,j,k$ give an unbiased product estimate of its square.

## Why the comparison score is bounded

Write $S$ for swap and $P_\pm=(I\pm S)/2$. Order averaging removes the cross terms between these two subspaces. Split the minus probability into symmetric and antisymmetric contributions $p=q+b$, with

```math
q(X,Y)=\mathrm{Tr}\, F_-\big(P_+(X\otimes Y)P_+\big)
```

and $b$ defined using $P_-$. For densities $\rho,\sigma$, positivity and trace preservation give

```math
0\le b(\rho,\sigma)\le \tfrac12(1-\mathrm{Tr}\,\rho\sigma).
```

The needed fact about the symmetric contribution is $q(\Delta,\Delta)\ge0$ for every traceless Hermitian $\Delta$. This follows from the return map.

Use $D_v=|v\rangle\langle v|$ without normalization. For orthonormal $x,y$ set $a_x=p(D_x,D_x)$, $a_y=p(D_y,D_y)$, $w=x\otimes y+y\otimes x$ and $B=F_-(D_w)$. On two copies of any vector $v$ the bound

```math
0\le F_-(D_v\otimes D_v)\le N(D_v\otimes D_v)=\|v\|^2 D_v
```

forces the output to lie on the ray of $v$. The proportionality factor can depend on $v$.

For fixed $r>0$ average this minus output over $v=x+zy$ with $z=r,-r,ir,-ir$. Expanding $v\otimes v=x\otimes x+zw+z^2 y\otimes y$ gives the average
$$
K=a_xD_x+r^2B+r^4 a_yD_y .
$$
Each output lies in the plane of $x,y$ and its $yy$ entry is $r^2$ times its $xx$ entry. Hence $B$ is supported on that plane and $K_{yy}=r^2K_{xx}$. Comparing coefficients of $r^2$ and $r^4$ gives $B_{yy}=a_x$ and $B_{xx}=a_y$. As $P_+(x\otimes y)=w/2$, this proves
$$
q(D_x,D_y)=\tfrac14(a_x+a_y).
$$
In an orthonormal eigenbasis $x_i$ of $\Delta$ write its eigenvalues as $\lambda_i$ and $a_i=a_{x_i}$. Using $\sum_i\lambda_i=0$ gives
$$
q(\Delta,\Delta)=\sum_i a_i\lambda_i^2+
\tfrac14\sum_{i\ne j}(a_i+a_j)\lambda_i\lambda_j
=\tfrac12\sum_i a_i\lambda_i^2\ge0 .
$$
It follows that

```math
g(\rho,\sigma)
=b(\rho,\sigma)-\tfrac12[b(\rho,\rho)+b(\sigma,\sigma)]
-\tfrac12 q(\rho-\sigma,\rho-\sigma)
\le \tfrac12(1-\mathrm{Tr}\,\rho\sigma)\le\tfrac12 .
```

## Equality fixes the returned branches

Every distinct designated pair must attain the bound. Thus the $m$ supports are pairwise orthogonal. In dimension $m$ each is a single ray, giving an orthonormal basis $x_i$. For a pair of these rays the symmetric penalty is $(a_i+a_j)/4$, so all $a_i$ vanish. The formula for $q(D_{x_i},D_{x_j})$ now gives zero on every basis pair.

Let $E$ be the minus effect, $0\le E\le I$. The positive operator $P_+EP_+$ has zero trace by summing $q$ on the product basis. The positive residual $P_-(I-E)P_-$ also has zero trace since $b$ attains its upper bound on every distinct pair and the equal pairs have no antisymmetric component. Order averaging therefore gives $E=P_-$. On a positive input supported in the wrong block a branch has zero trace and must vanish. By linearity and order averaging,
$$
F_\pm(W)=N(P_\pm W P_\pm).
$$
The two partial traces of each projected block agree. Expanding either gives the claimed formula and a positive implementation. This conclusion concerns the retained output and sign of the averaged device. It does not determine a discarded second output or the response to a history of uses.

## Why leaving out even one matching label can fail

Consider a weaker test with every distinct designated pair at minus rate $1/2$ and only the first $m-1$ matching rates required to vanish. Use a spanning family containing the coordinate projectors $D_{e_i}$ as its designated labels. Fix $A=tD_{e_m}$ with $`0<t<1/2`$. For any $0\le B\le I$ define

```math
J_B(V)=\mathrm{Tr}_2\big[(I\otimes\sqrt B)V(I\otimes\sqrt B)\big].
```

Set
$$
F_-(W)=J_A(P_+WP_+)+J_{I-A}(P_-WP_-)
$$
and interchange $A$ and $I-A$ for $F_+$. The maps are completely positive. Their sum is exactly the arithmetic mean of the partial traces, so every return check passes. Expansion yields

```math
p(X,Y)=\tfrac12\big[\mathrm{Tr}\,X\mathrm{Tr}\,Y-\mathrm{Tr}\,XY+
\mathrm{Tr}\, A(XY+YX)\big].
```

For traceless nonzero $\Delta$, this gives $`p(\Delta,\Delta)\le -(1/2-t)\mathrm{Tr}\,\Delta^2<0`$. The table also has full rank since the form is negative definite on a codimension-one subspace and positive at $I$. Every distinct designated pair gives $1/2$. The matching rates are $0,\ldots,0,t$. The actual score $C=1/2-t/m$ detects the failure.

## Related results

The antisymmetric projection optimally detects a difference between two unknown pure states without false positives. [Barnett, Chefles and Jex, 2002](https://arxiv.org/abs/quant-ph/0202087). Self-consistent reconstruction of preparations and measurements has been studied through their joint Gram matrix. [Stark, 2014](https://arxiv.org/abs/1209.5737). Sequential random access codes also permit dimension-bounded certification of instruments with classical and retained quantum outputs. [Mohan, Tavakoli and Brunner, 2019](https://arxiv.org/abs/1905.06726). The argument here uses a repeated two-input device and its own sign rates to check the average return before bounding the comparison score.
