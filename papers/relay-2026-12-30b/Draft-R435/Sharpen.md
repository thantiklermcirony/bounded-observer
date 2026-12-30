# The entropy cost of staying visible after a blank start

**Daniel John Murray · Bounded Observer R435 · 30 December 2026 · Written proof for review**

[Guide](README.md) · [Window](Window.md) · [Numerical check](sharpen.py) · [Transcript](sharpen.txt)

Suppose a detector starts blank and then has to signal reliably at **every** inspection time in a long window. A weighted average over positive times puts a lower bound on the preparation cost. The exponential weight is part of the proof. The detector can have a deterministic inspection time, and the experiment needs no extra source of random waits.

## 1. Finite window theorem

Use ordinary trace, a density matrix $\rho$ on $d$ dimensions, one static Hermitian $H$, $U_t=e^{-itH}$, $\rho_t=U_t\rho U_t^\dagger$ and a fixed red effect $0\le E\le I$. Assume
$$
 \mathrm{Tr}(E\rho)=0,\qquad
 m(t)=1-\mathrm{Tr}(E\rho_t)\le\alpha
 \quad\text{for every }1\le t\le L,\quad L>1,\quad 0\le\alpha\le1.
$$
Time is in units of the earliest allowed inspection. Write $S(\rho)$ for entropy in bits, $J=\log_2 d-S(\rho)$, and $R$ for the dimension of the linear span of the supports of $\rho_t$ over $t\ge0$. Then

```math
 \boxed{\quad
 2^{-J}\le \frac{2^{S(\rho)}}{R}
 \le\frac{(\mathrm{Tr}\,\sqrt{\rho})^2}{R}
 \le \alpha+(1-\alpha)\varepsilon_L,\qquad
 \varepsilon_L=1-(1-1/L)L^{-1/(L-1)}
 \le\frac{1+\ln L}{L}.
 \quad}
```

The bound is uniform over the dimension, spectrum and eigenvectors of the generator. For fixed $0<\alpha<1$ this proves
$$
 J\ge\log_2(1/\alpha)-
 \frac{1-\alpha}{\alpha\ln 2}\frac{1+\ln L}{L}
$$
by $\ln(1+x)\le x$. Use the boxed expression itself when $\alpha$ varies. At $\alpha=0$ the hypotheses are impossible in the static finite model since the miss function is a finite exponential sum equal to one at zero.

## 2. Why the exponential average works

Let $P$ project onto the support of $\rho$. Blank launch makes $\sqrt E\sqrt\rho$ zero by its squared Hilbert–Schmidt norm, so $E\le I-P$. In particular $m(t)\ge\mathrm{Tr}(P\rho_t)$. Forward and backward survival can differ for a nonuniform launch.

For any $\tau>0$ form

```math
 X=\int_0^\infty e^{-u}\rho_{\tau u}\,du .
```

Its rank is $R$. Indeed $\langle v,Xv\rangle=0$ holds precisely when the nonnegative continuous integrand vanishes at all $u\ge0$. In particular the support of $X$ contains that of $\rho$. Integration by parts gives the decisive identity
$$
 \rho=X+i\tau[H,X].
$$
In any eigenbasis of $X$ the diagonal of $\rho$ equals the diagonal of $X$. If $X^+$ inverts the positive eigenvalues and is zero on the kernel, then
$$
 \mathrm{Tr}(X^+\rho)=R .
$$
Thus the matrices $`\sqrt X\,P`$ and $\sqrt{X^+}\sqrt\rho$ have ordinary Hilbert–Schmidt inner product $`\mathrm{Tr}\,\sqrt\rho`$ and squared norms $\mathrm{Tr}(PX)$ and $R$. Cauchy–Schwarz gives the bound. More precisely the error in this step is the square

```math
 \mathrm{Tr}(PX)-\frac{(\mathrm{Tr}\,\sqrt\rho)^2}{R}
 =\left\|\sqrt X\,P-
       \frac{\mathrm{Tr}\,\sqrt\rho}{R}\sqrt{X^+}\sqrt\rho
  \right\|_{\rm HS}^2 .
```

For the positive eigenvalues $\lambda$ of $\rho$, concavity of the logarithm applied with weights $\lambda$ to $\lambda^{-1/2}$ yields $`2\log_2\mathrm{Tr}\,\sqrt\rho\ge S(\rho)`$. Finally $R\le d$. No inverse on a zero eigenvalue and no backward-time assumption enter.

