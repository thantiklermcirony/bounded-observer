# The energy cost of starting with independent systems

**Daniel John Murray · Bounded Observer · R183 · Product preparations**

[Guide](README.md) · [Main](Relative.md) · [Exact finite checks](product.py) · [Transcript](product.txt)

The [main construction](Relative.md) uses an entangled input to give perfect agreement through tick $d-1$ and perfect reversal at tick $d$. Can two independently prepared systems do the same?

**They can approach the pattern arbitrarily closely. The mean energy needed grows logarithmically in the reciprocal error.** The bounds below are uniform in $d\ge2$ at fixed tick duration. Even an infinite mean cannot give the exact pattern with a normalizable separable state. At a known energy budget this yields a quantitative entanglement test.

## 1. Setup and bounds

Use nonnegative local Hamiltonians $H_A,H_R$ measured above their lower spectral bounds, $H=H_A+H_R$ on the tensor product, and a unitary $S$ commuting with all spectral projections of $H$. Let

```math
 W=e^{-i\tau H_A/\hbar},\qquad
 P_j=\frac14\|(W^jS-SW^j)\sqrt\rho\|_{\rm HS}^2,\qquad
 \beta=\sqrt{P_1}+\sqrt{P_{d-1}}+\sqrt{1-P_d}.
```

Here $\tau>0$, and $P_1$ occurs twice for $d=2$. A separable state is a trace-norm limit of finite mixtures of product density operators. Write $\bar E=\mathrm{tr}(\rho H)$. For every separable state,
$$
 \boxed{\displaystyle
 \beta\ \ge\ \left[\mathrm{tr}(\rho e^{-yH/\hbar})\right]^{1/c_y}>0,
 \qquad c_y=\frac2\pi\arctan\frac{2y}{\tau},\quad y>0 .}                \tag{1}
$$
For finite mean energy, scalar Jensen on the energy distribution gives $\mathrm{tr}(\rho e^{-yH/\hbar})\ge e^{-y\bar E/\hbar}$. Taking $y$ down to zero gives
$$
 \boxed{\displaystyle \beta\ge e^{-\pi\tau\bar E/(4\hbar)} .}          \tag{2}
$$
In particular, with the early probabilities all zero, a final miss probability at most $\epsilon\in(0,1)$ requires
$$
 \frac{\tau\bar E}{\hbar}\ge\frac2\pi\log(1/\epsilon).
$$
If each early probability may also be as large as $\epsilon$, the lower bound decreases by $(4/\pi)\log 3$. Section 3 attains the logarithmic order with pure product inputs and exact early zeros. The constants need not be optimal.

## 2. Why the energy distribution constrains the response

Let $T_t=e^{itH/\hbar}$ and put $D_j=(W^jS-SW^j)/2$, $C_j=(W^jS+SW^j)/2$. They commute with $T_t$ and satisfy $D_j^\dagger D_j+C_j^\dagger C_j=I$. Set $m=d-1$, $X=\sqrt\rho$. The identity $C_m W=C_d-W^m D_1$ yields

```math
 \|C_m W X\|_{\rm HS}\le\sqrt{1-P_d}+\sqrt{P_1}.
```

Insert the above resolution of the identity in $\langle X,T_t W X\rangle_{\rm HS}$. Bound the two resulting terms using $`\|D_mX\|_{\rm HS}=\sqrt{P_{d-1}}`$ and the last display, bounding the other factors by one. Thus for every real $t$,
$$
 |\mathrm{tr}(\rho T_t W)|\le\beta.                             \tag{3}
$$
The common time shift in (3) is an algebraic probe. The experiment need only measure the indicated $P_j$.

For a product input, write $f_J(z)=\mathrm{tr}(\rho_J e^{izH_J/\hbar})$ for $J=A,R$. Equation (3) becomes
$$
 |f_A(t-\tau)f_R(t)|\le\beta .
$$
Each function is analytic in the upper half-plane, bounded by one and continuous at every real boundary point, by its nonnegative energy distribution. Its value at $iy$ is strictly positive for every $y>0$, with no moment assumption.

**A logarithmic mean bound.** For either function $f$, let $L(t)=-\log|f(t)|$, allowing infinity at zeros. Then

```math
 \int_{\mathbb R} L(t)K_y(t)\,dt\le-\log f(iy),
 \qquad K_y(t)=\frac{y}{\pi(t^2+y^2)} .                              \tag{4}
```

