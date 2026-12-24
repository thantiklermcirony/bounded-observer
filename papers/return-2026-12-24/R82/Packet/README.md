# R82 • Which spin result survives unknown three-particle correlations?

[Return to R82](../README.md) · [Lean](Packet.lean) · [Proof log](Lean-log.txt) · [Calculation](check.py) · [Results](results.txt)

Two sources can agree on **every two-mode density matrix** and give different three-spin results under exactly the same factorized dynamics. For the preparation below there is just **one independent fixed spin probability** immune to all such changes. It is the chance that an incoming singlet on modes 1 and 2 leaves a singlet on 2 and 3. An outer-pair experiment predicts this chance exactly even for broad, correlated packets.

This is a conditional test of a scattering model. The numerical examples are calculated, with no experimental data.

## Modes, phases and the protected probability

Order the incident rapidities $a>b>c$ and carry the spin slots 1,2,3 along these **momentum modes**. For positive mass the velocity order is the same. Left-to-right spatial order at late positive time is 3,2,1, reversed from early negative time. Thus the outgoing 23 test uses the **left** two bins. Use the ordered rapidity sector for identical particles. A spatial-wire convention also permutes the output slots.

Write $s=\theta/\pi$, $x=(a-b)/\pi$, $y=(b-c)/\pi$ and $z=x+y$. Assume elastic, nondiffractive scattering with spin matrix

$$
U=R_{12}(x)R_{13}(z)R_{23}(y),\qquad R_{ij}(d)=\frac{dI-iP_{ij}}{d-i}.
$$

Here $P$ exchanges spins. The reversed product is the same operator, including any common product of scalar pair phases. These are two descriptions of one map. Adding their amplitudes as independent histories would double-count. An apparatus that actually records a collision order introduces extra degrees of freedom.

Prepare singlet 12 and a maximally mixed third spin, independently of the orbital state. In the sector with one spin down let $A=(1,-1,0)/\sqrt 2$, $B=(0,1,-1)/\sqrt 2$ and $C=A+B$. The complementary sector follows by flipping all spins. In this basis $R_{ij}=I+2i vv^\dagger/(d-i)$ with $v=A,B,C$ respectively for 12,23,13. Multiplication gives, omitting the common scalar,

$$
r=A^\dagger U A=\frac{(x+i)[2yz+1-i(y+z)]}{2(x-i)(y-i)(z-i)},\qquad
t=B^\dagger U A=-\frac{(x+i)(y+i)(z-2i)}{2(x-i)(y-i)(z-i)} .
$$

The outer collision alone has transfer amplitude $-(z-2i)/[2(z-i)]$. The other collisions change only its phase in this channel. Consequently the return $F$, transfer $G$ and outer-pair opposite-spin swap probability $K$ obey

$$
F=1-\frac{3(1+x^2)}{4(1+y^2)(1+z^2)},\qquad
G=\frac{1+3K}{4},\qquad K=\frac1{1+z^2}.
$$

For an inclusive spin readout the momentum trace integrates these probabilities against the joint momentum law. This follows directly from multiplication by $U$ on the ordered sector, for pure packets and hence mixtures. Incoming orbital phases, including position offsets, and common scattering phases disappear. The **same affine identity holds for the observed averages** if the pair run reproduces the outer marginal. Equivalently, bypass mode 2 and use the same singlet test with that spin stored separately. Coherent orbital projections, spin-dependent preparation errors or mismatched event selection need separate analysis.

## Sharp ambiguity and uniqueness

Give each mode two normalized orbitals with disjoint bands, separated across the three slots so all eight cells are ordered. Put $|\pm\rangle=(|0\rangle\pm|1\rangle)/\sqrt2$ in each slot and prepare

$$
|\psi_\phi\rangle=(|+++\rangle+e^{i\phi}|---\rangle)/\sqrt2.
$$

Tracing out any slot kills the cross term. **All pair states are fixed**, including relative phases within them. At $\phi=0,\pi$ the binary cell distributions are uniform on even and odd parity respectively. These are orthogonal pure states.

For any orbital state in this eight-dimensional span with those pair reductions, every pair of bits is uniform. The mass of any two cells differing in one bit sums to $1/4$. Starting from cell 000 fixes all masses to $p/4$ on even cells and $(1-p)/4$ on odd cells, $0\le p\le1$. For cell-averaged spin scores $h$ the exact interval of possible readings therefore has endpoints **the even and odd averages of $h$**. Disjoint supports remove interference in the inclusive score and $p=(1+\cos\phi)/2$ attains the entire interval.

**Uniqueness theorem.** For this input, any fixed spin-only outcome probability determined by the three pair reductions for *every* ordered packet is an affine function of $G$ on the reachable states.