## 3. Choose the mean wait

The weight of the inspection window is $e^{-1/\tau}-e^{-L/\tau}$. Bound the miss outside it by one. Then

```math
 \mathrm{Tr}(PX)\le \int_0^\infty e^{-u}m(\tau u)\,du
 \le 1-(1-\alpha)(e^{-1/\tau}-e^{-L/\tau}).
```

The parenthesis is maximal at $\tau=(L-1)/\ln L$, found by differentiating in $1/\tau$. This gives exactly $\varepsilon_L$ above. The inequality follows from $1-e^{-x}\le x$ with $x=\ln L/(L-1)$. This optimizes the exponential family. The finite-window optimum over all arguments remains open here.

At a miss ceiling of $1/16$ the bound gives **3.1321 bits** at $L=100$, **3.8387 bits** at $L=1000$ and **3.9960 bits** at $L=65535$, rounded down. At $L=2$ it only gives 0.3852 bits. A large ratio of latest to earliest times matters. A guarantee that holds only at selected times or for one different average need not meet the hypotheses.

## 4. A check where the sign of time matters

In four dimensions use energies $(2\pi/3)(0,1,2,1)$. In the first three coordinates let
$$
 v_j=(1,e^{2\pi i j/3},e^{4\pi i j/3},0)^\top/\sqrt3,
 \qquad j=0,1,2 .
$$
Launch with weights $15/16,1/16$ on $v_0,v_1$ respectively and take $E=I-P$. The fourth coordinate stays empty. At time one $U_1v_j=v_{j-1\bmod 3}$, so $m(1)=1/16$ while $m(-1)=15/16$. Throughout $[1,5/4]$ the contribution to red from $v_0$ alone is at least
$$
 \frac{15}{16}\frac{(1+\sqrt3)^2}{9}>\frac34
$$
since its overlap amplitude with $v_2$ has magnitude $(1+2\cos(2\pi(t-1)/3))/3$ there.

The [calculation](sharpen.py) constructs $X$ by dividing each energy-basis entry $\rho_{jk}$ by $1+i\tau(H_{jj}-H_{kk})$. It checks the result against separate quadrature on the evolving states, verifies the support and squared residual identity and reproduces the window bounds. These are synthetic checks. The interval guarantee for this example comes from the cosine inequality.

## 5. Which part requires closed evolution?

The same boxed inequality holds for a continuous semigroup $\Phi_t$ of positive linear maps preserving both trace and identity on the finite matrix algebra, with $\rho_t=\Phi_t(\rho)$. Here a one-sided inequality replaces the commutator identity. Put $`Q=\mathrm{supp}\,X`$ as an orthogonal projector. The semigroup rule gives

```math
 \Phi_s(X)= e^{s/\tau}\left(X-\int_0^{s/\tau}e^{-u}\rho_{\tau u}\,du\right)
 \preceq e^{s/\tau} X .
```

Since $X$ dominates a positive multiple of $Q$, positivity implies $\Phi_s(Q)$ is supported on $Q$. It is at most identity and has trace $R$, hence equals $Q$.

Write $X=\sum_{i=1}^R x_i P_i$ on its support using rank-one eigenprojections. The matrix $b_{ij}=\mathrm{Tr}(P_i\Phi_s(P_j))$ has nonnegative entries and all row and column sums one. Therefore
$$
 \mathrm{Tr}(X^+\Phi_s(X))=\sum_{ij} b_{ij} x_j/x_i
 \ge\sum_{ij} b_{ij}(1+\ln x_j-\ln x_i)=R .
$$
Equality holds at $s=0$. The right derivative there, computed from the integral above, is $(R-\mathrm{Tr}(X^+\rho))/\tau$. It must be nonnegative. This gives the same Cauchy–Schwarz bound with $\mathrm{Tr}(X^+\rho)\le R$.

If identity preservation is dropped, the two-level channel
$$
 \Phi_t(M)=e^{-ct}M+(1-e^{-ct})\mathrm{Tr}(M)|1\rangle\langle1|
$$
is a counterexample for sufficiently large $c,L$. Starting in $|0\rangle$ and reading $|1\rangle$ gives $J=1$ bit and $m(t)=e^{-ct}$. The reset process supplies a resource outside the counted two levels. This distinction matters when interpreting a preparation cost as a physical limit.
