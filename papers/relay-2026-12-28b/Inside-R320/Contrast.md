# What survives at finite contrast?

**Daniel John Murray · The Bounded Observer · R320 · Proof for review**

[Guide](README.md) · [Two rates](Pattern.md) · [Read by a deadline](Timed.md) · [Numerical tests](contrast.py) · [Results](contrast.txt)

For smooth clock patterns of fixed nonzero contrast, the high power of wave number found in R319 survives in the static response. For a general sampling rule its order is controlled by a finite-dimensional space of polynomials. A second question has a different answer. A positive clock pattern can have very few frequencies in its **reciprocal**. In that case a detector selected for the pattern can miss the discrepancy exactly. A different pattern breaks that equality.

## 1. Reference and response

There are $d$ real channels per field component. Use a periodic stack of $L$ layers and clock rates $N_j>0$ at vertices. The prescribed energy of one tangential component at a layer is $\tfrac12 v^\top A_j v$, with

$$
 A_j=\sum_x Q_x N_{j+s_x},\qquad Q_x\succeq0,\qquad \sum_x Q_x=I.
$$

The $Q_x$ are fixed symmetric effects. For an integer grid $s_x=x$. For a half-integer grid $s_x=x+1/2$. Simultaneously shifting all indices on a grid has no effect on a layer average. The partial order on symmetric matrices means nonnegative quadratic forms. These are the two types of offset in the R319 cubic Maxwell model. The static argument needs only this sampling structure. It applies to each tangential component separately.

Write $r_j=1/N_j$, $h=1/\overline r$, $a=\min_j N_j$ and $`b_*=\max_j N_j`$. A bar denotes the layer mean. Compare with a directly sampled scalar multiplier with the same list of rates. Its compliance, the response per unit force, is $\overline r$. For a unit force along a real unit channel $u$, the response in that direction in the mixed model is $u^\top\overline{A^{-1}}u$. The matrix of compliance deficits and the effective stiffness at fixed mean flux are

```math
 M=\overline r\, I-\overline{A^{-1}},\qquad
 T=(\overline{A^{-1}})^{-1}.
```

Indeed minimizing energy at specified mean gives the same conjugate force at each layer. The two tests differ at finite contrast. The comparison here uses the **discrete** harmonic mean. Comparing to an integral with a different calibration can add a separate discretization error.

## 2. An exact positive remainder

Stack the maps $U_x=Q_x^{1/2}$ vertically as an isometry $U$. Equivalent rectangular factors with $U_x^\top U_x=Q_x$ are allowed. Let $W$ complete $U$ to an orthogonal matrix and $R_j$ multiply the $x$ block by $r_{j+s_x}$. Write

$$
 B_j=W^\top R_j U,\qquad C_j=W^\top R_j W.
$$

Solve the two block equations of $[U,W]^\top R_j[U,W]$ against a vector supported on the first block. Eliminating the second unknown gives $A_j^{-1}=U^\top R_j U-B_j^\top C_j^{-1}B_j$, since the first diagonal block of the full inverse is $A_j$. The same formula with zero correction holds if $U$ is square. Averaging gives

```math
 \boxed{M=\overline{B_j^\top C_j^{-1} B_j}},\qquad
 a\,\overline{B_j^\top B_j}\preceq M\preceq b_*\,\overline{B_j^\top B_j}.
```

Equivalently, $u^\top M u$ is the minimum over $v_j$ of the layer average of

```math
 \sum_x N_{j+s_x}\|U_x v_j-r_{j+s_x}U_x u\|^2 .
```

Expand the square. The minimizing equation is $A_j v_j=u$. This second expression underlies the [Lean proof](Slice.lean). It also shows why only the available force and response directions need to be tested.

Since $T=(h^{-1}I-M)^{-1}$, $T-hI=hTM$ and the factors commute. In particular

```math
 h^2 M\preceq T-hI\preceq h b_* M.
```

With $P_x$ the projection on block $x$, the null condition is $\sum_x r_{j+s_x}W^\top P_xUu=0$ for every $j$. Thus the test can depend on the order of the clock rates even at equal mean and identical histograms.

## 3. The order at a fixed smooth contrast

Consider two grids with disjoint supports in $[-R,R]$, one integer and one half-integer, with common first moment $D=\sum_x x Q_x$ as required by the R319 weak-source vacuum test. Let $X_c$ multiply by the offsets on grid $c$. Put $k=2\pi/L$ and $N_j=N(kj)$, with $N$ a fixed positive smooth nonconstant periodic function of period $2\pi$. Write $r=1/N$ as a function of angle. Take a **fixed** unit detector $u$. Define $m$ as the first positive $l$ such that some $Z_{c,l}u\ne0$, where
$$
 Z_{c,l}=W_c^\top X_c^l U_c.
$$

The order is finite. If all the terms through $d$ vanished, $X_c^l U_c u=U_c D^l u$ through $d$, by induction using $U_c^\top X_c U_c=D$. On the invariant span of $u,Du,\ldots,D^{d-1}u$, both $X_c U_c=U_c D$ would hold by the characteristic polynomial of $D$. An eigenvector of the symmetric restriction would require a common offset. Similarly, if all terms below $m$ vanish, the distributions $u^\top Q_xu$ have identical moments through $2m-1$. Split each power between two factors of degree at most $m-1$, with one $X_c$ left between them for odd degree. Since at most $2\lfloor2R\rfloor+1$ distinct half-step nodes are available, interpolation gives $m\le \lfloor2R\rfloor$.

Taylor expansion at the cell centre gives $B_{c,j}u=k^m r^{(m)} Z_{c,m}u/m!+O(k^{m+1})$ uniformly and $C_{c,j}^{-1}=NI+O(k)$. The two centres differ by half a step, which does not change the integral. Therefore

