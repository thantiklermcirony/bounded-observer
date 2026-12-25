# A pulse with no blind shifts across the full interval

**Daniel John Murray · Bounded Observer · R182 · Uniform excitation bound**

[Guide](README.md) · [Reader](One.md) · [Exact checks](gap.py) · [Transcript](gap.txt)

Can a shift make the reader return exactly to its vacuum during the pulse, hiding that shift at every subsequent wait? For the specified pulse the answer is no throughout the entire interval used for spectral recovery. Two different pairs of energy levels supply the lower bound. When one pair comes close to returning in phase, the other pair is far from it.

**Theorem.** Write $\Omega$ for the unit-frequency oscillator vacuum, $\Pi=I-|\Omega\rangle\langle\Omega|$, $[Q,P]=i$ and $N=(P^2+Q^2-1)/2$. Use bare clock inertia one, $b=10^{-4}$, $p=100\sqrt3$, $\hbar=1$ and the central momentum pulse of duration $\pi$. For
$$
 D_p(P)=\max_v\left(pv-\frac{v^2}{2}-\frac{bv^2}{2(1+bv^2)}P^2\right)
$$
defined pointwise in momentum space, the exact reader response satisfies

```math
 \boxed{\displaystyle q(x)=\|\Pi e^{-i\pi(N+D_p+x\Pi)}\Omega\|^2>
 \frac{1}{200}\qquad(0\le x\le1).}
```

Thus the calibrated pulse in [Reader §3](One.md) has no zeros obstructing identification of the occupied distribution on $[0,1]$. The subsequent wait still contributes its own factor $\sin^2(r\pi x/2)$. It vanishes at zero for every integer $r$, and division by the corresponding cosine moment weight near zero remains ill-conditioned. The theorem bounds excitation during a pulse. A single wait can still give zero detection probability.

## 1. The first three even levels before the shift

Parity is preserved, so work on the full even subspace. Remove the constant $p^2/2$ and set
$$
 A=N+D_p-p^2/2,\qquad K=N-\tfrac38P^2=(P^2/4+Q^2-1)/2 .
$$
The trial velocity $v=p$ gives $K$. Since $bv^2/(1+bv^2)$ has derivative of magnitude at most $\sqrt b$, optimizing the excess $`-(v-p)^2/2+\sqrt b\,P^2|v-p|/2`$ gives
$$
 0\le A-K\le P^4/80000.                                             \tag{1}
$$
These are multiplier bounds on the difference. The lower form comparison extends from oscillator test functions by closure. For the upper estimates we apply (1) only to Gaussian oscillator states and their finite sums. Since $0\le D_p\le p^2/2$, $A$ is a bounded perturbation of $N$ with discrete spectrum and a complete eigenbasis.

Write $g_j$ for the unit trial eigenvector at the even level $2j$ of $K$, with energy $e_j=j-1/4$. The trial annihilation operator is $c=Q+iP/2$, and the original annihilator is $(3c-c^\dagger)/(2\sqrt2)$. The vacuum equation gives the successive coefficient ratios $\sqrt{(2j+1)/(2j+2)}/3$ between even levels $2j$ and $2j+2$. Normalizing by the binomial series gives
$$
 |\langle g_j,\Omega\rangle|^2=\frac{2\sqrt2}{3}\frac{\binom{2j}{j}}{36^j}.
$$

The fourth moments of $P$ for $j=0,1,2$ are $3,39,123$ and the eighth moments are $105,4305,33705$. To verify them, use $P=i(c^\dagger-c)$ and move the creation exponential to the left in $e^{tP}$. The scalar commutator gives the factor $e^{t^2/2}$. Equal powers of creation and annihilation alone contribute to the diagonal, giving
$$
 \langle g_j,e^{tP}g_j\rangle
 = e^{t^2/2}\sum_{\ell=0}^{2j}\binom{2j}{\ell}\frac{t^{2\ell}}{\ell!}.
$$

Write the even eigenvalues of $A$ in order as $a_0\le a_1\le\cdots$ with corresponding orthonormal eigenvectors $v_j$. The variational principle gives $a_j\ge e_j$. Restrict to the span of $g_0,\ldots,g_j$. The positive compression of $A-K$ has norm at most its trace, so the same principle gives
$$
 a_j\le e_j+\delta_j,\qquad
 (\delta_0,\delta_1,\delta_2)=(3,42,165)/80000 .
$$
These first three levels are simple since $a_3\ge e_3$ as well.

Let $p_j=|\langle v_j,\Omega\rangle|^2$. The residual $`\|(A-e_j)g_j\|`$ is bounded by the square root of the eighth moment divided by $80000$. Every other eigenvalue is at distance at least $1-\delta_{j-1}$ from $e_j$, with $\delta_{-1}=0$. Expanding the residual in the eigenbasis bounds the norm of $g_j$ outside the $v_j$ direction by
$$
 L_j=\frac{\sqrt{\langle g_j,P^8g_j\rangle}}{80000(1-\delta_{j-1})}.
