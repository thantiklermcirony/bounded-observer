# One inspection beyond the exact clock

**Daniel John Murray · The Bounded Observer · R463 · Written proof for review**

[Clock model](First.md) · [Cumulative bound](Budget.md) · [Numerical checks](overrun.py) · [Output](overrun.txt)

A closed clock of dimension $D$ can implement the capped geometric stopping law exactly through inspection $D$. What is the smallest detectable loss at inspection $D+1$? For the event that the system has moved exactly once, the answer reduces to an extremum over a single real vector. A mixed initial clock and extra active directions cannot improve this optimum.

## 1 · The two readings

Take $D=n+1\ge2$. Let $P$ be the active clock projection, $Q=I-P$ and $V$ a fixed clock unitary. A step applies a cyclic shift $U$ to the system only when the clock is active, then applies $V$ to the clock. Start the system at label zero on a cycle longer than $L=D+1=n+2$. Start the clock in any density $\rho$ supported in $P$. The system and clock start independently. No intermediate measurement or reset is made.

Write $p_j$ for the probability that the system label is one upon inspection at step $j$. Each inspection uses a separate preparation. Since the first shift is certain and there is no wraparound, the only contributing history is inactive at every subsequent step. The final rotation has no effect on this probability. Thus

```math
 p_j=\mathrm{Tr}\!\left((QV)^{j-1}\rho\,((QV)^{j-1})^\dagger\right).
```

These probabilities decrease weakly with $j$. Fix $p=p_2$ and minimize the loss $\delta=p_2-p_L$ over all such clocks. Denote the minimum by $F_n(p)$.

For $`0<p\le1`$ put $a=\sqrt{1-p}$. For $z=(z_0,\ldots,z_n)$ write $`c_j=(z*z)_j=\sum_{i=0}^j z_i z_{j-i}`$ for $0\le j\le n$. Then

```math
 \boxed{\displaystyle F_n(p)=
 \min_{\substack{z\ge0,\ \sum_{i=0}^n z_i^2=1\\
                     \sum_{j=0}^{n-1} c_j^2>0}}
 \frac{(1-a c_n)^2}{\sum_{j=0}^{n-1}c_j^2}.}
```

The minimum is attained by a real orthogonal clock with one active direction. At $p=0$ simply keep the initial state active, so $F_n(0)=0$.

This is an exact statement about one event at two inspections. It supplies a necessary error bound for the full stopping channel. A clock optimized for these readings need not approximate the other events or the channel coherences well.

## 2 · Why mixing cannot improve the pair of readings

For fixed $P,V$, both readings are linear expectations of Hermitian effects on the active space. Any given mixed launch has a pure replacement with exactly the same two readings, with no change to $P,V$.

Indeed, on a support of rank $r\ge2$ the real space of Hermitian perturbations has dimension $r^2>3$. Choose a nonzero perturbation preserving trace and both expectations. It has both signs since its trace is zero. Move along it until the density first reaches the boundary of the positive cone on that support. Positivity and the two readings are preserved, and the support loses at least one dimension. Iterate to rank one. This argument does not require the two effects to commute and need not preserve intermediate readings.

## 3 · The finite matrix forced by reversibility

Now use a pure launch $\psi$. For $0\le j\le n$ set
$$
 f_j=PV(QV)^j\psi,\qquad u_j=(QV)^{j+1}\psi.
$$
The $f_j$ are vectors in the active space. Conservation of norm gives

```math
 \|f_0\|=a,\qquad
 \|u_n\|^2=p_L,\qquad
 \sum_{j=1}^n\|f_j\|^2=\delta.
```

Make an upper triangular block matrix $T$ with entries $T_{ij}=f_{j-i}$ for $0\le i\le j\le n$ and zero below the diagonal. Its columns lie in $n+1$ copies of the active space. Unitarity gives

```math
 I-T^\dagger T=[\langle u_i,u_j\rangle]_{i,j=0}^n .
```

