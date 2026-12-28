# Which mixed clocks leave the vacuum quiet?

**Daniel John Murray · Bounded Observer · R319 · Mathematical argument for review**

[Guide](README.md) · [Parity](Parity.md) · [Calculation](vacuum.py) · [Results](vacuum.txt)

**The six first moments must coincide as matrices.** That condition is also sufficient for the bare vacuum loss to be $o(k^2)$. The common moment may mix the fields and need not commute with the individual weights. After the order-$`k^2`$ cost, the next logarithmic term counts the number of free fields. This criterion concerns all vacuum modes, even if only one combination is used to transmit a signal.

## 1. The finite model and the answer

Use $d$ identical real Maxwell fields on the periodic cubic lattice of $V=L^3$ vertices, with $L>2$, $k=2\pi/L$ and lapse $N_j=1+P\sqrt2\cos(kj)$ on layer $j$. Each field uses the same forward curl. Its link coordinate and electric momentum live in the row space of that curl, omitting gradients and harmonic modes. For each of the six types of field square use the energy $\tfrac12 X^\top W_c X$, where $X$ lists the $d$ fields of that type on one cell. There is no electric-magnetic mixing.

For a cell centred at layer coordinate $z$ put

$$
 W_c(z)=\sum_r Q_{c,r} N_{z+r},\quad
 G_c(k)=\sum_r Q_{c,r}e^{ikr},\quad
 D_c=\sum_r r Q_{c,r},\quad M_c=\sum_r r^2 Q_{c,r}.
$$

Each fixed finite family consists of real symmetric positive semidefinite matrices summing to $I_d$. Offsets $r$ are integers on $E_2,E_3,B_1$ and half-integers on $E_1,B_2,B_3$, always relative to the physical centre. Denote the first moments by $A_i=D_{E_i}$ and $B_i'=D_{B_i}$. The prime here distinguishes a matrix from a magnetic field.

Let $R_L$ be **minus** the coefficient of $P^2$ in the vacuum energy per vertex, taking the derivative before increasing $L$. There is no direct second variation because the weights are linear. A uniform lapse rescales every frequency and gives zero quadratic coefficient. For fixed $d$ and filters,

```math
 \boxed{R_L=\mathcal C k^2+
 \frac{d\,k^4}{120\pi^2}\log(1/k)+O(k^4).}
```

Write $s_i(p)=2\sin(p_i/2)$, $\omega=|s|$, $n=s/\omega$, $\Pi_n=I-nn^\top$ and $J_n v=n\times v$. A spatial matrix acts identically on each species. Let $\mathcal A,\mathcal B$ be block diagonal in the three spatial indices with blocks $A_i,B_i'$ respectively. With brackets the Brillouin-zone integral normalized by $(2\pi)^3$,

```math
 \mathcal C=\frac1{16}
 \left\langle\omega\left\|\Pi_n\mathcal A\Pi_n-
                 J_n^\top\mathcal B J_n\right\|_F^2\right\rangle .
```

If the integral vanishes its continuous integrand is zero away from the origin. Take $n$ along each coordinate axis in turn. On the two remaining axes $J_n$ exchanges the diagonal blocks, so $A_i=B_j'$ for every $i\ne j$. These equalities connect all six matrices. Conversely a common matrix factors out of the spatial calculation, giving zero since $J_n^\top J_n=\Pi_n$.

For a quantitative version set $e=\langle\omega\rangle$, $t=\langle\omega n_1^2n_2^2\rangle/e$, and write $A_i=\bar A+a_i$, $B_i'=\bar B+b_i$ relative to the two three-axis means. Then

```math
 \frac{48\mathcal C}{e}=6\|\bar A-\bar B\|_F^2+
 (1-9t)\sum_i(\|a_i\|_F^2+\|b_i\|_F^2)
 +\sum_i\|a_i+b_i\|_F^2.
```

To expand the integral use $\omega/e$ as the weight. The mean of $`(\Pi_n)_{ij}^2`$ is $2/3-2t$ on the diagonal and $t$ off it. For $`(J_n)_{ij}^2`$ these means are zero and $1/3$. The result follows entry by entry. Also $2-18t>0$ is the weighted mean of $`\sum_{i<j}(n_i^2-n_j^2)^2`$. In particular the cost controls the squared distance from a common matrix with coefficient $e(1-9t)/48$, sharp when the means agree and $a_i=-b_i$.

## 2. Pair calculation and logarithm

For $q=k e_1-p$ use the displayed lift in the sines, $u=\omega(p)$, $v=\omega(q)$ and $m=s(q)/v$. Omit zero-frequency pairs. Form the block diagonals $U,W$ from $G_{E_i},G_{B_i}$. The exact expression is

