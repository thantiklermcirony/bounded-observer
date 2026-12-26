# Which parts of a particle's energy survive annihilation?

**Daniel John Murray · The Bounded Observer · R201 · 26 December 2026**

[Guide](README.md) · [Numerical checks](offsets.py) · [Transcript](offsets.txt)

Identical-particle scattering cannot see a species' energy and momentum origins. Here a generic annihilation into two rays fixes the **sum** of the two offsets and forces both species to use the same exponent from R200. We do not prescribe the observed energy change of either photon. Two further dilation comparisons propagate this result to a whole set of reaction products. There is a precise ambiguity left over, one four-vector for each independently conserved count. A stronger spectrum condition can remove that ambiguity.

## 1 · What is allowed to change

Work within the common transitive record geometry of R200. Use the pairing $[U,V]=U^0V^0-\mathbf U\cdot\mathbf V$, a future null direction $N=(1,n)$, a unit future velocity record $U$ and $q=[N,U]$. Assign each species its own constant offset $A_i$, positive scale $c_i$ and exponent $`-1<b_i\le1`$. Its four-momentum is $A_i+P_i(U)$ where

```math
 P_i(U)=
 \begin{cases}
 c_i q^{b_i}\left(U+\dfrac{b_i N}{(1-b_i)q}\right),& b_i<1,\\
 c_i(qU-\log(q)N),& b_i=1 .
 \end{cases}
```

