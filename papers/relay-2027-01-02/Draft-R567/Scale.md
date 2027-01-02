# The growing equilibrium with a smaller penalty

**R567 · Written proof for independent review**  
[Original action](../Draft-R560/Microscopic.md) · [Uniform sector bounds](../Draft-R566/Window.md) · [Nearest commuting configurations](../Draft-R566/Polynomial.md) · [Fourier certificate](../Draft-R566/Interval.md) · [Angle partitions](Limits.md)

The earlier sufficient example used $\beta=q^{96}$. Here $\beta=q^{16}$ suffices with an adjusted height. The two main changes are a direct Frobenius approximation on the unitary group and a change of variables in the **actual** commutators of separated pairs. Merely bounding the difference from the first-order approximation wastes powers of the size.

## 1. Result and inputs

Take the five unmarked doors, a single full open determinant, independent Haar reference, ring cost $S$ and $b=3/4$ of R566. Let $q\to\infty$, $B=\log_{1/b}\beta$ and take any one of the following choices.

| Penalty | Stack height $L$ |
| --- | --- |
| $\beta=q^{16}$ | $\lfloor(21/128)B-2\log_{1/b}B\rfloor$ |
| $\beta=q^{17}$ | $\lfloor B/6\rfloor$ |
| $\beta=q^P$ for fixed $P>16$ | $\lfloor (21/128)B\rfloor$ |

For all sufficiently large $q$, with probability at least $1-\exp(-c q^2\log B)$, the four relative doors admit a commuting approximation within combined Frobenius distance

$$
 \epsilon=C q^{11/8} B^{1/4}\beta^{-1/4}.
$$

For its empirical four-angle measure $\mu$, with $g$ the periodic potential of [Interval](../Draft-R566/Interval.md), $E(\mu)=\iint g(x-y)d\mu(x)d\mu(y)$ and $D(\mu)=E(\mathrm{Haar})-E(\mu)$,

$$
 0\le D(\mu)\le T_\ell+C\frac{\log B}{B},\qquad
 \ell=\lfloor q^{1/4}\rfloor,\quad T_\ell=400(99/100)^\ell/\ell .
$$

The low-frequency conclusion of [Polynomial](../Draft-R566/Polynomial.md) follows with the same $m$. In particular these choices meet both small-error hypotheses of the [common-pole theorem](../Draft-R566/paper/SharedPole.pdf). Constants can depend on the fixed choice. The heights are sufficient, with no claim to optimality. Sections 2–6 prove this statement. Sections 7–8 give a second route via low-rank coverings and a uniform inverse bound. The [finite checks](stack.py) and [output](stack.txt) compare direct inverses and transfer solutions. The [exponents](powers.txt) include both routes.

Write $s=b^L$. The estimates needed in §§2–6 are

$$
 L\asymp B\asymp\log q,\quad L\epsilon/s=o(1),\quad
 s^8/\epsilon^4=O(1),\quad
 q^{-6}\epsilon^8(\epsilon+s)^8\le C\beta^{-3}B^{18}.
$$

At $P=16$ the two radii are $\epsilon=C q^{-21/8} B^{1/4}$ and $s\asymp q^{-21/8}B^2$. At $P=17$ and $\alpha=L/B$ before rounding equal to $1/6$, $L\epsilon/s=O(B^{5/4}q^{-1/24})$. For $P>16$ and unrounded $\alpha=21/128$, the power of $q$ here is $11/8-11P/128<0$. For either fixed slope the power in $q^{-6}\epsilon^8s^8\beta^3$ is $5-P(8\alpha-1)<0$. The common factor $s^8/\epsilon^4$ is bounded since all limiting slopes exceed $1/8$. Rounding changes $s$ by at most a fixed factor.

## 2. Low action and the commuting approximation

Keep $S\le Mq^2 B/\beta$ for a large fixed $M$. The total unnormalized mass discarded is at most $\exp[-Mq^2B+8Lq^2\log 17]$ by the stack norm bound in [Window §3](../Draft-R566/Window.md). The lower bound in §5 will make this cutoff valid. After fixing the fifth door to identity, the six triples touching that door imply that each of the six commutators of the remaining unitaries has Frobenius norm at most $\kappa=C_M q\sqrt{B/\beta}$.

