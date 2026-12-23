# What the two flags reveal between commuting and anticommuting

**R44 supplement · Finite model · 23 December 2026**  
[Reproduction](#reproduction) · [Algebra checks](algebra.py) · [Physical matrices and spectral tests](check.py) · [Results](results.txt)

The two flags can reveal much more than a yes or no answer. Suppose the hidden device contains several sectors. Each has an angle parameter $x$ between $-1$ and $1$ and an unknown initial probability. A timed series of joint alerts recovers **every interior angle and its probability**, even distinguishing the signs of $x$. One individual flag probability resolves the two endpoints. This determines the smallest possible hidden dimension in this model and the statistics of future repetitions.

The proof uses the highest frequency in the alert curve. Every occupied interior sector contributes its own highest frequency with a strictly negative coefficient. The largest surviving frequency identifies one sector, which can then be subtracted. Lower frequencies may coincide without defeating this argument.

The data requirement is exact probabilities on fresh identically prepared devices or runs with the hidden state reset. A finite list of exact probabilities can require arbitrarily many trials to estimate accurately. The result does not assume a hidden state is reset between steps of the separate history prediction below. No hardware data or general reconstruction of physical laws is claimed.

## Setup

Let $S,T$ be Hermitian involutions on a finite hidden space. The initial hidden state $\rho$ may have an inaccessible purifying reference. Prepare two data qubits in the $X$ eigenstate $|++\rangle$ and independent flags of dimensions $m,n\ge2$ in uniform superpositions $F_m,F_n$. Put $Q_d=I-|F_d\rangle\langle F_d|$ and $N=mn$. With $Z_i,X_i$ Pauli operators, use $U(t)=\exp(2\pi i t H)$ throughout, where

$$
H=\frac{Z_1(S+T)+Z_2(S-T)}4
  +(X_1-I)\mathrm{diag}(a_j)+(X_2-I)\mathrm{diag}(b_k),
$$

$$
g=\frac1{2\sqrt3},\qquad
a_j=g+\frac{j}{32m},\qquad
b_k=-g+\frac{k}{32\cdot66mn}.
$$

The indices start at zero. The two diagonal terms act on different flags. The event $Q_m\otimes Q_n$ is called AND, with probability $p(t)$. Write $p_A,p_B$ for the marginal probabilities of $Q_m,Q_n$. All three probabilities can be read from the same type of local measurement.

Let $K=(ST+TS)/2$. It commutes with both involutions. Its distribution $\nu$ gives mass $\mathrm{Tr}(\rho\Pi_x)$ to eigenvalue $x$, where $\Pi_x$ is the spectral projector of $K$. Since $(S\pm T)^2=2(I\pm K)$, the support lies in $[-1,1]$. Define

```math
\mu=\frac14\mathrm{Tr}\,\rho [S,T]^\dagger[S,T]
   =\int(1-x^2)\,d\nu(x),\qquad
r=\nu((-1,1)).
```

The identity follows by multiplying out and using $(ST)^{-1}=TS$. Here $\mu$ quantifies the strength of noncommutation sampled by this state, while $r$ counts the probability of occupying any noncommuting sector, however weak. In particular $0\le\mu\le r$. The difference $r-\mu$ equals the interior mean of $x^2$ weighted by the original masses. It vanishes precisely when the only occupied values are among $-1,0,1$.

## Reduction to four amplitudes

On $`-1<x<1`$ define

$$
R=\frac{S+T}{\sqrt{2(1+x)}},\quad
W=\frac{S-T}{\sqrt{2(1-x)}},\quad
v=\sqrt{\frac{1+x}{8}},\quad w=\sqrt{\frac{1-x}{8}} .
$$

The operators $R,W$ square to the identity and anticommute. For any normalized hidden-reference vector $\psi$ in the sector, the four orthonormal vectors

$$
|++\rangle\psi,\quad |-+\rangle R\psi,\quad
|+-\rangle W\psi,\quad |--\rangle WR\psi
$$

span the occupied dynamics for each flag label $\alpha=(j,k)$. The effective matrix is

```math
M(a,b;x)=
\begin{pmatrix}
0 & v & w & 0\\
v &-2a&0&w\\
w&0&-2b&-v\\
0&w&-v&-2(a+b)
\end{pmatrix}.
```

For each label let $u_\alpha=\exp(2\pi i t M_\alpha)e_0$. The flag density in that sector has entries $\langle u_\beta,u_\alpha\rangle/N$. For $x=1$ the second flag stays uniform because $S=T$. For $x=-1$ the first stays uniform because $S=-T$. The same formula extends to the endpoints with one hop zero. Distinct sectors remain orthogonal when the hidden space is traced out, even with an entangled reference. Thus the observed density is exactly the $\nu$ mixture of these matrices. The AND signal vanishes at both endpoints.

## The highest frequency identifies one hidden sector

Put $h=a+b$, $A=a^2+b^2+1/4$ and $C=a^2b^2+a^2w^2+b^2v^2$. Expanding the determinant gives

$$
\det(\lambda I-M)=((\lambda+h)^2-A)^2-4C .
$$

At $(g,-g)$ all $x$ have the four ordered energies $-3g,-g,g,3g$. Across the field rectangle the diagonal perturbation has norm less than $1/8$. Consequently the four bands stay simple, the energy norm stays below one and different bands have a common separation greater than $2g-1/4$.

On the interior each ordered energy decreases strictly with either field. Indeed differentiating the normalized eigenvalue equation gives $`\partial_a\lambda=-2\|y_-\|^2`$, where $y_-$ is the part with negative first data sign. The block across that sign is $v$ times a unitary, so $`v\|y_+\|\le2\|y_-\|`$. The latter bound follows by projecting the eigenvalue equation and using both norm bounds of one. Therefore

$$
-\partial_a\lambda\ge\frac{2v^2}{4+v^2}\ge\frac{1+x}{17},
\qquad
-\partial_b\lambda\ge\frac{2w^2}{4+w^2}\ge\frac{1-x}{17}.
$$

Write $z_{\alpha l}$ for the projection of $e_0$ onto ordered energy $\lambda_{\alpha l}$, $l=1,\ldots,4$, and $F=Q_m\otimes Q_n$. Since the matrices are real, each sector's exact AND signal is

```math
p_x(t)=s+\frac2N\sum_{\alpha<\beta} F_{\alpha\beta}
 \sum_{l,h'=1}^4
 (z_{\alpha l}\cdot z_{\beta h'})
 \cos\!\left(2\pi(\lambda_{\alpha l}-\lambda_{\beta h'})t\right),
\qquad s=(1-1/m)(1-1/n).
```

The term $s$ comes from identical labels, where the evolved vectors have norm one. The largest possible frequency is attained only between the top energy at $(g,-g)$ and the bottom energy at the opposite corner $(a,b)=(a_{m-1},b_{n-1})$. It equals

$$
\Omega(x)=3g+a+b+\sqrt{A+2\sqrt C}.
$$

It is strictly decreasing in $x$ since $\partial_x C=(b^2-a^2)/8<0$ at this corner. The remaining question is whether the coefficient might vanish.

**Nonvanishing.** The normalized top eigenvector at the first corner is $u=(w,0,3g,-v)^T$. Orient the normalized bottom vector $y$ at the opposite corner to have $y_0>0$. This orientation is possible since the determinant of the four columns $e_0,Me_0,M^2e_0,M^3e_0$ is $-4v^2w^2(a-b)^2$. A vector orthogonal to $e_0$ cannot be an eigenvector. At the bottom eigenvalue $\lambda$ we also have $y_3>0$, because

```math
y_3y_0=\frac{\mathrm{adj}(\lambda I-M)_{30}}
 {\left.\frac{d}{dz}\det(zI-M)\right|_{z=\lambda}}
=\frac{-2(a-b)vw}{\prod_{l>1}(\lambda-\lambda_l)}>0.
```

Let $d_a=a-g>0$ and $d_b=b+g>0$. Applying the corner difference of the two matrices to $u$ gives

```math
(\lambda-3g+2d_b)\,y^T u=2d_b w y_0+2d_a v y_3>0 .
```

The factor on the left is negative, hence $y^Tu<0$. The corners differ on both flags, so $F_{\alpha\beta}=1/N$. The coefficient of the largest frequency is exactly $2w y_0(y^Tu)/N^2<0$.

**Reconstruction.** If any interior mass remains, the largest frequency of the mixture comes only from the smallest remaining interior $x$. Read $x$ by inverting $\Omega$ and divide the measured coefficient by the strictly negative coefficient just proved. This recovers the mass. Subtract that sector's entire curve and repeat until no nonzero line remains. Finite dimension ensures termination. The argument works even when some lower frequencies agree exactly.

After all interior contributions are removed, one additional measurement of $p_A(1/4)$ determines the mass at $+1$. That endpoint has a positive first-flag firing probability. Its flipped data component for label $a$ is

$$
\frac{i}{2}\exp(-i\pi a/2)
\frac{\sin((\pi/2)\sqrt{a^2+1/4})}{\sqrt{a^2+1/4}} .
$$

The real sine factor is positive and the phases are distinct, so these components are not constant over the flag. At $-1$ the first flag stays uniform. Normalization now determines the other mass. AND alone cannot distinguish the two endpoints.

## Finite exact sampling and what it determines

If the hidden dimension is at most $d$, the number of occupied interior values is at most $\lfloor d/2\rfloor$. In each interior sector $W$ swaps the two eigenspaces of $R$, forcing equal dimensions. Put

$$
B=16\lfloor d/2\rfloor\binom{mn}{2}.
$$

**Sufficient data.** The exact probabilities $p(j/4)$ for $j=0,\ldots,2B$, together with $p_A(1/4)$, determine $\nu$. The zero-time probability is already known. This upper bound need not be minimal.

Each unordered label pair contributes at most sixteen positive frequencies per interior value. All frequencies are below two by the energy bound. Quarter-step sampling takes $\cos(2\pi\omega j/4)$ to the Chebyshev polynomial $T_j(z)$ at $z=\cos(\pi\omega/2)$. Distinct frequencies in $[0,2)$ give distinct $z$. The difference of two candidate traces has at most $2B$ positive frequencies and possibly a constant. The evaluation matrix of $T_0,\ldots,T_{q-1}$ on $q$ distinct nodes is invertible by the Vandermonde determinant and the nonzero leading coefficients. Thus agreement on these samples forces agreement at all times. This proves uniqueness without resolving nearby lines numerically.

For an exact recovery algorithm, take successive differences of the samples. Since $(T_j-T_{j+1})/(1-z)$ is a polynomial of degree $j$ with nonzero leading coefficient, the differences yield ordinary moments $m_0,\ldots,m_{2B-1}$ of the signed atoms with weights $(1-z)c_\omega$, where $c_\omega$ is the cosine coefficient. The constant disappears. The rank of $`(m_{i+j})_{0\le i,j<B}`$ gives the number $q$ of distinct nonzero atoms, by its factorization as a full-column Vandermonde times a nonsingular diagonal times its transpose. For $q>0$ the leading $q$ by $q$ block is invertible. The shifted block $`(m_{i+j+1})_{0\le i,j<q}`$ against that block has generalized eigenvalues $z$. Recover the weights from the first $q$ moments and then use the highest-frequency proof. Nearly coincident nodes and tiny coefficients can make these steps severely ill-conditioned.

**Minimum dimension.** If $\nu$ has $k$ occupied interior values and $e$ occupied endpoints, the smallest compatible hidden dimension is exactly $2k+e$ when the input state is arbitrary. The lower bound was proved above. For each interior value use the two-dimensional block $S=Z$, $T=xZ+\sqrt{1-x^2}X$. Each occupied endpoint needs one scalar block with $S=1,T=x$. Mix these blocks with the recovered weights. No multiplicities, unoccupied sectors or within-sector hidden state are identified.

**Future records.** On each fresh preparation of the visible pair and flags, any flag outcome has a probability depending only on $x$ within that sector. It cannot change $x$ because the evolution and flag measurement commute with $K$. Consequently a record of outcomes $o_j$ at chosen waits $t_j$ on the same hidden device has probability

```math
\int \prod_j \Pr(o_j\mid x,t_j)\,d\nu(x).
```

The waits may depend on earlier outcomes. This holds when earlier data and flags are discarded after the flag measurement, fresh ones are supplied and no other hidden motion mixes sectors. Resetting the hidden state between records would give a different prediction.

## One probability gives a quantitative witness

Set $\theta=2\pi |t|$, $`\sigma_a^2=\mathrm{Var}_j(a_j)`$ and $`\sigma_b^2=\mathrm{Var}_k(b_k)`$ with uniform weights. Then

```math
p(t)\le\min\{r,\ D(t)\mu\},\qquad
D(t)=\min\left\{\frac{\theta^2}{8},\frac{\theta^4}{64},
                     \frac{\theta^8\sigma_a^2\sigma_b^2}{4}\right\}.
```

This is a lower bound on the actual occupied commutator strength from a nonzero alert rate at a known time. It concerns a probability, not an estimate from one trial.

**Proof.** Removing the weaker hop from the effective matrix makes the alert impossible. Duhamel's formula bounds the amplitude change by $\theta\min(v,w)$, whose square is at most $\theta^2(1-x^2)/8$. One may also take a mixed difference in $v,w$, since the alert vanishes on either zero axis. For a Hermitian matrix linear in independent parameters, the mixed derivative of its unitary in $k$ different parameters has operator norm at most $\theta^k$ times the product of the coefficient norms. Repeated Duhamel expansion gives $k!$ time orderings of volume $\theta^k/k!$, with unitary factors of norm one. The hop coefficients each have norm one. The mixed difference bound is therefore $\theta^2vw$ in amplitude.

For the last bound, applying $Q_m\otimes Q_n$ to the array $u(a,b)$ subtracts its row and column means and restores the grand mean. Denote this double centering by $\mathcal C$. By expanding the square, its mean squared norm is one quarter the expected squared norm of

$$
u(a,b)-u(a',b)-u(a,b')+u(a',b')
$$

for independent grid draws. This difference vanishes at either zero hop. Integrate the mixed derivative in $v,w,a,b$ over the four differences. The two field coefficients have norm two, giving $4\theta^4vw|a-a'||b-b'|$. Taking the mean square gives the stated last bound since $64v^2w^2=1-x^2$. Average each estimate over $\nu$.

**Calibration errors.** Suppose the actual generator differs by at most $\epsilon$ in operator norm throughout the wait, the prepared vector differs by at most $\delta$ in norm on a common purification and the measurement adds at most $\beta$ absolute probability error. For any lower bound $p_{\rm low}$ on the observed probability and $t\ne0$,

```math
\mu\ge
\frac{\left[\max\{0,\sqrt{\max(0,p_{\rm low}-\beta)}-\delta-\theta\epsilon\}\right]^2}
 {D(t)} .
```

Projecting onto an event is contractive. The prepared vector and evolution errors change its projected norm by at most $\delta+\theta\epsilon$. This proves the bound under the stated deterministic error model. A value above one rejects the assumptions or error budgets. A trial-based lower confidence limit requires its own statistical sampling model.

### Exact short-time coefficient

Let $J^2=\mathbb E|\mathcal C(ab(a-b))|^2$. It is positive. The mixed partial derivative of $ab(a-b)$ equals $2(a-b)>0$ on the rectangle, so a difference across two distinct rows and columns cannot vanish. Direct multiplication gives

```math
\mathcal C M^k e_0=0\quad(0\le k<5),\qquad
\mathcal C M^5e_0=-16vw\,\mathcal C(ab(a-b))e_3 .
```

At order four the two paths through the opposite data sign have opposite signs and cancel. Squaring the order-five amplitude gives

```math
p(t)=\frac{J^2(2\pi t)^{10}}{3600}\,\mu+O(t^{12}).
```

The odd cross term vanishes since the matrices are real. This identifies exactly the same $\mu$ measured by the tuned two-reversal experiment of R43. The tenth power and small field spreads make direct estimation near zero difficult.

## Late measurements with no timestamp

For an average over any interval $[\tau,\tau+L]$ let bars denote uniform time means. Define $u_m=1-1/m$ and $u_n=1-1/n$. Then as $L$ tends to infinity, uniformly in the starting time,

```math
\frac{\bar p_A}{u_m}\longrightarrow 1-\nu(\{-1\}),\qquad
\frac{\bar p_B}{u_n}\longrightarrow 1-\nu(\{1\}),\qquad
\frac{\bar p_A}{u_m}+\frac{\bar p_B}{u_n}-1\longrightarrow r .
```

A marginal uses only label pairs differing on one flag. For $x>-1$ the energy gap for distinct first labels at fixed second label is at least $(1+x)/(544m)$ by the derivative and band bounds above. Similarly the gap for distinct second labels at fixed first label is at least $(1-x)/(35904mn)$ for $x<1$. These estimates include the active endpoints by continuity. The mean of an exponential with nonzero frequency $f$ has magnitude at most $1/(\pi |f| L)$. Each vector $u_\alpha$ has four orthogonal spectral components with sum of norms at most two. The off-diagonal contribution to a marginal, divided by $u_m$ or $u_n$, is therefore bounded by four times that exponential estimate at the corresponding minimum gap. On the inactive endpoint the corresponding marginal is identically zero. This proves the limits.

For a quantitative version let $\zeta$ be the smallest positive number among $1+x,1-x$ over occupied sectors. The error in the last limit is bounded by

$$
\frac{4(544m+35904mn)}{\pi L\zeta}.
$$

For any chosen $0<\eta\le1$, even when $\zeta$ is unknown, the mass with $|x|\le1-\eta$ is at most the observed normalized sum minus one plus $4(544m+35904mn)/(\pi L\eta)$. In that interval each marginal is active with gap controlled by $\eta$. Outside it at least one marginal is active with its corresponding $1\pm x\ge1$ and the other contributes nonnegatively. No finite window recovers $r$ uniformly over unknown distributions. An interior mass arbitrarily near an endpoint can look commuting throughout any fixed finite observation period.

### Why the late AND rate alone can be misleading

For this grid the long-window limit obeys

```math
s\,r \le \lim_{L\to\infty}\bar p \le
\min(u_m,u_n)\,r .
```

It equals $`s\,r`$ except for extra contributions from a finite set of resonant interior values. The upper bound follows from the two marginal limits restricted to the interior. For the lower bound, only equal energies at distinct labels can add to the diagonal $s$ within each interior sector. Such labels differ on both coordinates by strict monotonicity, hence their flag entry is $+1/N$. They belong to the same band. Orient each eigenvector by its positive first component as above. Two same-band eigenvectors have positive overlap. Indeed projecting one eigenvalue equation onto the other matrix's remaining bands bounds the norm of that component by $(1/8)/(2g-1/4)<1$, using the norm of the matrix difference. The overlap cannot cross zero on the connected field rectangle and equals one at equal labels. Consequently all surviving extra terms are strictly positive.

Each difference of ordered energies at distinct labels is real analytic in $x$ on a neighborhood of $[-1,1]$ by simplicity and the displayed characteristic polynomial. None is identically zero. At $x=1$ any first-coordinate step shifts each ordered energy by at least $(2/17)/(32m)$, exceeding the entire possible compensation from changing the second field, less than $2/(32\cdot66m)$. Labels differing only on the second coordinate are separated in the interior. Thus the exceptional set is finite.

It is nonempty. Compare the second ordered energy at labels $(1,0)$ and $(0,1)$. At $x=-1$ this band is $-b-\sqrt{b^2+1/4}$, independent of $a$, by the two active levels at the center and the absence of band crossings. The first label has higher energy there. At $x=1$ the first-coordinate shift just bounded makes its energy lower. An interior equality follows. This is why the two individual flag rates are preferable for measuring $r$ without timing information.

## Reproduction

Run the following in this directory with Python 3.12 and NumPy. The first check uses only the standard library. Both require assertions enabled.

~~~text
python -B algebra.py
python -B check.py
~~~

The algebra check uses exact integer polynomial operations. The numerical check compares physical matrices against the sector formula with a coherent hidden reference, tests the spectral coefficient, recovers a mixture from resolved spectral lines, verifies a late resonance and checks the probability bounds. It does not claim stable inversion from noisy quarter-step samples. These are analytic proofs with executable cross-checks. No Lean certification of this supplement is claimed.
