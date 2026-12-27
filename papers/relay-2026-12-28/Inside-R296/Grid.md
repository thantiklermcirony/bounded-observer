# What changes when the clock is inside the room?

Daniel John Murray · Bounded Observer · R296 · 27 December 2026 UTC

[Guide](README.md) · [Comparison](Clock.md) · [Calculations](grid.py) · [Results](grid.txt)

The observer sees a clock label and a return bit together. The joint state is stationary. Label zero identifies the preparation. Labels $2,3,4,6$ replace the four delays in R295. What does it cost to do this with finitely many equally spaced clock energies?

**The exact four-return minimum is strictly higher for every finite clock in this family.** Its excess is at most of order the inverse square of the number of clock levels. The approach need not be monotone. A 140-level clock gets closer than a 144-level clock. There is also a test where eight levels already suffice.

A different obstruction appears if we increase the system bandwidth until all four returns can vanish. The continuum threshold cannot be attained by any finite equidistant clock. For the clock family below, rounding that threshold up to the next allowed width is exactly sufficient for a set of clock sizes of natural density one. All sufficiently large sizes need at most one further step.

## 1. A stationary joint table

Take an integer $K\ge2$, clock dimension $D=4K$ and energy step $h=\pi/K$ in dimensionless units. Write $H_C|n\rangle=hn|n\rangle$ for $n=0,\ldots,D-1$. The system generator is $H$. Assume the sum $H_C+H$ with identity factors understood, no interaction term, and a joint state in one fixed total-energy sector $q$. Read the clock in the orthonormal Fourier basis

```math
|l\rangle_C=\frac1{\sqrt D}\sum_{n=0}^{D-1}
 e^{-2\pi i n l/D}|n\rangle_C,\qquad 0\le l<D.
```

The clock ket advances one label under the half-unit translation. Two clicks define the unit in which we compare widths. These assumptions specify the spacing, period and orientation of the clock. They are additional structure.

For a pure sector state write

$$
|\Psi\rangle=\sum_n |n\rangle_C|\psi_n\rangle,\qquad
H|\psi_n\rangle=(q-hn)|\psi_n\rangle .
$$

The nonzero vectors $|\psi_n\rangle$ are mutually orthogonal. With $|\psi\rangle=\sum_n|\psi_n\rangle$ we have

```math
{}_C\langle l|\Psi\rangle
=D^{-1/2} e^{iql/2}e^{-ilH/2}|\psi\rangle .
```

Every label has probability $1/D$. The same conditional evolution holds for a mixed state by taking mixtures in the sector. Let $\rho$ be the system state conditioned on zero, and require $P\rho P=\rho$ for a common orthogonal return projector $P$. Conditional on $l$, the probability of return is

```math
p_{l/2}=\mathrm{Tr}\!\left(Pe^{-ilH/2}\rho e^{ilH/2}\right).
```

These probabilities can be read from one stationary table. If invariant effects are needed, compress the joint effects $|l\rangle\langle l|\otimes P$ and $|l\rangle\langle l|\otimes(I-P)$ to the sector. They sum to its identity and are invariant there. The setup supposes access to those effects and fresh copies for repeated statistics. It does not use a first measurement that starts an evolving system or a second intervention timed by another clock. In particular, it gives no winding count across multiple periods.

**Sampling the four labels.** The weighted bound below concerns conditional probabilities. With an ordinary label readout, retain label $l$ with probability $w_l/\max_j w_j$ and discard all other labels, taking $w_l=0$ outside the schedule. The retained fraction is $1/(D\max_j w_j)$. Alternatively use the sector effects $D w_l \Pi (|l\rangle\langle l|\otimes F)\Pi$ for $F=P,I-P$, where $\Pi$ projects onto the total sector. Each pair sums to $w_l\Pi$ by uniformity for every sector state. This realizes the weighted law directly given access to that joint measurement.