Use the conditional circle partitions in [Limits §4](Limits.md), here optimized for the **Frobenius** metric. At each of three stages diagonalize the selected remaining unitary within the current blocks and take cell length between $R/2$ and $R$ with $R=q^{3/8}\sqrt\kappa$. Forbidding cuts in consecutive gaps shorter than the cell length divided by $4q$ keeps at least three quarters of the rotations. For two phases at arc separation $d$, conditional separation probability is $O(q d^2/R^2)$. This follows from the ordinary bound by arc length divided by cell length and zero separation probability in the forbidden range. The sum over matrix entries of the squared chord times squared entry magnitude is the squared Frobenius commutator norm. Consequently one rotation makes every discarded off-block Frobenius norm at most

```math
 \rho_j=C\sqrt q\,\kappa_j/R,\qquad \kappa_{j+1}\le\kappa_j+C\rho_j^2,\qquad \kappa_1=\kappa .
```

The update uses compression of the commutators and unitary polar completions, costing at most $\rho_j^2$ per retained contraction as shown in Limits. Rounding the selected door to scalar phases on the new blocks costs $\sqrt q R$ in Frobenius norm. The exponents on $q$ for $\kappa_j/\kappa$ are bounded by $0,1/4,3/4$ and for $\rho_j/\sqrt\kappa$ by $1/8,3/8,7/8$. After three stages all doors commute, with combined Frobenius error $O(q^{7/8}\sqrt\kappa)=O(\epsilon)$. In particular $\epsilon=o(1)$. Constants are enlarged once so that the nearest point in the geodesic metric also has distance at most $\epsilon$, by chord-angle comparison.

## 3. The normal chart and determinant

Take the nearest commuting tuple $D_i$ in the product geodesic Frobenius metric, writing $V_i=e^{iY_i}D_i$ for the four relative doors. Here $D_i$ denotes a diagonal unitary in the joint frame, distinct from the deficit $D(\mu)$. Use the intrinsic volumes of [Polynomial §§2–3](../Draft-R566/Polynomial.md). We recall the facts needed and sharpen one bound.

A repeated joint label at a nearest point occurs on a null set of ambient volume. For multiplicities $n_j$, put $M_2=\sum_j n_j^2$, and let $k$ count the blocks. Independent variations of a single door within a repeated block force all within-block entries of $Y$ to vanish. Stationarity in the remaining orbit directions leaves $3(q^2-M_2)$ normal parameters. The base has dimension $q^2-M_2+4k$, so the sum is strictly below $4q^2$ if any label repeats. Smooth charts on each stratum give the null-set claim.

At a regular nearest point denote joint angles by $x_a$. Put $v_{ab,i}=1-e^{i(x_{ai}-x_{bi})}$, $`r_{ab}=\|v_{ab}\|_2`$ and $`y_{ab}=((Y_i)_{ab})_{i=1}^4`$. All diagonal entries of $Y$ vanish and $y_{ab}\perp v_{ab}$, with six real normal coordinates per unordered pair. The metric on orbit coordinates in an orthonormal basis of off-diagonal generators has entries $r_{ab}^2$ repeated twice. Phase coordinates have unit metric entries.

In these coordinates the Jacobian on the portion of the normal bundle with minimizing foot is bounded by

```math
 C^{q^2}\prod_{a<b} r_{ab}^2 .
```

Here are details. Let $T$ be the base velocity map in left coordinates, $F$ an orthonormal normal frame, $Y=F u$, and $J(z,V)$ the logarithmic coordinates of $V$ relative to the base $z$, divided by $i$. Differentiating $Fu=J(z,V)$, the columns in the $u$ directions are $F$ before applying the inverse logarithm differential. In the remaining columns projection by $`(T^*T)^{-1/2}T^*`$ gives $`(T^*T)^{-1/2}\nabla_z^2 f`$ for the squared distance divided by two, since $`\nabla_z f=-T^*J`$ and $`T^*F=0`$. The exponential differential has norm at most one. Thus the Jacobian is at most $`\det(\nabla_z^2 f)/\sqrt{\det(T^*T)}`$.

