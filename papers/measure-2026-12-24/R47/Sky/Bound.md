# Two moments of a quantum source during expansion

**R47 · Analytic bound for [the model](Model.md)**  
[Arithmetic check](check.py) · [Small matrix test](virial.py) · [Distance response](Distance.md)

Use the positive expanding generator and the initial state of that model. Set $y=e^{-\alpha}$, $1\le y\le Y=10600$, $E=P^2$, and $D=d\mu^2$. Here $V$ denotes the multiplication operator $2\mu^2(1-\cos\phi)$. Write physical volume as $V_{\rm phys}$. Put
$$
 A=p^2+V,\quad R=(A+D+q/s)^{1/2},\quad
 h=\mu/E\le10^{-36},\quad z=P/\mu=r y^3\le1.
$$
Here $z$ is a scale ratio. The positive offset obeys $D<3E$. Primes mean partial derivatives in increasing $\alpha$ except on states and expectations. The state obeys $i\psi'=R\psi$. Estimates run from the present backwards. Work in any sector $1\le q\le s$.

**Claim.** For $k=1,2$,
$$
 \left|y^{3k}\langle A^k\rangle/E^k-1\right|<3\cdot10^{-15}.
$$
The packet can rotate and shear many times. No bound on its distance to a fixed oscillator eigenfunction is needed.

## 1. Domains and evolution

On the circle the coefficients and all their derivatives are bounded on this compact interval at fixed parameters. The positive elliptic operator $R^2$ has domain $H^2$. Its square root has domain $H^1$ by the energy form. Integration by parts gives
$$
 A=(\partial_\phi+\mu\sin\phi)^\dagger(\partial_\phi+\mu\sin\phi)
 +\mu +\mu^2(1-\cos\phi)^2-\mu(1-\cos\phi)
 \ge\mu-\tfrac14\ge3\mu/4
$$
since $\mu\ge1$. For two such roots $T,S$ with common second order part in their squares,

```math
 T-S=\int_0^\infty e^{-tT}(T^2-S^2)e^{-tS}\,dt .
```

Differentiate $e^{-tT}(T-S)e^{-tS}$ on smooth vectors and use the positive gaps. The difference of squares is a smooth multiplier. The graph norm of $(1+T)^j$ is uniformly equivalent to $H^j$ for each fixed integer $j$. For even powers solve for $p^2$ and induct. For odd powers use the first order form as well. Thus the semigroups are bounded on $H^j$ with exponential decay at infinity. The integral bounds the difference of roots on each $H^j$, tending to zero in operator norm as the two times approach.

Take $S=(p^2+1)^{1/2}$ as fixed reference. The interaction picture has a bounded strongly continuous perturbation on each $H^j$. Iterated integration gives the propagator there, unitary on $L^2$ by self-adjointness. Applying the difference formula to neighbouring times gives

```math
 R'=\int_0^\infty e^{-tR}\,6(V+D)\,e^{-tR}\,dt .
```

The semigroups converge strongly under these bounded changes of generator by the integrated difference formula for exponentials. This justifies the limit under the integral. Integrate the identities below first on smooth data, then extend to $H^4$ by density. The highest endpoint norm used is $`\|A^2\psi\|`$. No joint diagonalization at different times is used.

## 2. Bounds throughout the interval

Write $\psi_0=e^{iP\phi} f$ with the normalized real envelope of the model. Its first three derivatives vanish at the ends of its support, so its fourth weak derivative is square integrable. For $1\le j\le4$,

```math
 \|\partial_\phi^j f\|\le4(7/\sigma)^j .
```

Expand the fourth power of the cosine. Absolute coefficients sum to one and frequencies are at most $2\pi/\sigma$. On the core $|\phi|\le\sigma/3$ the unnormalized envelope is at least $9/16$. The length ratio of support to core is three. Since $P\sigma\ge10^{26}$, the binomial expansion gives $`\|(p^j-P^j)\psi_0\|/P^j<10^{-23}`$ for $j=1,2,4$. On the support $V\le\mu_0^2\sigma^2=10^{-20}E$. Consequently

```math
 \|(A-E)\psi_0\|\le2\cdot10^{-20}E,\qquad
 \|A^2\psi_0\|\le1.01E^2 .
```

For the second estimate expand $p^4+2Vp^2+[p^2,V]+V^2$ and bound the commutator by $`2\mu_0^2+4\mu_0^2\sigma\|p\psi_0\|`$. The first estimate puts both normalized moments within $10^{-18}$ of one.

At any time integration by parts gives

```math
 \|A\xi\|^2=\|p^2\xi\|^2+\|V\xi\|^2+
 2\|\sqrt V p\xi\|^2-\langle\xi,\partial_\phi^2 V\,\xi\rangle .
```

Thus $`\|V\xi\|`$ and $`\|\sqrt V p\xi\|`$ are each at most $`\|A\xi\|+2\mu\|\xi\|`$. Also $`\mathrm{Re}\,\langle A\xi,V\xi\rangle\ge-\mu^2\|\xi\|^2`$. With $`J=\{p,\sin\phi\}/2`$ and braces denoting the sum of the two orders, $|\sin\phi|\le\sqrt V/\mu$ gives $`\|J\xi\|\le\|A\xi\|/\mu+3\|\xi\|`$.

At each instant $[A,R]=0$ and $A'=6V$, so

```math
 (\|A\psi\|^2)'=12\mathrm{Re}\,\langle A\psi,V\psi\rangle\ge-12\mu^2 .
```