To see this, compose $f$ with $z=iy(1+\zeta)/(1-\zeta)$ on the unit disk. On a circle of radius $r<1$ avoiding zeros, the mean of the log modulus is at least its value at the center. Indeed, divide out each interior zero $a$ with the factor $r(\zeta-a)/(r^2-\bar a\zeta)$ of boundary modulus one and center modulus $|a|/r$. The remaining log modulus is harmonic. Apply Fatou's inequality to $-\log|f(z)|\ge0$ as these radii increase to one. The boundary substitution $t=-y\cot(\theta/2)$ gives (4).

Now $L_A(t-\tau)+L_R(t)\ge\log(1/\beta)$, interpreted in the extended sense at zero. Integrate against $\min(K_y(t-\tau),K_y(t))$. The integral of this minimum is $`2\int_{\tau/2}^{\infty}K_y(t)\,dt=c_y`$. Applying (4) separately gives
$$
 c_y\log(1/\beta)\le-\log(f_A(iy)f_R(iy)).
$$
This proves (1) for products, including exclusion of $\beta=0$. The left side of (1), $\beta$, is concave in $\rho$. The right side is convex since $1/c_y\ge1$ and the trace is linear. Both are trace-norm continuous. This proves the stated separable bound, including arbitrary classical mixing.

## 3. Finite nondegenerate ladders approaching perfect reversal

Fix $n=d+1$, level spacing $\delta=2\pi\hbar/(n\tau)$ and an integer $N\ge1$. Use levels $a\delta$ on $A$ and $b\delta$ on $R$, starting from zero. Choose **amplitudes** equal to the positive square roots of two probability laws.

* The index $a$ has the distribution of a sum of $N$ independent uniforms on $`\{0,\ldots,d\}`$.
* The index $b$ has the distribution of a sum of $N$ independent uniforms on $`\{0,\ldots,4d-1\}`$.

The input is the tensor product of these two pure states. The sums prescribe amplitudes on single ladders of sizes $Nd+1$ and $N(4d-1)+1$. The summands require no physical labels. The exact mean is

```math
 \frac{\tau\bar E}{\hbar}=\pi N\,\frac{5d-1}{d+1}<5\pi N.               \tag{5}
```

Condition on the total index $k=a+b$ to describe a block of the pulse. No measurement of $k$ is needed. Write $p_r$ for the conditional probability of $a\bmod n=r$ in this block. Let $e_r$ be the normalized projection of the conditional input onto residue $r$ when present. Then the conditional input is $\psi_k=\sum_r\sqrt{p_r}e_r$ and $W e_r=\omega^r e_r$ with $\omega=e^{-2\pi i/n}$.

If all $p_r>0$, reflect about the hyperplane normal to
$$
 v_k=\frac{\sum_r\omega^{dr}e_r/\sqrt{p_r}}{\sqrt{\sum_r1/p_r}},
 \qquad S_k=I-2|v_k\rangle\langle v_k|.
$$
Otherwise use the identity on the whole block. The direct sum $S$ preserves energy. For $`0\le j<d`$, the Fourier sum $\sum_r\omega^{(j-d)r}$ vanishes. Hence $S_k$ fixes $\psi_k$ and all these earlier steps. At $d$ the conditional minus probability is
$$
 P_d(k)=\frac{n^2}{\sum_r1/p_r},
$$
interpreted as zero if any residue is missing. This is the squared projection of $W^d\psi_k$ onto the normal. The identity pulse on incomplete blocks also obeys the formula.

**Bounding the failure.** In the classical counting problem for the squared amplitudes, pair the summands of the two sums. Call a pair good when its total is in $`\{d,\ldots,4d-1\}`$. Each such total admits every $A$ index exactly once. A pair is good with probability $3/4$. Conditional on the full list of pair totals, if even one pair is good the residue of the full $A$ sum is uniform. Independence of the pairs given their individual totals proves this claim.

Write $\gamma_k$ for the conditional probability of at least one good pair given $k$. Then $p_r\ge\gamma_k/n$ for every residue, so $P_d(k)\ge\gamma_k$. Averaging over $k$ gives

```math
 \boxed{\displaystyle P_j=0\quad(1\le j<d),\qquad 1-P_d\le4^{-N}.}
```

Take $N=\lceil\log_4(1/\epsilon)\rceil$ in (5). For a finite example, $d=3,N=5$ uses $16$ and $56$ levels with mean $35\pi\hbar/(2\tau)$. The [exact calculation](product.txt) bounds the miss probability by $0.000001065074$, well below the general guarantee.

The product state requires local energy coherences with a specified relative phase. Randomizing a **common** time origin uniformly over one period $2\pi\hbar/\delta$ leaves every probability invariant, since both operations conserve energy. This averaging gives a stationary separable input with the same performance. Independent randomization of the two local phases need not work. The pulse can itself entangle the systems, and its detailed implementation, relative phase preparation, register and measurement costs lie outside the initial energy budget.