For any unit-speed coordinate path in the base coordinates put $K_i=\dot D_iD_i^\dagger/i$. Twice differentiating the distance gives $-\langle\dot J,K\rangle-\langle J,\dot K\rangle$. The first term is bounded by $`C\|K\|_F^2`$ since the logarithm differential is bounded near identity. The second term vanishes for a phase basis path. For conjugation by $e^{iuA}$ supported on one pair,
$K_i=A-D_i A D_i^\dagger$ and $\dot K_i=-i[K_i,D_i A D_i^\dagger]$ at the chosen point. This commutator is diagonal because both factors are off diagonal on that pair. Its pairing with $Y_i$ vanishes as well. Thus each orientation diagonal of the minimizing Hessian is bounded by $C r_{ab}^2$. Positivity and Hadamard's inequality now give the displayed Jacobian. The coarser bound with $r_{ab}+\epsilon$ in [Polynomial](../Draft-R566/Polynomial.md) would also suffice through §6. Integrating over all minimizing preimages only increases the upper bound.

Let $N=q(q-1)/2$, $f_0=4\log(b(b+10))$ and let $w$ denote the entire absolute determinant. The commuting sector estimates of [Window §2](../Draft-R566/Window.md) imply

```math
 w(D)\le
 \exp\!\left(L[q f_0+q^2 E(\mu)-qg(0)]+Cq^2\log B\right)
 \prod_{a<b}(r_{ab}+s)^8 .
```

The two ordered sectors per pair are both included. The diagonal sectors have log weight $L f_0$ each. Chord length is uniformly comparable to the wrapped angular distance. The change in the open matrix from $D$ to $V$ has operator norm $O(\epsilon)$ and the inverse at $D$ has norm $O(1/s)$. Therefore $|\log w(V)-\log w(D)|=O(L q^2\epsilon/s)=o(q^2)$ by singular-value comparison. Only a log error small on the scale $q^2$ is required here. The actual ring penalty is always evaluated on the original tuple.

## 4. Using the exact commutators

Pick a large fixed $`A_*>1`$. Label a pair far if $`r_{ab}>A_*\epsilon`$. There are $F$ far pairs, $N-F$ near pairs. For fixed $D$ let $\mathcal C(Y)$ be the six commutators of the four matrices $e^{iY_i}D_i$, right multiplied componentwise by $(D_iD_j)^\dagger$. Its combined Frobenius norm is bounded by $\delta=C_M q\sqrt{B/\beta}$ on the cutoff. The linearization at zero on an unordered pair consists of the entries

$$
 i(v_{ab,j}y_{ab,i}-v_{ab,i}y_{ab,j}).
$$

Summing the squares over the six commutators gives $`r_{ab}^2\|y_{ab}\|^2`$ by orthogonality, with the companion lower-triangle entries supplying the matching factor in the Frobenius metric. Thus the singular values on the far normal subspace are $r_{ab}$ repeated six times for each far pair. No division by the small near separations has occurred.

Fix the near entries and project $\mathcal C(Y)$ onto the image of the far linearization $T_0$. Call this map of the far entries $G$. The exponential differential and product rule give $`\|DG-T_0\|\le C\epsilon`$ for the whole convex section $`\|Y\|_F\le\epsilon`$. In this bound, a derivative has one unit Frobenius insertion. Replacing any other factor by its increment costs $O(\epsilon)$ in operator norm. The same estimate for a differentiated exponential follows from its integral formula. All word lengths and the number of commutators are fixed. With $`A_*`$ sufficiently large, the derivative of $T_0^{-1}G$ is within $1/2$ of identity. Integrating along segments proves injectivity on the section. The absolute Jacobian of $G$ is at least $2^{-6F}\prod_{\rm far}r_{ab}^6$.

The image under $G$ of the relevant set is contained in a $6F$-dimensional ball of radius $\delta$. Hence the far volume at each choice of near entries is at most

$$
 \exp(Cq^2)(B/\beta)^{3F}\prod_{\rm far} r_{ab}^{-6}.
$$

Indeed a radius $d$ ball in dimension $6n$ has volume at most $(Cd/\sqrt n)^{6n}$, and $n\log(q^2/n)=O(q^2)$ uniformly for $1\le n\le N$. Use volume one when $n=0$. The near volume is at most $\exp(Cq^2)(\epsilon/q)^{6(N-F)}$ by the same calculation. This treats the whole near part with one radius, avoiding an independent radius $\epsilon$ in every pair.

