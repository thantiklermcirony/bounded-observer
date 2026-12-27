# How far can three clocks be trusted?

**R267 · A finite precision test for one common clock direction**

[Guide](README.md) · [Calculation](noise.py) · [Results](noise.txt)

R266, *Move the same clock between three carriers*, gives an exact selection theorem. Here is a quantitative version for a particular choice of carriers. Inside their common speed range the worst possible amplification of comparison error grows **linearly** in the generator range. Extending the conclusion to every speed of the same three carriers costs **exponentially** more. Both orders are necessary even if every common speed is measured.

## 1 · A measurement budget

Keep the same unperturbed waves and the same Hermitian generator $G(k)$ after each unperturbed step. Assume its entries have known trigonometric degree at most $m\ge1$. Put $d=m+1$ and choose

$$
r_i=1,2,4,\qquad \gamma_i=r_i/2,\qquad c_i=\gamma_i/\sqrt{1+\gamma_i^2}.
$$

Write $x=\cos k$, $p=\gamma_i x$ and $v=\sigma p/\sqrt{1+p^2}$ for band $\sigma=\pm1$. With $t=\mathrm{Tr}(G)/2$, $Z=(G_{11}-G_{22})/2$ and $A=\Re(e^{-ik}G_{12})$, the magnitude of the eigenphase derivative is

$$
M_{i,\sigma}(k)=\left|t(k)+\sigma B_i(k)/\sqrt{1+p^2}\right|,\qquad
B_i=A+\gamma_i xZ .
$$

The same $t,A,Z$ enter all three readings. Take $N=32d$. Test $2|p|=y$ at

$$
y_j=\cos(j\pi/N),\quad y_j/2,\qquad 0\le j\le N/2.
$$

At each $y$ use all three carriers, both bands, both signs of $x=\pm y/r_i$ and both signs of $\sin k$ where distinct. Include rest and the slowest carrier's maximum speed. Require the following bounds on the true readings.

* Each tested magnitude lies in $[0.8,1.2]$.
* At each tested $y$, the largest minus smallest reading is at most $\epsilon\le0.01$.
* At rest every reading is within $\delta$ of one.

Then **one** curve $F(v)=1$ or $F(v)=\sqrt{1-v^2}$ satisfies the following uniform bounds on $|M-F|$ for all three carriers, including unsampled momenta. Here $T_d$ is the Chebyshev polynomial with $T_d(\cos u)=\cos(du)$.

```math
\begin{aligned}
2|p|\le1 &\qquad \delta+(32d+4)\epsilon,\\
\text{all momenta} &\qquad \delta+(544d+4+18T_d(2))\epsilon .
\end{aligned}
```

For $m=5$ and $\epsilon=\delta=10^{-5}$ the first bound is $0.00197$. A true deviation from one larger than this within the common interval excludes the constant curve. With measurement errors bounded simultaneously by $a$, enlarge the measured spread by $2a$ and the rest error by $a$, and check the required magnitude interval including those errors. These statements assume exact speed settings and control of errors in estimating the derivatives. They give no sampling confidence by themselves.

## 2 · Recover one consistent sign

