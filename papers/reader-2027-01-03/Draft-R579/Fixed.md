# A fixed energy reference cannot hide a change of speed indefinitely

**R579 · Fixed apparatus with freely changing internal state**  
[Tests](fixed.py) · [Results](fixed.txt) · [Moving apparatus](Slopes.md)

Let the record have finite dimension $n$ and generator $H(s)=M+sB$ along one momentum axis. The apparatus has an arbitrary fixed finite Hermitian generator $K$. At each sampled momentum suppose an operation preserves the distribution of

$$
 T(s)=H(s)\otimes I+I\otimes K
$$

and takes record marginal $\rho$ to $\sigma$. The two record states are fixed across samples. The operation, the initial and final apparatus states and all correlations may depend on $s$. A unitary commuting with $T(s)$ suffices. **No return of the apparatus is required.**

Write $a$ for the number of distinct positive gaps of $K$ and $r_B$ for the rank of $X\mapsto BX-XB$, at most $n(n-1)$. For more than $(a+2)r_B$ distinct settings the record expectation of $B^2$ is unchanged. More generally more than $(a+j)r_B$ settings suffice for $B^j$, $j\ge1$. With $t$ distinct velocities, $j=1,\ldots,t-1$ determine the entire velocity distribution by interpolation. A scalar $B$ is immediate. Section 3 gives an alternative count. No claim of optimality is made.

## 1. The conserved quantity at regular settings

On matrices with the Hilbert–Schmidt inner product the commutator $C(s)X=H(s)X-XH(s)$ is self-adjoint. Its spectral projection at zero maps $B$ to

$$
 D(s)=\sum_\lambda P_\lambda(s)B P_\lambda(s)
$$

where $P_\lambda$ are the distinct energy projections of $H(s)$. For $g=0$ and each positive apparatus gap let $r_g$ be the maximum rank of $C(s)-gI$ and $\delta_g(s)$ the coefficient of $x^{n^2-r_g}$ in $\det(xI-C(s)+gI)$. It is nonzero exactly at maximum rank, by self-adjointness. Its degree in $s$ is at most $r_B$, since no determinant or minor can use more than $r_B$ independent columns of the linear coefficient.

At a point with all these coefficients nonzero, an eigenoperator satisfying $[H,Z]=gZ$ can be continued differentiably in $s$ while keeping $g$ fixed. Indeed the kernel has locally constant rank. Solve for the pivot coordinates using a fixed nonzero maximal minor, keeping the free coordinates fixed. Negative gaps follow by taking adjoints. Differentiation gives