The interior family is related to [Gibbons, Gomis and Pope, equations 17–18](https://arxiv.org/pdf/0707.2174#page=3). R200 includes the logarithmic endpoint and derives the class using smooth global convexity, transitivity of record isometries and identical-species elastic incidence. Here the form and **one common** group acting on the records are premises. The ordinary branch uses $b_i=0$ and ignores $N$.

Use coordinates $(x,w,y)=(E-n\cdot p,p_\perp,E+n\cdot p)$ with square $xy-|w|^2$. Two record changes are the null translations $T_d$ and dilations $D_s$,

$$
 T_d(x,w,y)=(x,w+xd,y+2d\cdot w+x|d|^2),\qquad
 D_s(x,w,y)=(sx,w,y/s).
$$

A transverse rotation may accompany $D_s$. For either change $L$, take $s=1$ for translations. Since $LN=N/s$ and $q(LU)=s q(U)$, direct substitution gives

```math
 L^{-1}P_i(LU)=s^{b_i}P_i(U)-\mathbf1_{b_i=1}\,c_i s\log(s)N .
```

The offset contributes $L^{-1}A_i$ in these pulled-back coordinates. Thus the record map is Lorentzian while the energy transformation remains undetermined. We require conservation of the actual sums both initially and for the specified transformed events, using the same parameters in all cases. This is a substantive incidence assumption.

## 2 · A finite annihilation test using only photon directions after the change

Take two incoming species with velocity records $U_1,U_2$ and two outgoing nonparallel photons with four-momenta $k,h$. A photon is a positive multiple of its future null ray with zero fixed by the zero-frequency limit. Under a change $L$ only the **rays** of $Lk,Lh$ are prescribed. Both energy multipliers may be arbitrary positive numbers for each event. Require

$$
 \det(k,h,N,U_1)\ne0 .
$$

The condition uses directions alone. To cover an unknown $N$, first keep only events in which $k,h,U_1$ are linearly independent. For these events it suffices that the intersection of the spaces $\mathrm{span}(k,h,U_1)$ over the available events contain no future null vector. This is a coverage requirement on the data.

**Result.** In addition to the initial event, require the two translated events for independent $d_1,d_2$ and one dilation with $s>1$. Then

$$
 A_1+A_2=0,\qquad b_1=b_2=b<1,\qquad
 k'=s^b Lk,\quad h'=s^b Lh .
$$

The last equations use the two rays to label the photons. They hold on these events and whenever the same premises apply.

**Proof.** Set $A=A_1+A_2=(x,w,y)$ and $S=\mathrm{span}(k,h)$. The pulled-back transformed sum belongs to $S$. Subtract the initial sum for each translation to obtain

$$
 T_d^{-1}A-A=(0,-xd,-2d\cdot w+x|d|^2)\in S .
$$

The section of $S$ at first component zero has dimension one, since the two future nonparallel rays cannot both have zero first component. Independent $d$ therefore require $x=0$. Both differences are now parallel to $N$, which lies outside $S$ by the determinant condition. Thus $w=0$ and $A=\alpha N$.

Apply $f(Z)=\det(k,h,N,Z)$ to the initial and pulled-back dilated equations. The offsets and endpoint logarithms drop out,

$$
 f(P_1)+f(P_2)=0,\qquad s^{b_1}f(P_1)+s^{b_2}f(P_2)=0 .
$$

Since $f(P_1)=c_1 q_1^{b_1}f(U_1)\ne0$, the exponents agree. Subtract $s^b$ times the initial sum from the pulled-back sum. This leaves

$$
 \left((s-s^b)\alpha-\mathbf1_{b=1}(c_1+c_2)s\log(s)\right)N \in S .
$$

The endpoint is impossible. Otherwise $\alpha=0$. Independence of the two rays uniquely fixes both coefficients. This proves the claim.

**Limits.** If both incoming records are at rest and the photons point along $\pm n$, any two interior exponents can pass. With zero offsets, both $P_i$ are future timelike vectors in the photon plane, so every positive linear combination after pulling back is still a positive mixture of those rays. The replay exhibits this failure. Small determinant or scales near one also limit precision. For example, after $A=\alpha N$ has been established exactly, if the two scalar equations for $f$ have residuals at most $\epsilon$, then

$$
 |b_1-b_2|\le \frac{s(1+s)\epsilon}{|f(P_1)|\log s}.
$$

This follows by subtraction and the minimum derivative of $s^b$ on the allowed interval. An actual uncertainty calculation would need to include errors in the rays, translations and unobserved recoil.

## 3 · How the result spreads through matter

Consider any further reaction with massive legs only. Let $\nu_i$ be incoming count minus outgoing count and put $A=\sum_i\nu_i A_i$. Two translated events now give $T_d^{-1}A-A=0$ directly, hence $A=\alpha N$. Suppose the incoming species already share $b<1$. Write $X_j=[N,P_j]=c_j q_j^{1+b_j}>0$ for each **outgoing** particle and $w_j=X_j/\sum X_j$.

Compare the initial event and dilations by $s$ and $s^2$. First components after pulling back ignore $A$ and any logarithmic term along $N$. With $z=s^b$ and $z_j=s^{b_j}$ the equations give

$$
 \sum_j w_j z_j=z,\qquad \sum_j w_j z_j^2=z^2,\qquad
 \sum_j w_j(z_j-z)^2=0.
$$

Every outgoing exponent is $b$. The remaining four-vector equation for the first dilation gives $(s-s^b)\alpha N=0$. Thus $\sum_i\nu_i A_i=0$. The same argument runs in reverse when the known side is outgoing. Iteration can reach species that never annihilate to light. An elastic collision between a known and an unknown species also forces their exponents to agree if the unknown leg changes its $X$ and the dilation preserves the event. This follows by subtracting $s^b$ times the initial first-component equation. No offset appears in that elastic test.

If the two normalized moments miss by at most $\epsilon_1,\epsilon_2$, the weighted sum of squares is at most $\epsilon_2+2z\epsilon_1$. A product with tiny weight is weakly constrained. The [replay](offsets.txt) gives a mixture matching the first moment exactly while missing the second by over 0.092 in model units.

## 4 · The exact residual freedom

For a network reached by these steps, form a matrix $R$ of the signed counts, omitting photons. For each component of the offsets the solution space is exactly $\ker R$. Necessity follows above. Conversely any such shift leaves all the tested sums and velocity derivatives unchanged. This concerns the kinematic tests only. It places no restriction on other ways an external apparatus might couple to the species.

For example use species $e^-,e^+,p,\bar p,H,\bar H$. Start with electron–positron annihilation into light. Add pair conversion into $p,\bar p$, three-body capture $e^-+p+e^-\to H+e^-$ and its charge conjugate. Assume the required comparisons for these idealized channels. The four independent rows give

$$
 (A_i)=(a,-a,d,-d,a+d,-a-d) .
$$

These are two conserved signed counts. Even an electrically neutral atom can retain a shift. An assumption identifying charge-conjugate species' **offsets** would eliminate each opposite pair, but equality of their curvature scales alone would not.

**A different sufficient input.** Require each species' full translated shell to lie in the future cone in one common convention at all velocities. Then $A_i$ itself lies in that cone. Indeed for any future ray $K=(1,e)$ choose $U=(\cosh r,e\sinh r)$ and let $r\to\infty$. When $K=N$, $[K,P_i]=c_i e^{-(1+b_i)r}\to0$. Otherwise $q$ grows proportionally to $e^r$, and both terms of $[K,P_i]$ are $O(e^{(b_i-1)r})\to0$. Hence $[K,A_i]\ge0$ for every such $K$, which means $A_i^0\ge|\mathbf A_i|$. Opposite offsets in this cone must vanish. This fixes all six offsets in the example. Applying the cone condition only to the neutral pairs would miss the opposite shifts entirely. Positive energy in one laboratory is also weaker. Small opposite time shifts preserve the positive energy minima $c_i/(1-b_i)$ up to those shifts while one shell crosses the cone at high speed.

## 5 · Connection to measurements

The first two reaction types have clear experimental counterparts. OPAL selected 5,235 multiphoton candidates at 181–209 GeV. The event sample permits additional radiation. [OPAL, selected sample and Table 4](https://arxiv.org/pdf/hep-ex/0210016#page=6). BESIII reported proton–antiproton production at 12 center-of-mass energies from 2232.4 to 3671.0 MeV. [BESIII, 2015](https://arxiv.org/abs/1504.02680).

Neither published sample supplies our matched frame changes with independent record calibration. A change of beam energy is a different preparation, and computing transformed data using textbook photon energies would build in the very multiplier under test. All calculations here are synthetic. The atomic rows illustrate a conditional extension.

The resulting common $b$ may still differ from zero. Indeed taking photons to transform by $s^b L$ and using the offsets in the kernel preserves every displayed incidence for any interior $b$ whenever the initial sums agree. One independent way to fix it is a single photon energy comparison on the generic annihilation with measured multiplier one relative to $L$ and $s\ne1$. Another is a constraint on the allowed wave dynamics. Reaction bookkeeping alone cannot choose the exponent, the masses or the interactions.
