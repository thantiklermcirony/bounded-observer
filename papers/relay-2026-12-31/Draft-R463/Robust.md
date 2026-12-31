# Two inspection times force a cost in both spectrum and dimension

**Daniel John Murray · The Bounded Observer · R463 · Written proof for review**

[Static coupling](Static.md) · [Matrix checks](robust.py) · [Transcript](robust.txt)

How accurately can a finite static device leave an unknown motion untouched at the first inspection and reduce it at the second? The exact obstruction in [Static](Static.md) has a quantitative form. Four settings along one known direction suffice. If the second error stays strictly below the obstruction, both the number of distinct frequencies of the coupling and its spectral width must grow at least logarithmically in the inverse first error. Neither a derivative measurement nor an unbounded range of unknown gaps is needed.

## 1 · Two finite tests

Use the static model with fixed preparation $Jv=\psi\otimes v$, inspection times $\tau,2\tau$, and fixed Hermitian $K$. A mixed preparation may be purified, extending $K$ by an identity. For a rank-one projection $A=|v\rangle\langle v|$ on the system let $w$ be any orthogonal unit vector. In this direction the joint generator for a dimensionless angle $x$ is
$$
 G(x)=K+(x/\tau)R,\qquad 0\le R\le I.
$$
This includes $R=P\otimes A$ and the single-direction extension in [Static](Static.md). The ideal free step on the system is $U_x=e^{-ixA}$. Write $\mathcal U_x$ for its channel. The first target is $\mathcal U_x$ and the second is $(1-r)\mathcal U_x+r\mathcal U_x^2$, with $`0<r<1`$.

Use the input $|\chi\rangle=(v\otimes|0\rangle+w\otimes|1\rangle)/\sqrt2$ with an untouched reference. All errors are trace distances on system and reference after discarding the apparatus. Worst-case channel bounds also suffice.

* At the first inspection test $x=0,u$ with $`0<u<1`$ on $\chi$. Let $\epsilon_1$ bound the two errors.
* At the second inspection test $x=\theta$ on $\chi$ and $x=0$ on $(U_\theta^2\otimes I)\chi$. Let $\epsilon_2$ bound both errors.

The inputs at zero for the two inspections can differ. At $\theta=\pi$ they coincide. If the allowed gaps range from zero to a finite maximum, choose both test angles within that range after multiplying it by $\tau$.

Define

```math
 C_*=\epsilon_1\left(\frac{\sqrt2+\sqrt{2+4(1-u)/u}}{1-u}\right)^2 .
```

For $u=1/2$ one can use $`C_*=60\epsilon_1`$. The estimates below give two independently usable constants $M,E$ from $`C_*`$ and either the spectral width or the number of distinct eigenvalues of $K$. The first conclusion is
$$
 \boxed{2\epsilon_2\ \ge\ (1-r)|\sin(\theta/2)|-|\theta|M.}
$$

For the specific model $R=P\otimes A$ with a common $0\le P\le I$, repeat the first test also for the ordered pairs $(w,v)$ and $((v+w)/\sqrt2,(v-w)/\sqrt2)$ with their corresponding projections. Use the largest first error. For the original direction the error at the single second setting $x=\theta$ then obeys

```math
 \boxed{\epsilon_2\ \ge\ (1-r)\sin^2(\theta/2)-
      \big(\sqrt5\,E+|\theta|M\big)^2.}
```

Here $\epsilon_2$ can refer just to that setting. At $\theta=\pi$ the two zero-error limits for the first inspection give the lower bounds $(1-r)/2$ and $1-r$ respectively. The different premises matter. A device can dephase a known axis while preserving its readings at the first inspection.

## 2 · A finite-angle estimate of the initial defect

Use time $s$ in units of $\tau$. Write $J_s=e^{-is\tau K}J$ and

```math
 g(s)=\big((I-R)^{1/2}J_sv,\ R^{1/2}J_sw\big),\qquad
 C=\int_0^1\|g(s)\|^2\,ds=c_v+c_w ,
```

where $c_v,c_w$ are the integrated squares of the respective components. We show $`C\le C_*`$.

