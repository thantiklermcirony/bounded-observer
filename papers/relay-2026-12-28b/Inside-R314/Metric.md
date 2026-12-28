# Test the other directions before changing the rule

**Daniel John Murray · Bounded Observer · R314 · Mathematical model for review**

[Guide](README.md) · [Calculation](metric.py) · [Results](metric.txt)

The fixed-link Maxwell rule from R312 agrees with the attractive Einstein coefficient for a clock and an isotropic squeeze. **The same rule fails on a longitudinal change of coordinate and gives the opposite shear sign.** These failures survive the long-wavelength limit. The mixed clock and longitudinal response is strictly positive even on every finite cube at every axial mode considered below. No parameter was adjusted.

## 1. What is varied

Keep a periodic unit lattice of $L^3$ vertices and the noncompact, free Maxwell oscillators of R312. The vector potential and electric momentum live on links, the magnetic field is the oriented face curl, and both canonical variables are restricted to the row space of that curl. This removes gradients and harmonic modes, leaving $2(L^3-1)$ oscillators. The Hamiltonian is half the weighted sum of squared electric and magnetic variables.

Use a real mode $f=\sqrt{2}\cos(k n_1)$ at vertex $n$, with $k=2\pi j/L$ and $`0<2j<L`$. Take $N=1+Pf$, $a_i=1-q_i f$, $V=a_1a_2a_3$. For every link along $i$ and face normal to $i$ use exactly

```math
 w_i=\frac{\overline{N/V}}{\overline{1/V}}\,
       \frac{A_i^2}{A_1A_2A_3},\qquad A_i=\overline{a_i}.
```

The bar averages that cell's own vertices. For uniform sources this is the diagonal Maxwell multiplier $Na_i^2/V$ on either square. Indeed the electric momentum is $V(\dot A_i^{\rm field}-\partial_i A_0^{\rm field})/(Na_i^2)$ and the magnetic coefficient is $NV/(a_j a_l)^2$ for the complementary directions. The cell averaging is an additional model choice.

Write $x=q_1,y=q_2,z=q_3$, $S=x+y+z$ and $h=(y-z)/2$. Subtract the quadratic vacuum energy per vertex with $f=1$ from that with the normalized mode. Use coefficients of the polynomial, including the full mixed term. The static Einstein target after division by $k^2$ is

$$
 \frac{B}{2}\big[P(y+z)-yz\big].
$$

To check the convention, use proper distance along direction 1 and warp factors $N,a_2,a_3$ in the other three directions of the Euclidean metric. Up to a divergence the curvature integral is twice the sum of products of two distinct warp derivatives times the remaining factor. Multiplying by $-1/(16\pi G)$ gives the target with $B=1/(4\pi G)$. The first length only changes the distance variable and drops out at quadratic order. The comparison concerns the two-derivative term about flat space.

## 2. Exact finite formula

Put $A=P+x$, $B_1=y+z-2x$ and $C=\cos(k/2)$. Define $e_L$ as the mean lattice frequency over reciprocal momenta including zero. The answer before division by $k^2$ is

```math
 \begin{aligned}
 \Delta E_2={}&\frac{e_L(1-C^2)}6
       \left[2PS+\frac{S^2-5(x^2+y^2+z^2)}2\right]\\
 &+a_k A^2+b_k AB_1+l_k B_1^2+m_k h^2.
 \end{aligned}
```

The first line is the direct second variation. In fact the linear coefficient of $w_i$ is $(P+S-2q_i)\bar f$. The quadratic coefficient is

$$
 PS\overline{f^2}+
 \left[\frac{S^2+\sum_j q_j^2}{2}-2Sq_i+q_i^2-2Pq_i\right]\bar f^2.
$$

Each electric or magnetic square including its factor of one half contributes $e_L/6$ in the flat vacuum. For each $i$ one of its two averages has mean square $C^2$, the other one. Summing and subtracting the uniform term gives the first line.

The second line is the change in the two-photon transition sum. Use reciprocal momentum $p$ and write

```math
 \begin{gathered}
 v=2\sin(p_1/2),\quad v'=2\sin((p_1-k)/2),\quad
 d_j=2\sin(p_j/2),\quad r=d_2^2+d_3^2,\quad D=d_2^2-d_3^2,\\
 u=\sqrt{v^2+r},\quad w=\sqrt{v'^2+r},\quad
 \mu=v/u,\quad \nu=v'/w,\quad R=r/(uw),\quad F=uw/(u+w),\\
 f_1=1-R-C\mu\nu,\qquad f_2=C(1-R)-\mu\nu .
 \end{gathered}
```