```math
 R_L=\frac1{8V}\sum_p\frac{uv}{u+v}
 \left\|\Pi_n U\Pi_m+J_n^\top W J_m\right\|_F^2.
```

With cell-centred phases the curl is $i s(p)\times$. For a transverse polarization the electric momentum creates with factor $i\sqrt{u/2}$ and the curl with $-i\sqrt{u/2}$ times the crossed polarization, apart from the normalized plane wave. Each square supplies one half. Thus the ordered pair coefficient is $-\sqrt{uv}/4$ times the polarization entry and source Fourier amplitude. Real symmetric species blocks give the exchange contraction the same weight as the direct one, including coincident modes. The two source powers sum to one. The excitation denominator is $u+v$. Summing squared entries over both polarizations and both species labels yields the norm above.

Write $R_0$ for the one-field sum with every Fourier factor equal to one, just a mathematical reference. The two singular values on transverse planes are $1+n\cdot m$ by choosing a common perpendicular and completing the two frames by crossing. Put $r=\max(u,v)$. Since $|s(p)+s(q)|\le k$, the reference amplitude is $O(k^2/r^2)$. The real parts of the block responses differ from identity by $O(k^2)$, their imaginary parts from $k\mathcal A,k\mathcal B$ by $O(k^3)$. Real and imaginary parts add in squared norm. Consequently

$$
 R_L=dR_0+k^2 T_L(k)+O(k^4),
$$

where $T_L$ is the same pair sum with $U,W$ replaced by $\mathcal A,\mathcal B$. The real-part cross error per summand before averaging is $O(k^4/r)$ after the frequency weight. The other errors are $O(k^4 r)$. Both bounds sum with uniformly bounded averages after dividing by $k^4$.

In fact $T_L(k)=\mathcal C+O(k^2)$. The sum is even in the transfer by reversing both momenta. Folding $p$ back by a reciprocal vector flips the same components of both sine vectors. The projectors conjugate by that diagonal sign matrix, and the two cross matrices each acquire the same additional determinant sign. The norm is unchanged. Use the average of the two transfers $\pm k$. For centred $p$ with $|p|>4k$, the second transfer derivative of the weighted summand is $O(1/|p|)$. Indeed each derivative of the unit vectors costs at most one inverse power of $|p|$, and the frequency weight and its first two derivatives are $O(|p|^{1-j})$ for order $j$. Near the origin the finitely many mesh points contribute $O(k^4)$ in total. At zero transfer the periodic summand has the same $O(1/|p|)$ Hessian bound. Midpoint integration on cubes centred on the mesh points therefore costs $O(k^2)$, using $O(k^4)$ for cubes meeting the origin. This proves the claim, including when the first moments differ.

For completeness, on $4k<\rho=|p|<\rho_0$ with $\rho_0$ fixed and small, put $\xi=p_1/\rho$. Expansion gives

$$
 n+m=(I-\hat p\hat p^\top)k e_1/\rho+O(k\rho+k^2/\rho^2).
$$

Since $1+n\cdot m=|n+m|^2/2$, the reference summand including $1/8$ is

```math
 \frac{k^4(1-\xi^2)^2}{32\rho^3}
 +O\!\left(\frac{k^4}{\rho^3}(\rho^2+k/\rho)\right).
```

The errors sum to $O(k^4)$ on dyadic shells. Replacing the leading sum by its integral costs the same since its gradient is $O(k^4/\rho^4)$ and the mesh is $k$. The two boundary shells of thickness $O(k)$ and both excluded regions cost $O(k^4)$ by the reference amplitude bound. The angular mean of $(1-\xi^2)^2$ is $8/15$, giving the displayed logarithm.

## 3. A fourth-order difference between the two sampling grids

Now use the same response $I(k)$ at every integer centre and $H(k)$ at every half centre. These letters label matrices. In the pair sum put

$$
 a=2\sin(p_1/2),\quad b=2\sin((p_1-k)/2),\quad
 z=s_2^2+s_3^2,\quad A=1-z/(uv),\quad B=ab/(uv).
$$

In the common-perpendicular frame the two polarization entries, up to frame signs, are $A I(k)-B H(k)$ and $A H(k)-B I(k)$. This follows because the perpendicular lies in the transverse coordinate plane and the crossed vectors have longitudinal product $-z/(uv)$ and transverse inner product $-ab/(uv)$. Axial momenta follow by continuity. Let $R_\pm$ denote the scalar sums of $2(A\mp B)^2$ with the same pair weight, so $R_+=R_0$. The parallelogram law gives exactly