This uses the conditional construction in [R189, A working relational clock](https://github.com/thantiklermcirony/bounded-observer/blob/e7bde25d3a1c12d7f879b53a19da8494da3028f5/papers/relay-2026-12-25/Inside-R189/Static.md). For the treatment of periodicity and covariant observables see [Relational Dynamics with Periodic Clocks](https://arxiv.org/abs/2409.06479).

## 2. The allowed spectra

Let $B$ denote the width of the occupied system energies. Only differences of energies matter. In the sector, all such differences are multiples of $h$. When $B\le2\pi$, subtract an origin placing the lowest occupied energy at $-\pi$. All energies then belong to

$$
E_j=jh,\qquad -K\le j\le K.
$$

The shift can leave unused grid points. The convention also handles a narrower interval or a spectrum that originally lay halfway between two centered nodes.

Conversely every probability distribution $w_j$ on this grid is physically available in the model. Give the system the energies $E_j$ and pair them with clock indices $n=2K-j$. Use amplitudes $\sqrt{w_j}$ in the total sector $q=2\pi$. All indices fit. Conditional on zero the state is the ray with those amplitudes. Use its own projector as $P$.

For any allowed state, let $E$ have its occupied spectral law. For $r=1,3/2,2,3$,

$$
m_r=\mathbb E\cos(rE),\qquad
|m_r|\le |\mathrm{Tr}(\rho e^{-irH})|\le\sqrt{p_r}.
$$

The last inequality follows by Hilbert–Schmidt Cauchy–Schwarz on $\sqrt\rho$ and $P e^{-irH}\sqrt\rho$. The pure construction above, with weights symmetric in $E$, gives $p_r=m_r^2$. Thus a spectral bound on the real parts and a symmetric grid construction suffice even though the original preparation and projector can have higher rank.

## 3. The finite formula

Write $t$ for a cap on the three integer **amplitudes**, so $p_1,p_2,p_3\le t^2$. For $K\ge3$ set

$$
u=\cos E,\qquad y=\sqrt{(1+u)/2},\qquad
f(u)=(2u-1)y,\qquad
s(u)=\frac3{4y}+\frac1{4(1+y)} .
$$

The quantity $f$ is $\cos(3E/2)$ on $[-\pi,\pi]$. Define $S_K$ by linear interpolation of $s$ at the **interior** grid nodes $\cos(j\pi/K)$, $`1\le j<K`$. We need it only on $0\le v\le1/8$, which these nodes bracket. Put

$$
v=\frac{t}{1-t},\qquad
F_K(t)=\frac{1+t-(1-t)S_K(v)}{2}.
$$

For $K=2$ use the separate formula

$$
F_2(t)=\frac{1+3t-\sqrt2(1-t)}4 .
$$

The exact conditional answer for $0\le t\le1/9$ is

$$
\min p_{3/2}=\big[\max(0,-F_K(t))\big]^2 .
$$

It stays zero for larger caps. The sharp four-return result is

```math
\min\max_{r\in\{1,3/2,2,3\}}p_r=t_K^2,\qquad F_K(t_K)=-t_K .
```

The first cap amplitude permitting $p_{3/2}=0$ is denoted by $z_K$ and satisfies $F_K(z_K)=0$. For $K\ge3$, the two roots in the $v$ coordinate are simply the intersections of $S_K$ with $1+4v$ and $1+2v$, respectively. Convert back by $t=v/(1+v)$. For $K=2$,

$$
t_2=\frac{\sqrt2-1}{7+\sqrt2},\qquad
z_2=\frac{\sqrt2-1}{3+\sqrt2}.
$$

| Clock levels $4K$ | Minimum largest return $t_K^2$ | First zero cap $z_K$ | Minimum $p_{3/2}$ with zero integer returns |
| --- | --- | --- | --- |
| 8 | 0.0024233803 | 0.0938363214 | 0.0107233047 |
| 12 | 0.0044444444 | 0.1111111111 | 0.0277777778 |
| 16 | 0.0020426978 | 0.0801995844 | 0.0107233047 |
| 140 | 0.0019017355 | 0.0759141842 | 0.0108093964 |
| 144 | 0.0019137212 | 0.0757442237 | 0.0107233047 |
| Continuum | 0.0019013408 | 0.0756917572 | 0.0107233047 |

### Why the line between neighboring nodes is optimal

For $`-1<u<1`$ direct simplification gives

$$
f(u)=\frac{1+u}{2}-(1-u^2)s(u).
$$

The function $s$ is strictly decreasing and strictly convex. Each term is decreasing convex in $y$, and $y$ is increasing concave in $u$. Take two adjacent interior nodes $`a<b`$ bracketing $v$, using either neighboring interval at a grid point. Write $L(u)=c+du$ for their secant. Then $d<0$ and $c>0$ since $L(v)>0$ and $v\ge0$. By convexity this line is below $s$ outside $(a,b)$. No grid point lies inside that open interval. Thus on the whole allowed grid

$$
f(u)\le Q(u)=\frac{1+u}{2}-(1-u^2)L(u).
$$

At $u=-1,1$ this follows by direct evaluation without using $s(-1)$. Equality holds just at $-1,a,b,1$. Using $T_j(\cos E)=\cos(jE)$ gives

$$
Q=(1-c)/2+(1/2-d/4)T_1+(c/2)T_2+(d/4)T_3 .
$$

The three nonconstant coefficients have signs $+,+,-$. Consequently $m_{3/2}\le\mathbb E Q\le F_K(t)$, with the second bound attained by $(m_1,m_2,m_3)=(t,t,-t)$.

To attain both bounds, let $\rho_a=(b-v)/(b-a)$ and $\rho_b=1-\rho_a$. These are scalar barycentric weights. Put

$$
w_i=\frac{(1-t)\rho_i}{2(1-i^2)}\quad(i=a,b),\qquad
w_{\pm1}=\frac{1\pm t-\sum_{i=a,b}(1\pm i)w_i}{2}.
$$

The endpoint formulas enforce total mass one and first moment $t$. Also

$$
\mathbb E(1-u^2)=(1-t)/2,\qquad
\mathbb E[u(1-u^2)]=t/2,
$$

giving the required second and third Chebyshev moments. Split the mass of each node $u<1$ equally between energies $\pm\arccos u$ and put the remaining mass at zero.

Here is a check of positivity including the smallest grids. For $K\ge9$, $|a|,|b|\le1/8+\pi/K<1/2$. For $K=3,5,6,7,8$ direct inspection gives $|a|,|b|\le1/2$. Thus $\sum_i\rho_i/(1+i)\le2$ and $\sum_i\rho_i/(1-i)\le2$. In the first inequality equality would require $v=-1/2$, and in the second $v=1/2$. Both are excluded. Substitution gives positive endpoint masses. For $K=4$ use $a=0,b=1/\sqrt2$. The first sum is at most one and the second is $1+v/(1-b)<2+4v$, again sufficient.

For $K=2$ only $-1,0,1$ occur. Here $m_3=m_1$ and $m_{3/2}=(1+m_2+2m_1)/4-(1-m_2)/(2\sqrt2)$. The maximum is $F_2(t)$, with weights $(1-t)/4,(1-t)/2,(1+3t)/4$ in that node order.

### Where the two crossings occur

For $K\ge3$, $S_K$ is decreasing and $S_K(0)\ge s(0)>1$. Except for $K=4$, the nodes bracketing $1/8$ lie in $[-1/2,1/2]$. The secant joining the endpoints of that larger interval is $4/3-2v/3$. It bounds $S_K$ from above on the smaller interval, giving $S_K(1/8)\le5/4$. For $K=4$, $S_K(1/8)\le s(0)<5/4$. These facts and the direct $K=2$ formula give unique crossings $`0<t_K<z_K\le1/9`$.

The signed ceiling is negative up to $z_K$. Until then the symmetric witness attains the corresponding probability floor. For larger caps retain the witness at $z_K$. If all four probabilities were strictly less than $t_K^2$, applying the conditional bound at their greatest square root would give a contradiction. The witness at $t_K$ attains all four simultaneously.

One can also pool the four tests. For $K\ge3$ evaluate the secant at the minimax crossing, and normalize $(1/2-d/4,1,c/2,-d/4)$ to a probability vector in the order $1,3/2,2,3$. The majorant gives a weighted mean of $\sqrt{p_r}$ at least $t_K$. Squaring and using convexity proves the same guarantee $t_K^2$ for the weighted mean of the probabilities. For $K=2$, the equivalent weights before normalization are $(1/4,1,1/4+1/(2\sqrt2),1/4)$ since $m_1=m_3$. The simultaneous witness precludes a stronger guarantee from a different pooling.

## 4. Why the continuum optimum is missed

If every energy in $[-\pi,\pi]$ is available, replace the secant by the tangent to $s$ at $v$. It lies below $s$ everywhere. The same construction now uses just one interior node $v$ with mass $(1-t)/(2(1-v^2))$. The two endpoint weights are $(1-t^2)/4$ at $-1$ and $(1-5t^2)/(4(1-2t))$ at $1$. Substitution gives R295's continuum formula,

$$
F(t)=\frac{1-5t^2+\sqrt2(1-t)^{3/2}(3t-1)}{4(1-2t)} .
$$

At any cap where this is strictly negative, the continuum minimum is attained on the finite grid exactly when $v$ is a node. Indeed strict tangency forces the occupied cosines to be $-1,v,1$ and their weights are fixed by the moments. In particular zero integer returns have the continuum floor precisely for even $K$, including $K=2$.

At the continuum minimax crossing $v_0$ and the first zero crossing $v_z$, the equations are $s(v_0)=1+4v_0$ and $s(v_z)=1+2v_z$. Both require all three cosine nodes. The real parts saturate the magnitude bounds at all four times. The sine moment at time one balances the two interior signs and the sine moment at $3/2$ then balances the endpoints. Thus in each case all five energies $0,\pm\arccos v,\pm\pi$ must occur after centering.

Any equidistant energy ladder containing these five energies requires $\arccos v/\pi$ rational, even if the unit of delay can be chosen freely. Then $x=2v$ is a root of unity plus its inverse, an algebraic integer whose conjugates are all real and in $[-2,2]$. Neither crossing permits that.

* At $v_0$, the equation reduces to $1-5x-2x^2=4x\sqrt{x+2}$. Squaring and dropping the nonzero factor $x+1$ gives $4x^3-11x+1=0$. This primitive cubic has no rational root and is not monic, ruling out an algebraic integer.
* At $v_z$, squaring $1-3x-x^2=2x\sqrt{x+2}$ gives $x^4+2x^3-x^2-6x+1=0$. There is no rational root. In a monic integral quadratic factorization the two constants would both be $1$ or both $-1$, forcing the linear coefficient to be $\pm2$. Thus the quartic is irreducible. It has no negative root. At $x=-w$ with $0\le w\le3$ its value is $w^2(w-1)^2+2w(3-w)+1>0$, and for $w\ge3$ positivity is immediate from $w^2(w^2-2w-1)+6w+1$. Descartes' sign rule permits at most two positive roots, leaving a nonreal conjugate.

It follows that $t_K>t_0=v_0/(1+v_0)$ and $z_K>v_z/(1+v_z)$ for every finite clock in this family. For $K\ge3$ the new intersection lies in the same grid interval as the corresponding continuum crossing, since the endpoints of the two graphs being interpolated agree there. For the minimax crossing the displacement in $v$ is exactly

$$
\frac{S_K(v_0)-s(v_0)}{4-d}.
$$

The numerator equals $s''(\xi)(v_0-a)(b-v_0)/2$ for some $\xi$ between the nodes. The derivatives are bounded on the relevant interior intervals and $b-a\le\pi/K$. This proves the stated $O(K^{-2})$ excess. It also explains why a nearly aligned smaller clock can win.

## 5. The wider spectrum that permits four zeros

Let $`B_*`$ be the least unrestricted occupied width for four exact zeros. The needed facts from R295's width certificate are summarized here to separate the continuum theorem from the arithmetic added by the clock.

For width below $4\pi$, center the spectrum and write $x=\cos(E/2)$. Zero returns imply zero expectations of $T_2,T_3,T_4,T_6$, hence

$$
\mathbb E x^2=1/2,\qquad \mathbb E x^4=3/8,\qquad
\mathbb E x^6=5/16,\qquad \mathbb E(4x^3-3x)=0.
$$

At the threshold the nodes are $\ell,b,1$, where

```math
64\ell^6+96\ell^5-32\ell^4-72\ell^3+10\ell+1=0,
\qquad -0.109<\ell<-0.108,\qquad
b^2=\frac{1-2\ell^2}{2(1-4\ell^2)},\quad 0.715<b<0.717.
```

Indeed the expectation of $(x^2-\ell^2)(x^2-b^2)(x^2-1)$ gives the displayed relation for $b^2$. Set $a=\ell^2$, $d=b^2$. Interpolating the first two even moments gives

$$
w_\ell=\frac{4d-1}{8(d-a)(1-a)},\qquad
w_b=\frac{1-4a}{8(d-a)(1-d)},\qquad w_1=1-w_\ell-w_b .
$$

They are positive. The last odd moment gives the stated sextic after elimination of $b$ with its positive sign. For the converse, the R295 certificate is a nonnegative polynomial $(x-\ell)(1-x)(x-b)^2$ times a strictly positive quadratic on $[\ell,1]$. Its odd part is $-T_3$ and its even part has degree at most six. It has zero expectation under the three displayed weights, so the moment equations force zero expectation under every candidate measure on this interval. This confines the measure to those same three nodes. See the linked certificate for the explicit quadratic and sign verification.

The occupied energies are therefore $0,\pm2\arccos\ell,\pm2\arccos b$ at equality, with both signs required. Indeed the two sine equations at one and two have determinant $2\sin v\sin w(\cos w-\cos v)\ne0$ for $v=2\arccos\ell,w=2\arccos b$. Thus

```math
B_*=4\arccos\ell\simeq2.138617650634\,\pi .
```

### No equidistant ladder attains this width

Put $z=2\ell$ and $y=z^2+z$. The sextic becomes $G(y)=y^3-5y^2+5y+1=0$. The cubic is irreducible by the rational root test. In the cubic field the norm of $1+4y$ is $-64G(-1/4)=37$, so it cannot be a square. The quadratic $z^2+z-y=0$ doubles the degree and the sextic in $z$ is irreducible.

The cubic has a root between two and four. Taking the negative quadratic root above it gives a conjugate $z'<-2$. In particular $`B_*/\pi`$ is irrational by the root-of-unity argument. More strongly, if the two positive occupied energies were commensurate, there would be positive integers $m,n$ with $T_n(\ell)=T_m(b)$. Extend the embedding carrying $2\ell$ to $z'$ to the field also containing $b$. Since $\ell'=z'/2<-1$, the formula for $b^2$ gives $0<(b')^2<1$. The left side then has absolute value greater than one and the right side has absolute value at most one. This is impossible. Changing the delay calibration cannot fit this threshold spectrum on an equidistant ladder.

### The exact rounding rule for almost all sizes

Let $B_K$ be the least occupied width giving four exact zeros with our $4K$ clock levels. Such a width exists. Equal mass on the full ladder gives a vanishing Fourier sum at all four nonzero labels. Every attainable width is an integral number of steps. In particular

```math
h\lceil B_*/h\rceil\le B_K .
```

We prove that for all sufficiently large $K$,

```math
B_K\le h\left\lceil B_*/h+2\sqrt h\right\rceil .
```

This is an existence bound. The upper and lower counts differ by at most one for large $K$.

**A nonsingular moment matrix.** Write $M(x)=(1,T_2(x),T_3(x),T_4(x),T_6(x))^\top$. The five columns

$$
M(\ell),\quad M'(\ell),\quad M(b),\quad M'(b),\quad M(1)
$$

are independent. Otherwise a nonzero polynomial in the five displayed coordinates has double roots at $\ell,b$ and a root at one, so has form $(x-\ell)^2(x-b)^2(1-x)(A x+C)$. Put $s_1=\ell+b$ and $s_2=\ell b$. The missing degree-five term requires $C=A(1+2s_1)$, so $A\ne0$. Its degree-three and degree-one coefficients $q_3,q_1$ would have to satisfy $3q_3+4q_1=0$ since $T_3$ is the only odd coordinate. Expansion instead gives

$$
3q_3+4q_1=-2A s_1
\left(3[(1+s_1)^2+s_2]+4s_2[s_2+1+2s_1]\right)\ne0.
$$

The bracket is positive since $`0.60<s_1<0.61`$ and $`-0.08<s_2<0`$.

**Rounding with positive weights.** Let $`J=\lceil B_*/h+2\sqrt h\rceil`$. Use centered integer indices when $J$ is even and half-integer indices when $J$ is odd. Denote the offset by $\eta=0$ or $1/2$. For each $r=\ell,b$, put $\theta_r=2\arccos r$. Choose two allowed positive indices

$$
j_-=\eta+\lfloor\theta_r/h-\eta-\sqrt h\rfloor,\qquad
j_+=\eta+\lceil\theta_r/h-\eta+\sqrt h\rceil .
$$

The largest index is exactly $J/2$, since at $r=\ell$ this is the first index of the chosen parity at least $\theta_\ell/h+\sqrt h$. The positive angles $h j_\pm$ bracket $\theta_r$ with gaps between $h^{3/2}$ and $h+h^{3/2}$. In the cosine variable write $`x_-=\cos(hj_+/2)<r<x_+=\cos(hj_-/2)`$. Both gaps are bounded below by a positive constant times $h^{3/2}$ and above by a constant times $h$, because the cosine derivative is nonzero near both limiting angles. Also $x_+-x_-$ is of order $h$ since the two indices differ by at least one and at most three for small $h$.

For this pair of nodes use transformed columns

$$
A_r=\frac{(x_+-r)M(x_-)+(r-x_-)M(x_+)}{x_+-x_-},
\qquad
D_r=\frac{M(x_+)-M(x_-)}{x_+-x_-}.
$$

Taylor expansion gives $A_r=M(r)+O(h^2)$ and $D_r=M'(r)+O(h)$. The fifth column is $M(\cos(h\eta/2))=M(1)+O(h^2)$. By the independence just proved, the inverse of this five-column matrix stays bounded. Solve against $(1,0,0,0,0)^\top$. The trial coefficients $(w_\ell,0,w_b,0,w_1)$ already have residual $O(h^2)$, so the exact solution differs from them by $O(h^2)$.

Return to the original node columns. The two interpolation fractions in each $A_r$ are at least a positive constant times $\sqrt h$. The signed corrections from the $D_r$ coefficients are only $O(h)$ after division by the node separation. All five weights are therefore positive for sufficiently small $h$. Split each nonzero energy equally across its two signs, including the central pair when $\eta=1/2$. All four complex amplitudes vanish. The indices fit in the clock, since $`J/(2K)\to B_*/(2\pi)<2`$. An energy $hj$ pairs with the integral clock index $2K+\eta-j$ in sector $(2K+\eta)h$. The occupied width is $Jh$.

**Density one.** Failure of the two rounding formulas to agree requires the fractional part of $`KB_*/\pi`$ to be within $2\sqrt{\pi/K}$ of one. For any fixed block length $M$, irrationality gives a strictly positive minimum separation modulo one between the fractional parts in a block of $M$ consecutive indices. Eventually the shrinking interval contains at most one index per block. Its upper density is therefore at most $1/M$ for every $M$. This proves exact upward rounding outside a set of density zero. It does not decide which exceptional sizes actually require an extra step.

## 6. Checks and limits

[The calculation](grid.py) verifies the two crossings and finite certificates for $K=2$ through $256$, projects the actual joint eigenstates onto the Fourier basis, and checks examples of the positive five-node width construction with both index parities. [The results](grid.txt) distinguish the lower step count from the constructed count. The grid calculations use floating point. The claims for all sizes and for natural density follow from the arguments above.

The conditioning removes external scheduling from the probability table. The common energy constraint, choice of clock, Fourier measurement, calibration of two clicks per unit and access to repeated preparations remain assumptions. An interacting clock, an unrestricted energy spectrum or a measurement that changes the history calls for a separate analysis.