For the first row, the original inputs $\psi,u_0,\ldots,u_{n-1}$ have inner products $1,0,\ldots,0$ against $\psi$. For the other entries, subtract $\langle f_i,f_j\rangle$ from $\langle u_{i-1},u_{j-1}\rangle$ and iterate to the first row or column. This yields the displayed identity.

The inactive space has dimension at most $n$. Thus the right side is positive semidefinite and singular. In particular $`\|T\|_{\rm op}=1`$. Write $`b_j=\|f_j\|`$ and $T(b)$ for the ordinary upper triangular matrix with entries $b_{j-i}$. The triangle inequality on each output coordinate gives $`\|T(b)\|_{\rm op}\ge1`$.

Let $R$ reverse the $n+1$ coordinates. Then $T(b)R$ is real symmetric with nonnegative entries. Its norm is the largest Rayleigh quotient over nonnegative unit vectors, since taking coordinatewise absolute values can only increase the absolute quadratic form to that bound. For a maximizing $z$ we therefore have
$$
 1\le z^\top T(b)Rz
 =a c_n+\sum_{j=1}^n b_j c_{n-j}
 \le a c_n+\sqrt{\delta}\left(\sum_{\ell=0}^{n-1} c_\ell^2\right)^{1/2}.
$$
Since $c_n\le1$ and $a<1$, the denominator in section 1 is positive. This proves the lower bound. A minimizing $z$ exists because the numerator stays at least $(1-a)^2$ and the quotient diverges when its denominator tends to zero.

## 4 · Turning the extremum into a clock

Choose a minimizing $z$ and put
$$
 b_0=a,\qquad
 b_j=\frac{(1-a c_n)c_{n-j}}{\sum_{\ell=0}^{n-1}c_\ell^2}
 \quad(1\le j\le n).
$$
The Rayleigh quotient at $z$ is one and the sum of the positive-lag squares is the stated minimum. In fact $`\|T(b)\|_{\rm op}=1`$. If its norm were larger, continuously shrink all positive lags together until the norm equals one. Such a point exists since the zero-lag matrix alone has norm $a<1$. The Rayleigh and Cauchy–Schwarz argument of section 3 applies to any such scalar matrix of norm one, contradicting the smaller sum of squares.

Consequently $I-T(b)^\top T(b)$ is positive semidefinite with rank at most $n$. Take real vectors $u_0,\ldots,u_n$ with that Gram matrix in an $n$-dimensional space and adjoin one orthogonal unit vector $\psi$. The two lists
$$
 (\psi,u_0,\ldots,u_{n-1}),\qquad
 (b_0\psi+u_0,b_1\psi+u_1,\ldots,b_n\psi+u_n)
$$
have identical Gram matrices by the same entrywise recurrence. Thus mapping the first list to the second is an isometry of their spans, even when the lists are dependent. Extend it to an orthogonal matrix $V$. With $P=|\psi\rangle\langle\psi|$, this is precisely the required clock.

The same construction also works from a trial vector. With a nonoptimal trial, shrink the positive lags to the norm-one boundary before factoring the Gram matrix. This produces a feasible upper bound without a global optimization certificate.

## 5 · Small cases and the size of the loss

To drop the unit-vector constraint replace the numerator by $`(\|z\|^2-a c_n)^2`$. This makes the quotient invariant under rescaling. At fixed earlier coordinates the denominator is independent of $z_n$ and the minimum occurs at $z_n=a z_0$ by completing the square. It follows that
$$
 F_1(p)=p^2,\qquad
 F_2(p)=(1-a)^2(3+4a)/4 .
$$
Indeed for $n=2$, a nonzero denominator requires $z_0>0$. Setting $t=(z_1/z_0)^2$ leaves $(1-a)^2(1+a+t)^2/(1+4t)$, minimized at $t=a+1/2$. For example, with $p=1/2$ the two-level clock must lose at least $1/4$ at step three. A three-level clock must lose at least $1/8$ at step four. Both endpoint losses are attainable.

For all $n\ge1$,