*Proof.* The spin output in the one-down sector lies in the real-basis plane spanned over the complex numbers by $A,B$. Compress any fixed effect to this plane, averaging with its spin-flipped counterpart for the other sector. Its expectation is a real linear combination of $1,F,G$ and

$$
J=\mathrm{Im}(\bar r t)=-\frac{3z(1+xy)}{4(1+y^2)(1+z^2)} .
$$

Indeed the identity and the two projectors onto nonorthogonal, distinct $A,B$ span the real symmetric matrices on the plane. The imaginary antisymmetric direction gives $J$. On the following limiting grids in $s$, the even minus odd contrasts are

| Centers of 1, 2, 3 | $\Delta F$ | $\Delta J$ |
|---|---:|---:|
| $(2,3),(1,2),(0,1)$ | $0$ | $3/80$ |
| $(2,4),(1,2),(0,1)$ | $6/425$ | $201/3400$ |

Shift the first pair of centers up by $2\epsilon$, the middle pair up by $\epsilon$, then use bands of half-width $\epsilon/4$. Every $0<\epsilon<1$ gives strictly ordered normalizable packets. Continuity gives the table as $\epsilon$ tends to zero. Constants and $G$ always have zero contrast. The two rows force both remaining coefficients to vanish. Conversely the outer marginal determines $G$. This proves the theorem for fixed effects, with no restriction on the experimenter's spin frame. Momentum-dependent readout is outside its scope.

## A signal, a blind spot and a false positive

As a challenge device, switch on $D=I+(i-1)CC^\dagger$ before and after $U$ only when all three modes are present. In the full spin space $CC^\dagger$ denotes the outer singlet projector with spectator identity. This coherent exchange phase preserves spin symmetry, norm and rapidities and leaves every isolated pair run unchanged. It is a controlled three-mode operation. A switch sensitive even to a distant spectator would violate cluster separation. No local field-theory realization is claimed.

The dressed transfer $H=|B^\dagger DUD A|^2$ has

$$
H-G=\frac{3[(2z(1+xy))^2-(x^2+y^2+2)^2]}{16(1+x^2)(1+y^2)(1+z^2)} .
$$

At equal center gaps $x=y=d$ this becomes $3(4d^2-1)/[4(1+4d^2)]$. The test misses this alternative exactly at $d=1/2$ for sharp momenta and separates it by $0.45$ at $d=1$. With finite half-width $0.01$ the respective differences are $-0.0000333$ and $0.449982$.

Use real orbitals $h^{-1/2}\cos(\pi u/(2h))$ for displacement $`|u|<h=0.01`$ in $s$, zero elsewhere, with measure $ds$. The grid $(0.7,1.5),(-0.7,-0.1),(-1.5,-0.8)$ gives

| Orbitals | Return $F$ | Transfer $G$ | Swap $K$ | Dressed $H$ |
|---|---:|---:|---:|---:|
| Even | 0.683635 | 0.388359 | 0.184479 | 0.698390 |
| Odd | 0.675139 | 0.388359 | 0.184479 | 0.682238 |

Within each slot both bands have the same sign of rapidity, so $E=m\cosh\theta$ also distinguishes the two bands. The two preparations differ in a **three-way energy correlation** invisible in every pair energy spectrum. They need a spread in total energy. No conclusion about a state constrained to fixed total energy and momentum is assumed here.

The last digits use quadrature. Independently, varying one $s$ changes two factors with derivative norms at most 2 and second derivatives at most 4 each. Thus $`\|U'\|\le4`$, $`\|U''\|\le16`$ and the probability second derivative is at most 64 in magnitude, also with fixed dressings. Taylor expansion averaged successively over the three independent within-cell coordinates bounds each cell error from its center by $96h^2(1/3-2/\pi^2)<13h^2$. Exact rational center checks give $F_{\rm even}-F_{\rm odd}>0.0058$. They also certify $H-G>0.29$ for the entire parity family on this grid.

**The blind spot survives nonzero bandwidth.** In the single-cell experiment with centers $(d,0,-d)$ the center residuals at $d=0.498,0.502$ have opposite signs and both magnitudes exceed twice the cell error. By continuity some strictly ordered normalizable packet between them gives exactly $H=G$. Scan more than one gap.

**Protocol.** Calibrate the full pair spin maps and ordered mode assignments. Match the outer momentum distribution, predeclare windows and count failures. From independent triple and pair trials estimate $G$ and $K$. Reject the calibrated null when

$$
\left|\widehat G-\frac{1+3\widehat K}{4}\right| >
e_3+\frac34 e_2+\frac74\sqrt{\frac{\log(4/\alpha)}{2N}} .
$$

