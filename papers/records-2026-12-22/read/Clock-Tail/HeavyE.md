[All studies](../../ORDER.md) · [Original source](../../collection/Clock-Tail/HeavyE.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Twelve radial modes bound the heavier reader's energy

[Guide](README.md) · [Flat design](../Autonomous-Reader/Price.md) · [Clock moment](Curvature.md) · [Integer calculation](../../collection/Clock-Tail/heavy_e.py) · [Results](../../collection/Clock-Tail/heavy_e.txt)

For the frozen positive-square design at $m=2/3$, the outgoing energy per squared signal amplitude satisfies
$$
\boxed{E_0>0.00261376.}
$$
This bound retains only the two probes and twelve radial sine modes for each. It applies to the original radial output bump of radius $1/4$ and to the unit point receiver at zero, each with its own inverse switch. The calculation bounds continuum solutions. It does not assume that a discretized evolution agrees with them.

## 1. Test the outgoing waves

Use unit plateau input in the flat calculation. Put $\beta=9/4$, $F_i=g_i\Psi$ for probe $i$, and let $C_i$ denote its wave with zero initial data. The forcing is supported inside radius one through time $1.5$, so at closure the probes vanish beyond radius $2.5$. Radial symmetry follows from the symmetric data and uniqueness of the switch and evolution. The variables $r C_i$ solve one-dimensional massive wave equations with sources $rF_i$ on $[0,3]$, with vanishing endpoint values through closure. Integration by parts gives $`\int r^2 C_{i,r}^2\,dr=\int|\partial_r(r C_i)|^2\,dr`$.

Write $p_k=k\pi/3$, $\omega_k=\sqrt{p_k^2+4/9}$ and $t_i=1/4,5/4$ respectively. Expanding in the orthonormal basis $\sqrt{2/3}\sin(p_k r)$ and solving each oscillator gives

```math
E_0\ge\frac{4\pi}{3}\sum_{i=1}^2\sum_{k=1}^{12}
\left|\int rF_i(t,r)\sin(p_kr)\cos(\omega_k(t-t_i))\,dr\,dt\right|^2 .
```

Indeed the energy uses the squared modulus with a complex exponential. Taking only its real part after rotation to $t_i$ gives this lower bound. All omitted energies are nonnegative.

## 2. Bound the two sources

Use the normalized target $f_i=\rho(r)w_i(t)$ in window $i$ and the switch estimates and notation of [Price, section 3](../Autonomous-Reader/Price.md). In particular $`|g|_1\le G=0.095`$, $f_i\le0.625$ and the first probe has no late source. Let $v$ denote the free gain-weighted backward massive tail. On the respective windows we use
$$
l_i f_i/v\le F_i\le1.005 f_i/v,\quad
(l_1,l_2)=(0.9968,0.9865),\qquad
|F_2|\le0.0089 f_1/v\quad\text{on window one}.
$$

Here is a derivation. A spherical mean of a function supported in the unit ball uses at most half the sphere for delay above one. Integrating delay times this fraction over a cross-window interval $[z,z+1/2]$ with $1/2\le z\le1$ gives at most $0.375$. The same-window integral is at most $0.125$. Hence the advanced massless weights $u_i$ are at most $0.078125$ on their own window and $0.235$ across windows. Their sum is at most $0.3125$ early and $0.078125$ late.

The correction $E_g$ in the inverse has induced sum norm at most $0.105G$ by $1.18(0.125\cdot0.3125+0.625\cdot0.078125)<0.105$ using the absolute massive propagator. Its first row entries have the sharper bound $0.012G$ since $u_1$ vanishes late. The Bessel estimate below gives $v>6.9$. Thus $`|g|_1\le f_i/(v-0.08)\le f_i/6.82`$. From $vg=f+\beta |g|^2u-E_g g$, the ratio of $g_i$ to $f_i/v$ lies between $1-e_iG/6.82$ and $`1+(0.105+\beta\,0.078125)G/6.82`$, with $e_1=0.012$, $e_2=0.105$. The early ratio of $|g_2|$ to $f_1/v$ is at most $`(0.105+\beta\,0.235)G/6.82`$, in particular $|g_2|<0.00082$ there.

The absolute retarded bound of Price gives $|\Psi|\le[1-0.75(\beta+1.23\cdot0.75)G^2]^{-1}<1.03$. During window one both $|C_i|$ are below $0.017$. During window two only $C_2$ enters the signal force, and its absolute bound is $1.23(1.03)(0.125G+0.625\cdot0.00082)<0.017$. The signal differs from one by at most $zG(0.017+1.03\beta G)$ with $z=0.125,0.5$ on the two windows by the same spherical cap estimate. Thus $\Psi$ is above $0.997,0.988$ respectively. Dropping the negative self term against the nonnegative massless kernel gives $\Psi\le1.001$. Multiplication proves the source bounds.

## 3. Enclose the massive tail

Put $z=(4/9)[(3-t)^2-r^2]$ and $B(z)=\sum_{j\ge0}(-z/4)^j/[j!(j+1)!]$. For the point design $v=12B(z)$. For the radial bump average the argument is shifted by $\Delta=(4/9)(2y\cdot Y-|Y|^2)$, where $|y|=r$ and $Y$ has the normalized output law. The radial density decreases, so $\mathbb E|Y|^2\le3(1/4)^2/5=0.0375$ by comparison with the uniform ball. By symmetry $\mathbb E\Delta=-(4/9)\mathbb E|Y|^2$ and $\mathbb E\Delta^2\le(4/9)^2(4/3+1/16)0.0375$. On the relevant interval $[0,4]$ the alternating series gives $-1/8\le B'\le0$ and $0\le B''\le1/96$. Taylor's formula therefore puts $v/12$ between $B(z)$ and $B(z)+0.0022$. Terms through degree five and six enclose $B$ from below and above. The lower polynomial at four, times twelve, exceeds $6.9$.

## 4. Reproduce the integral bounds

The [standard-library replay](../../collection/Clock-Tail/heavy_e.py) uses 240 subdivisions per unit for the slowly varying ratios in section 2. The tail increases with time and radius in the point formula, so the two opposite corners and the allowance in section 3 suffice. Split each trigonometric factor into positive and negative parts, enclosing the one-dimensional integrals of each against the taper on 200 subcells per cell. Multiply these four bounds with the appropriate sign to enclose each rectangle. For probe two subtract the absolute early contribution from the lower modulus. The radial profile is left unnormalized until the end, when the positive lower modulus is divided by an upper bound on the normalization.

The integer scale for enclosure is $10^{12}$. The step values at endpoints suffice by monotonicity on each subcell. In the lower half of the step use $1/(1+\exp d)$, enclosing the exponential by its positive series through degree 80 plus at most one more copy of its last upper term for $0\le d<32$. For $d\ge32$ the step is below $10^{-12}$. Reflect for the other half. The code verifies the bracket for $\pi$ using Machin's arctangent identity with alternating bounds.

For the trigonometric factors the left-endpoint rotation uses scale $10^{24}$. The increment is below $1/2000$. The degree-six Taylor error is below $10^{-24}$ and integer truncations cost less than $20$ units of this finer scale per rotation, including the complex product. The exact rotation preserves norm, so even $60000$ steps cost less than $2\times10^{-18}$ in amplitude. Truncating the frequency, including the integer square root, costs less than $10^{-10}$ in phase over the interval. The enclosure adds $10^{-9}$ plus $13/48000$ for variation across a subcell. Only the printed decimals use floating point.

The [log](../../collection/Clock-Tail/heavy_e.txt) gives the partial sums. Already six modes of each probe suffice for $E_0>0.00257$. The final comparison is an exact rational inequality.