Multiply by the Jacobian and the pair factors of the determinant in §3. Each far pair costs at most

```math
 C (B/\beta)^3\, (r_{ab}+s)^8/r_{ab}^4
 \le C'(B/\beta)^3
```

since $r_{ab}$ is bounded, $`r_{ab}>A_*\epsilon`$ and $s^8/\epsilon^4=O(1)$. Each near pair costs at most

$$
 C(\epsilon/q)^6\epsilon^2(\epsilon+s)^8
 \le C'\beta^{-3}B^{18}.
$$

These bounds hold uniformly in the base angles. At fixed base the split is prescribed, so there is no extra count of simultaneous collision patterns.

## 5. Normalization, the discarded tail and the scalar comparison

In the product Frobenius metric write

```math
 Q=\frac{\mathrm{vol}(U(q)/U(1)^q)}{\mathrm{vol}(U(q))^4},\qquad
 Z_*=\beta^{-3N}\exp\{L[q f_0+q^2 E(\mathrm{Haar})-qg(0)]\}.
```

The angle volume is at most $(2\pi)^{4q}$. Combining §§3–4 gives an upper bound on the unnormalized cutoff mass with a minimizing foot satisfying $D(\mu)\ge d$,

```math
 Q Z_*\exp[-Lq^2d+Cq^2\log B].
```

The quotient volume uses the same metric on both sides of the comparison. Multiple nearest points or permutations cause no problem for this upper bound. Critical images of the normal map have measure zero, as in [Polynomial §3](../Draft-R566/Polynomial.md).

For the lower bound use the rank-one lattice of [Window §5](../Draft-R566/Window.md) with angles $2\pi j(1,\ell,\ell^2,\ell^3)/q$, $`0\le j<q`$. Its deficit is at most $T_\ell$. In fact a nonzero balanced index with $`\|n\|_1/2<\ell`$ has four free coordinates of magnitude at most $\ell-1$, so the dot product with $(1,\ell,\ell^2,\ell^3)$ has magnitude below $\ell^4\le q$. Vanishing would force each digit to be zero by successive reduction modulo $\ell$. The Fourier tail therefore bounds the deficit.

Use disjoint first-angle boxes and four-angle widths $c/(qL)$ as in [Polynomial §5](../Draft-R566/Polynomial.md). Smoothness changes the periodic energy by $O(1/(qL))$. The first-door orientation Jacobian is the squared Vandermonde. Its value at the exact grid is $q^q$ by Fourier orthogonality. The product in the boxes stays at least $q^q e^{-Cq^2}$ because every first chord stays above a fixed fraction of its grid length. The open lower bound at each pair relative to the periodic exponential costs at worst a fixed power of that chord times a constant. This follows by the finite-rank periodic comparison and the $C/r_{ab}$ inverse estimate in Window. The same Vandermonde bound absorbs all those costs.

For each remaining door take exponential coordinates with zero-diagonal Hermitian off-diagonal entries of size $c/\sqrt\beta$ in both real components. The combined displacement is $O(q/\sqrt\beta)$ so $\beta S=O(q^2)$. These coordinates together with the phase box are injective for large sizes. Their differential after right translation differs uniformly from the identity isometry at the center by $O(q/\sqrt\beta+1/(qL))$, by the exponential series. The entire domain is convex, and the volume cost beyond the three sets of normal coordinates is at most exponential in $q^2$. The upper bound on determinant variation in §3 also applies here in both directions, since $q/\sqrt\beta=o(\epsilon)$. The angle widths cost $\exp[-O(q\log(qL))]$. This gives

```math
 Z\ge Q Z_*\exp[-Lq^2T_\ell-Cq^2\log B].
```

