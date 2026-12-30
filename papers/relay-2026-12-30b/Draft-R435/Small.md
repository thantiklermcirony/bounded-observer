# Nine coefficients cover a factor of 65,535 in waiting time

**Daniel John Murray · Bounded Observer R435 · 30 December 2026 · Written proof and integer certificate for review**

[Guide](README.md) · [Calculation](small.py) · [Transcript](small.txt) · [Earlier rate menu](../Draft-R434/Menu.md)

Eight independent signs added to a fixed leading rate give 256 different magnitudes. The construction below keeps the average green probability above $1/16$ throughout the inspection window. It also works with nine independent signs, including a random sign on the leading rate. The two versions agree for this particular statistic.

## 1. The list

Measure time in units of the shortest permitted wait. The dimensionless rates below correspond to physical couplings divided by the unit of frequency. Put

```math
 \begin{aligned}
 M&=131072=2^{17},\\
 (d_1,\ldots,d_8)&=(21239,8148,3423,3254,3056,2877,1655,32),\\
 b_0&=3/2,\qquad b_j=3d_j/(2M)\quad(1\le j\le8).
 \end{aligned}
```

All coefficients are positive and exactly representable with 18 binary fractional places. The sum after the leading coefficient is $32763/65536<1/2$. For independent uniform signs $`\epsilon_j\in\{-1,1\}`$ the rate
$$
 B=\sum_{j=0}^8\epsilon_j b_j
$$
satisfies $65541/65536\le |B|\le131067/65536$. The leading sign can be fixed positive when computing the expectation of an even function of $B$. Indeed the relative signs $\epsilon_0\epsilon_j$ for $j\ge1$ are again independent and uniform, and the leading magnitude exceeds the sum of the others.

**Certified statement.** For every real $1\le t\le65535$,
$$
 \boxed{\quad \mathbb E\sin^4(2tB)>\frac{127}{2000}>\frac1{16}.\quad}
$$
The list was selected by numerical search. The proof below checks this fixed list independently of its selection. There is no minimality claim.

## 2. A product of cosines eliminates almost all the intervals

Let $u=6t/\pi$, $\delta_j=d_j/M$ and $F(u)=\mathbb E\sin^4(2tB)$. By independence and the fourth-power identity,
$$
 C(u)=\mathbb E\cos(4tB)=\cos(\pi u)\prod_{j=1}^8\cos(\pi\delta_j u),
 \qquad F(u)=\frac{3-4C(u)+C(2u)}8 .
$$
A useful lower bound avoids the second product. Since $\sin^4(2tB)=(1-\cos(4tB))^2/4$, nonnegative variance gives $F(u)\ge(1-C(u))^2/4$.

Write $`\|x\|_{\mathbb Z}`$ for distance to the nearest integer. The inequality

```math
 |\cos(\pi x)|\le\exp(-\pi^2\|x\|_{\mathbb Z}^2/2)
```

follows by integrating $\tan y\ge y$ from zero on $[0,\pi/2)$ and taking the endpoint by continuity. Pick a nearest integer $N$ to $u$, set $v=u-N$ and put

```math
 D(u)=v^2+\sum_{j=1}^8\|\delta_j u\|_{\mathbb Z}^2 .
```

If $D(u)\ge1/7$, the cosine product has magnitude at most $e^{-\pi^2/14}<99/200$. For the strict inequality use $\pi>3.14$ and
$$
 \pi^2/14>88/125,\qquad
 \sum_{j=0}^5 (88/125)^j/j!>200/99 .
$$
Hence $F(u)>10201/160000$.

We can test a whole interval $|u-N|\le1/2$ at once. Distance to the integers is 1-Lipschitz. By the triangle inequality for Euclidean vectors, followed by Cauchy–Schwarz,