Remove the desired phase on the first branch by writing
$$
 v_x=e^{-i(\tau K-x(I-R))}Jv,\qquad
 w_x=e^{-i(\tau K+xR)}Jw.
$$
Let $T=I\otimes|w\rangle\langle v|$ on apparatus and system. The corrected coherence $z_x=\langle w_x,Tv_x\rangle$ obeys $|z_x-1|\le2\epsilon_1$ at $x=0,u$. Indeed its real part after any phase rotation is the expectation of a norm-one Hermitian observable connecting $v\otimes|0\rangle$ and $w\otimes|1\rangle$, with the known phase compensated. At zero this implies

```math
 \|Tv_0-w_0\|,\ \|T^\dagger w_0-v_0\|\le2\sqrt{\epsilon_1}.
```

Put $\Delta v=v_u-v_0$ and $\Delta w=w_u-w_0$. Duhamel's formula and Cauchy–Schwarz give $`\|\Delta v\|\le u\sqrt{c_v}`$ and $`\|\Delta w\|\le u\sqrt{c_w}`$. Expanding once more gives
$$
 |\langle v_0,\Delta v\rangle-iu c_v|\le u^2c_v/2,\qquad
 |\langle\Delta w,w_0\rangle-iu c_w|\le u^2c_w/2 .
$$
For the first bound, the remainder integrates over $`0<t<s<1`$ an inner product between $(I-R)J_sv$ and $(I-R)J_tv$ separated by the perturbed unitary for time $s-t$. Its magnitude after integration is at most half the square of the integrated vector norm, hence at most $c_v/2$ before the factor $u^2$. This uses $(I-R)^2\le I-R$. The other estimate uses $R^2\le R$ and the reversed inner product.

In $z_u-z_0$, replace $Tv_0$ by $w_0$ and $T^\dagger w_0$ by $v_0$ in the linear terms. The cross term costs at most $u^2\sqrt{c_v c_w}$. Consequently
$$
 |z_u-z_0-iu C|\le u^2 C+2u\sqrt{2\epsilon_1 C}.
$$
Since $|z_u-z_0|\le4\epsilon_1$, solving $(1-u)C\le4\epsilon_1/u+2\sqrt{2\epsilon_1 C}$ proves the assertion.

## 3 · Transfer to the second inspection

Use any valid upper bounds

```math
 \|g\|_{L^2[0,2]}\le M,\qquad \|g(2)\|\le E
```

uniform across the tested directions. The first conclusion needs only $M$. Duhamel's formula over two time units compares the actual joint vector at $\theta$ with
$$
 (J_2 U_\theta^2\otimes I)\chi .
$$
Their distance is at most $|\theta|M$. Indeed each reference branch has input weight $1/2$ and squaring the integrated norm on a length-two interval costs a factor two. These factors cancel. The comparison vector is precisely the output before discarding the apparatus at the phase-adjusted zero setting. The trace distance between actual outputs is therefore at most $|\theta|M$. Their two ideal targets differ by $(1-r)|\sin(\theta/2)|$, which proves the first bound.

For the three-direction test, $I-P\otimes A\ge I\otimes(I-A)$. Thus
$$
 J_2v=a\otimes v+\xi,\qquad J_2w=b\otimes w+\zeta
$$
where the errors have norm at most $E$ and no component along their respective system directions. Applying the same estimate to the plus direction and projecting onto the minus direction gives $`\|a-b\|\le4E`$. For the comparison vector above, the squared norm outside the desired doubled-step system-reference line is

```math
 \tfrac12(\|\xi\|^2+\|\zeta\|^2)+\tfrac14\|a-b\|^2\le5E^2 .
```

The actual probability outside that line is therefore at most $(\sqrt5 E+|\theta|M)^2$. The ideal mixture assigns probability $(1-r)\sin^2(\theta/2)$ there. This proves the second bound.

## 4 · Continuation from a coupling bandwidth

Let $B=\tau(\lambda_{\max}(K)-\lambda_{\min}(K))/2$. Center $K$ by a scalar. This multiplies $g$ by a common phase and gives $`\sup_s\|g^{(j)}(s)\|\le\sqrt2 B^j`$ for real $s$.