Integrating backwards, $`\int\mu^2\,d\alpha\le\mu_0^2/6`$ over the interval. This gives $`\|A\psi\|\le2E`$ and

```math
 \|[A,V]\psi\|\le2\mu^2+4\mu\|\sqrt V p\psi\|\le16\mu E .
```

Let $`Z=\|A^2\psi\|`$. By $AV+VA=2VA+[A,V]$,

```math
 (Z^2)'=12\mathrm{Re}\,\langle A^2\psi,(AV+VA)\psi\rangle
 \ge-24\mu^2\|A\psi\|^2-192 Z\mu E .
```

While $Z\le2E^2$, the backward increase in $Z^2/E^4$ is at most $16h_0^2+128h_0$, with $h_0=\mu_0/E$, using $`\int\mu\,d\alpha\le\mu_0/3`$. This plus $1.01^2$ is strictly below four. Continuity excludes a first crossing.

## 3. The correction for a square root

Define $L=RJ+JR$. The inner factors of $R$ cancel in the commutator,
$$
 i[R,L]=i[R^2,J]=2(A-2V)+W,\qquad
 W=-p V p/\mu^2+\tfrac12\cos\phi+V^2/(2\mu^2).
$$
In detail, $`i[p^2,J]=2p\cos\phi\,p+\cos\phi/2`$ and $i[V,J]=-2\mu^2\sin^2\phi$. This identity is why the proof works with a time-dependent square root. Only its explicit derivative remains to be bounded.

Here are upper bounds. The second column is a chosen scale, the others are bounds after dividing by the indicated factors.

| $\xi$ | $d_\xi$ | $`\|\xi\|/d_\xi`$ | $`\|A\xi\|/(E d_\xi)`$ | $`\|R^2\xi\|/(E d_\xi)`$ | $`\|R\xi\|/(P d_\xi)`$ | $`\|J\xi\|/(E d_\xi/\mu)`$ |
|---|---:|---:|---:|---:|---:|---:|
| $\psi$ | 1 | 1 | 2 | 6 | 3 | 3 |
| $A\psi$ | $E$ | 2 | 2 | 10 | 5 | 3 |
| $V\psi$ | $E$ | 3 | 3 | 15 | 7 | 4 |

For the last row use $AV\psi=VA\psi+[A,V]\psi$. The $R$ column follows by Cauchy–Schwarz. The gap and the graph estimate give $`\|(V+D)v\|\le5\|R^2v\|`$, since $1+8/3+1<5$. Split the derivative integral at $1/P$, using $`\|R^2e^{-tR}\|\le t^{-2}`$ on the tail. Then

```math
 \|R'\xi\|\le30(\|R^2\xi\|/P+P\|\xi\|).
```

This gives factors 210 and 360 in units $P d_\xi$ for the first two rows.

By pairing factors on opposite sides of the inner product,

```math
 \begin{aligned}
 |\langle\xi,L\psi\rangle|/(E d_\xi z)&\le 18,\ 24,\ 33,\\
 |\langle\xi,L'\psi\rangle|/(E d_\xi z)&\le 1260,\ 1710,\\
 |\langle\xi,W\psi\rangle|/(E d_\xi z^2)&\le20,\ 30 .
 \end{aligned}
```

The latter two lists use only the first two rows. For example the second bound on $L'$ is $360\cdot3+3\cdot210$. For $W$ each of $`\|V\xi\|,\|\sqrt V p\xi\|`$ is at most $3Ed_\xi$ in these two rows, and $E z^2=h^{-2}\ge1$ controls the cosine.

## 4. The two corrected moments

Set

```math
 b_1=\langle A+\tfrac32 L\rangle,\qquad
 b_2=\langle A^2+\tfrac32\{A,L\}\rangle .
```

Using the generator commutator in addition to explicit derivatives gives

```math
 \begin{aligned}
 b_1'-3 b_1 &=\tfrac32\langle W+L'-3L\rangle,\\
 b_2'-6 b_2 &=\tfrac32\langle\{A,W+L'-6L\}+6\{V,L\}\rangle .
 \end{aligned}
```

Thus $|b_k-\langle A^k\rangle|\le72 E^k z$ and $|b_k'-3k b_k|\le7000 E^k z$. Integrate the derivative of $y^{3k}b_k/E^k$ in $\log y$ and include the two endpoint corrections. The absolute error from one for the desired moment is bounded by
$$
 10^{-18}+72r(1+Y^{3k+3})+\frac{7000rY^{3k+3}}{3k+3}<3\cdot10^{-15}.
$$

The mean square of $A/(E/y^3)-1$ is therefore below $9\cdot10^{-15}$. Set $`R_*^2=E/y^3+D`$. Adding $q/s\le1$ and dividing by $`R_*^2`$ gives $`\|[(R/R_*)^2-1]\psi\|<10^{-7}`$. For a nonnegative scalar $u$, $|\sqrt u-1|\le |u-1|$. Consequently the relative rms error of $H_{\rm red}=R/(12K V_{\rm phys})$ about $`H_*=\sqrt{A_0+C y^3}`$ is below $10^{-7}$, which also implies the looser $2\cdot10^{-7}$ used for the detector. Orthogonality extends the estimate to superpositions with the same prepared packet in every relative sector. The proof gives a background scaling for that preparation. It leaves the choice of potential, measurement process and formation of the packet open.