Here $e_L=\langle u\rangle_L$ and brackets mean a normalized momentum sum. Keep the displayed sine lift at the zone boundary. Write $\Delta$ for the value at $k$ minus its own value at zero, omitting zero-frequency pairs separately at each momentum transfer. Then

```math
 \begin{aligned}
 a_k&=-\langle F(f_1^2+f_2^2)\rangle_L/8,\\
 b_k&=\langle FR(f_1+C f_2)\rangle_L/4,\\
 l_k&=-\Delta\langle(1+C^2)FR^2\rangle_L/8,\\
 m_k&=-\tfrac12\Delta\left\langle F\left[
 (C\mu+\nu)^2+(C\nu+\mu)^2+(1+C^2)D^2/(u^2w^2)\right]\right\rangle_L .
 \end{aligned}
```

For a derivation, use edge and face center phases. The curl acts by $i d(p)\times$. Let $n=(v,d_2,d_3)/u$ and $n'=(-v',-d_2,-d_3)/w$. Put $g=(A+B_1,A-2h,A+2h)$. For transverse unit polarizations $b,b'$ the signed amplitude factor is

$$
 b^\top\mathrm{diag}(Cg_1,g_2,g_3)b'
 +(n\times b)^\top\mathrm{diag}(g_1,Cg_2,Cg_3)(n'\times b').
$$

Each ordered creation coefficient multiplies this by $-\sqrt{uw}/4$ per Fourier amplitude. The two bosonic contractions and the energy denominator give $-F/8$ times its squared polarization sum. In each frame take the common perpendicular $(0,-d_3,d_2)/\sqrt r$ and its cross product with the momentum direction, using any transverse basis at $r=0$. At $h=0$ the two entries are $Af_1-B_1R$ and $Af_2-CB_1R$, with off-diagonals zero. For shear, squaring the two diagonal and two off-diagonal entries gives the bracket multiplying $4h^2$ above. The shear cross terms vanish by interchanging directions 2 and 3. In particular the homogeneous anisotropic transition energy must also be subtracted.

## 3. A finite obstruction

The coefficient of $Px$ in $\Delta E_2$ is exactly

$$
 \frac{e_L(1-C^2)}3-\frac14\left\langle
 F\left[2C(\mu-\nu)^2+(1-C)^2(\mu^2+\nu^2)\right]\right\rangle_L .
$$

This follows by expanding $2a_k-2b_k$. The second term cannot cancel the first. Write $T_L=\langle1/u\rangle_L$ with the zero summand set to zero. The factorization $(\mu-\nu)^2=(1-\mu\nu-R)(1-\mu\nu+R)$ gives

$$
 F(\mu-\nu)^2\le (v-v')^2/(u+w),\qquad (v-v')^2\le8(1-C).
$$

Use $4/(u+w)\le1/u+1/w$ and $F\le\min(u,w)$. The subtracted quantity is at most $(1-C)[2CT_L+(1-C)e_L/6]$.

Here $`T_L<3/4<e_L/3`$. For the second bound the moments of $u$ of orders two and four are 6 and 42, so interpolation gives $e_L\ge6/\sqrt7$. For the first, take centered integer momentum indices $j$ so $u\ge4|j|/L$. In each full shell $`\|j\|_\infty=m`$ there are $24m^2+2$ points. Bounding $1/|j|$ by $1/m$ except at the eight corners, where it equals $1/(\sqrt3 m)$, gives a shell sum below $24m$. For odd $L$ summing gives less than $3L^2$. For even $L=2l$ use the same estimate through $l-1$ and at most $(12l^2-6l+1)/l$ in the last shell, again below $3L^2$ overall. This proves the claim after division by $4L^2$.

It follows that the mixed coefficient is strictly positive for every stated finite mode. The next calculation shows that this failure remains of order $k^2$.

## 4. Long-wave coefficients and their signs

Let brackets now denote the Brillouin-zone integral divided by $(2\pi)^3$. Set $e=\langle u\rangle$, $c=\cos(p_1/2)$ and

$$
 J=\left\langle c^2r^2/u^5\right\rangle,\quad
 K=\left\langle r^2/u^3\right\rangle,\quad
 M=\left\langle r^2v^2c^2/u^7\right\rangle,\quad
 T=\left\langle D^2v^2c^2/u^7\right\rangle .
$$

Along nonzero axial modes tending to zero, the direct prefactor divided by $k^2$ tends to $e/24$, and

