# A lower price bound from imperfect returns

**Daniel John Murray · Bounded Observer R398 · 30 December 2026 · Written stability argument**

[Exact bound and notation](Price.md) · [Numerical tests](price.py) · [Log](price.txt)

What if the observer only sees small probabilities of finding the old mark? We show that the price tends to the sharp ideal lower bound as those probabilities vanish, uniformly in the unknown dimension and spectral width. The error estimate is conservative. It charges only failures at the listed positive times. There is no assumption on return probabilities under reversed motion or on errors for individual pure constituents of the preparation.

## 1. A usable inequality

Keep the hypotheses of [Price](Price.md) except that the measured $e_k$ in (1) may be nonzero. In particular the ready projection $B$ still contains the initial support $P$ exactly. Let $p=p_0+q$ be the trigonometric minorant constructed there. If
$$
 q(x)=\sum_{k=1}^{L-1}(u_k\cos kx+v_k\sin kx),
 \qquad A=\sum_{k=1}^{L-1}\sqrt{u_k^2+v_k^2},
$$
then with $c=e^{C_L}/L$ take any $0<\delta<1$. Define
$$
 b=\delta/(Lc),\qquad M=A+\log(1/b),\qquad
 d=\sum_{k=1}^{L-1}\sqrt{e_k}.
$$
The bound is
$$
 \boxed{D(\rho\Vert\gamma_H)\ \ge\
 C_L+\log(1-\delta)-
 \frac{\log(1/b)}{1-b}(A+2M)d.} \tag{1}
$$
Zero is always another lower bound. One may optimize $\delta$ after computing upper bounds on the errors, since (1) is simultaneous in $\delta$. Taking $\delta=\sqrt d$ as $d$ tends to zero suffices to recover the exact limit. No claim of an optimal modulus is made.

## 2. The problem with small probabilities at very low energies

A small change of state in norm can greatly change the expectation of $e^{-\beta H}$ if the spectral width is unrestricted. We first derive a bounded operator for the comparison and reserve some of the actual Gibbs weight to control the omitted part.

Take a normalized eigenvector $v_r$ of $\rho$ with positive eigenvalue and set $\mu_r=\langle H\rangle_r$. For a scalar energy $E$ put $u=\beta(E-\mu_r)$. Evaluate $F\ge p$ of Price at $x=(u+\log c)/a$ to obtain
$$
 y=e^{-u}/c\ \ge\ \ell=1+q(x)-u .
$$
Set $h=\min(M,\max(0,\ell))$. Then
$$
 0\le h\le M,\qquad y\ge h,\qquad \ell\le h+\frac{\delta}{L}y .
$$
For the last inequality use $q\le A$ and $\sup_u(1+A-u-be^{-u})=A+\log(1/b)$. These scalar statements apply to functions of $H$. Let

```math
 d_r=\sum_{j=1}^{L-1}\|P U^j v_r\|.
```

Since $\mathbb E_r u=0$ and the phase at frequency $k$ is a fixed multiple of the spectral phase of $U^{-k}$, we have $\mathbb E_r\ell\ge1-A d_r$. The same is true on $z_{kr}=U^k v_r$.

## 3. A replacement for the missing orthogonality

Write $P_j=U^j P U^{-j}$ and

```math
 w_{kr}=(I-P_0)\cdots(I-P_{k-1})z_{kr},\qquad 0\le k<L.
```

For $k=0$ the product is identity. These vectors satisfy

```math
 \sum_{kr}|w_{kr}\rangle\langle w_{kr}|\le I,
 \qquad \|w_{kr}-z_{kr}\|\le d_r .
```

For the first formula put $R_k=(I-P_0)\cdots(I-P_{k-1})$. Summing over $r$ gives $R_kP_kR_k^\dagger=R_kR_k^\dagger-R_{k+1}R_{k+1}^\dagger$, a telescoping sum. For the second, expand $`I-R_k=\sum_{j<k}R_j P_j`$ and use $`\|P_j z_{kr}\|=\|P U^{k-j} v_r\|`$. All differences are positive times. This is a proof device. We need no physical implementation of those projected vectors.

Split the trace $Z$ into fractions $1-\delta,\delta$. In the first use the vectors $w_{kr}$ and in the second use $z_{kr}/\sqrt L$, which also satisfy the operator inequality because each list at fixed $k$ is orthonormal. For each summand remove the common factor $c e^{-\beta\mu_r}$ and denote the remaining expression by
$$
 J_{kr}=(1-\delta)\langle w_{kr},y(H) w_{kr}\rangle
        +\frac{\delta}{L}\langle z_{kr},y(H)z_{kr}\rangle .
$$
Here $y(H)$ and $h(H)$ use the shift specific to $r$. Since $h$ is bounded and both vectors have norm at most one, replacing $w$ by $z$ in its expectation costs at most $2Md_r$. Consequently
$$
 J_{kr}\ge(1-\delta)(1-(A+2M)d_r).
$$
Also $J_{kr}\ge b$ by Jensen on the unmodified vector, since $\mathbb E_r e^{-u}\ge1$. Combining these two bounds gives

```math
 Z\ge Lc(1-\delta)\sum_r e^{-\beta\mu_r}
         \max\{b,1-(A+2M)d_r\}.
```

Apply the log-sum inequality with weights equal to the eigenvalues of $\rho$. For $x\ge0$ the chord of the logarithm gives $`\log\max\{b,1-x\}\ge-x\log(1/b)/(1-b)`$. Finally $\sum_r p_r d_r\le d$ by Cauchy–Schwarz and $P\le B$. This proves (1).

## 4. Statistical scope

An experiment can bound each $e_k$ by launching independent copies and inspecting once. For example if no return is seen in $n$ independent launches for each delay, a simultaneous one-sided confidence procedure with failure probability at most $\alpha$ uses $1-(\alpha/(L-1))^{1/n}$ as the upper limit for each zero-count row, and one for any other row. This follows directly from the probability of zero successes and a union bound. Include any certified additive measurement error in the limits. If the apparatus has an unbounded unknown clock error or an uncertified ready state, this inference need not apply. The calculation concerns first inspections at specified delays under the same free evolution. Continuous monitoring between them can change the conclusion.
