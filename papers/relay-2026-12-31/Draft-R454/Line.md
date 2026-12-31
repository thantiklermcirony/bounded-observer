# A detector made of fixed-size neighbours

**Daniel John Murray · Bounded Observer R454 · 30 December 2026 · Written proof for review**

[Main](Main.md) · [Memory tests](Read.md) · [First-contact test](Contact.md) · [Calculation](line.py) · [Results](line.txt)

The [R453 detector](../Draft-R453/Reset.md) gave every used word its own family of extensions. Here the port touches one neighbour. Earlier signals and later ones travel through the same chain. The issue is whether old signals return to the source, or meet new signals often enough to destroy the lower bound.

## 1 · One wave packet

Let $M\ge2$ be an integer, $q=2M-1$. Use a $q$-site one-particle chain, sites $0,\ldots,q-1$. Choose the real tridiagonal matrix $h$ whose eigenvalues are $2\pi j$, $`0\le j<q`$, with weights $p_j$ at site zero given by the sum of two uniforms on $0,\ldots,M-1$. In particular $\max p_j=1/M$. Such a chain is obtained by applying Gram-Schmidt to $1,x,\ldots,x^{q-1}$ on the weighted spectral points. Multiplication by $x$ has no entries more than one diagonal away by degree and symmetry. The constant polynomial is site zero. These frequencies are a chosen laboratory design.

Write $L=2\pi(q-1)$ and $f(t)=e^{-iht}|0\rangle$. The return modulus satisfies

```math
 r(t)=|\langle0|f(t)\rangle|
 =\left|M^{-1}\sum_{j=0}^{M-1}e^{-2\pi ijt}\right|^2,\quad
 \int_0^1 r(t)dt=1/M,\quad
 \left\|\int_0^1 |f(t)\rangle\langle f(t)|dt\right\|=1/M .
```

Both identities use orthogonality on the full unit interval. In particular the return near time one is included. A prescribed event exactly at the revival can fail a test which is accurate on average.

## 2 · A physical tensor product