Here $e_3,e_2$ bound all systematic probability errors, with $N$ independent Bernoulli trials per arm. The last term follows from the two-sided Hoeffding bound and a union bound. For $N=2000$ and $\alpha=0.01$ the sampling term is 0.06773. Keeping only the faster band of mode 1 in the triple arm alone fakes a residual of $-0.04124$ on the uniform grid. Matching that gate removes it. Rejection challenges the joint assumptions and cannot identify a unique microscopic force.

## What a finite position detector can guarantee

Here is one sufficient estimate for a **free outgoing** packet. Take $\hbar=c=m=1$, $p=\sinh\theta$, $E=\cosh\theta$, $v=p/E$. Define position detection by the unitary Fourier transform in $dp$. Divide $X/t$ into bins at midpoints of neighboring velocity-support gaps for $t>0$. Let $d_j>0$ be the smaller adjacent half-gap for slot $j$, $E_j$ its minimum energy and $L_j$ a bound on the absolute derivative in $s_j$ of any extra incoming and scalar phases combined. For the packets above with $n=2,3$ and a product of one collision per pair, put

$$
B_j=\frac{\pi/(2h)+2(n-1)+L_j+\pi/2}{\pi E_j},\qquad
q=\frac2{t^2}\sum_j\left(\frac{B_j}{d_j}+\frac1{E_j^3d_j^2}\right)^2 .
$$

The chance of any wrong labeled bin is at most $q$. To see this, use the spin-valued momentum amplitude $f$ with factor $(\pi E)^{-1/2}$ for the change from $ds$ to $dp$. The orbital derivative norm is $\pi/(2h)$ in $s$ by disjoint supports, and the Jacobian contributes at most $\pi/2$ to its logarithmic derivative. Hence $`\|\partial_{p_j} f\|_2\le B_j`$.

On the right tail $X/t\ge v_{\max}+d_j$ integrate the Fourier phase $e^{i(pX-tE)}$ by parts once. The two terms have amplitudes $\partial_p f$ and $E''f$, weighted by $1/[t(X/t-v)]$ and $1/[t(X/t-v)^2]$ up to phases. For powers $k=1,2$ write the inverse power as the integral of

$$
u^{k-1}e^{-u(X/t-v_{\max})}e^{-u(v_{\max}-v)},\qquad u\ge0.
$$

The first exponential costs at most $e^{-u d_j}$ on that tail, the second at most one on the support. By the triangle inequality and Fourier isometry the tail norm is at most $(B_j/d_j+E_j^{-3}/d_j^2)/t$ since $E''=E^{-3}$. The left tail is analogous. Sum the squared bounds over tails and slots.

For identical particles, score loss or wrong occupancy as zero. The labeled amplitude has disjoint momentum support from its nonidentity permutations. Normalize its signed or unsigned permutation sum by $1/\sqrt{n!}$. On the sector with one particle per bin the $n!$ coordinate orderings are equivalent, cancelling this normalization in the probability. In one ordering, the sum of the squared norms of the unwanted assignments is at most $q$ by disjointness of their preimage bins. Their combined norm is at most $\sqrt{(n!-1)q}$. Comparing expectation values of a spin effect between vectors of norm at most one and allowing $q$ for the omitted labeled events gives the ceiling

```math
e_{\rm bins}\le\min\{1,\ q+2\sqrt{(n!-1)q}\}.
```

At $mt=10^7$ with zero extra phase slopes the grid gives ceilings 0.03512 for triples and 0.0000042 for pairs. With only these errors and the stated sampling allowance, twice the total radius is below 0.206. Thus on the grid the dressed device would be detected with probability at least 0.99 under the stated idealizations. These deliberately loose free-motion bounds say nothing about the time for an interacting system to reach its outgoing state. A separately justified norm error $\eta$ between normalized actual and free states adds at most $2\eta$. Unknown scalar delays, overlapping velocity bands, missed particles and incoming preparation errors can invalidate a finite-time comparison. [Scalar phase examples](../Cross/README.md) illustrate why spin data alone cannot set this clock.

## Replay

Run `python check.py` with NumPy 2.3.5 and SymPy 1.14.0. Run `lean -j3 -DwarningAsError=true Packet.lean` with Lean 4.37.0-rc2 and the project Mathlib environment. Lean checks the scalar score identities, finite averaging, exact parity interval, limiting grid arithmetic and coefficient elimination, dressed residual and deterministic error budget. The matrix identities use exact symbolic computation. The Hilbert-space reduction, continuity argument, integral estimates and experimental assumptions are given here in prose.