Use shifted Legendre polynomials $p_j(s)=P_j(2s-1)$ and write $D_j=p_j(2)=P_j(3)$. For any integer $\ell\ge1$ with $q_\ell=(3+\sqrt8)B/[2(2\ell+1)]<1$, take

```math
 E=\sqrt{C_*\sum_{j<\ell}(2j+1)D_j^2}
    +\frac{\sqrt2 B^\ell\ell!D_\ell}{(2\ell)!(1-q_\ell)},
 \qquad M=\sqrt{C_*+E^2}.
```

One may minimize this expression over admissible $\ell$.

To prove the estimate, use the orthonormal functions $`\sqrt{2j+1}\,p_j`$ on $[0,1]$. The coefficient of $g$ on such a function has norm bounded by

```math
 \sqrt{2(2j+1)}\, B^j\,\frac{j!}{(2j+1)!}.
```

Indeed the shifted Rodrigues formula is $p_j(s)=(d/ds)^j[s^j(s-1)^j]/j!$. Integrate by parts $j$ times and use $\int_0^1s^j(1-s)^j ds=(j!)^2/(2j+1)!$. By the product rule,
$$
 p_j(s)=\sum_{a=0}^j\binom ja^2 s^a(s-1)^{j-a}.
$$
The factorial coefficient estimate and this polynomial formula give locally uniform convergence even for complex $s$. The series equals $g$ on $[0,1]$ by polynomial density and continuity, hence everywhere by analyticity.

On $[1,2]$, $|p_j(s)|\le D_j$. Also $D_j=\sum_a\binom ja^2 2^a$ is the squared coefficient norm of $(1+\sqrt2 z)^j$. Multiplication by $1+\sqrt2 z$ increases that norm before squaring by at most $1+\sqrt2$. Thus $D_{j+1}\le(3+\sqrt8)D_j$. The first $\ell$ terms are bounded by Cauchy–Schwarz and the measured bound on $C$. The remaining terms are bounded by the series with terms $\sqrt2 B^j j!D_j/(2j)!$, whose ratios from $\ell$ onward are at most $q_\ell$. This gives $`\sup_{1\le s\le2}\|g(s)\|\le E`$ and the claimed $M$.

## 5 · Continuation from a frequency count

An alternative uses no bound on bandwidth. Let $s$ now denote an upper bound on the number of distinct eigenvalues of $K$, a positive integer. Form the $s$ by $s$ nonnegative matrix

```math
 W_{kj}=\binom{k}{j}\binom{k-j-1}{s-j-1},
 \qquad s\le k\le2s-1,\quad 0\le j<s .
```

Then valid choices are

```math
 M=\sqrt{(1+\|W\|_{\rm op}^2)C_*},\qquad
 E=\sqrt{(2s-1)C_*\sum_{j<s}W_{2s-1,j}^2}.
```

For any starting point $x$ and sampling step $h$, the sequence $y_j=g(x+jh)$ is a sum of at most $s$ vector-valued geometric sequences with roots $\zeta_i$ on the unit circle. Complete the list to $s$ roots if needed. For $k\ge s$,

```math
 y_k=\sum_{j<s}a_{kj}y_j,\qquad |a_{kj}|\le W_{kj}
```

for the indicated range of $k$. To verify this, the generating function for the sequence has denominator $\prod_i(1-\zeta_i z)$ and numerator of degree below $s$. Write $e_l$ for the elementary symmetric polynomials in the roots and $h_l$ for the coefficients of the reciprocal denominator. Multiplication and division of the series give
$$
 a_{kj}=\sum_{l=0}^{s-1-j}(-1)^l e_l h_{k-j-l}.
$$
All nonzero monomial coefficients in this polynomial have the same sign. For a monomial involving $t$ distinct root variables, its coefficient is $\sum_{l=0}^{s-1-j}(-1)^l\binom tl=(-1)^{s-1-j}\binom{t-1}{s-1-j}$. Thus setting all roots to one gives the largest possible modulus. In that case the recurrence is vanishing $`s`$th finite difference. Interpolating the degree-below-$`s`$ polynomial sequence from $0,\ldots,s-1$ gives the absolute Lagrange coefficients $W_{kj}$. Coincident or aliased frequencies cause no division by a spectral gap.

