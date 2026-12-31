# Reading a generator from bounded wave steps

**R465 · Upper bound, part 2 · [Model](Main.md) · [Moment estimate](Register.md)**

This argument turns the particular wave evolution into a family of coherently repeatable statistical experiments. The mean estimation theorem used below is an external mathematical input. No random draw of an unknown link from its stiffness weight is supplied.

## 1. Interfere two integer counts

Let $F$ be a known smooth real function on the circle equal to $x$ on $[-\Omega,\Omega]$. Such a function exists because $\Omega<\pi$. For example multiply $x$ by a smooth cutoff equal to one on the band and zero near $\pm\pi$ before periodic extension. Write
$$
 F(x)=\sum_{n\in\mathbb Z} c_n e^{-inx}.
$$
Integration by parts gives $|c_n|\le C_k(1+|n|)^{-k}$ for each fixed $k$. Only a fixed finite decay order, say 12, is needed, so a polynomial transition matching derivatives through order 12 would work as well. The coefficients and conservative decay bounds depend only on the known band. Spectral calculus gives $D=F(D)=\sum_n c_n U^n$ exactly. Therefore
$$
 E_L=\sum_{n,j\in\mathbb Z}
 \mathrm{Re}\big(\bar c_n c_j\langle U^n\psi,Y U^j\psi\rangle\big).
$$
At any finite $L$ the expansion is absolutely convergent. For a pair of nonzero coefficients prepare
$$
 \frac{|0\rangle U^n\psi+e^{i\arg(\bar c_n c_j)}|1\rangle U^j\psi}{\sqrt2}.
$$
The signed $Y$ outcome using the plus/minus basis of the first qubit has mean equal to the corresponding summand divided by $|c_n c_j|$. This follows by subtracting the two squared amplitudes. The second moment is

```math
 \tfrac12\big(\|Y U^n\psi\|^2+\|Y U^j\psi\|^2\big).
```

The [moment estimate](Register.md) bounds its square root by $S_{nj}=C (1+|n|+|j|)^2 L^\gamma$.

**Required controls.** The inverse tick is obtained by reversing the sign of the edge sector before and after the tick. This conjugates $D$ to $-D$. A known stationary vector exists on the enlarged room, the uniform vertex state over all sites and counter values in a fixed component. The incidence annihilates it. To bypass an unknown tick coherently, swap the data with this stationary auxiliary copy on the idle branch, apply the tick unconditionally, then undo the swap. The auxiliary copy is returned intact. This also avoids relying on an observable global phase. The space and swaps are charged as assumptions. Measuring a moving black box alone would not supply this control.

Computing the sign and $r^2$ into an output register can be done reversibly. No readout is made until the estimation circuit calls for it. The preparation, its inverse and their controlled versions use $O(1+|n|+|j|)$ wave calls each. Index work, a stationary copy, preparation of $\psi$, coherent controls, and a known sector and origin for every edge are required, even when the individual bond displacements remain unknown.

## 2. Allocate the accuracy without a logarithmic overhead

The real output is a signed integer bounded by $L^2$. By [Kothari and O'Donnell, Theorem 1.1](https://arxiv.org/pdf/2208.07544#page=2), a circuit with a fixed input from which a random variable can be coherently sampled permits mean estimation to error $\sigma/b$ with failure probability at most $1/3$ using $O(b)$ circuit calls including inverses and controls. Here $\sigma$ denotes standard deviation and $b$ is a positive integer. Use $S_{nj}$ in place of $\sigma$ as an upper bound.

Fix one target scalar error $\eta$ for estimating $E_L$ and a fixed failure probability $\beta$. Put $a_{nj}=|c_n c_j|$. Assign strictly positive shares $w_{nj}=c(1+|n|)^{-2}(1+|j|)^{-2}$ normalized to sum to one. Omit a pair if $a_{nj}S_{nj}\le\eta w_{nj}$. Its absolute contribution is at most this tolerance by Cauchy–Schwarz. For each remaining pair use
$$
 b_{nj}=\left\lceil a_{nj} S_{nj}/(\eta w_{nj})\right\rceil
$$
and repeat with medians to reduce failure to $\beta w_{nj}$. The sum of tolerances is $\eta$ and the union bound gives the stated success probability. A known envelope for $a_{nj}$ can be used in both decisions, avoiding a need to compare an unknown or tiny coefficient to a threshold. With degree-12 decay only finitely many pairs are retained. For example, choose the cutoff window real and even before multiplying by $x$. Then all coefficients of $F$ are imaginary or zero and the phases can be handled by a known sign or by estimating a real part before applying the signed weight.

Each retained ceiling is at most twice its argument. With $h=1+|n|+|j|$ the total number of wave queries is bounded by a fixed multiple of

```math
 \frac{L^\gamma}{\eta}\sum_{n,j}
   \frac{|c_n c_j|h^3}{w_{nj}}\log\!\frac{2}{\beta w_{nj}} .
```

The sum converges independently of $L,\eta$. Replacing the coefficients by the same degree-12 envelope preserves convergence. Clip each estimated mean to $[-L^2,L^2]$, which cannot increase its error. Coefficients in the final classical sum can then be evaluated to sufficient absolute precision since only finitely many are used and outcomes are bounded. Allocate a separate fixed fraction of the tolerance to that rounding. The statement uses the ideal quantum query convention for known circuit operations. Finite approximations to those operations need total state error below the chosen failure margin. No uniform gate count is inferred.

## 3. Recover the whole quadratic form

Use the six directions of [Register](Register.md) and the $d$ internal unit basis vectors and their normalized pair sums. For each real symmetric matrix the basis readings give its diagonal. A normalized pair-sum reading minus half the two diagonal readings gives an off-diagonal entry. Subtract the two singleton-direction matrices from a sum-direction matrix to obtain the mixed spatial coefficient. These finitely many operations have a fixed error factor for fixed $d$. For example input errors at most $\xi$ imply operator errors at most $2d\xi$ per directional matrix and $6d\xi$ per mixed coefficient, hence $`\|Q-\widehat Q\|_*\le8d\xi`$ by $`\sum_{i<j}|p_i p_j|\le1`$ on the unit sphere. The supremum in the decision problem can also be bounded using these finitely many coefficients, or evaluated as a fixed-size polynomial optimization.

Split each scalar tolerance among folding, estimation and rounding. Use $\eta$ of order $\epsilon$, $L$ of order $\epsilon^{-1/\delta}$ and distribute the total failure allowance across the fixed number of readings. The resulting cost is

```math
 O(L^\gamma/\epsilon)=O\!\left(\epsilon^{-\max(1,\,1/2+1/\delta)}\right).
```

The [two lower bounds](Limit.md) match. Neither the bound nor the estimator needs the shortest-link reconstruction from the untwisted room. In particular longer links may cancel in the traceless acoustic tensor. The method estimates their combined effect.
