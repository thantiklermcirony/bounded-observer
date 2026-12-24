# One internal mode can hide the failure of a fixed reference

[R85 overview](../README.md) · [Run the checks](../Checks.md)

[Replay](check.py) · [Output](results.txt)

An exchange measurement compares two reflected waves. Changing the triplet reference as well as the singlet changes what a positive boundary can achieve. **One internal mode and one constant contact hit both calibration points exactly, with no turn or extreme in the exchange curve.** A sequence with more modes can approximate the relative complex phase uniformly at every positive momentum. No member of this finite family reproduces the rapidity curve exactly.

The cost is explicit. Both channels now have free bulk motion. This gives up the inverse-square triplet used in the R84 recorder. The construction tests how much the observer can conclude from spin comparisons alone.

## A one-mode counterexample

Take $E=k^2$ and two free half-lines carrying the singlet and triplet channels respectively. Each free quadratic form starts with $\int|\psi'|^2$. With endpoint value $u=\psi(0)$, add $3|u|^2$ to the triplet. In the singlet add one complex state $z$ of norm squared $|z|^2$, with form

```math
|\sqrt{t}\,z-\sqrt g\,u|^2,\qquad t=905/422,\quad g=1771/422 .
```

Both forms are nonnegative. Varying $z$ gives $`(t-E)z=\sqrt{tg}\,u`$. The boundary derivative is $`g u-\sqrt{tg}\,z`$ in the singlet and $3u$ in the triplet. Thus in the convention $\psi'(0)=\beta(E)\psi(0)$,

$$
\beta_S=-\frac{g E}{t-E}, \qquad \beta_T=3 .
$$

With incoming wave $e^{-ikr}$ the reflection is $s=(k-i\beta)/(k+i\beta)$. At $E=t$ the singlet condition forces $u=0$ and $s_S=-1$, the smooth limit of the reflection. The unbounded contact coefficient causes no divergence in that reflection. Taking the ratio,

$$
q=\frac{s_S}{s_T}=\frac{F-i}{F+i},\qquad
F=\frac{E+\beta_S\beta_T}{k(\beta_S-\beta_T)}
=\frac{k(4408+422 k^2)}{2715+505 k^2}.
$$

The label exchange probability is $P=|s_S-s_T|^2/4=1/(1+F^2)$. Swapping the channel assignments conjugates $q$ and preserves $P$. This implements either orientation of the internal phase. It does not establish relativistic crossing for the total amplitudes.

Write $F=k(C+D/(L+k^2))$, where $C=422/505$, $L=2715/505$ and $D=4408/505-CL$. The derivative is at least $C-D/(8L)>0$ because $(L-E)/(L+E)^2$ takes its minimum at $E=3L$. Hence $P$ decreases smoothly from one to zero, even across the contact pole.

| Quantity | $k=1$ | $k=5/2$ |
|---|---:|---:|
| $F$ | $3/2$ | $3$ |
| Two-channel exchange | $4/13$ | $1/10$ |
| Rapidity target exchange | $4/13$ | $1/10$ |
| R84 constant contact with fixed reference | $4/13$ | $16/241$ |

The two parameters were chosen to match these points. For this example a phase-sensitive external reference would see the triplet slope $d\arg s_T/dk=6/(k^2+9)$, which is $0.6$ at the first node. The R84 fixed triplet has zero slope. No common phase affects the exchange probability at a fixed momentum.

**In this family the mode count is sharp.** With two nonnegative constant contacts, the relative phase at threshold tends to $-1$ only when exactly one coefficient is zero. The magnitude of $F$ is then proportional to $k$, which cannot fit the two points. This lower bound counts modes for free channels with ordinary finite Robin constants and no boundary inertia.

## A bound between calibrations

Set $H(k)=[3/(2\log 2)]\mathrm{asinh}(3k/4)$. Both $F$ and $H$ have first and second derivatives bounded in magnitude by 2 on the nonnegative axis. For $F$ use $C+D/L<2$ and $|F''|\le 6Dk/(L+k^2)^2\le 3D/L^{3/2}<2$. For $H$ differentiate directly and use $\log 2>2/3$. The function $p(v)=1/(1+v^2)$ has $|p'|\le1$, $|p''|\le2$. Thus the second derivative of $p(F)-p(H)$ is bounded by 20 in magnitude.

The script encloses the error by rational intervals at 4,097 evenly spaced points. It bounds square roots by integer squares and uses $`\mathrm{asinh}\, x=2\mathrm{atanh}(x/(1+\sqrt{1+x^2}))`$. The series has a positive geometric tail bound since the argument does not exceed $3/5$. Linear interpolation of a twice differentiable function with curvature bounded by 20 on a cell of width $h$ adds at most $20h^2/8$ to the larger absolute endpoint error. This follows by bounding the departure from the secant above and below with parabolas of curvature $20$ and $-20$.

