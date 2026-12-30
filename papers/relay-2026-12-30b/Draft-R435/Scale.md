# How many pointer spins keep the comparison ready?

**Daniel John Murray · Bounded Observer R435 · 30 December 2026 · Written proof for review**

[Guide](README.md) · [Smaller finite example](Small.md) · [Rate menus in R434](../Draft-R434/Menu.md) · [Exact checks](scale.py) · [Transcript](scale.txt)

One pointer spin supplies a signed contribution to the detector rate. With $m$ spins there can be $2^{m-1}$ different magnitudes. They share the same $m$ coefficients, so they can also approach a blind time together. This constraint determines the leading asymptotic cost.

## The result

Use dimensionless time $s$ and dimensionless coefficients. Take $b_0=3/2$, $b_i\ge0$ and $\sum_{i=1}^{m-1} b_i\le1/2$. With independent fair signs $\sigma_i$, set
$$
 x=b_0+\sum_{i=1}^{m-1}\sigma_i b_i,\qquad
 R(s)=\mathbb E\sin^4(2sx).
$$
Then $1\le x\le2$. Taking a uniform sign on the leading coefficient as well gives the same average because the function is even. Multiplicities count. $R$ quantifies the opportunity to reveal an error at the common inspection time. It need not be an extra observed event.

Let $`m_*(L)`$ be the minimum number of coefficients, including $b_0$, for $R(s)\ge 1/16$ throughout $[1,L]$. With natural logarithms,

```math
 \boxed{\displaystyle m_*(L)\sim\frac{2\log L}{\log\log L}\quad(L\longrightarrow\infty).}
```

The upper bound permits a common dyadic mesh of size at most $1/(800mL)$. This result counts spins for this signed-sum readiness criterion. It gives no lower bound on every possible detector, or on full resource costs such as control precision and readout.

## 1. An integer time that defeats a small pointer

Put $Q=\lceil9\sqrt m\rceil$. Divide the unit $m$-cube into $Q^m$ equal boxes. Two of the $Q^m+1$ vectors with coordinates $`\{2j b_i/\pi\}`$, $0\le j\le Q^m$, lie in the same box. Subtraction gives a positive integer $s\le Q^m$ with $2s b_i=\pi n_i+\delta_i$ and $|\delta_i|<\pi/Q$ for all $i$. Allowing an independent fair sign also on the leading term gives
$$
 R(s)\le\mathbb E\left(\sum_i\sigma_i\delta_i\right)^4
 =3\left(\sum_i\delta_i^2\right)^2-2\sum_i\delta_i^4
 \le\frac{3m^2\pi^4}{Q^4}<\frac1{16}.
$$
Only products with even powers of each sign survive. Consequently a successful window has

```math
 \log L<m\log Q\le \tfrac12m\log m+m\log 10 .
```

For every fixed $\epsilon>0$ this excludes $m\le(2-\epsilon)\log L/\log\log L$ for sufficiently large $L$.

## 2. Constructing a long window

By squaring the mean of $\sin^2$,
$$
 R(s)\ge\frac14(1-\Phi(s))^2,\qquad
 \Phi(s)=\mathbb E\cos(4sx)=\cos(6s)\prod_{i=1}^{m-1}\cos(4s b_i).
$$
It suffices to bound $|\Phi|$ below $1/2$. We use two groups of coefficients. Choose an integer $k\ge10$ with
$$
 (4L+1)(3/\sqrt{k})^k<1.
$$
Take $d=\lceil\log_2(2048 k)\rceil$ and $m=1+d+k$. The first group has $d$ coefficients $`b_i=0.49\,2^{-i}`$, $1\le i\le d$. The second has $k$ independent draws uniform on $[0,0.01/k]$ made once at design time. Their total with the first group is less than $1/2$ in every realization.

**Early times.** For $1\le s\le100k$ put $z=1.96s$. Repeated double angles give the first group's absolute product
$$
 \left|\frac{\sin z}{2^d\sin(z/2^d)}\right|
 \le\frac{|\sin z|}{z}\frac{600}{599}<0.48 .
$$
Indeed $z/2^d\le196/2048<0.1$, so $\sin(z/2^d)/(z/2^d)\ge599/600$. On $[1.96,\pi]$ the sinc function decreases, by differentiating its numerator after applying the quotient rule. Its value at $1.96$ is below $0.473$ by the alternating series through the $z^8$ term. Beyond $\pi$ the absolute ratio is at most $1/\pi$.

