# A four-site clock defeats any single regular ladder

**R490 · [Setup](Main.md) · [Interactive comparison](Reader.html) · [Construction](fourier.py) · [Transcript](fourier.txt)**

The signal is the [R489 four-site adjacency](../Draft-R489/Four.md) at unit hopping, with the two end sites as tags. We now require a joint decision commuting with total energy. Define
$$
 r=\sqrt5,\qquad a=(5-r)/20,\qquad b=(5+r)/20.
$$
After shifting the lowest energy to zero the sine modes give
$$
 E=(0,1,r,1+r),\qquad (a_i)=(a,b,b,a),\qquad z=(-a,b,-b,a).
$$
One may also check this from eigenvalues $2\cos(j\pi/5)$ and endpoint amplitudes $\sqrt{2/5}\sin(j\pi/5)$ with relative signs $(-1)^{j+1}$ in descending energy order. The first mixed power $u^\dagger H^s v$ that is nonzero is $s=3$, and its value is one. In the site basis this counts the unique shortest walk.

## 1. One spacing of any size

Allow arbitrarily many reference levels in any one arithmetic progression, including missing rungs, any pure weights, phases or degeneracies. In coordinates $t+kr$ the four signal energies form a unit square. Two nonparallel integer differences cannot both be multiples of the same spacing, since their ratio would be rational and $r$ is irrational. Thus collisions along any single progression can join only one of the directions in this table. Joining fewer levels cannot increase the [class bound](Main.md).

| Direction | Maximum limiting contrast if all indicated pairs join |
|---|---:|
| $(1,0)$ | $4\sqrt{ab}=2/\sqrt5$ |
| $(0,1)$ | $0$ |
| $(1,1)$ | $2a$ |
| $(-1,1)$ | $2b$ |
| No joined pair | $0$ |

For instance along $(1,0)$ there are two disjoint pairs with opposite signs and weights $a,b$. Each contributes $2\sqrt{ab}$. Along $(0,1)$ the signs agree. The diagonal directions each join only one pair.

The best possible success probability is therefore bounded by $1/2+1/\sqrt5$, about **94.72136%**. For a unit ladder with $m$ levels and masses $p_j$, the contrast is exactly $4\sqrt{ab}\sum_j\sqrt{p_jp_{j+1}}$. The sum is at most $\cos(\pi/(m+1))$ by the path calculation below, attained by sine amplitudes. Thus the ceiling is a supremum. A more precise or longer reference with the wrong spacings can never achieve 98%.

## 2. Two spacings and the exact column limit

Every finite reference can be split into classes modulo $\mathbb Z+r\mathbb Z$. Different classes never share a total energy. In one class, subtract a common offset. Each level now has unique integer labels $(t,k)$ and energy $t+kr$. Put the mass at each such level into the sequence $P_t(k)$, and write $p_t=\sum_k P_t(k)$. Missing columns have mass zero. Let $m$ be the longest consecutive run of nonempty columns in any class. A change of offset within the same class translates the indices. This resource is defined relative to the two tagged energy differences. It need not equal the energy span.

Define two probability polynomials $A(x)=2a+2bx$, $B(x)=2b+2ax$. Multiplication of polynomials represents convolution in $k$. At a total-energy column $t$, the contributions of the two signs to $m_{t,k}$ are $`(AP_t)_k/2`$ and $`(BP_{t-1})_k/2`$. Their difference is $c_{t,k}$ up to sign. Consequently

```math
 d=\sum_{t,k}\sqrt{(AP_t)_k(BP_{t-1})_k}
 \le\sum_t\sqrt{p_t p_{t-1}}\le\cos(\pi/(m+1)).
```

Here the sums also run over classes. First use Cauchy–Schwarz in each column. Then use, on each consecutive run, the largest Rayleigh quotient of half the path adjacency on the vector $\sqrt{p_t}$. Its eigenvectors have entries $\sin((j+1)\ell\pi/(m+1))$ by the sine addition formula and the zero boundary values. The largest eigenvalue on a run of length $m$ is $\cos(\pi/(m+1))$. A weighted sum over runs cannot exceed it.

Equality is attained by a single run. With $`0\le j<m`$, choose

```math
 p_j=\frac{2}{m+1}\sin^2\!\frac{(j+1)\pi}{m+1},
 \qquad P_j(x)=p_j A(x)^{m-1-j} B(x)^j .
```

The normalized rows satisfy $AP_j/p_j=BP_{j-1}/p_{j-1}$, giving equality in every overlap. The reference state has amplitudes equal to square roots of these coefficients. A global shift fixes the energy origin. The construction uses $m^2$ distinct levels in span $(m-1)(1+r)$.

## 3. Why exactly $m^2$ levels are needed to attain that optimum

Every positive run in a saturating distribution must have length $m$ and every adjacent pair must satisfy equality in Cauchy–Schwarz. Normalize each row to $Q_j=P_j/p_j$ and multiply by a common monomial to remove all negative powers. Then $AQ_j=BQ_{j-1}$. Since $A,B$ have distinct nonzero negative roots and are coprime, $A^{m-1}$ divides $Q_0$ and
$$
 Q_j=A^{m-1-j}B^j R
$$
for a common nonzero real polynomial $R$. Each row has at least $m-1$ negative roots counted with multiplicity. Descartes' rule applied after $x\mapsto-x$ implies at least $m$ nonzero coefficients per row. Irrationality makes these distinct physical levels. This lower bound includes mixed references by the purification argument in [Main](Main.md), which preserves the occupied energies. The construction above attains it.

## 4. Certifying a threshold is cheaper

At most ten consecutive columns give at most 97.97465% success. Eleven allow about 98.29629% success, with **121 levels necessary and sufficient for that eleven-column maximum**. They are not all needed to reach 98%. Keeping just the six largest coefficients in each of the eleven rows and normalizing the whole distribution gives a 66-level example with approximately **98.00941%** success. [Reproduce it](fourier.txt). The absolute minimum level count at 98% is open.

These are different constraints from [R489](../Draft-R489/Main.md). That study optimized response drift over effects at a required success rate. This study optimizes success with an invariant joint effect and a finite reference. We have not proved that the same physical reader simultaneously minimizes both resources.

**Test boundary.** The ideal result depends on exact additive conservation, independent preparation and the specified spectrum. A finite-time frequency filter or a drive supplying the second spacing changes the admissible effects. A measured violation would challenge this package of assumptions. It would not by itself refute the exchange law.