$$
0.0010459 < \max_{0\le k\le5/2}|p(F(k))-p(H(k))| < 0.001047 .
$$

The fixed reference error at the second node alone is $1/10-16/241$, more than 32 times the upper bound. The bound applies to the specified momentum interval and the calibrated dimensionless scale. The one-mode fit degrades outside it.

## Any prescribed uniform accuracy with finite nonnegative contacts

Use dimensionless $x=k/m$ with $m>0$, $`H=A\mathrm{asinh}\, x`$ with any fixed $A>0$, and $Q(v)=(v-i)/(v+i)$. We construct a finite pair of passive contacts such that $\sup_{x\ge0}|q(x)-Q(H(x))|$ is arbitrarily small. This is an approximation of the relative phase only.

**First reduce the target to a positive average.** Draw $v$ uniformly on $[0,1]$ and $\theta$ independently and uniformly on $[0,\pi/2]$. Put $y=v\sin\theta$. Direct integration gives

```math
\frac{\mathrm{asinh}\, x}{x}
=\int_0^1\frac{dv}{\sqrt{1+x^2v^2}}
=\mathbb E\frac{1}{1+x^2y^2}.
```

For the inner angle integral substitute $\tan\theta$. Integrating $\min(1,y/\sin\theta)$ gives the cumulative weight $2[\arcsin y+y\mathrm{acosh}(1/y)]/\pi$ on $`0<y\le1`$.

**Discretize without losing the high-momentum limit.** For integer $n\ge2$, round $y$ down to the largest available node in $`\{0\}\cup\{\exp(-j/n):j=0,\ldots,2n^2\}`$. Use exact interval masses $w_j$ and omit nodes of zero mass. The resulting function is

$$
F_n(x)=A x\sum_j\frac{w_j}{1+x^2 y_j^2}
=x\left(a_0+\sum_{\ell=1}^r\frac{c_\ell}{x^2+b_\ell^2}\right)
$$

with all coefficients positive, including $a_0$ from the zero node. Rounding down guarantees $F_n\ge H$. For $x\le e^n$ each nonzero rounded node changes the integrand by a factor at most $e^{2/n}$. A value rounded to zero changes it by at most $1+e^{-2n}\le e^{2/n}$. On the remaining tail $H\ge An$. The identity

$$
|Q(F_n)-Q(H)|=\frac{2(F_n-H)}{\sqrt{1+F_n^2}\sqrt{1+H^2}}
$$

therefore bounds the error over **the entire axis** by $\max(e^{2/n}-1,2/(An))$, tending to zero. The first bound uses $2H/(1+H^2)\le1$. The second uses $F_n-H\le F_n$. This controls absolute exchange error as well since $`P=(1-\mathrm{Re}\,q)/2`$.

**Realize the rational answer with two channels.** Sort the distinct $b_\ell>0$. Along the imaginary axis set

$$
J(z)=F_n(iz)/i=a_0z+\sum_\ell\frac{c_\ell z}{b_\ell^2-z^2}.
$$

Every summand has positive derivative away from its poles. On the first positive interval $J$ rises from zero to infinity. On every subsequent interval it rises from negative to positive infinity, including the last by $a_0>0$. Thus $J=1$ has $r+1$ positive roots $u_j$, and $J=-1$ has $r$ positive roots $v_j$. Oddness supplies the remaining roots. These exhaust the degree $2r+1$ after clearing denominators. With $B_a(x)=(x-ia)/(x+ia)$,

$$
Q(F_n(x))=\frac{\prod_j B_{u_j}(x)}{\prod_j B_{v_j}(x)}.
$$

Indeed all poles and zeros agree and both sides tend to one. Assign one product to each channel. Conjugation exchanges the assignments.

**Each product is a nonnegative contact.** In units $m=1$ take $s=\prod_{j=1}^N B_{a_j}$ and $\delta(x)=\sum_j\arctan(a_j/x)$. Then $s=e^{-2i\delta}$ and $\beta=x\tan\delta$ is rational in $E=x^2$, with finite limit $\sum a_j$ at infinity. Its denominator in $E$ has degree at most $\lfloor N/2\rfloor$ by expanding $\prod_j(x+i a_j)$ and dividing its imaginary part times $x$ by its real part. The angle decreases strictly from $N\pi/2$ to zero. This gives exactly $\lfloor N/2\rfloor$ simple poles $t_j>0$ at the interior half-odd multiples of $\pi$. Their residues $`-\sqrt{t_j}/(d\delta/dE)_{t_j}`$ are positive. At zero, $\beta_0$ is zero for even $N$ and $1/\sum_j(1/a_j)$ for odd $N$. Partial fractions now give