Use $\nu=\sqrt5/2$, $h=\pi d/(2N)$ and $\beta=(1-h)^{-1}$. A real trigonometric polynomial of degree at most $d$ obeys Bernstein's inequality $`\|H'\|_\infty\le d\|H\|_\infty`$. To see this, if the derivative exceeded that bound in magnitude, match the value there by a degree $d$ sinusoid of amplitude just above $`\|H\|_\infty`$ with derivative of the same sign and smaller magnitude. The difference alternates signs at the $2d$ extrema and has two extra crossings in the matching interval, impossible by the degree bound. Thus on a circle sampled every $\pi/N$ the supremum is at most $\beta$ times the sampled maximum, by moving to the nearest node. The same holds for polynomials in $\cos u$ on $[0,\pi]$ by reflection.

The average of $|a+b|,|a-b|$ is $\max(|a|,|b|)$ and their difference in magnitude is $2\min(|a|,|b|)$. Thus at each sample one of $t,B_i$ has absolute value at least $0.8$, the other at most $\nu\epsilon/2$. Both are bounded there by $1.2\nu$.

Neither the large component nor its sign can change between successive nodes. For carrier one this follows from the circle bound above for $t,B_1$ of degrees at most $d$. For the others, write either polynomial as

```math
H(k)=P(x)+\sin k\,Q(x),\qquad \deg P\le d,\quad \deg Q\le d-1 .
```

Put $x=\cos u/r_i$ and $w=|\sin k|\ge\sqrt3/2$. If both orientations have sampled magnitude at most $M$, the two polynomials in $\cos u$ have suprema at most $\beta M$ and $2\beta M/\sqrt3$ respectively. Since $|w'|\le1/(2r_i^2 w)$, the derivative of $P\pm wQ$ in $u$ is bounded by $(1+2/\sqrt3+1/(6d))d\beta M$. Hence between adjacent nodes, including any inserted half-scale samples, the change is at most $5h\beta(1.2\nu)<0.35$. Switching components would cost more than $0.79$. The first carrier joins both orientations at $x=\pm1$. At $x=0$ all carriers share $t$ and $B_i=A$. This connects every arc to one common choice and sign $s$.

## 3 · A stable equation on the shared interval

Let $e=0$ if the large component is $t$ and $e=1$ if it is $B_i$. Define $D_i=s[(1-e)t+e B_i]$. Average $D_i$ at $x=\pm y/r_i$ over both signs of $\sin k$, counting coincident representatives with multiplicity. Call the result $C_i(y)$ and put $C=C_1$. These are even polynomials of degree at most $d$. At each sample every $D_i$ is within $\nu\epsilon$ of $C(y)$, because it equals the two-band mean magnitude times $(1+p^2)^{e/2}$. Also $|C(0)-1|\le\delta$.

At fixed $k$, affinity in $\gamma$ gives $D_3-3D_2+2D_1=0$. At $|x|=y/4$ this gives $C_3(y)-3C_2(y/2)+2C(y/4)=0$. Hence

```math
J(y)=C(y)-3C(y/2)+2C(y/4),\qquad \|J\|_{[-1,1]}\le b=4\beta\nu\epsilon .
```

Indeed the sample bound at $y_j$ is $4\nu\epsilon$, and the cosine mesh extends it by evenness. Since $J$ is even and vanishes at zero, applying Bernstein twice to $J(\sin u)$ gives $|J(y)|\le b\min(1,\pi^2d^2 y^2/8)$ using $|\arcsin y|\le\pi|y|/2$.

The inverse on nonconstant even powers is exact,

$$
C(y)-C(0)=\sum_{j\ge0}(2^{j+1}-1)J(y/2^j).
$$

On $y^n$ for even $n\ge2$ the forward multiplier is $(1-2^{-n})(1-2^{1-n})$, whose reciprocal is the displayed geometric sum. Put $z=\pi d|y|/(2\sqrt2)$. The sum of $2^{j+1}\min(1,z^2/4^j)$ is at most $6z$. For $z<1$ it equals $4z^2$. Otherwise split at $q=2^{\lfloor\log_2 z\rfloor}$ to get at most $4q+2z^2/q\le6z$. Thus

```math
\|C-C(0)\|_{[-1,1]}\le S=(3\pi/\sqrt2)d b <32d\epsilon
```

for positive $\epsilon$, with zero error at $\epsilon=0$.

## 4 · The cost outside the shared interval

Set $R_t=t-s(1-e)C(x)$ and $R_i=B_i-se C(r_i x)$. The band argument bounds $R_t$ on the first grid by $\epsilon$ and $R_i$ on their own grids by $\nu\epsilon$. Section 2 gives global bounds $\beta\epsilon,\beta\nu\epsilon$ for $R_t,R_1$. For the others it gives $(1+2/\sqrt3)\beta\nu\epsilon$ inside their sampled intervals. Adding $\delta+S$ proves the first claim by the triangle inequality. Only one component contains $C$.

For $|x|\ge1/2$ fix the target $a=\sin k$ and use the decomposition of $R_2$ in §2. The polynomial $P(y/2)+aQ(y/2)$ at the grid lies between the two sampled orientations since $|a|\le\sqrt3/2$. Its supremum on $[-1,1]$ is at most $\beta\nu\epsilon$. Outside, a degree $d$ polynomial bounded by one on this interval is bounded by $|T_d(y)|$. Otherwise subtract a multiple of $T_d$ matching the exterior value. Alternation at the $d+1$ extrema forces $d$ interior roots in addition to the exterior root. Thus $|R_2|\le\beta\nu\epsilon W$ everywhere, with $W=T_d(2)\ge7$ also covering the interior.

The same comparison gives $|J(2x)|\le bW$, so $|C(2x)-C(0)|\le bW+5S$ by the definition of $J$. Hence $B_2$ differs from $se C(0)$ by at most $5\beta\nu\epsilon W+5eS$. Use $B_3=3B_2-2B_1$ to avoid extrapolating to four. The total error is bounded by

$$
\delta+17S+\beta\epsilon[1+(15W+2)\nu],
$$

which gives the second claim.

## 5 · Why neither order can be improved in general

Both examples have $t=0$ and exact rest calibration. Each polynomial $A(x)=\sum_{j=0}^d a_j T_j(x)$ is realized by $G_{12}=\sum_j a_j e^{i(1-j)k}$ of degree at most $m$. Each $Z$ below has degree at most $m$. These are common Hermitian generators. The range assumption is on the derivative, with no independent norm bound outside the tested region.

**Inside.** Let $n=2\lfloor d/2\rfloor$. Truncate the cosine series of $|\cos u|$ at degree $n$ and subtract the value at $x=0$. Integrating the cosine coefficients gives

$$
P_n(x)=\frac4\pi\sum_{j=1}^{n/2}\frac{1-(-1)^j T_{2j}(x)}{4j^2-1}.
$$

The omitted tail telescopes in absolute bound to $4/[\pi(n+1)]$. Choose $A=1$, $Z=2\zeta P_n(x)/x$, $\zeta=\pi(n+1)\epsilon/32$, using polynomial continuation at zero. At $|x|=y/r_i$, $B_i$ is within $\epsilon/2$ of $1+\zeta y$. All common speeds pass for $d\epsilon\le0.1$. Yet at $y=1$ carrier one differs from the dynamic law by at least $(\pi(n+1)-4)\epsilon/(32\nu)$ and from one by more than $0.08$. The nearly allowed shape is a rounded absolute value, an even approximation to the forbidden linear term.

**Outside.** Choose

$$
K(x)=\frac{T_d(2x)-T_d(0)}{1+|T_d(0)|},\quad
\eta=\epsilon/6,\quad A=1-\eta K,\quad Z=2\eta K/x .
$$

Then $B_1=1$ and $B_2,B_3$ are $1+\eta K,1+3\eta K$. On the common range the last two only use $|x|\le1/2$ where $|K|\le1$, so all comparisons pass. At $x=1$ carrier three departs from the dynamic curve by $X=\epsilon K(1)/(2\sqrt5)$, proportional to $\epsilon T_d(2)$ with $T_d(2)=((2+\sqrt3)^d+(2-\sqrt3)^d)/2$. For a constant fit, carriers one and three at $x=1$ force error at least $\max(1-1/\nu,X-1+1/\sqrt5)\ge X/7$. With $m=9$ and $\epsilon=10^{-5}$ the dynamic departure is **0.293** despite passing every shared speed. A tight guarantee over the full range would need additional information, for example a carrier comparison covering the omitted speeds.