Here $|\log Q|\le Cq^2\log q$ by the group volume bounds in Window. Thus $Z\ge\exp(-C_0q^2 B)$ for a constant independent of the upper cutoff. The lower construction itself uses only $\beta S=O(q^2)$. Choose $M$ large enough that the discarded relative tail in §2 is bounded by $\exp(-q^2B)$, also valid for any larger fixed cutoff. Dividing the cutoff bound by the displayed lower bound and taking $d=T_\ell+C'\log B/B$ with sufficiently large $C'$ proves §1. The same estimates give $`\log Z=\log(Q Z_*)+O(q^2\log B)`$, since $D\ge0$ and $L T_\ell=o(1)$.

**The scalar comparison.** A scalar neighborhood always contributes positive mass at fixed parameters. At fixed $q,L$, [R560](../Draft-R560/Microscopic.md) found the large-penalty scale $\beta^{-(q^2-1)}$ from four traceless Hermitian displacements of size $\beta^{-1/4}$. The displayed regular volume here contains $\beta^{-3N}$, a smaller quantity at fixed $q>2$. Comparing those powers alone omits the changed weight and the size dependence of the volume constants. In the fixed-size calculation the scalar determinant has log weight $L q^2 f_0$. The periodic exponent in $`Z_*`$ exceeds it by

$$
 L[q^2(E(\mathrm{Haar})-g(0))+q(q-1)(g(0)-f_0)].
$$

The first bracketed difference is positive by the strictly negative nonconstant Fourier coefficients. The second equals $4\log(1/b)$. For any limiting slope $L/B>1/8$ this exponent gain eventually exceeds $(3N-q^2+1)\log\beta$ by order $q^2\log\beta$. This comparison of reference factors is explanatory only. The uniform integral proof used $Q$ and all the other volume factors. In particular a sufficiently small fixed neighborhood of scalar relative doors forces a first Fourier average of the approximating list to have magnitude at least $1/2$. Its deficit stays bounded below by a positive constant by [Interval](../Draft-R566/Interval.md), so its relative mass here is at most $\exp[-c q^2B]$ including the discarded tail. A lower bound on its absolute mass at fixed penalty is compatible with this statement about a different limit.

## 6. Frequency range

Use four free Fourier indices and let the fifth make their sum zero. By [Interval](../Draft-R566/Interval.md) the deficit is the sum of $-\widehat g(n)|\widehat\mu(n)|^2$ over nonconstant indices. Set

```math
 m=\left\lfloor\min\left(\frac{\ell}{8192},\,\frac{\log(B/\log B)}{128}\right)\right\rfloor,\qquad J=\max(7,8m).
```

The box of four free indices of maximum magnitude $2m$ has balanced half one-norm at most $8m$. Therefore, on the good event,

```math
 \sum_{0<\|n\|_\infty\le2m}|\widehat\mu(n)|^2
 \le J\,2000^J(T_\ell+C\log B/B)\le C'e^{-c'm}.
```

Indeed $2000(99/100)^{1024}<1$ and $8\log 2000<128$. The floor in the definition preserves these bounds. The hypothesis $m\to\infty$ holds slowly, at order $\log\log q$. At the endpoint $P=16$, $\epsilon/s=O(B^{-7/4})$ and $s$ itself goes to zero faster than any inverse power of $m$. At the two fixed-slope choices both errors decay at least as a positive power of $q^{-1}$ up to logarithmic factors. These are existence regimes. No ergodic time bound or law selecting the schedule follows.

## 7. A lower-power variant for the equilibrium law

This section is independent of the three schedules in §1. It uses a finer cover of the normal ball. With

$$
 \beta=q^{11},\qquad L=\left\lfloor \frac{15}{88}B-2\log_{1/b} B\right\rfloor ,
$$

the commuting **Frobenius** approximation, deficit probability and Fourier estimate of §§1 and 6 still hold. The resulting $\epsilon$ is now larger than $b^L$. Thus these estimates by themselves do not give the small operator error used in the R566 endpoint theorem.

Put $\tau=\epsilon\sqrt{B/q}$. Then
$\epsilon\asymp q^{-11/8} B^{1/4}$,
$\tau\asymp q^{-15/8} B^{3/4}$ and
$s\asymp q^{-15/8} B^2$.
Use the following changes to the upper bound.