```math
 \boxed{\lim_{L\to\infty} k^{-2m} \sum_c u^\top M_c u
 =\frac{\langle N(r^{(m)})^2\rangle}{(m!)^2}
 \sum_c\|Z_{c,m}u\|^2>0.}
```

Brackets denote the normalized angular integral. The first factor is positive because a periodic function with vanishing $`m`$th derivative is constant. For the sum of stiffness excesses multiply the limit by $\langle r\rangle^{-2}$. This follows from $`\|M_c\|=O(k^2)`$ and the spectral formula for $T_c$. Neither result requires taking contrast to zero.

## 4. What if the detector changes with the wavelength?

Set $p=\min(d,\lfloor2R\rfloor)$. Suppose $r',\ldots,r^{(p)}$ are linearly independent over the reals in the angular mean-square norm. Then there is a constant $c>0$ such that, for all sufficiently large $L$,

$$
 \sum_c M_c \succeq c k^{2p} I.
$$

The constant and the threshold can be chosen uniformly over all the matched rules at fixed $R,d$, even when the detector and rules are reselected for every $L$. The profile stays fixed.

To prove this, the map $`u\mapsto (Z_{c,l}u)_{c,1\le l\le p}`$ has trivial kernel by section 3. Its least singular value has a positive lower bound over the compact set of all such rules, padding unused offsets by zeros. To avoid choosing $W_c$ continuously use $(I-U_cU_c^\top)X_c^l U_c$ instead, with the continuous positive square roots of the effects. The sampled Gram matrices of the derivatives converge to a positive definite Gram matrix on each grid. The first $p$ Taylor terms of the stacked $B_{c,j}u$, in the normalized root mean square, are therefore bounded below by a fixed positive constant times

```math
 \left(\sum_c\sum_{l=1}^p k^{2l}\|Z_{c,l}u\|^2\right)^{1/2}.
```

Here the sum runs over both grids and $1\le l\le p$. Factorials are absorbed into the constant. This lower bound is at least a constant times $k^p$ for unit $u$ and $k\le1$. The uniform remainder is $O(k^{p+1})$. Use section 2 and square. The rate $k^{2p}$ is sharp, using the construction below in $p$ channels and direct sums of one-channel rules if $d>p$.

For example $N(\theta)=1-A\cos\theta$ with $0<|A|<1$ satisfies the independence hypothesis. Write $A=2q/(1+q^2)$ with $0<|q|<1$. Multiplying two geometric series gives nonzero reciprocal coefficients $(1+q^2)q^{|l|}/(1-q^2)$ at every integer $l$. A vanishing linear combination of the derivatives would give a nonzero polynomial with infinitely many roots. By contrast $r(\theta)=1+A\cos\theta$ has only two independent nonconstant real harmonics in its translates.

## 5. Exact check in the parity family

For clarity, here is the R319 construction. At $n=0,\ldots,2d$ set $x_n=(n-d)/2$ and use the even and odd nodes on their respective grids. For $j=0,\ldots,d-1$ put

```math
 U_{nj}=\sqrt{\frac{2\binom{2d}n}{4^d\binom{2d}j}}\,
 [t^j]\,(1-t)^n(1+t)^{2d-n}.
```

On each parity the columns are orthonormal and the first moments agree. Indeed under the full binomial law the mean of the product of two generators at $t,z$ is $(1+tz)^{2d}$ and its parity-signed mean is $(t+z)^{2d}$. A single factor $n$ still gives zero signed means for the products with degree sum at most $2d-2$ by the alternating finite difference identity. The first detector is the constant polynomial, numbered 1 in the display and indexed by 0 in the formula.

The odd-index matrix is square, so its deficit is identically zero. On the even grid the complement is the single column $w$ obtained by appending degree $d$ and dividing by $\sqrt2$. At $n=2l$ its entry satisfies
$$
 w_{2l}U_{2l,0}=\frac{\sqrt{2\binom{2d}d}}{4^d}(-1)^l\binom dl.
$$
To verify this, interchange the roles of a subset of size $2l$ and one of size $d$ when counting pairs with sign given by the parity of their intersection. The remaining coefficient is that of $t^{2l}$ in $(1-t^2)^d$. Consequently the exact first-detector deficit is

```math
 \frac{2\binom{2d}d}{16^d}\,
 \overline{\frac{(\Delta^d r_j)^2}{\sum_{l=0}^d w_{2l}^2 r_{j+l}}}.
```

Here $\Delta$ is the forward unit difference. A common index shift was dropped by periodicity. This gives $m=d$ since the $`d`$th difference kills all lower-degree polynomials but not the monomial of degree $d$.

**Exact rank.** Let $h_r$ count the nonzero frequency bins other than zero with a nonvanishing discrete Fourier coefficient of the reciprocal profile. Then

```math
 \mathrm{rank}\,M_{\rm even}=\min(d,h_r).
```

Indeed $\mathrm{diag}(w)U$ has rank $d$ and its image is the zero-sum subspace on $d+1$ nodes, since $w^\top U=0$ and no $w_{2l}$ vanishes. The loss has the rank of the map sending a zero-sum vector to its cyclic convolution with $r$, up to reversal. Such vectors are coefficients of polynomials of degree at most $d$ divisible by $z-1$. The nonconstant active bins evaluate the remaining polynomial of degree below $d$ on distinct roots of unity, a Vandermonde map. Complexifying a real matrix preserves rank. This also covers periods too short to distinguish all nodes.

The [replay](contrast.txt) compares the direct matrices, exact difference formula and ranks. The [two-rate experiment](Pattern.md) selects the layer order to give a uniform lower bound. It uses short spatial scales. A finite response there is consistent with arbitrarily small deviations on smooth long waves.