$$
\beta(E)=\beta_0-\sum_j d_j\frac{E}{t_j-E},\qquad d_j>0 .
$$

Use the form $`\beta_0|u|^2+\sum_j|\sqrt{t_j}\,z_j-\sqrt{d_j}\,u|^2`$ on each contact, as in the first example. Scaling back to $k$ multiplies each factor parameter by $m$. The [numerical checks](results.txt) demonstrate the reconstruction for $n=3$ with nine modes per channel. The convergence argument above is analytic.

**What is left out.** A finite pair of rational contact functions gives a rational reflection ratio in $k$. If it equalled $Q(H)$ on an open interval, inversion would give a rational $H$ there. Its derivative squared would be $A^2/(m^2+k^2)$ as a rational identity, impossible because that function has simple complex poles. The approximation theorem does not imply convergence of the Hamiltonians or their time delays. The two-channel construction supplies neither spacetime locality nor a relativistic dispersion relation. It prevents a finite-precision match of internal phases alone from uniquely identifying the source of the rapidity dependence.

## A price visible to a clock

For the construction above the two products have $2n^2+1$ and $2n^2$ factors. Each factor has positive phase derivative $2a/(k^2+a^2)$ with integral $\pi$ over $k>0$. Their **combined integrated phase slope** is $(4n^2+1)\pi$. This price concerns the two actual reflections. A common delay cancels from their ratio.

Here is an independent qualitative argument that the price cannot all be moved out of the observed band. Suppose the relative complex phases of a sequence of pairs converge uniformly to $Q(H)$ on a nontrivial compact interval of positive momenta. For each channel, the minimum of $d\arg s/dk$ on **any fixed compact positive interval** must diverge. This includes the product construction and, more generally, rational passive reflections with the same phase reference.

1. For $\beta=\beta_0-d k^2-\sum c_j k^2/(t_j-k^2)$ with nonnegative coefficients and $t_j>0$, $w=\beta/k$ has nonpositive imaginary part in the upper half-plane. Indeed $2k/(t-k^2)=1/(\sqrt t-k)-1/(\sqrt t+k)$. Thus $s=(1-iw)/(1+iw)$ is holomorphic and bounded by one there. Its real-axis values have modulus one after removing any removable singularities. As a rational function it is a constant phase times a product $(k-z_j)/(k-\bar z_j)$ over its upper zeros. Reflection across the real axis pairs each zero with a pole and leaves no other factors.

2. From any subsequence, extract a further one on which both reflections converge locally uniformly inside the upper half-plane to holomorphic functions $S,T$. This follows by bounding derivatives on compact subsets using Cauchy's formula and taking successive convergent subsequences on expanding compact sets. Choose a small upper half-disk with its diameter inside the measured interval, small enough for $Q(H)$ to be holomorphic nearby. Apply the Cauchy integral to $s_S-Q(H)s_T$ on its boundary. The diameter contribution vanishes in the limit by the uniform fit. The semicircle contribution converges by bounded convergence, and defines a holomorphic function throughout the open disk. For points in the lower half it is zero because those points lie outside the original contour. Consequently it vanishes throughout the disk. On the upper half this proves $S=Q(H)T$.

3. If $T$ is not identically zero, $i(T+S)/(T-S)$ is meromorphic in the full upper half-plane and equals $H$ on an open set. Its derivative squared would have a simple pole at $im$, an impossibility for the square of a meromorphic function. Thus both limits vanish identically. Since this applies to every subsequence, each reflection tends locally uniformly to zero in the interior.

4. For a real $x$, let $`D(x)=d\arg s(x)/dx=\sum_j 2\mathrm{Im}\, z_j/|x-z_j|^2`$. At height $\eta>0$, multiplication of the squared factor moduli gives

```math
|s(x+i\eta)|^2
=\prod_j\left(1-\frac{4\eta\mathrm{Im}\, z_j}{|x+i\eta-\bar z_j|^2}\right)
\ge 1-2\eta D(x).
```

For every fixed $\eta>0$ the left side tends uniformly to zero on any compact set of $x$. Hence the limiting lower bound on the minimum slope is $1/(2\eta)$ for every such $\eta$. This proves divergence. For the chosen $E=k^2$ the corresponding energy derivative is $D(k)/(2k)$, also divergent on compact positive intervals.

This argument requires a band of complex relative-phase data and a sequence of errors tending to zero. It supplies no finite timing threshold by itself. The [timing study](../Delay/README.md) treats quantitative bounds.