$$
 \frac{(a_k,b_k,l_k,m_k)}{k^2}\ \longrightarrow\
 \left(0,\frac J8,\frac{K+10M}{64},\frac{7e}{48}+\frac{5T}{8}\right).
$$

**Limit justification.** The finite sums are even in $k$ by inversion. Use centered second differences. In $|p|\le4|k|$ each energy summand is $O(|k|)$, so this region contributes $O(k^2)$ after normalization and division by $k^2$. Outside it, differentiating the smooth frequencies and unit vectors twice bounds the divided difference by a constant times $1/|p|$ near the origin. The sum inside radius $\epsilon$ of this bound is $O(\epsilon^2)$ by shell counting. Elsewhere ordinary Riemann convergence applies. Thus one may calculate the quadratic coefficients by differentiating the limiting integral.

**Calculation.** Both $f_i$ vanish quadratically for fixed nonzero $p$. Use $f_1+C f_2=(1+C^2)(1-R-\mu\nu)+(1-C)^2\mu\nu$ and the coefficient $c^2r/(2u^4)$ of $k^2$ in $1-R-\mu\nu$ to get $b_k$. For the other two coefficients use the autocorrelation of $g(p_1)$ with $g(p_1-k)$. Its quadratic coefficient is $-\langle|\partial_1g|^2\rangle/2$ by integration by parts. This holds also for antiperiodic $g$ since the product is periodic.

Specifically $FR^2=r^2/[uw(u+w)]$. Write $1/(u+w)=\int_0^\infty e^{-t(u+w)}dt$ and $g=e^{-tu}$. The squared derivative of $g/u$ integrated in $t$ gives $5v^2c^2/(4u^7)$. Combining this with $1+C^2=2-k^2/4+O(k^4)$ gives $l_k$.

For $m_k$ the bracket including $F$ can be rewritten as

$$
 (1+C^2)\left[2F+\frac{2r}{u+w}-r(1/u+1/w)+\frac{D^2}{uw(u+w)}\right]
 +\frac{4Cvv'}{u+w}.
$$

The terms from expanding the explicit factors of $C$ give $e/12+\langle D^2/u^3\rangle/16$ after multiplication by $-1/2$. The other terms use the same autocorrelation identity. The sum of squared derivatives for $`ug,\sqrt r\,g,vg`$ integrated in $t$ is $c^2/(2u)$ by elementary integration. The remaining $D$ term gives $5T/8$. Finally

$$
 \langle c^2r/u^3\rangle=e/12,\qquad
 \langle D^2/u^3+8c^2/u\rangle=e .
$$

The first follows by integrating $\partial_1(vc/u)$, the second by expanding the first using $c^2=1-v^2/4$ and permuting axes. All squared derivative integrals here are integrable at the origin. This yields the stated limits.

**Three strict failures.** Since $`J<e/12`$, $K\le2e/3$ and $T\le M\le e/48$ by $v^2r/u^4\le1/4$, the limiting coefficients obey

$$
 [Px]=e/12-J/4>e/16,\qquad
 [x^2]<-11e/384,\qquad [h^2]=-e/16+5T/8\le-19e/384 .
$$

For the middle inequality use $[x^2]=-e/12-J/4+(K+10M)/16$. The first two must vanish for a coordinate change. The last is negative where the clock and isotropic squeeze fit requires positive shear.

## 5. Independent checks

These are approximate long-wave coefficients from direct midpoint quadrature, rounded to four decimals. Write $I$ for a common amplitude on all three squeezes. Interchanging $y,z$ gives the other entries.

| Term | Fixed rule | Einstein with $B=e/4$ |
|---|---:|---:|
| $P^2$ | 0 | 0 |
| $PI$ | 0.5969 | 0.5969 |
| $I^2$ | −0.2985 | −0.2985 |
| $Px$ | 0.1571 | 0 |
| $Py$ | 0.2199 | 0.2985 |
| $x^2$ | −0.1544 | 0 |
| $xy$ | 0.0340 | 0 |
| $y^2$ | −0.0890 | 0 |
| $yz$ | −0.0341 | −0.2985 |
| $h^2$ with $y=-z=h$ | −0.1438 | 0.2985 |

The [replay](metric.txt) also diagonalizes the weighted physical oscillator matrices directly for 36 comparisons on finite cubes, checks the mixed bound at 144 modes, and compares first axial modes up to $L=256$ with independent limiting integrals. It checks this fixed choice of couplings and subtraction. No general exclusion of other metric assignments follows.