```math
 \begin{aligned}
 \left(\sum_j\|\delta_j N\|_{\mathbb Z}^2\right)^{1/2}
 &\le \left(\sum_j\|\delta_j u\|_{\mathbb Z}^2\right)^{1/2}
       +|v|\left(\sum_j\delta_j^2\right)^{1/2}\\
 &\le \sqrt{(1+\sum_j\delta_j^2)D(u)} .
 \end{aligned}
```

Let $r_j$ be the least absolute residue of $Nd_j$ modulo $M$, with either sign at a tie. If
$$
 7\sum_j r_j^2\ \ge\ M^2+\sum_j d_j^2,
$$
then $D(u)\ge1/7$ throughout that interval. The norm here measures phase errors in a finite list of numbers. No spatial metric enters the instrument.

The bounds $3.14<\pi<22/7$ place the entire requested range within the intervals centered at $N=2,\ldots,M-2$. Of these 131,069 integer centers, only 256 require the next step.

## 3. Certify all points in the remaining intervals

For each of the remaining centers the [program](small.py) takes 97 nodes $u=N+j/96$, $-48\le j\le48$. At each node it evaluates lower bounds directly for the 256 equally likely relative signs. For a sign choice let
$$
 w=M+\sum_{j=1}^8\epsilon_0\epsilon_j d_j,\qquad
 y=\frac{u w}{2M}.
$$
The response is $\sin^4(\pi y)$. Since $96u$ is integral, the program obtains the distance of $y$ to the nearest integer by reducing $(96u)w$ modulo $192M$. Round this distance down to $k/8192$ and put $`z=3.14\,k/8192`$. Monotonicity on $[0,\pi/2]$ and the alternating sine series give

```math
 0\le z-z^3/6+z^5/120-z^7/5040
 \le\sin z\le\sin(\pi\|y\|_{\mathbb Z}).
```

Raise the left polynomial to the fourth power and round down to a multiple of $10^{-6}$. The lookup table uses exact fractions. The vectorized integer calculations check their magnitude bounds before using signed 64-bit arrays. No floating-point trigonometric evaluation determines the certificate.

The lowest of the 24,832 resulting node bounds is $16330089/256000000$. To cover the gaps, each contribution has the form $\sin^4(\pi a u/2)$ with $a=w/M\le4/3$. Its second derivative with respect to $u$ equals
$$
 \frac{(\pi a)^2}{2}\big(\cos(\pi a u)-\cos(2\pi a u)\big).
$$
Thus $|F''(u)|\le(4\pi/3)^2<18$. A function with second derivative bounded in magnitude by 18 lies above its chord on $[l,r]$ minus $9(u-l)(r-u)$. Subtract the chord and add that quadratic to obtain a concave function zero at both ends. The interpolation loss is at most $18/(8\cdot96^2)=1/4096$. Throughout these intervals,
$$
 F(u)\ge \frac{16330089}{256000000}-\frac1{4096}
        =\frac{16267589}{256000000}>\frac{127}{2000}.
$$
The bound for discarded intervals in Section 2 is larger. This proves the stated result.

## 4. The resource and its limits

The certificate counts nine signed coefficients, or eight independent relative signs for this even response. It does not count any additional preparation, comparison or readout hardware. A parity detector using a sign for each term must also implement the leading sign if its other operations require it. The probability bound assumes that the inspection time is independent of the current signs. A time chosen from past trials is allowed under fresh independent signs.

The derivative of $\sin^4(2tB)$ in $B$ has magnitude at most $(3\sqrt3/2)t<3t$. If the sum of the absolute dimensionless coefficient errors is at most $1/200000000$, the readiness loss is at most $3\cdot65535/200000000<1/1000$. The guaranteed probability then remains above $1/16$. This is a sufficient tolerance for the reference probability. Correct matching across different parts of the detector is a separate requirement.

Finally all $w$ are even because $M$ and $\sum_j d_j$ are even. At $u=M$, or $t=\pi M/6$ just beyond the verified window, every response vanishes. The calculation covers a finite range and supplies no permanent clock.