Use [R453's centered jumps](../Draft-R453/Rate.md) $J_\alpha$, drift $H_0$, intensity operator $S\le RI$, $R>0$, and the maximizing unit vector $u$ on the port and its finite reference. Thus $Su=Ru$, $\langle u,J_\alpha u\rangle=0$. Complete $u$ to a basis with $d$ vectors $v_b$ in $u^\perp$. Site zero is precisely this cell. It has one vacuum state $u$ and $d$ possible one-letter states. Other sites each have $2^d$ states, one bit for each flavour $b$. The dimension of each site stays fixed when $M$ grows.

For calculation only, first let **all** sites have all $2^d$ states, and identify the occupation basis in site-first order with the exterior algebra over $\mathbb C^q\otimes\mathbb C^d$. Write $G_0=d\Gamma(h\otimes I_d)$ for the sum of the one-particle generator on the occupied slots. Project by $\Pi$ onto states having at most one occupation at site zero. The physical hopping Hamiltonian is $G=\Pi G_0\Pi$ restricted to this subspace. It acts on the stated tensor product. A fermionic symbol is a matrix convention here. Creation at the first site on its vacuum gives $v_b$, with no past occupations in the order. Each nearest-neighbour hopping product has parity factors only within its two adjacent sites because their common earlier signs cancel. The local projection modifies only site zero and the first bond. No superselection rule is imposed on the port jumps.

Take $C=G-H_0$, so the physical lab setting cancels the centered drift of the target. On-site and bond norms are $O_d(M)$, and the [contact cost](Speed.md) is at most $`3dL+\|H_0\|`$ by bounding the first site and first bond separately. The extent of the rest of the chain does not enter this estimate. The full laboratory spectral width can be quadratic in $M$. The upper bound used here concerns contact cost.

## 3 · The finite counter

Optionally fix a maximum tested count $J$ and put a reserve of dimension $J+1$ at the boundary, initialized to $J$. A hop out of site zero subtracts one from the reserve and its reverse adds one. Use a truncated shift of coefficient one, not the square root of the population. The first bond includes the reserve. Group it with site zero, preserving the line geometry. The conserved quantity
$$
 \text{reserve}+\text{number at sites }1,\ldots,q-1=J
$$
is independent of the port state. A port-only source, arbitrary port jumps and any port-only coupling preserve it. On this sector forgetting the redundant reserve coordinate gives exactly the compression of the chain to at most $J$ particles away from the port. Through $n\le J$ jumps from vacuum the total particle number never exceeds $n$, because each jump can change it by at most one, while $S$ and $G$ preserve it. Thus the truncation has no effect on these trajectories. In this sector the width of $G$ is at most $(J+1)L$, since $0\le h\le LI$ and there are at most $J+1$ particles. This bound is not a statement about arbitrary states of the whole tensor product.

The initial ray can now be tested by a single local projection
$$
 P=|u,J\rangle\langle u,J|\otimes I_{\rm rest}.
$$
Within the invariant sector $P$ is exactly the vacuum projection. Add the detuning $aQ$ with $Q=I-P$ to $C$. On every nonempty sector the shift is scalar. After a scalar shift its contact cost is at most $|a|/2$ beyond the previous bound. This provides the test in [Contact](Contact.md). Without the reserve we take $a=0$ and can use the full memory.

## 4 · A controlled comparison after $n$ jumps

Write $`s_1<\cdots<s_n`$ for times in $[0,1]$. Let $`z_\alpha=\|J_\alpha u\|`$, $\pi_\alpha=z_\alpha^2/R$, and $y_\alpha$ be the unit flavour vector of $J_\alpha u/z_\alpha$ for a nonzero $z_\alpha$. A history with a zero factor gives no component in the highest possible number sector. In that sector every jump must have increased number, hence its action there is projected creation of $z_\alpha|0\rangle\otimes y_\alpha$. A missed step cannot catch up. This uses only the maximum change in number. It does not rule out repeated visits to earlier layers.

After $j$ jumps at time $t$, form the auxiliary exterior product
$$
 W(t)=\bigwedge_{i=j,\ldots,1}\big(f(t-s_i)\otimes y_{\alpha_i}\big).
$$
A wedge of orthonormal vectors has norm one. Multiply $\Pi W(t)$ by $e^{-Rt/2}\prod_{i\le j}z_{\alpha_i}$ and by $e^{-ia(t-s_1)}$ after the first jump. Before that jump use the damped vacuum. At a jump this comparison transforms exactly by the number-increasing action because prepending a site-zero letter cannot repair a forbidden occupation.

Between jumps the non-Hermitian generator is $G+aQ-iS/2$. The damping difference vanishes on the site-zero vacuum. Hopping from the forbidden complement into the allowed space uses only the first bond of norm at most $B=2dL$. For the projections $P_{\ge1},P_{\ge2}$ counting auxiliary occupations at zero,

```math
 \|P_{\ge1} W(t)\|\le\sum_i r_i(t),\qquad
 \|P_{\ge2} W(t)\|\le\sum_{i<j}r_i(t)r_j(t),\qquad
 r_i(t)=\mathbf1_{\{s_i\le t\}}r(t-s_i).
```

Expand each packet into its site-zero part and its orthogonal part. Group terms by the first site-zero factor, keeping later factors whole. For the second estimate group by the first two such factors, projecting earlier and intervening factors away from site zero. The norm of each decomposable wedge is at most the product of the norms of its factors.

The true no-jump propagator is contractive. The number-increasing part of jump $\alpha$ has norm at most $z_\alpha$. Variation of constants and summing interval errors bound the final vector discrepancy in the $n$-particle sector by $\prod_i z_{\alpha_i}$ times

```math
 F(s)=\int_0^1\left[\frac R2\sum_i r_i(t)+B\sum_{i<j}r_i(t)r_j(t)\right]dt .
```

Both compared vector norms are at most $\prod_i z_{\alpha_i}$. Any test supported in that sector changes in probability density by at most $2F(s)\prod_i z_{\alpha_i}^2$.

Since $F$ is symmetric, average it using $n$ independent uniform times before sorting. For each fixed $t$, the means of $r_i(t)$ and $r_i(t)r_j(t)$, $i\ne j$, are at most $1/M$ and $1/M^2$. Sum over labels and integrate over the ordered simplex, with its factor $1/n!$. For all the tested counts combined the error is at most
$$
 \boxed{\Delta_M=2\sum_{n=1}^\infty\frac{R^n}{n!}
 \left(\frac{Rn}{2M}+\frac{B n(n-1)}{2M^2}\right)
 =e^R R^2(1/M+B/M^2).}
$$
Thus the cost of encounters between old and new signals is $O(1/M)$ for fixed $d,R$, despite bond strength of order $M$. The estimate uses only the highest possible number component for each count. It gives no general approximation of a full output state containing other sectors. The lower tests in [Read](Read.md) use positive contributions from these components.

## 5 · A tighter average

There is slack of a factor two in the last display. For $`\mu(t)=\int_0^t r(s)\,ds`$, reflection of the return profile gives $\mu(t)+\mu(1-t)=1/M$. Thus $\int_0^1\mu=1/(2M)$ and $\int_0^1\mu^2\le1/(2M^2)$. Conditional on $t$, independent uniform times give precisely $\mu(t)$ for one return and $\mu(t)^2$ for a pair. Both terms in the integrated bound can therefore be halved. The other pages and transcripts keep the conservative $\Delta_M$. Neither bound guarantees accuracy at prescribed event times. In small chains even the improved envelope can exceed one.