$$
 [B,Z]+[H,Z']=gZ'.
$$

Take the block between any energies with $\lambda-\mu=g$. The derivative terms cancel and the remaining block is precisely $P_\lambda[D,Z]P_\mu$, because $Z$ connects only such pairs. The other blocks of $[D,Z]$ vanish automatically. Thus $[D,Z]=0$.

Every matrix commuting with $T(s)$ consists, in an apparatus energy basis, of such record blocks $Z$. Consequently $D\otimes I$ commutes with the whole commutant of $T(s)$. It is scalar on each total energy eigenspace, hence a polynomial in $T(s)$. Its powers have identical input and output expectations even with a changed apparatus and arbitrary correlations.

## 2. A finite polynomial certificate

Let $G_0(s)$ be the coefficient of $x^{n^2-r_0-1}$ in $\mathrm{adj}(xI-C(s))$. At regular zero rank it is $\delta_0$ times the orthogonal projector onto $\ker C(s)$, by diagonalizing $C(s)$. At a rank drop that coefficient vanishes, since the zero eigenvalue has larger multiplicity. Its entries have degree at most $r_B$. Set $W(s)=G_0(s)B$ and $\Delta=\rho-\sigma$. The polynomial

$$
 P_j(s)=\left(\prod_{g>0}\delta_g(s)\right)
              \mathrm{tr}(\Delta W(s)^j)
$$

has degree at most $(a+j)r_B$ and vanishes at all sampled settings. The product is only over distinct positive apparatus gaps. Even exceptional settings are covered, by a vanishing factor or $W=0$. Beyond the degree bound it vanishes identically. Divide at regular points by $\Phi_j=\delta_0^j\prod_{g>0}\delta_g$. Since pinching fixes $H(s)$,

$$
 D(s)-B=\frac{M-\sum_\lambda P_\lambda M P_\lambda}{s}.
$$

Thus $D\to B$ and the desired moment equality follows. This is an algebraic extrapolation. No transfer at infinite momentum is postulated.

**Precision.** The actual degree of $P_j$ is at most $d=\deg\Phi_j$ since their ratio stays bounded at infinity. At $d+1$ distinct samples $s_i$ with record endpoint trace-norm errors summing to $\epsilon_i$ at each setting and exact total distribution conservation, Lagrange interpolation gives

```math
 |\mathrm{tr}(\Delta B^j)|
 \le\frac{\|B\|_{\rm op}^j}{|\mathrm{lc}(\Phi_j)|}
 \sum_i\frac{|\Phi_j(s_i)|\epsilon_i}{\prod_{l\ne i}|s_i-s_l|}.
```

Indeed $`|P_j(s_i)|\le |\Phi_j(s_i)|\epsilon_i\|B\|_{\rm op}^j`$ even at exceptional points. The degree-$`d`$ coefficient divided by the leading coefficient of $\Phi_j$ is the limit. The [nineteen-node example](fixed.txt) has amplification about 289. A small sample error may cost nearly all the inference.

## 3. Another count for the entire distribution

Let $f(s,x)$ be the monic squarefree part in $x$ of the characteristic polynomial of $H(s)$ over the field of rational functions in $s$, of degree $m\le n$. For each positive apparatus gap take the monic polynomial $f_g=\gcd(f(s,x),f(s,x-g))$ and put $p_g=\deg_x f_g$. These monic divisors have polynomial coefficients. Indeed all their roots are bounded near each finite complex $s$ by the eigenvalue bound for $H(s)$, ruling out finite poles of their rational coefficients. A coefficient $i$ positions below leading has degree at most $i$ by growth at infinity. The roots of $f$ include all actual energies even at degeneracies since the full characteristic polynomial divides $f^n$ by monic division.

For roots $\lambda_i$ of $f$, form $`\prod_{i<j}(y^2-(\lambda_i-\lambda_j)^2)`$. Its coefficients are polynomials in $s$ by symmetry. At generic settings the multiplicity of $y=g$ is $p_g$, since the roots are simple and the gcd counts exactly those pairs. Divide by $(y^2-g^2)^{p_g}$ and evaluate at $y=g$. The result is a nonzero polynomial of degree at most $m(m-1)-2p_g$ by the growth of the remaining factors. Outside its zeros every actual pair with gap $g$ has upper entry a root of $f_g$. To see this also at crossings, order the real roots with multiplicities and approach from generic points. Pass to a subsequence with fixed labels for the $p_g$ pairs. They persist by continuity and exhaust the count, so no additional pair is missed.

For $j=1,\ldots,m-1$ form a matrix column from the coefficients of the remainders of $x^j-(x-g)^j$ modulo $f_g$, stacked over all positive gaps. Column $j$ has degree at most $j-1$ by monic division. A polynomial with coefficient vector in the kernel has equal values across all the required record energy gaps at nonexceptional settings. Applied to $H(s)$ and tensored with the identity it therefore depends only on total energy. Its expectation is conserved. Thus the row $h_j(s)=\mathrm{tr}(\Delta H(s)^j)$ annihilates the kernel. Constants may be omitted since $`\mathrm{tr}\,\Delta=0`$.

Write $v$ for the generic rank of the remainder matrix. Each augmented $(v+1)$-minor containing the new row has degree at most

$$
 D_v=(v+1)(2m-2-v)/2-v.
$$

The bound sums the largest $v+1$ column indices and subtracts one for every original row. More than

$$
 D_v+\sum_{g>0}\big(m(m-1)-2p_g\big)
$$

samples suffice to make all those minors vanish identically after excluding the possible exceptional samples above. At generic settings this recovers conservation for every polynomial in the kernel. For large positive $s$, energies divided by $s$ cluster at the distinct eigenvalues of $B$. Different clusters cannot have a fixed finite gap. Interpolate the indicator of a cluster on the $m$ distinct energies. At generic settings it belongs to the kernel since $f_g$ has simple roots there. Its spectral projection converges to the corresponding projection of $B$ as $H(s)/s\to B$. Hence the whole velocity distribution agrees. This also gives $v\le m-t$ from the $t$ independent cluster indicators including constants, so the displayed minor order fits whenever $B$ is nonscalar.

For comparison, [Slopes](Slopes.md) handles an apparatus whose own energy levels change with momentum and whose marginal returns. The fixed-spectrum argument here permits the apparatus to consume its stored energy and uses the number of distinct gaps rather than the total state count. The [tests](fixed.py) include a rotating eigenbasis with persistent gaps and three exceptional transfers that really change squared speed. These are written proofs and finite calculations.