**One-sided determinant estimate.** The change $E$ of the stack upon leaving its commuting foot has $`\|E\|_F\le C\sqrt{qL}\epsilon`$. Tensoring two unitaries in the paired action costs $2\sqrt q$ in the Frobenius Lipschitz bound and the same blocks repeat $L$ times. Write $W_0$ for the open stack at the foot. For any square matrix $X$ we have $`\log|\det(I+X)|\le\|X\|_*`$, the sum of singular values, by triangularization and the bound on the sum of absolute diagonal entries by that norm. Thus

```math
 \log w(V)-\log w(D)
 \le\|W_0^{-1} E\|_*
 \le C L q^{3/2}\epsilon/s=o(q^2).
```

For the lower tube in §5 the actual displacement is $O(q/\sqrt\beta)$, small enough for the original two-sided comparison since $`L q/(\sqrt\beta\,s)=o(1)`$.

**Cover by low-rank centers.** The normal ball $`\|Y\|_F\le\epsilon`$ can be covered in the maximum of the four operator norms to accuracy $2\tau$ by $\exp(O(q^2))$ centers $C$ for which each $C_i$ has rank at most $d=\lceil q/B\rceil$. Indeed truncate each Hermitian matrix to its largest $d$ absolute eigenvalues. The operator error is at most $\epsilon/\sqrt d\le\tau$. Cover the remaining matrices by covering the $q$ by $d$ orthonormal column frames and their real eigenvalue lists. A frame has Frobenius norm $\sqrt d$ and can be covered in that metric to radius $\tau/(4\epsilon)$ by at most $`(1+8\sqrt d\,\epsilon/\tau)^{2qd}`$ points by disjoint balls. For the eigenvalue list use a radius $\tau/2$ net of the radius $\epsilon$ ball in dimension $d$. These perturbations change the matrix in operator norm by at most $\tau$. The logarithm of the combined count is $O(qd\log q)=O(q^2)$, with centers independent of the unknown tuple in a fixed frame.

**Recovering the far Jacobian.** Call a pair far now if $`r_{ab}>A_*\tau`$. In one covering cell the derivative of $\mathcal C$ differs from its derivative at the center by operator norm $O(\tau)$ as a map between Frobenius spaces. Use the integral derivative formula with each increment estimated in operator norm. The difference between the derivative at the center and at zero has real rank $O(qd)$ on the full space of input directions. To see this, write each differentiated word term using an integral of products $P(u) H_i Q(u)$, with one direction $H_i$ and all remaining factors fixed unitaries, exponentials of the centers or their adjoints. Subtract the corresponding term at zero by expanding each exponential as $I+(e^{iu C_j}-I)$. Every difference term contains a factor supported in the fixed range of $C_j$. If any such factor precedes $H_i$, the leftmost one restricts the column space to a fixed space of dimension at most $d$, after fixed unitary multiplications. Otherwise the rightmost one similarly restricts the row space. Integration preserves each of these fixed linear spaces. There are a bounded number of words and terms. This proves the rank estimate even after restricting the domain to the far normal directions.

Split the far domain orthogonally into the kernel of this difference and at most $p\le C qd$ exceptional real directions. Hold the latter and the near entries fixed. Project to the image at zero of the kernel directions. The proof of §4 now applies on each convex section of the Frobenius ball intersected with the operator balls about the center. The least singular value of the restricted linearization is at least $`A_*\tau`$ when there is a nonzero domain. Its volume factor is at least $C^{-p}\prod_{\rm far}r_{ab}^6$ by singular-value interlacing, since the omitted $p$ singular values are bounded above by a constant. This includes the zero-dimensional case with the empty volume factor one.

The far image ball now has dimension $6F-p$. The loss of $p$ powers in its volume is at most an extra $(\beta/B)^{p/2}$ times $\exp(O(q^2))$ relative to the bound of §4. This follows directly from the ball-volume estimate there in dimension $6F-p$. Integrating the exceptional coordinates over a radius $\epsilon$ ball costs at most another $\exp(O(q^2))$. Since $p\log\beta=O(q^2)$, these losses and the total number of cells are absorbed. The remaining far pair factor is bounded as before using $s^8/\tau^4=O(1)$. The near pair cost now uses the sharper Jacobian of §3 and is at most

$$
 C(\epsilon/q)^6\tau^2(\tau+s)^8=O(\beta^{-3} B^{19}).
$$