```math
 \boxed{\displaystyle
 \frac{\min\{p^2,2(1-a)^2\}}{n}
 \ \le\ F_n(p)\ \le\
 \frac{6(n+a)^2(1-a)^2}{n(n+1)(2n+1)} .}
```

The upper estimate uses $z_0=\cdots=z_{n-1}=1$ and $z_n=a$ before normalization. Then $`\|z\|^2-a c_n=(1-a)(n+a)`$ and $c_j=j+1$ for $`j<n`$. This choice is exact for $n=1$. One can also cap this estimate at the trivial bound $p$.

For the lower estimate let $s=c_n$ and $U_j=\sum_{i=0}^j z_i^2$. Cauchy–Schwarz gives $c_j\le U_j$. Pair $u=U_j$ with $v=U_{n-1-j}$. Splitting the reversal inner product at $j$ gives
$$
 s\le\sqrt{u(1-v)}+\sqrt{(1-u)v}.
$$
Write $u=\cos^2\theta$, $v=\cos^2\phi$ with angles in $[0,\pi/2]$. Their sum is at least $\arcsin s$. Decreasing the angles until their sum is $\arcsin s$ can only increase $u^2+v^2$. At that sum put $w=\cos(\theta-\phi)$ and $c=\sqrt{1-s^2}$. Then
$$
 \frac{u^2+v^2}{2}
 =\frac{1+s^2+2cw+(1-2s^2)w^2}{4},
 \qquad c\le w\le1 .
$$
Maximizing this quadratic gives

```math
 \sum_{j=0}^{n-1} c_j^2\le n\,g(s),\qquad
 g(s)=\begin{cases}
 (1+\sqrt{1-s^2})^2/4 & 0\le s\le\sqrt3/2,\\
 s^4/[2(2s^2-1)] & \sqrt3/2\le s\le1 .
 \end{cases}
```

On the first interval $(1-a s)/\sqrt{g(s)}=1+t^2-2at\ge1-a^2=p$ with $t=s/(1+\sqrt{1-s^2})$. On the second interval its derivative has the sign of $2-2s^2-as$, which can only change from positive to negative. Its minimum there is at one of the endpoints. At $s=1$ it equals $\sqrt2(1-a)$. This proves the lower estimate.

Thus the smallest loss at a fixed $p>0$ is of order $1/n$. [The cumulative constraint](Budget.md) measures the sum of survival probabilities over many inspections. The extremum here concerns their last value at the first step beyond the exact dimension budget.

## 6 · If both readings may miss their target

For a capped geometric clock let the desired probability be $`p_*=1-r`$ with $`0<r<1`$. The exact minimum of the worst absolute error in these two probabilities is

```math
 \min_{0\le p\le1}
 \max\{p-p_*,\ p_*-p+F_n(p)\}.
```

Indeed $p_L\le p_2=p$, and for fixed $p$ the largest possible $p_L$ is $p-F_n(p)$. Minimizing over the two readings therefore requires only the previous extremum and a one-dimensional search. Existence also follows from compactness of the unitary matrices, projections and allowed launches at fixed dimension.

For a direct necessary test at tolerance $`\epsilon<p_*`$, put $`b=p_*-\epsilon`$. The loss cannot exceed $2\epsilon$, and the explicit lower bound in section 5 is increasing in $p$. Hence

```math
 2n\epsilon\ge\min\{b^2,\ 2(1-\sqrt{1-b})^2\}.
```

This condition applies to every full-channel guarantee that implies these two event tolerances on the shift experiment.

## 7 · Checks and limitations

[The script](overrun.py) builds real orthogonal clocks, evolves the joint clock and shift, and compares the endpoint probabilities with the matrix recurrence. It checks the two closed forms and the upper and lower estimates. The search in larger dimensions uses a restricted numerical trial family. Its constructed values are upper bounds to numerical precision. The proof of the variational statement does not depend on that search.

The [transcript](overrun.txt) also tests mixed launches on complex unitary clocks. The pure replacements reproduce both prescribed endpoints. Intermediate event probabilities can change. These are calculations on finite models, with no claim that an experimental clock has those properties.
