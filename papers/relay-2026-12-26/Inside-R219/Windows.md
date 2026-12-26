# A finite experiment with an unknown pulse and blur

**Daniel John Murray · The Bounded Observer · R219 · Analytical draft for review**

[Guide](README.md) · [Causal identity](Pulse.md) · [Surface test](Shape.md) · [Estimates](Error.md)

Do we need a continuous record of the waveform, perfect onset detection, a reference pulse or exact time derivatives? This construction uses only bounded integrals through a fixed positive time. It gives an upper bound on how many suffice, with no claim of optimality.

## 1 · Statement

Use [Pulse §1](Pulse.md) and the uniform coefficient ranges of [Error §1](Error.md). Assume the spatial moments of the effective blur through order eight are uniformly bounded and $S(0)=1$. Its support and the speed bounds give a known finite observation aperture. Take a fixed deadline $T>0$. A sufficient temporal condition after orienting the sign is

$$
 h\ge0,\qquad h([0,T])\le H,\qquad h([0,T-\delta])\ge m>0
$$

for fixed $`0<\delta<T`$. Gain, delay, duration and shape can vary within this class. One can allow signed measures with total variation bounded by $H$ if the truncated transform obeys the lower bound in §3 for every $p$ above a fixed threshold common to the class. Blind or arbitrarily late instruments require separate treatment.

**Theorem.** There is a design of 3,795 fixed real linear reports from one trial with the following property. If all reports differ from those of a permitted two-field candidate by at most $\eta$, then the discrepancy of the bare coefficients in [Shape §1](Shape.md) and of the normalized spatial blur through degree eight is at most $C\eta$. In particular exact agreement certifies equality of the entire bare first-field response within the specified model family. For each fixed finite bandwidth and future time horizon the bare response error is $O(\eta)$, uniformly in the finite number of fields. The temporal pulses and spatial blurs in the two trials can be different. The error must include systematic effects and any uncertainty in the candidate fit.

For two competing coupled two-field laws this controls all their physical parameters up to the hidden orientation. For larger systems it controls an accessible plane. The constants and choice of weights depend on the assumed ranges. No practical noise floor is inferred. The experiment can compare a proposed law with a measured record while fitting nuisance spatial moments. It does not require knowing the actual temporal pulse.

## 2 · A fixed list of readings

Write $I$ for integration in time from zero. For each of the $\binom{11}{3}=165$ spatial weights $x^\alpha/\alpha!$, $|\alpha|\le8$, let $Y_\alpha(t)$ be its time trace. Take

- 17 reports $`\int_0^T e^{-p_i t}Y_\alpha(t)\,dt`$ at $p_i=P/i$, $i=1,\ldots,17$,
- six reports $(I^jY_\alpha)(T)$, $j=1,\ldots,6$.

Here $P$ is a single sufficiently large number chosen for the ranges. The 23 reports for each weight give every integral $`\int_0^T e^{-p_i t}(I^j Y_\alpha)(t)\,dt`$ for $0\le j\le6$. Indeed integrate by parts once to obtain the recursion

$$
 L_p^T(I^j Y)=p^{-1} L_p^T(I^{j-1}Y)-p^{-1}e^{-pT}(I^jY)(T).
$$

These are finite integrals of bounded polynomial and exponential weights. No derivatives need be taken at zero. Large $P$ can render them extremely insensitive in ordinary units, a cost this count does not address.

## 3 · Remove the unknown pulse inside the window

For a candidate define

```math
 A_i(p,z)=(p-\alpha_{i,*}\cdot z)^2-z^TG_{i,*}z+M_{ii,*},\quad
 B(p,z)=A_2(p,z),\qquad D(p,z)=A_1(p,z)A_2(p,z)-g_*^2 .
```

Thus $`R_*(p,z)=B(p,z)/D(p,z)`$. Subscript zero on $B,D,R$ means evaluation at $z=0$. Truncate all spatial series after degree eight. Consider the residual expression

```math
 p^{-6}\left[B_0 D(p,z)Y(p,z)-S_*(z)B(p,z)D_0 Y(p,0)\right]. \tag{1}
```