Thus all the mass bounds in §5 and the frequency estimate of §6 hold for this schedule as well. The proof concerns full-equilibrium concentration. An extension to an observable singular in $s$ requires a fresh perturbation estimate for that observable.

**An intermediate schedule retaining the original endpoint hypotheses.** The same covered argument works for $\beta=q^{25/2}$ and $L=\lfloor (7/40)B-2\log_{1/b}B\rfloor$. Here $\epsilon\asymp q^{-7/4}B^{1/4}$, $\tau\asymp q^{-9/4}B^{3/4}$ and $s\asymp q^{-35/16}B^2$. The determinant error divided by $q^2$ is $O(q^{-1/16}B^{-3/4})$ and the near bound gains one power of $q^{-1}$ beyond $\beta^{-3} B^{19}$. For the endpoint comparison choose a separate commuting approximation from [Limits §4](Limits.md) in operator norm, with error $O(q^{15/16} B^{1/4}\beta^{-1/4})=O(s B^{-7/4})$. The phase labels retain the same low-frequency control by telescoping normalized traces of words between the two approximations. This uses only that their operator distance is $O(\epsilon)$, since $O(m^6\epsilon^2)$ is smaller than any fixed negative exponential in $m$. This intermediate schedule is not used in §§1–6.

## 8. A uniform inverse estimate and the $q^{11}$ endpoint

For the $q^{11}$ schedule of §7 the nearest-foot Frobenius estimate cannot by itself be used in an operator-norm Neumann series. A different estimate rescues the **averaged** endpoint argument.

**Uniform inverse lemma.** For every five-tuple, without near-commutation, $`\|\mathcal W_L^{-1}\|_{\rm op}\le C L b^{-L}`$. Use the [transfer matrix](../Draft-R566/Fock.md) $T$ of the open stack. With the diagonal hand block denoted here by $B_0$, the transfer is positive definite,
$`(T)_{22}\ge B_0\ge bI`$, $`(T^{-1})_{11}\ge B_0\ge bI`$ and $`\|T\|+\|T^{-1}\|=O_b(1)`$ from its factors. The constants are independent of $q,L$.

For a homogeneous solution $x_j=T^j x_0$ prescribe the first component at $0$ and the second at $L$. First take $x_0=(0,u)$, $x_L=(z,v)$. Scalar Jensen applied to the spectral measure of $T$ at $x_0$ gives

```math
 b^L\|u\|^2\le\langle x_0,T^Lx_0\rangle=\langle u,v\rangle .
```

Thus $`(T^L)_{22}`$ is invertible and $`\|u\|\le b^{-L}\|v\|`$. For $x_L\ne0$, let $`r=\|v\|/\|x_L\|`$. The projection inequality for $T^{-1}$ and the triangle inequality give
$`\|T^{-1/2}x_L\|\ge(\sqrt b-Cr)\|x_L\|`$ with $C$ fixed. If $Cr\le \sqrt b/(2L)$, Jensen at $x_L$ implies

```math
 \tfrac14 b^L\|x_L\|^2
 \le\langle x_L,T^{-L}x_L\rangle
 =\langle v,u\rangle
 \le b^{-L}\|v\|^2 ,
```

using $(1-1/(2L))^{2L}\ge1/4$. Otherwise $`\|x_L\|\le C' L\|v\|\le C'' b^{-L}\|v\|`$. Log convexity of $`\|T^jx_0\|`$ by spectral Hölder gives the same order at all intermediate times. Reversing the roles of the ends and of $T,T^{-1}$ bounds the solution for the other prescribed component. Superposition solves general boundary data.

For the inhomogeneous stack the two-hand equations have the form

$$
 B_0 u_j+C_0 v_j-u_{j-1}=f_j,\qquad
 -C_0^\dagger u_j+B_0 v_j-v_{j+1}=g_j,
$$