**Late times.** At fixed $s\ge100k$ each random phase $4s b_i$ is uniform on an interval of length $a=0.04s/k\ge4$. Reduce it modulo $\pi$ to $u_i\in[-\pi/2,\pi/2)$. The density is at most $1/\pi+1/a<7/12$ because each point has at most $a/\pi+1$ preimages. Independence is preserved. Since $\tan u\ge u$ on $[0,\pi/2)$, one has $|\cos u|\le e^{-u^2/2}$. An absolute product above $0.48$ in this group requires
$$
 \sum_{i=1}^k u_i^2 < 2\log(25/12)<3/2 .
$$
The chance of this is at most $(3/\sqrt{k})^k$. To see the constant, majorize the indicator of this ball by $`\exp(k/2-k\|u\|^2/3)`$ and integrate over all of $\mathbb R^k$. Multiplying the resulting Gaussian integral by the density bound gives
$$
 \left(\frac7{12}\sqrt{\frac{3\pi e}{k}}\right)^k
 < (3/\sqrt k)^k .
$$

Use grid points $100k+j/4$ in $[100k,L]$ with $j\ge0$ integer, if this interval exists. There are at most $4L+1$ points. The union bound gives a realization with absolute product at most $0.48$ at every such point. Only the random group's product needs interpolation. Its derivative has magnitude at most $4\sum_{\rm random} b_i\le0.04$, so each time is within $0.01$ in product value of the preceding grid point. All omitted cosine factors have modulus at most one. Thus $|\Phi(s)|\le0.49$ throughout the window.

For any fixed $\epsilon>0$, $k=\lceil(2+\epsilon)\log L/\log\log L\rceil$ satisfies the probability inequality eventually, since $k(\tfrac12\log k-\log3)/\log L\to1+\epsilon/2$. The extra $1+d$ terms are $O(\log k)$. This proves the matching upper bound.

**One further term.** Take the smallest admissible $k\ge10$. For large $L$ the previous integer fails, so
$$
 \log(4L+1)\ge (k-1)\big(\tfrac12\log(k-1)-\log3\big).
$$
Since $`m_*\le k+O(\log k)`$ and $`k\sim m_*`$ by the bounds just proved, this gives $`\log L\ge\tfrac12m_*\log m_*-O(m_*)`$. Together with Section 1 this says $`2\log L/m_*=\log m_*+O(1)`$. Substituting the leading equivalent inside the logarithm yields

```math
 m_*(L)=\frac{2\log L}{\log\log L-\log\log\log L+O(1)} .
```

## 3. Precision and one reproducible construction

Round each nonleading coefficient down to a multiple of $2^{-p}$ where $p=\lceil\log_2(800mL)\rceil$. This preserves the rate band. Telescoping the product bounds the change in $\Phi$ by $4Lm2^{-p}\le0.005$, giving the final guarantee
$$
 R(s)\ge(1-0.495)^2/4=10201/160000>1/16.
$$
On a common mesh every signed sum is a multiple of $2^{-p}$, so $s=\pi 2^{p-1}$ is an exact blind time. The asymptotic count of spins assumes increasing precision.

[The script](scale.py) certifies one instance at $L=65535$ with $k=25$, $d=16$ and $m=42$. The last 25 coefficients use the displayed integer list divided by $D=2^{24}$ and are unchanged by the final $p=32$ rounding. This deliberately follows the asymptotic construction. [Small](Small.md) handles this finite interval with fewer spins.

For clarity, at grid time $s=j/4$ a last-group phase is $jc_i/D$. It is below 105, so a closest multiple of $\pi$ has index at most 40. From $3.14<\pi<22/7$ its distance to $\pi\mathbb Z$ is at least its distance to $(22/7)\mathbb Z$ minus $40/350=4/35$. If $r_i$ is the distance of $7jc_i$ to $22D\mathbb Z$, this gives the lower bound
$$
 2^{-16}\max\left(0,\left\lfloor\frac{5r_i-4D}{35\cdot256}\right\rfloor\right).
$$
Integer arithmetic verifies that the squared lower distances sum to at least $3/2$ at every late grid point. The same derivative and early-time arguments then cover the continuum. The numerical checks concern the designed mathematical model. Physical coupling errors require their own budget.