Here $Y(p,z)$ denotes the time transform for a causal continuation. Both multipliers of observations are polynomials in $p^{-1}$ of degree at most six. Apply these in time using $I$, with the constant term acting as identity. This makes (1) a causal combination on the observed window, independent of the continuation. Its 17 window integrals are linear combinations of the stated reports once a candidate is fixed. The candidate itself gives zero for every time, regardless of its own pulse. Thus differences of reports at most $\eta$ bound these window integrals by $C(P)\eta$.

For the actual data (1) is the convolution of $h$ with a bare kernel $k$ of transform

```math
 \widehat k(p,z)=p^{-6}\left[B_0D(p,z)S(z)R(p,z)-S_*(z)B(p,z)D_0 R(p,0)\right].
```

For analysis only, truncate $h$ to $[0,T]$ and continue the bare kernel indefinitely. Its pulse transform satisfies

$$
 |\widehat h(p)|\ge m e^{-p(T-\delta)}
$$

for large positive $p$ by the stated positivity assumption. This is the lower bound needed in the signed variant.

Let $r=1/p$ and define $G(r,z)=p^2\widehat k(p,z)$. Define $d$ as the maximum of the errors of the spatial blur coefficients through degree eight and of the normalized $J$ coefficients specified in [Shape](Shape.md). There are constants $C_1,C_2$ uniform over the model and instrument ranges with

$$
 |[r^j z^\alpha]G|\le C_1 d C_2^j,\qquad
 |[z^\alpha]k(t,z)|\le C_1 d e^{C_2 t},\qquad |\alpha|\le8. \tag{2}
$$

Indeed subtract the identically zero expression obtained with the candidate $`S_*,R_*`$. Use the impulse coefficient estimate in [Error §3](Error.md), the finite polynomial multipliers and the bound on $`S-S_*`$. The second inequality follows also by termwise inversion of $p^{-2-j}$ to $t^{j+1}/(j+1)!$. This **factor of $d$** is essential. An absolute truncation error, however small, would not prove exact identification.

The discarded tail of the time integral of $`h*k`$ after $T$ is bounded coefficientwise for large $p$ by $C d e^{-pT}$ using (2) and the total variation bound. Divide the full integral by $\widehat h(p)$ and multiply by $p^2$. At all 17 nodes we have

$$
 |[z^\alpha]G(1/p_i,z)|
 \le C(P)\eta+C d P^2 e^{-P\delta/17}. \tag{3}
$$

Only a finite window was measured. The pulse transform is used in the bound and never estimated by the observer.

## 4 · Recover the coefficient test

For each spatial coefficient interpolate the first 17 powers of $r$ at $r_i=i/P$. Apply the inverse of the fixed Vandermonde matrix with entries $i^j$ for $1\le i\le17$, $0\le j\le16$ to obtain bounds on the coefficients divided by $P^j$. Terms after degree 16 have total size at most $C d P^{-17}$ at all nodes for sufficiently large $P$, by (2). Multiplying back by at most $P^{16}$ and using (3) yields

```math
 \|G\|_{16,8}
 \le C(P)\eta+C d(P^{18} e^{-P\delta/17}+P^{-1}).
```

Here the norm means the maximum coefficient in the rectangular range through $r^{16}$ and total spatial degree eight.

It remains to link this norm to $d$ without any hidden assumption on the actual number of poles. In that truncated ring, write $J_r=J(r^2,rz)$ and use the same convention for the candidate. Direct substitution gives

```math
 G=(r^6 B_0 D(p,z))(p^2 R(p,0))
       \left(\frac{S}{J_r}-\frac{S_*}{J_{*,r}}\right).
```

The prefactor has constant coefficient one at $r=0$ and uniformly bounded truncated inverse by the coefficient bounds. Hence the difference in parentheses is bounded by $`C\|G\|_{16,8}`$. Its $r^0$ coefficient is $`S-S_*`$. Both spatial polynomials have constant term one, so subtraction and multiplication by bounded inverses give the same bound for $`J_r-J_{*,r}`$. Every desired entry occurs at $r^{|\alpha|+2j}z^\alpha$ with $|\alpha|\le8,\ j\le4$, hence at order at most 16. We obtain $`d\le C\|G\|_{16,8}`$.

Choose $P$ so large that the combined coefficient on $d$ on the right is at most $1/2$. This choice is made uniformly, before observing any reports. Absorbing that term proves $d\le C'(P)\eta$ and the result follows from [Shape](Shape.md) and [Error](Error.md).