with $u_0=v_{L+1}=0$. Therefore $x_j=(u_j,v_{j+1})$ satisfies $x_j=T x_{j-1}+h_j$ with $`\|h_j\|\le C(\|f_j\|+\|g_j\|)`$. A particular solution bounded in maximum norm by $`\sum_j\|h_j\|`$ is obtained by evolving each impulse forward on eigenvalues $\le1$ and backward with negative sign on eigenvalues $>1$. Explicitly the impulse at $k$ gives $T^{j-k}P_{\le1}h_k$ for $j\ge k$ and $-T^{j-k}P_{>1}h_k$ for $`j<k`$. Correct its two boundary components by the homogeneous estimate. Cauchy–Schwarz on the source and summation over output layers give the stated inverse bound.

**Averaged surface response.** At $P=11$ use the commuting tuple from §7 as reference. The difference of the open matrices has Frobenius norm $O(\sqrt{qL}\epsilon)$. The ordered test filter and the return filter each change in Frobenius norm by at most $`P_m\sqrt q\,\epsilon`$, where $P_m$ denotes a fixed polynomial in $m$, by telescoping and the tensor-product norm. The commuting filtered full inverse has operator norm $O(\sqrt t)$ by the [paper](../Draft-R566/paper/SharedPole.pdf). Put this factor on the left of the resolvent identity for the difference of inverses. Compressing between the endpoint isometries does not increase the Frobenius norm. Each entry of the normalized paired partial trace costs at most $1/q$ times that norm. Consequently, including the changed filters, the total error of the rescaled trace is at most

```math
 P_m L^{3/2}\,\frac{\epsilon}{\sqrt q\,s}=O(P_m B^{-1/4})=o(1).
```

The uniform inverse lemma was used on the actual tuple. Changes in the ordered test and return filter need only the factor $L$ in place of $L^{3/2}$. The scalar polynomial response needs no inverse estimate. The commuting proof in the paper applies with §7's Fourier control. Thus its two averaged limits survive even though this proof gives no small operator-norm error for the unaveraged spinor.

**Implication for the instrument estimates.** The bounds also permit the following refinement of the [transfer calculation](Transfer.md) for this $q^{11}$ path. We list the powers because the comparison errors are weaker than on its $q^{16}$ path. Up to $q^{o(1)}$ factors on the doubled cutoff, $`\|R\|_F`$ for the triangle residual is at most $q^{-9/2}$, the inverse norm at most $q^{15/8}$ and the log determinant derivative per unit tangent at most $q^{31/8}$. The full Hessian correction after dividing by $\beta$ is at most $q^{-21/4+o(1)}$. In [R566's integration by parts](../Draft-R566/Fluctuations.md) the log derivative divided by $\sqrt\beta$ costs $q^{-13/8+o(1)}$. All the other errors vanish by the same bounds there.

In [Matrix §2](Matrix.md) the interpolation denominator is $q^6$. The summed first derivative coefficients cost $O(q^{-1/8+o(1)})$ since $2+31/8-6=-1/8$. The mixed coefficient costs $q^{-4+o(1)}$ and the second derivative coefficients cost $`q^{-3/2+o(1)}(1+\|\zeta\|/q)`$. Smooth each real coordinate at standard deviation $q^{-5/4}$. The smoothing error is $O(q^{-1/4} L_z)$, the second term after smoothing is $q^{-1/4+o(1)} L_z$, and the mixed term costs $q^{-11/4+o(1)} L_U$. Moving the Gaussian to the commuting foot costs $q^{-7/8+o(1)}L_z$. Thus the combined comparison error is at most $q^{-1/10} L_z+q^{-5/2} L_U$ eventually. This suffices for the spectral norm ramp and the actual clipped test in [Limits §3](Limits.md), whose constants are at most $P_m/\sqrt q$ and $P_m\sqrt q$ respectively. The unsmoothed trace bootstrap on $`\|\zeta\|\le q^2`$ has a negative exponent as well, at most $-1/10$ for large sizes. The Gaussian row and moment arguments still use the same Fourier hypothesis. The deformation remainder is $q^{-7/2+o(1)}$.

Finally the [pulse](Pulse.md) exposure factor is now $\sqrt{\beta/q}=q^5$. With $q^2$ cycles the three error exponents are $-4,-5/2,-1$ before logarithmic factors. Hence, for the same fixed annular decision problem as in Transfer, the upper and lower cost on this additional schedule is of order $q^5/a$. This claim uses the extra covering and uniform inverse arguments of §§7–8. The simpler $q^{16}$ argument does not depend on them.
