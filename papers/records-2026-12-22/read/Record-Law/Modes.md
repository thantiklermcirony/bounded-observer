[All studies](../../ORDER.md) · [Original source](../../collection/Record-Law/Modes.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Two charges suffice for every finite band of clock patterns on a circle

**[D] Finite theorem for review · 21 December 2026**  
[Quantum charge identity](Clock.md) · [Tests](../../collection/Record-Law/modes.py) · [Results](../../collection/Record-Law/modes.txt) · [Selected algebra](../../collection/Record-Law/Modes.lean) · [All positive frequencies](../../collection/Record-Law/Band.lean)

## 1. A locality assumption that can itself be tested

Use the quantum charge identity in [Clock](Clock.md). Retain the clock modes $e_m(x)=\exp(imx)$ with $-N\le m\le N$ on a circle of material labels, $N\ge1$. Real signals have conjugate coefficients. Extend the alternating curvature bilinearly over complex coefficients as a calculation device. Cosine and sine controls suffice. Assume that at each allowed initial profile $T$ the matrix-valued curvature has the representation
$$K_T(e_m,e_n)=i(n-m)B_{m+n},\qquad B_{-j}=B_j^\dagger.$$
For noncoincident indices this requires the quotients by $i(n-m)$ to agree whenever the index sum agrees. It is exactly the restriction of an integrated first-spatial-derivative expression $`\int(f g'-g f')B(x)\,dx`$ to these modes, with normalization absorbed in $B_j$. Only $|j|\le2N-1$ matters. It need not describe a quantum system with higher-order spatial derivatives or a nonlocal response. One can test it using a redundant collection of pairs of harmonics.

Conservation of the two charges gives
$$K_T(f,1)=K_T(f,T')=0$$
for the allowed $f$. At first sight this probes only two of the $2N+1$ clock directions. The first-order structure lets one do more.

## 2. Proof at a nonzero highest harmonic

First $K_T(e_m,1)=0$ implies $B_m=0$ for $1\le|m|\le N$. Write $T'=\sum_{n\ne0}t_n e_n$ with $t_{-n}=\overline{t_n}$, and $p=\sum_{n=1}^N t_n e_n$. The second charge gives $K_T(p,T')=K_T(p,\bar p)=0$ by alternation. In this expression the mixed index sums are between $-N+1$ and $N-1$. Only the zero sum can survive. Hence
$$-2i B_0\sum_{m=1}^N m|t_m|^2=0.$$
If $t_N\ne0$, then $B_0=0$ as well. This is a positive real weight multiplying each matrix entry. It needs no positivity assumption on the matrix.

Now make $N-1$ upward steps. At step $j=1,\ldots,N-1$, $K_T(e_j,T')=0$. All sums smaller than $N+j$ in this row have been eliminated. The only term remaining is
$$i(N-j)t_N B_{N+j}=0.$$
It forces $B_{N+j}=0$. Conjugation gives the negative indices. No $B_{2N}$ enters because the only pair giving that sum repeats the same mode. This proves the entire curvature vanishes. Profiles with $t_N\ne0$ are dense in an open family with that mode available. Continuity of each entry of $K$ extends the result to the rest. There is no need to divide by a zero mode in a real preparation. At $N=1$ the upward list is empty.

The two-harmonic failure in [Clock](Clock.md) violates the index-sum test. In that example the curvature between the first and second cosine directions at $a=c=1,b=d=0$ is $4\lambda Z$. Pairs with a constant direction vanish, as do all pairs containing one sine direction at that point. In particular $K(e_1,e_{-2})$ is nonzero while $K(e_{-1},1)$ vanishes at the same index sum. Global covariance and two conserved charges alone allow it.

## 3. Finite accuracy and a limitation

The division in step $j$ amplifies an error by $1/[(N-j)|t_N|]$ before propagating the earlier uncertainties. It cannot be treated as uniformly stable near a vanishing highest harmonic. The [calculation](../../collection/Record-Law/modes.py) compares ranks, singular values and direct inversions of the two families of charge equations. It treats $B_j$ as independent complex unknowns when computing rank, a stronger check than enforcing conjugacy first. It does not sample a continuum of systems.

## 4. Several spatial directions with additional measured modes

There is a different finite route when a band limit is known independently. On a periodic $d$-dimensional label box assume $B^i_T(x)$ has componentwise Fourier cutoff $M$ at the tested profiles, and $T$ has cutoff $N$. Require the first-order formula and the charge identities for all test directions $f$ up to cutoff $M+N$. This is an explicit enlargement of the available control range. The density $`\mathrm{div}\,B`$ then has cutoff $M$, so uniform-charge comparisons determine it completely and set it to zero. Each component of $`(\mathrm{Hess}\,T) B`$ has cutoff at most $M+N$, so all components vanish by the spatial comparisons. The Hessian argument of [Clock, section 6](Clock.md) now applies. At a given point one can independently perturb the diagonal Hessian entries with translated first cosines for $N\ge1$. A fixed nondegenerate Hessian on the whole box is unnecessary.

This argument does not assert that the same cutoff for the clocks, the response density and the test directions suffices in dimension three. Nor does exact vanishing within one band establish that the omitted frequencies have no effect.

## 5. A sharp derivative threshold for a continuum of clock settings on a circle

We can go beyond the first-order assumption in one spatial dimension. This part assumes access to arbitrary smooth profiles and directions on a periodic circle. Let $D=d/dx$ and write $`K_T(f,g)=\int f L_T g\,dx`$ with a finite-order differential operator. Its matrix-valued coefficients are smooth functions of a finite number of spatial derivatives of $T$ at the same point. The bilinear transpose is taken by integration by parts in $x$, entry by entry. Assume profiles can be changed outside a small observation interval so that $T'$ has at least three distinct critical values without changing the profile inside. All smooth periodic profiles have this **preparation freedom as a class**. A restricted family may lack it.

Antisymmetry gives $L_T^t=-L_T$. Conservation of both charges says
$$L_T 1=0,\qquad L_T T'=0.$$
We prove that order at most four forces $L_T=0$. An even highest order term vanishes by skewness. To cover the remaining third order term, let $a$ be half its coefficient and subtract $D a D^2+D^2 a D$, with $a$ acting by multiplication. What remains is skew of order at most one, still killing constants, hence $bD$ with $b$ constant in $x$ at each fixed profile. Thus
$$L_T=2aD^3+3a'D^2+(a''+b)D.$$
Set $u=T'$. The second charge implies
$$D(2a u''+a' u'+b u)=0.$$
Call the parenthesis $c$. Multiply by $u'$ and integrate once more:
$$a(u')^2=c u-\tfrac12 b u^2+k.$$
The quadratic on the right vanishes at every critical value of $u$. With at least three distinct such values its coefficients must all vanish. Wherever $u'\ne0$ also $a=0$.

For any tested point with $T''\ne0$, change the profile elsewhere to impose those additional critical values, using smooth bumps in three disjoint arcs. For example insert locally linear pieces of $T$ at three different slopes with cutoffs to the old profile. Local dependence makes the original $a$ at the tested point equal to that on the modified profile. Hence it is zero. Perturb $T''$ by a small local bump and use continuity to cover zero $T''$ as well. Now $a$ vanishes identically on every profile. For any nonconstant periodic $T$ the remaining condition $bT''=0$ forces $b=0$. Continuity covers constant profiles. This proves the claim entry by entry.

The derivative count here is the order of $L_T$ **after integration by parts in the two advance functions**. It is neither the number of spacetime dimensions nor the highest derivative in the gravitational action. Nonlocal dependence of coefficients on the whole background, missing profiles, or a finite harmonic cutoff changes the argument.

## 6. Order five really can fail

Let angular brackets denote the average over a full circle and use the commuting $G,Z$ from [Clock](Clock.md). For a smooth periodic profile set $p=T''$, $q=T'''$, $r=T''''$. Consider the quantum law
$$H_f=G\langle f\rangle+\lambda Z\langle V(T) f'\rangle,\qquad
V=2q^3+2pqr.$$
It is covariant under uniform time shifts and rotations of the material origin, with generators $D_s=0,\ D_x=Z/2$. Both charges are conserved for **all** profiles. Indeed $H_1=G$, and $H_{T'}=0$ because $p V=(p^2 q^2)'$ and $\langle T'\rangle=0$. All operators here commute. This is a local functional of the control profile acting on a finite system. The construction does not supply a quantum field algebra of separate local instruments.

The curvature has a contribution $\lambda Z\langle 2p q (f''''g'-g'''' f')\rangle$. After shifting derivatives onto the second argument the fifth derivative has coefficient $4\lambda Z p q$. All other terms have lower order. The zero-curvature theorem is therefore sharp within this class.

### A pair of forward schedules giving different outcomes

Set $T=s+a\cos x+c\cos 2x$. Expanding the products and keeping the constant Fourier coefficient gives

```math
\langle V\,dT'\rangle=(-a^3/2-64ac^2)\,da+(-512c^3-16a^2c)\,dc.
```

Equivalently use $\langle\sin^4 x\rangle=3/8$, $\langle\sin^2 x\sin^2 2x\rangle=1/4$ and the corresponding mixed sine and cosine averages. The curl is $96ac$. Grow $a$ and $c$ from zero to one in opposite orders, increasing $s$ by one on each leg. The profiles advance by $1+\cos x$ or $1+\cos 2x$. The two integrals are $-136.125$ and $-160.125$. The common $G$ term cancels in comparison. At $\lambda=\pi/96$ the phase difference is $\pi/4$. On the same initial state as in [Clock](Clock.md) the squared overlap is $1/2$.

**Failed first attempt.** The simpler $V=2q^2+p r$ also satisfies $p V=(p^2 q)'$. On the attempted plane $T=s+a\cos x+c\sin 2x$ the two coefficients are $-3ac$ and $-3a^2/2$. They form the exact differential of $-3a^2 c/2$, giving no path difference there. A mistaken sign for the third derivative of $\sin 2x$ had suggested otherwise. The replay retains the corrected zero result and checks the successful counterexample on three periodic grids.