```math
 R_L=\tfrac14\|I(k)+H(k)\|_F^2 R_+
       +\tfrac14\|I(k)-H(k)\|_F^2 R_- .
```

As $k\to0$, $R_-\to C/2$ with $C=\langle\omega n_1^4\rangle=e(1/3-2t)$. Indeed $A+B\to2n_1^2$ and the weighted summands stay bounded. If the first moments agree then

```math
 \lim_{L\to\infty}\frac{R_L-dR_0}{k^4}
 =\frac{C}{32}\|M_{\rm integer}-M_{\rm half}\|_F^2 .
```

The first squared norm divided by four is $d+O(k^2)$ and the second difference of responses starts at order $k^2$. This isolates a finite effect beyond the common logarithm.

For two fields take $Q_r=p_r(1,2r)^\top(1,2r)$ on each grid, using probabilities $(1/8,3/4,1/8)$ at $(-1,0,1)$ and $(1/2,1/2)$ at $(-1/2,1/2)$. Both sums are identity and both first moments are

```math
 D=\begin{pmatrix}0&1/2\\1/2&0\end{pmatrix}.
```

The second moments are $\mathrm{diag}(1/4,1)$ and $I_2/4$. The first of these does not commute with $D$. The one-field arithmetic rule has moments of order two equal to $0,1/4$. Calling its loss $R_A$, we get

$$
 \lim_{L\to\infty}(R_L-2R_A)/k^4=7C/512\simeq0.00516091.
$$

Shifting every half-centre sample by one vertex while keeping its original effect changes the first moment by $I_2$. The same two-sum formula now gives $R_L/k^2\to C/4\simeq0.09437101$.

### What a detector at the sharp radius forces

For the [parity construction](Parity.md) in any fixed dimension, one grid has $M-D^2=0$ and the other has a rank-one $M-D^2$ with eigenvalue $d(d+1)/8$. Thus its fourth-order difference from $d$ arithmetic fields is

$$
 \lim_{L\to\infty}\frac{R_L-dR_A}{k^4}
 =\frac{C}{2048}\big[d^2(d+1)^2-4d\big].
$$

Within the two-family assumption of this section, **every** rule attaining the detector order $k^{2d}$ at radius $d/2$ has that same cost. To see why, take a unit input $u$ attaining this order. By the projection argument in [Parity](Parity.md), its two offset probability measures agree through degree $2d-1$. Their signed difference is supported on the $2d+1$ allowed nodes. The Vandermonde matrix for degrees $0$ through $2d-1$ has a one-dimensional nullspace, spanned by the alternating binomial coefficients by finite differences. The disjoint supports and normalization therefore fix both measures, with every allowed node used.

This also determines the matrices up to a common orthogonal basis change. On either grid the vectors $D^j u$ for $`0\le j<d`$ are sent by the stacking isometry to the stack of $x^jQ_x^{1/2}u$. Their Gram matrix is that of the monomials on at least $d$ distinct nodes of positive mass, so they form a basis. For each effect,

```math
 (D^j u)^\top Q_x (D^l u)=x^{j+l}u^\top Q_xu,\qquad 0\le j,l<d .
```

The common Gram matrix and these entries agree with the parity construction. Mapping the two ordered bases onto one another is orthogonal and identifies both families. This uniqueness argument fixes the tangential effects even when the two normal types have independent rules. The fourth-order formula here uses the stronger assumption that those normal types follow their respective grids too.

## 4. Checks and scope

The [replay](vacuum.py) builds the real periodic curl, projects the actual vertex sample matrices onto its physical row space and keeps up to 496 oscillators. It compares the Cartesian pair calculation with the matrix-square-root expansion and with new diagonalizations at $P=\pm1/64,\pm1/128$. For kinetic and stiffness matrices $T=FF^\top,K$ the positive frequencies are square roots of the eigenvalues of $F^\top K F$. The two-amplitude fit cancels the leading even-difference error. The third control conjugates just the $B_2$ effects by a real Hadamard matrix, breaking the two-group reduction.

At $L=512$ the matched and shifted losses divided by $k^2$ are about $0.00000251$ and $0.09436814$. The matched fourth-order difference from two arithmetic fields is $0.00516059$ in units of $k^4$. The finite doubling slope is a diagnostic for the logarithm. These are numerical checks of a free-field calculation. The conclusion depends on identical flat fields, a fixed physical projection and the stated linear block couplings. It does not select a physical set of fields or establish the propagation properties of a prepared signal.
