# How accurately can a smaller clock imitate the delay?

**Daniel John Murray · Bounded Observer · R182 · Timing bounds**  
[Guide](README.md) · [Experiment](Late.md) · [Exact arithmetic](sharp.py) · [Transcript](sharp.txt)

A pulse moved from one end of a wait to the other used to give identical outputs. At the eighth tick one order nearly reverses the other. Could eight internal phases still explain the record?

**Below 0.692% error, no. At 1.17% error, yes.** These are bounds for the specified unitary comparison. They leave a finite gap. The calculation counts distinct phases of a fixed tick on the occupied orbit. Phase count means cardinality of the spectral support of the occupied orbit, which is infinite for a continuous component. It assumes the same pulse, preparation and phase convention across waits. It gives no number of observations required to estimate the probabilities.

For $d\ge2$ use the probabilities $P_j$ of [Late §1](Late.md). Call a pair of error budgets feasible if at most $d$ occupied tick phases can give

```math
 P_j\le e\quad(1\le j<d),\qquad P_d\ge1-f .
```

Let $\varepsilon_d$ be the least feasible common budget $e=f$. We prove three statements.

1. A finite matrix test decides feasibility in principle. Mixed states confer no advantage for this question. A pure state and a pulse changing the phase of just one direction suffice.
2. If the last reversal is perfect, the exact minimum early error is
$$
 e_{\min}(d,0)=\frac{4}{(d-2+\sqrt{d^2+4d-4})^2}.
 \tag{1}
$$
3. With both errors allowed, the first two terms in the optimal asymptotic threshold are
$$
 \boxed{\ \varepsilon_d^{-1/2}=d+\sqrt{d/3}+o(\sqrt d)\ } .
 \tag{2}
$$

Thus the leading error scale for ruling out $d$ phases is $1/d^2$. Allowing the final event to miss helps a smaller clock at the next order. Section 3 gives a finite test that does not use the asymptotic estimate.

## 1. Exact reduction to a pure orbit

Let $X=\sqrt\rho$ for the initial density matrix, or use a unit vector in the pure case. As in [Late §4](Late.md), form
$$
 z_j=(W^jX,W^jVX)/\sqrt2,\quad S(a,b)=(V^\dagger b,Va),\quad Q=(I-S)/2 .
$$
These are unit vectors with the Hilbert–Schmidt norm in the mixed case. The orthogonal projection $Q$ gives $`P_j=\|Qz_j\|^2`$ and $Qz_0=0$. Both components advance by the same tick. Each distinct eigenphase occupied by this pair contributes one fixed vector to the orbit span. This includes phases reached after the initial pulse.

Reverse the order, $u_i=z_{d-i}$ for $0\le i\le d$. Use the inner product linear in its second argument. Their Gram matrix $G_{ij}=\langle u_i,u_j\rangle$ is Hermitian Toeplitz, meaning that an entry depends only on $j-i$. Set $H=\sqrt{P_d}$ and $\phi=Qu_0/H$ if $H>0$. Put $m_i=\langle\phi,u_i\rangle$. The following conditions are necessary and sufficient for feasibility with at most $d$ phases,

```math
\begin{gathered}
 G \text{ Hermitian Toeplitz},\qquad G_{ii}=1,\qquad \mathrm{rank}\,G\le d,\qquad
 \begin{pmatrix}G&m^*\\m&1\end{pmatrix}\succeq0,\\
 m=(H,m_1,\ldots,m_{d-1},0),\qquad H\ge0,\quad H^2\ge1-f,\quad
 |m_i|^2\le e\quad(1\le i<d).
 \tag{3}
\end{gathered}
```

Here $m$ is a row. Necessity follows from the vectors above and Cauchy–Schwarz. If $H=0$ we can take $m=0$.