For $h=1/s$, integrate the squared sequence estimate over $0\le x\le1/s$. The first $s$ entries cover $[0,1]$ and the next $s$ cover $[1,2]$, proving the $M$ estimate. To reach the endpoint use $x=2-(2s-1)h$ and average over $1/s\le h\le2/(2s-1)$. Now $y_{2s-1}=g(2)$. The first $s$ arguments range over disjoint intervals

```math
 [2j/(2s-1),(j+1)/s],\qquad 0\le j<s,
```

inside $[0,1]$, each with absolute slope at least $s$. The integral of the sum of their squared norms over $h$ is at most $`C_*/s`$. Divide by the averaging interval length $1/[s(2s-1)]$ and apply Cauchy–Schwarz on the last row to obtain $E$.

## 6 · Consequences and scale

Fix $u,\theta,r$ and hold the second error below the relevant limiting obstruction by a fixed positive margin. Then at least one of $M,E$ must stay bounded away from zero in each continuation estimate. As $\epsilon_1\to0$, both $s$ and $B$ must grow at least as fast as $\log(1/\epsilon_1)$.

For the count bound, $W_{kj}\le8^s$ by
$\binom{k}{j}\binom{k-j-1}{s-j-1}\le\binom{k}{s-1}\binom{s-1}{j}$.
Thus both bounds grow at most as a constant times $(s+1)8^s\sqrt{\epsilon_1}$. For the bandwidth estimate take $\ell=\max(\ell_0,\lceil12 B\rceil)$ with $\ell_0$ a sufficiently large fixed integer. Since $D_\ell\le6^\ell$ and $\ell!/(2\ell)!\le(\ell+1)^{-\ell}$, the tail term is at most $2\cdot2^{-\ell}$. Choose $\ell_0$ to make it smaller than the required fixed margin in $E,M$. The first term is at most $`\ell\,6^{\ell-1}\sqrt{C_*}`$. This proves the two logarithmic lower orders separately. The number of eigenvalues is bounded above by the original joint dimension, even if an untouched purification was added. At fixed system size the apparatus dimension is therefore also subject to this lower order.

For $\theta=\pi$, $r=1/2$, $u=1/2$ the following are conservative lower bounds on the second error, rounded down. Each row uses just the indicated resource bound.

| Resource bound | First tolerance | One axis | Three directions |
|---|---:|---:|---:|
| $B\le0.1$ | $10^{-6}$ | 0.1592 | 0.4041 |
| $B\le0.25$ | $10^{-8}$ | 0.1936 | 0.4628 |
| $s\le2$ | $10^{-6}$ | 0.1970 | 0.4541 |
| $s\le3$ | $10^{-8}$ | 0.2230 | 0.4837 |

The bounds become weak for large bandwidth or many frequencies relative to the accuracy tested. They do not prohibit the growing finite approximations in [Static](Static.md). They give no guarantee from a first inspection at a single calibration point.

## 7 · Why extrapolating the defect can be expensive

For $s\ge2$ take a clock with $\tau K$ diagonal in the clock index $j=0,\ldots,s-1$ with levels $\pi j/2$, tensored with the system identity. Use
$$
 \psi_j=\sqrt{\binom{s-1}{j}/2^{s-1}},\qquad
 b_j=(-1)^j\psi_j,\qquad P=I-|b\rangle\langle b|,\qquad R=P\otimes A .
$$
The binomial formula gives $`\|g(x)\|^2=\sin^{2(s-1)}(\pi x/4)`$. Hence $C\le2^{1-s}$ although $`\|g(2)\|=1`$. On the last interval of length $1/\sqrt{s-1}$ before time two, the norm is at least $1-\pi^2/32$ by the quadratic lower bound for cosine and Bernoulli's inequality. Thus both the endpoint and integrated norm can exceed $\sqrt C$ by exponentially large factors in $s$. This illustrates the cost of continuing the defect. It does not furnish an optimal stopping device.

[The script](robust.py) checks the finite-angle estimates, both continuation methods and the known-axis example. It evolves synthetic finite matrices and uses quadrature to inspect the defects directly. The [transcript](robust.txt) distinguishes those model checks from the guarantees computed using only the stated input tolerances.