The proof does not provide an optimized numerical $P$. It supplies a finite design family and a sufficiency result for all sufficiently large scales. The direct example in [Experiment](Experiment.md) illustrates cancellation in a smaller case. It is not a validation of a universal choice of scale.

## 5 · A smaller design with 970 readings

The preceding design keeps redundant directions and temporal powers to expose the argument. Here is a reduction for the **same physical conclusion**. The blur estimate now covers the retained indices only.

Retain the 95 indices

```math
 \mathcal I=\{\alpha:|\alpha|\le8,\quad\alpha_2+\alpha_3\le4\}.
```

There are $\sum_{j=0}^4(j+1)(9-j)=95$. This set is closed under decreasing any exponent. Thus products and inverses to these orders use no discarded entries. In the surface proof replace $|x|^4$ by $x_1^4$ in (2). Its exceptional plane contains no open patch of a positive definite ellipsoid, so the exact and quantitative surface arguments still apply. For the quantitative recovery of $W$ in [Error §2](Error.md) use the fourth term of $`Q-Q^2 Q_{1,*}`$ along a unit direction perpendicular to both candidate drifts. With $Q=1-as^2$, $`Q_{1,*}=1-bs^2`$ there, its fourth coefficient is $-a^2-2ab\le-3\gamma^2$. The complete fourth degree is retained. The last eighth-degree positivity test needs just the first coordinate axis. Thus all the previous bounds hold with $d$ defined only on the retained indices.

Take all six endpoint integrals as before. Use nodes $p_i=P/i$, $1\le i\le6$ for the ten indices of degree at most two, and just the first four nodes for the other 85. This gives $10\cdot12+85\cdot10=970$ scalar reports. Condition (3) now holds at the available nodes with right side

$$
 \Delta=C(P)\eta+C d P^2 e^{-P\delta/6}.
$$

At each node the available index set remains closed under decreasing exponents. Using the bounded prefactor and truncated inverses in §4, multiply by $`J_r J_{*,r}/S_*`$ to bound the coefficients of

```math
 E=(1+b)J_{*,r}-J_r,\qquad b=S/S_*-1
```

by $C\Delta$. The required inverses are uniformly bounded for large $P$. Here $b_0=0$. At order $\alpha$ with $k=|\alpha|\ge1$ the expansion is

```math
 E_\alpha=b_\alpha+
 r^k\sum_{j=0}^4 c_{\alpha j}r^{2j}
 +\sum_{0<\beta<\alpha} b_\beta[J_{*,r}]_{\alpha-\beta}
 +O(d P^{-k-10}),
```

where $\beta<\alpha$ means componentwise inclusion with inequality at at least one coordinate. The $c_{\alpha j}$ are the candidate minus actual coefficients of $J$. The tail bound follows by analytic inversion of the uniformly convergent series in [Error §3](Error.md) at sufficiently small $r$, since each coefficient difference there has an overall factor $d$. In particular the difference of reciprocals uses the difference of the original entries divided by the product. For $k\ge3$ the coefficients $c_{\alpha0},c_{\alpha1}$ vanish by [Shape §2](Shape.md).

Induct on $k$. If $b_\beta=O(\Delta+dP^{-|\beta|-10})$ at lower orders, its product with the candidate term of size $O(P^{-k+|\beta|})$ costs at most $O(\Delta+dP^{-k-10})$. The matrix at the available nodes is therefore a fixed interpolation matrix in the positive integers $i$, with powers $0,k,k+2,k+4,k+6,k+8$ for $k=1,2$ and $0,k+4,k+6,k+8$ otherwise. These matrices are invertible. A nonzero sum of $m$ distinct powers has at most $m-1$ positive zeros by dividing by the lowest power, differentiating and applying Rolle's theorem inductively. Thus

$$
 |b_\alpha|\le C(\Delta+dP^{-k-10}),\qquad
 |c_{\alpha j}|\le CP^{k+2j}(\Delta+dP^{-k-10}).
$$

This closes the induction. Since $`S-S_*=b S_*`$, the resulting bound is

$$
 d\le C(P)\eta+C d(P^{18}e^{-P\delta/6}+P^{-2}).
$$

Again choose $P$ uniformly large and absorb. The two designs trade redundancy for fewer integrals. Neither is known to be minimal.