$$
Consequently $\sqrt{p_j}\ge|\langle g_j,\Omega\rangle|-L_j$. All decimals used as bounds below are exact rationals.

| Even index $j$ | Trial vacuum amplitude exceeds | $L_j$ below | $p_j$ exceeds |
|---|---|---|---|
| 0 | 0.9709 | 0.00013 | 0.942 |
| 1 | 0.2288 | 0.00083 | 0.051 |
| 2 | 0.0660 | 0.00230 | 0.004 |

## 2. Keeping weight on separated levels as the shift changes

After removing the additional scalar $x$, the pulse operator is
$$
 A_x=A-x|\Omega\rangle\langle\Omega|.
$$
Write its ordered eigenvalues and orthonormal eigenvectors as $\beta_j,u_j$, and let $w_j=|\langle\Omega,u_j\rangle|^2$. For $s_j=\sum_{k\ge j}p_k$ we have
$$
 a_j-xs_j\le\beta_j\le a_j .
$$
The lower bound follows by restricting to the orthogonal complement of $v_0,\ldots,v_{j-1}$ in the variational principle. A unit vector there has squared vacuum overlap at most $s_j$. In particular $s_1<0.058$, $s_2<0.007$, $s_3<0.003$. These estimates separate the first three shifted levels from each other and the remaining spectrum. Also
$$
 a_0-xw_0\le\beta_0\le a_0-xp_0,
$$
using $u_0$ and the trial vector $v_0$ respectively. Hence $w_0\ge p_0>0.942$, including equality of the weights at $x=0$.

We need a lower bound on $w_j$ for $j=1,2$ as well. Put $d_{jk}=|a_k-\beta_j|$ for $k\ne j$. Project the eigenvalue equation onto $v_k$ to get
$$
 (a_k-\beta_j)\langle v_k,u_j\rangle=
 x\langle v_k,\Omega\rangle\langle\Omega,u_j\rangle .
$$
Expand $\langle\Omega,u_j\rangle$ in the same basis and isolate its $k=j$ term. The triangle inequality bounds $\sqrt{p_j}|\langle v_j,u_j\rangle|$ by $\sqrt{w_j}(1+x\sum_{k\ne j}p_k/d_{jk})$. Adding the squared norms of all components of $u_j$ now gives
$$
 1\le w_j\left[
 \frac{(1+x\sum_{k\ne j}p_k/d_{jk})^2}{p_j}
 + x^2\sum_{k\ne j}p_k/d_{jk}^2
 \right].                                                        \tag{2}
$$
No division by $w_j$ or $a_j-\beta_j$ was needed.

* For $j=1$, every $d_{1k}>0.94$, since $\beta_1-a_0\ge1-\delta_0-xs_1$ and $a_2-\beta_1\ge1-\delta_1$. On $0\le x\le0.79$, (2) gives $w_1>0.0145$.
* For $j=2$, $d_{20}>1.992$ and every other relevant $d_{2k}>0.992$, using $2-\delta_0-xs_2$, $1-\delta_1-xs_2$ and $1-\delta_2$ for the respective lower bounds. Thus the first sum is at most $p_0/1.992+(1-p_0)/0.992<0.532$. The second is at most $1/0.992^2$. Equation (2) gives $w_2>0.00170$ throughout $[0,1]$.

## 3. Two phase comparisons cover the interval

The vacuum return amplitude, up to a scalar phase, is $\sum_j w_j e^{-i\pi\beta_j}$. Since the weights sum to one, absolute convergence allows the expansion

```math
 q(x)=4\sum_{i<j} w_i w_j\sin^2\!\left(\frac{\pi(\beta_j-\beta_i)}2\right).
```

All terms are nonnegative. Write $G_j=\beta_j-\beta_0$. The previous inequalities imply
$$
 j-\delta_0+x(p_0-s_j)\le G_j\le j+\delta_j+x,\qquad j=1,2 .
$$

For $0\le x\le0.79$, $`1/5<G_1<9/5`$. The sine squared is at least $\sin^2(\pi/10)=(3-\sqrt5)/8>0.095$. Keeping just the first pair gives
$$
 q(x)>4(0.942)(0.0145)(0.095)>1/200 .
$$

For $0.79\le x\le1$, $`27/10<G_2<33/10`$. The sine squared is at least $\sin^2(7\pi/20)=(4+\sqrt{10-2\sqrt5})/8>0.79$. Keeping the pair with indices zero and two gives
$$
 q(x)>4(0.942)(0.00170)(0.79)>1/200 .
$$

The [replay](gap.py) checks the inequalities with rational arithmetic, including the moment and trigonometric bounds. The proof retains all oscillator levels and covers every real shift in the interval. A finite momentum packet, pulse mismatch or an unknown interaction law requires its own error analysis.