For sufficiency realize the block matrix as a Gram matrix. Work in the span of $u_0,\ldots,u_d$ of dimension at most $d$. The rule $Wu_i=u_{i-1}$ for $1\le i\le d$ preserves all inner products by the Toeplitz property. Thus it is well defined on the span of its inputs, and extending across equal-dimensional orthogonal complements gives a unitary tick. This is the elementary finite shift construction related to the [classical Toeplitz decomposition discussed by Yang and Xie](https://arxiv.org/abs/1605.02431).

Let $\xi$ be the projection of the final Gram vector $\phi$ onto the orbit span, and take $\psi=u_d$. Then $\xi\perp\psi$. For $`s=\|\xi\|>0`$ let $V$ change the phase of $\xi/s$ by $\theta$ with $\sin(\theta/2)=s$, fixing its orthogonal complement. Since $V\psi=\psi$,

```math
 \tfrac14\|(W^jV-VW^j)\psi\|^2
 =|\langle\xi,u_{d-j}\rangle|^2=|m_{d-j}|^2 .
```

Use the identity pulse if $s=0$. The final success is unchanged and early errors can only decrease. This reduction preserves the feasibility inequalities. It need not preserve all intermediate probabilities of the original apparatus, its Hamiltonian or its energy budget.

The rank condition in (3) matters. Removing it permits $G=I_{d+1}$ and perfect timing. The feasible matrices and vectors form a compact set for fixed budgets. Equivalently one can minimize the maximum error over the same compact constraints with the budget inequalities removed. The optimum is attained.

## 2. Two exact thresholds

**Perfect final reversal.** If $f=0$, then $\phi=u_0$. Thus $G$ has zero opposite corners and every other off-diagonal entry has magnitude at most $\sqrt e$. Let $A$ be the adjacency matrix of the complete graph on $d+1$ vertices with the edge joining the endpoints deleted. Its largest eigenvalue is
$$
 L=\tfrac12(d-2+\sqrt{d^2+4d-4}).
$$
Indeed a vector taking value $(d-1)/L$ at each endpoint and 1 elsewhere solves the eigenvalue equation. Positivity of this vector bounds every eigenvalue in modulus by $L$ by taking a largest absolute component relative to its entries. For any vector $c$, with $|c|$ taken entrywise,

```math
 c^*Gc\ge\|c\|^2-\sqrt e\,|c|^T A|c|\ge (1-L\sqrt e)\|c\|^2 .
```

Singularity forces $e\ge1/L^2$. Conversely $G=I-A/L$ is positive semidefinite, singular, Toeplitz and has the required corner zeros. Choose $\phi=u_0$ in (3). This proves (1) with a reflection as pulse.

**Two phases.** For $d=2$, a pair of tick eigenvalues $\lambda_1,\lambda_2$ gives $P_2=|\lambda_1+\lambda_2|^2P_1$ by the quadratic relation for $W$ on the two starting components. This also covers one occupied phase by repetition. Subtracting $(\lambda_1+\lambda_2)I/2$ from $W$ in the commutator and using the triangle inequality gives $P_1\le|\lambda_1-\lambda_2|^2/4$. Hence $P_2\le4P_1(1-P_1)$. Equal budgets require $\varepsilon_2\ge1/4$. A tick with phases $0,\pi/3$, an initial eigenstate and a pulse swapping the states give $P_1=1/4,\ P_2=3/4$, attaining equality.

## 3. A finite lower bound with both errors

Set $n=d+1$, $A_0=n/d$ and $C=d(d+1)-2$. Feasibility implies
$$
 \boxed{1\le
 \frac{(\sqrt{Ce}+\sqrt{2d A_0 f})^2}{A_0}
 +\frac{d-1}{2A_0}f .}
 \tag{4}
$$

Write $g_h=G_{0h}$ and $r=u_0-H\phi$. Then $`\|r\|^2=1-H^2\le f`$ and

```math
 g_h=H m_h+\langle r,u_h\rangle,\qquad
 \sum_{h=1}^d|\langle r,u_h\rangle|^2\le\lambda f,\quad \lambda=\|G\|_{\rm op}.
```

The last inequality uses the synthesis map with columns $u_i$, whose squared operator norm is $\lambda$. Crucially the same residual $r$ must explain all the lags. Let $`D=\|G-I\|_F`$ be the Frobenius norm. There are $C$ off-diagonal entries outside the two corners, and lag $h>0$ occurs $2(n-h)$ times including conjugates. Therefore
$$
 D\le\sqrt{Ce}+\sqrt{2d f\lambda}. \tag{5}
$$
Write the eigenvalues of $G$ as $\lambda_1,\ldots,\lambda_d,0$, padding by zeros if necessary. Their sum is $n$. Let $t^2=\sum_{i=1}^d(\lambda_i-A_0)^2$. Direct expansion and Cauchy–Schwarz on the remaining $d-1$ centered eigenvalues give
$$
 D^2=A_0+t^2,\qquad \lambda\le A_0+\sqrt{(d-1)/d}\ t.
$$
Use the tangent bound for the square root at $A_0$ in (5). This yields

```math
 \sqrt{A_0+t^2}\le\sqrt{Ce}+\sqrt{2d A_0 f}
       +\sqrt{\frac{(d-1)f}{2 A_0}}\,t.
```

Apply Cauchy–Schwarz to the right side against $(\sqrt{A_0},t)$ to obtain (4).

For $d=8$ equation (4) gives $\varepsilon_8>0.006923376$. Section 5 constructs an eight-dimensional example with early error below $0.011691465$ and final miss below $0.011630768$. These brackets concern the true probabilities before sampling uncertainty.

## 4. Why the second term in (2) cannot be larger

Let $\delta=\sqrt{\varepsilon_d}$. Along indices where $\delta>1/d$ the desired upper bound on $\delta^{-1}$ already holds. Consider the remaining indices as $d$ grows. Use optimal data from (3), and let $q$ be a unit null vector of $G$.

**A nearly rank-one matrix.** From (5) and $\lambda\le1+D$,
$$
 D\le\sqrt C/d+\sqrt{2(1+D)/d}.
$$
This first gives bounded $D$ by solving the quadratic inequality for $\sqrt{1+D}$. It then gives $D\le1+o(1)$. Since $(I-G)q=q$, we have

```math
 \|I-G-qq^*\|_F^2=D^2-1=o(1).
```

Set $`U_h=-dH m_h`$ for $`1\le h\le d`$, so $`|U_h|\le1`$. Let $`T`$ be Hermitian Toeplitz with zero diagonal and upper entries $`T_{i,i+h}=U_h/d`$. The common residual estimate from §3 gives

```math
 \|I-G-T\|_F\le\sqrt{2d f\lambda}=o(1),\qquad
 \|T-qq^*\|_F=o(1).
 \tag{6}
```

**The triangular products.** Equation (6) implies $`\mathrm{tr}\,T^3=1+o(1)`$ by telescoping the cube and using Frobenius Cauchy–Schwarz with bounded norms. For $i,j\ge1$, $i+j\le d$, put $p_{ij}=\mathrm{Re}(U_iU_j\overline{U_{i+j}})\le1$. Expanding the trace by the three distinct indices in increasing order,

```math
 \mathrm{tr}\,T^3=\frac6{d^3}\sum_{i,j}(n-i-j)p_{ij}.
```

Replacing every $p_{ij}$ by 1 gives $n(n-1)(n-2)/d^3=1-1/d^2$. All deficits have the same sign. Hence
$$
 \sum_{i,j}(n-i-j)(1-p_{ij})=o(d^3). \tag{7}
$$

**The residual can only act in one direction.** Define
$$
 b_h=\sum_{k=0}^{d-h}\overline{q_k}q_{k+h},\quad
 w_h=(n-h)\overline{U_h}/d,\quad B=\sum_{h=1}^d b_h u_h .
$$
Summing (6) along diagonals and applying Cauchy–Schwarz gives
$`\sum_h|b_h-w_h|^2\le d\|T-qq^*\|_F^2=o(d)`$.
Both coefficient vectors have norm $O(\sqrt d)$. In the quadratic form for $`\|B\|^2`$, replacing $b$ by $w$ and $G$ by $I-T$ therefore costs $o(d)$ since $`\|G\|_{\rm op}`$ stays bounded. Restrict to indices $1,\ldots,d$. We have
$$
 \sum_h|w_h|^2\le\frac1{d^2}\sum_{k=1}^d k^2=d/3+O(1)
$$
and

```math
 w^*T_{1:d,1:d}w
 =\frac2{d^3}\sum_{i,j}(n-i)(n-i-j)p_{ij}
 =d/4+o(d).
```

Indeed (7) permits replacing $p_{ij}$ by 1 at a cost $o(d)$ because $n-i\le d$. Summing first over $j$ then gives $d^{-3}\sum_{k=2}^d k^2(k-1)$. Thus $`\|B\|^2\le d/12+o(d)`$.

Finally $`q^*Gq=0`$ gives $`1=-2\mathrm{Re}\,\sum_{h=1}^d b_h g_h`$. Also $2\sum |b_h|\le(\sum |q_i|)^2-1\le d$. Using $g_h=H m_h+\langle r,u_h\rangle$ and $`\|r\|\le\delta`$,

```math
 1\le\delta d+2\delta\|B\|,\qquad
 \delta^{-1}\le d+\sqrt{d/3}+o(\sqrt d).
```

The factor $1/12$ arose from the sign and size of the triple products. Treating the errors at different lags independently loses this information.

## 5. A matching family of clocks

Here is a finite recipe with two real parameters $t,\eta$. Let $D_{ij}=|i-j|$ for $0\le i,j\le d$, let $E$ be 1 in the two opposite corners and zero elsewhere, and let $\mathbf1$ be the column of ones. Put
$$
 R=I+tD+\eta E,\qquad q=R^{-1}\mathbf1,\qquad
 a=1/(\mathbf1^T q),\qquad G=\frac{R-a\mathbf1\mathbf1^T}{1-a}.
 \tag{8}
$$
Here $D$ is a matrix of index differences, and $q$ is unnormalized. Require $R$ positive definite, $`0<a<1`$, $q_0>0$ and $S=(\sum q_i)/q_0>2$. Reversal symmetry gives $q_d=q_0$. By Cauchy–Schwarz in the $R$ inner product the numerator of $G$ is positive semidefinite with kernel exactly the span of $q$. Thus $G$ is a unit-diagonal Toeplitz matrix of rank $d$.

Set $\ell=1/(S-2)$ and use the column
$$
 h=(1,-\ell,\ldots,-\ell,0)^T,\quad
 r=h-Ge_0,\quad y=(1-a)R^{-1}r,\quad \tau=r^Ty ,
$$
where $e_0$ is the first coordinate vector. We have $q^Th=q^Tr=0$, hence $\mathbf1^Ty=0$, $Gy=r$ and $\tau\ge0$. For any vectors realizing $G$, the vector $`\sum_i(e_0+y)_i u_i`$ has overlaps $h$ and squared norm $1+\tau$ because $r_0=0$. Normalize it to obtain $\phi$ and use the reflection in §1. This gives exactly
$$
 e=\ell^2/(1+\tau),\qquad f=\tau/(1+\tau). \tag{9}
$$
In particular $t=149/10000$ and $\eta=3/40$ give the stated example at $d=8$.

**Asymptotic choice.** Fix $`0<c<\sqrt{12}`$, set $`t=c\,d^{-5/2}`$, $\eta=1/d$. The largest absolute row sum of $R-I$ is $O(d^{-1/2})$. Thus $R$ is positive definite for large $d$. The geometric series for the inverse in that norm gives, uniformly in $i$,

```math
 q_i=1-t\sum_j|i-j|+O(d^{-1}),\qquad
 q_i/q_0=1+t\,i(d-i)+O(d^{-1}).
```

Consequently
$$
 a=d^{-1}+O(d^{-3/2}),\qquad
 S=d+(c/6)\sqrt d+O(1),
$$
using $\sum_i i(d-i)=d(d^2-1)/6$. All the finite recipe's requirements now hold.

For $`1\le i<d`$ the residual obeys
$$
 r_i=-\ell+(a-ti)/(1-a)=t(d/2-i)+O(d^{-2}).
$$
To see the coefficient explicitly, averaging the row sums in the formula for $q$ gives $a=d^{-1}+(c/3)d^{-3/2}+O(d^{-2})$, since $\sum_{i,j}|i-j|=n(n^2-1)/3$. The previous estimate for $S$ gives $\ell=d^{-1}-(c/6)d^{-3/2}+O(d^{-2})$. The corner adjustment matters. It gives $r_d=(a-td-\eta)/(1-a)=O(d^{-3/2})$, keeping that single term from consuming the leading error budget.

Since $\sum_{i=1}^{d-1}(d/2-i)^2=d^3/12+O(d^2)$ and $`\|R^{-1}-I\|_{\rm op}=O(d^{-1/2})`$,
$$
 \tau=(1-a)r^TR^{-1}r=\frac{c^2}{12d^2}+O(d^{-5/2}).
$$
By (9) the early error exceeds the final miss for all sufficiently large $d$ at this fixed $c$. The attained common budget therefore gives
$$
 \varepsilon_d^{-1/2}\ge (S-2)\sqrt{1+\tau}
 = d+(c/6)\sqrt d+O(1).
$$
Taking the lower limit of $(\varepsilon_d^{-1/2}-d)/\sqrt d$ first, then letting $c$ increase to $\sqrt{12}$, gives $1/\sqrt3$ as a lower bound. Section 4 gives the matching upper bound, proving (2).

## What the replay establishes

Run [sharp.py](sharp.py) with ordinary Python 3 and assertions enabled. It uses rational elimination with positive pivots to check (8), the null vector, the orbit overlaps and the exact pulse probabilities at eight sizes. The [reported brackets](sharp.txt) round outwards. The asymptotic argument is written mathematics. The finite examples establish attainability in a general unitary apparatus. Realizing their controls in a prescribed mechanical clock is a separate problem.
