[All studies](../../ORDER.md) · [Original source](../../collection/Clock-Tail/Curvature.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A clock difference at the centre measures the earlier loss

[Guide](README.md) · [Einstein and scalar evolution](../Autonomous-Reader/Gravity.md) · [The two designs and their energy bounds](../Autonomous-Reader/Price.md)

Two clocks begin together. One controls the probes and the other evolves freely in **the same geometry**. On flat spacetime the disturbance of the driving clock has already passed the central receiver when it reads the probes. On the expanding solutions below a small part remains. Its leading coefficient measures the energy supplied to the experiment.

**Classical result.** For the two specified positive-square designs, with all five initial reference slopes equal to one, put
$$
\mathcal L=-\frac{40\pi\langle T-S\rangle}{H^2 M_1^2}.
$$
Both the clock difference and the first probe are sampled inside the central ball of radius $1/4$ in rod labels, at driving clock value $T=3$. For all sufficiently small $H>0$ and sufficiently small nonzero plateau amplitudes $x$,

```math
\begin{aligned}
m=1/2&\ \Longrightarrow\ \mathcal L>0.00466,\\
m=2/3&\ \Longrightarrow\ \mathcal L<0.00464 .
\end{aligned}
```

The same threshold $0.00465$ works without knowing $x$. The expansion scale $H$ and relative calibration of the clocks are supplied. The theorem allows **independent** approaches to zero of $H$ and $x$. It gives no numerical size of the neighbourhood, and observing a difference of order $H^2x^2$ is an additional physical problem.

## 1. Initial data and invariant readings

Use signature $(-+++)$, $D_g=-\Box_g$, Einstein gravity with no cosmological constant, and canonical minimally coupled classical scalars. Distinguish the metric $g$ from the fixed two-component switch $\mathbf g$. Take the flat inverse switches of [Price](../Autonomous-Reader/Price.md), including gain $216\pi$ and the two smooth windows. Use
$$
V=\frac{m^2}{2}|\boldsymbol\chi-m^{-2}\mathbf g(T,\mathbf R)\psi|^2 .
$$
The extra massless clock $S$ enters the stress tensor and has no direct interaction. Allow initial slope $c>0$ for this clock. Compare $T$ with $S/c$. On the initial Euclidean slice, with future unit normal $n$, prescribe

```math
\begin{aligned}
T=S=0,\qquad nT=1,\qquad nS=c,\qquad
\mathbf R=\mathbf y,\quad n\mathbf R=0,\\
\psi=x f(|\mathbf y|),\quad n\psi=0,\qquad
\boldsymbol\chi=n\boldsymbol\chi=0 .
\end{aligned}
```

The signal profile is one through radius ten, with smooth compact taper outside. Define

```math
D_*=4+c^2,\qquad H^2=4\pi G D_*/3,\qquad
\lambda=(1+c^2)/D_* .
```

Thus $c=1$ gives $`D_*=5,\ \lambda=2/5`$. Lengths and slopes are in the sampling units of the preceding calculation. We vary the dimensionless gravitational coupling to take the small-expansion limit.

The initial momentum density vanishes. The extra density above $`D_*/2`$ is $\rho=x^2|\nabla f|^2/2$. With positive expansion convention the angular and radial extrinsic curvatures are $w$ and $w+rw'$ where

```math
w^2=H^2+2G\,r^{-3}\int_0^r4\pi u^2\rho(u)\,du .
```

This solves the [spherical constraints](../Autonomous-Reader/Gravity.md). Both curvatures are **exactly $H$ on the plateau** for every $x$. This removes a possible initial perturbation of order $Hx^2$ from the entire domain needed below.

Let $p(z)$ be the event where $(T,\mathbf R)=(3,z)$. For the normalized smooth nonnegative $h$ of radius $1/4$, write

```math
\langle b\rangle=\int h(z)b(p(z))\,d^3z,\qquad
M_j=-216\pi\langle\chi_j\rangle .
```

This uses label volume. All three samples refer to scalar fields at the same material events, so a change of spacetime coordinates leaves them unchanged.

## 2. Keeping the two small parameters separate

Use harmonic coordinates $(\tau,y)$ with unit initial lapse and zero shift, extending the initial spatial coordinates. Both $S/c$ and $\tau$ obey the homogeneous wave equation with identical Cauchy data. Thus $S/c=\tau$ **exactly**, including the gravitational response. Put $\epsilon=x^2$, $\Psi=\psi/x$, $C=\boldsymbol\chi/x$ and
$$
W=(T-\tau)/\epsilon,\qquad B=(\mathbf R-y)/\epsilon .
$$
Their equations at $\epsilon=0$ are understood by continuation. In particular

```math
D_g W=J,\qquad
J=\Psi\,\partial_T\mathbf g(T,\mathbf R)\cdot(C-m^{-2}\mathbf g(T,\mathbf R)\Psi)
\tag{1}
```

with zero data. Each $B_i$ has the corresponding rod derivative. This sign follows from $D_gT=-\partial_TV$. The equations for $\Psi,C$ use the exact moving labels.

At zero signal the background metric and conformal time are
$$
g_0=-A^6d\tau^2+A^2dy^2,\qquad d\sigma=A^2d\tau,\qquad
\partial_\tau\log A=H\sqrt{\lambda+(1-\lambda)A^4},\qquad A(0)=1 .
$$
The two free time gradients redshift with density proportional to $A^{-6}$ and the rods with $A^{-2}$. Direct differentiation gives
$$
Q=A''/A=H^2(1-\lambda-\lambda A^{-4})
      =H^2(1-2\lambda)+4\lambda H^3\sigma+O(H^4), \tag{2}
$$
where primes use $\sigma$ and $\sigma(0)=0$.

On a fixed neighbourhood of the experiment through $\tau=13/4$ one has, in any fixed finite number of derivatives,
$$
W,B,\Psi,C=O(1),\quad g-g_0=O(H^2\epsilon),\quad
J=J_0+O(H+\epsilon),\quad M_j/x=1+O(H+\epsilon).
\tag{3}
$$
Subscript zero on a source means the *flat frozen-label* problem with unit input, hence the linear calibration in the last estimate. Here and below the constants can be common to the two masses and both $c=1,\sqrt2$.

For precision about (3), use the [harmonic evolution argument, section 4](../Autonomous-Reader/Gravity.md). On a bounded domain of dependence, the reduced Einstein and scalar equations are quasilinear waves with common principal part. Initial metric and first derivatives match the background on the plateau, including the gauge derivatives fixed by harmonicity. After rescaling, the scalar sources in (1) and its companion equations are smooth at $\epsilon=0$. The unscaled signal, probes and potential enter the stress with a factor $\epsilon$. The reference derivatives differ from their coordinate values by $O(\epsilon)$ for $T,\mathbf R$ and by zero for $S/c$. Thus the metric difference equation has inhomogeneous forcing $O(G\epsilon)$ plus terms homogeneous in the metric difference and its derivatives. Terms from the changed principal part acting on the smooth background obey the same linear bound.

In a high Sobolev norm including first derivatives, the difference estimate on the reduced system first gives bounded rescaled fields by continuation about the regular zero-load solution. For the metric alone its difference norm $E_g$ then satisfies $`E_g(t)\le C_*\int_0^t(E_g+H^2\epsilon)\,du`$. This yields the factor in (3). Smooth data allow spare derivatives for parameter differences and Sobolev embedding. Equivalently, one can insert $g=g_0+H^2\epsilon k$ in the reduced equations and divide the metric difference equation by $H^2\epsilon$. Each nonlinear difference has a smooth divided difference, and $`8\pi G/H^2=6/D_*`$. The new metric variable has zero initial difference data. At the corner it solves a linear forced wave equation with bounded smooth sources. This gives a regular extension of $k$ and finite-order parameter derivatives by the same wave estimates. Total stress conservation propagates the harmonic constraints.

The initial radius ten leaves room for these estimates and for a wall at radius $4.25$ through the readout. Restrict the neighbourhood so coordinate propagation speeds are below $1.1$ and all relevant material events are interior. The material map is a small $C^1$ perturbation of the identity with timelike clock gradient, hence injective with smooth inverse on the patch. Shrink again so sources lie in $|y|\le1.02,\ 0\le\tau\le1.52$, and output points have $|y|\le0.27,\ \tau\ge2.98$. The underlying background conformal separation is then strictly timelike, uniformly over every such pair. The use of the plateau avoids any assertion of small perturbations at spatial infinity.

## 3. A comparison that preserves the factor $H^2$

Let $W_b$ solve $D_{g_0}W_b=J$ with zero data, using the **actual** source from (1) in harmonic coordinates. Subtract the equations,
$$
D_{g_0}(W-W_b)=(D_{g_0}-D_g)W .
$$
By (3) the right side is $O(H^2\epsilon)$ in sufficiently many derivatives. A linear wave estimate on the same slab gives
$$
W-W_b=O(H^2\epsilon). \tag{4}
$$
This step matters when $\epsilon$ is much larger than $H^2$. Merely replacing $J$ with its limiting value in the original wave equation could leave an error $O(\epsilon)$ in $W$ before division by $H^2$.

In conformal time $(\partial_\sigma^2-\Delta-Q)(AW_b)=A^3J$. Denote flat retarded propagation by $R_0$. Its direct term vanishes at every actual output event because the source misses the past cone surface. The next term is $R_0 Q R_0$. At a strictly timelike pair the kernel of $R_0^2$ is $1/(8\pi)$ by spherical averaging. Inserting the intermediate time multiplies this by $(\sigma_o+\sigma_e)/2$ since reflection about the spacetime midpoint exchanges the two cone factors. Here $o,e$ denote output and emission. Terms with at least two insertions are $O(H^4)$ uniformly. Indeed the positive cone convolutions majorize them with $`\|Q\|_\infty=O(H^2)`$ on a bounded interval, as in [the background propagator proof](../Autonomous-Reader/Gravity.md).

The source measure after rescaling and converting back to harmonic time is $`A_e^5 J\,d\tau_e\,d^3y_e`$. Divide by $A_o$ for the outgoing field. Relative to the background spacetime volume this gives the factor $(A_o A_e)^{-1}$. By (2) the interior kernel in that volume, multiplied by $8\pi/H^2$, is
$$
(1-2\lambda)+H(4\lambda-1)(\tau_o+\tau_e)+O(H^2).
$$
In particular the propagation sign is positive for positive $Q$. The volume can be replaced by the actual $dV_g$ with relative error $O(H^2\epsilon)$. The output time is $3+O(\epsilon)$ and the output weight has integral one. Define

```math
I=\int J\,dV_g,\qquad I_0=\int J_0\,dt\,d^3y,\qquad
J_*=\int(3+t)J_0(t,y)\,dt\,d^3y .
```

All integrals here cover the complete compact source for this experiment. Combining the kernel with (4) yields

```math
\boxed{\displaystyle
\frac{8\pi\langle T-S/c\rangle}{H^2x^2}
=(1-2\lambda)I+(4\lambda-1)H J_*+O(H^2+x^2).}
\tag{5}
```

The remainder includes metric feedback. There is no unsuppressed $x^2/H^2$ term. The cone argument was applied to the background comparison only, without assuming that the curved, perturbed spacetime has a sharp wave front with zero interior response.

## 4. The sign and the decision

In the flat frozen calculation extend the initial unit plateau as a constant. This leaves the local solution unchanged. Take $E(t)$ to be the spatial integral of the kinetic and gradient energies of $\Psi_0,C_0$ plus $\tfrac12 m^2|C_0-m^{-2}\mathbf g(t,y)\Psi_0|^2$. These densities have bounded support. Differentiating the energy, the equations cancel all terms except the explicit switch derivative

```math
E'(t)=-\int J_0(t,y)\,d^3y .
```

The initial energy is zero. At $t=3/2$ the switch has closed and the energy is exactly the frozen $E_0$ of [Price, section 3](../Autonomous-Reader/Price.md). Hence $I_0=-E_0$ and $I=-E_0+O(H+x^2)$. This determines the sign without assigning a conserved global energy to the expanding spacetime.

There is also a direct interpretation of $I$. Integrate $D_g T=x^2J$ through the material tube of radius $4.25$ from the initial slice to $T=3$. The disturbance misses the side wall at zero expansion with strict margin, preserved by continuous dependence for small $H,x$. On the wall the background current has no outward flux. Thus the physical normal-derivative charge change of [Price, section 5](../Autonomous-Reader/Price.md) equals $x^2 I$. This auxiliary identity is a check. No wall measurement enters $\mathcal L$.

For $c=1$, equation (5) becomes

```math
\mathcal L=-\frac{x^2}{M_1^2}\left[I+3H J_*+O(H^2+x^2)\right]
=E_0+O(H+x^2) .
```

The denominator is safe for $x\ne0$ near the corner by (3). The [rational energy bounds](../../collection/Autonomous-Reader/prices.txt) give $E_0>0.004707$ for $m=1/2$ and $E_0<0.004514$ for $m=2/3$. Take a common rectangle where the last absolute error is below $0.00004$. This proves both strict margins. The signal and probes change sign with $x$ while the geometry and clocks are unchanged. The same decision therefore handles either incoming sign.

For other fixed $c$ with $\lambda\ne1/2$ the factor $40\pi$ can be replaced by $8\pi/(1-2\lambda)$ when comparing $T$ with $S/c$. This normalization becomes singular as the two homogeneous contributions approach equality.

## 5. When the passive clock starts faster

Set $c=\sqrt2$. The second time field now makes $\lambda=1/2$, so the term proportional to the unweighted charge disappears. Equations (4)–(5) give

```math
\frac{8\pi\langle T-S/\sqrt2\rangle}{x^2}
=H^3 J_*+O(H^4+H^2 x^2),\qquad
J_*=\int_0^{3/2} E(t)\,dt-\frac92 E_0 . \tag{6}
```

The second equality is integration by parts. Section 6 proves $`J_*>0`$ for both specified designs. In the weak-signal limit followed by small expansion, or on paths $x^2=o(H)$, this is a genuine cubic term in $H$, with the opposite sign to the slower-clock case. A cubic law uniform over all paths would need additional control of the metric response.

In fact the potentially competing coefficient has a definite mathematical prescription. Let $`k_*`$ be the corner value of the rescaled metric difference from section 2, raise its indices with the flat metric and put $`W_*=R_0J_0`$. Harmonic coordinates give $D_g=-g^{ab}\partial_a\partial_b$. Thus the limit of $(D_{g_0}-D_g)W/(H^2x^2)$ is $`-k_*^{ab}\partial_a\partial_b W_*`$. In (6) one may isolate the term $`H^2x^2 K_*`$ with

```math
K_*=-8\pi\int h(y)\,\left(R_0\{k_*^{ab}\partial_a\partial_b W_*\}\right)(3,y)\,d^3y ,
```

leaving error $O(H^4+H^3x^2+H^2x^4)$ by smooth parameter dependence. The source here can extend beyond the switch. No vanishing or nonvanishing of $`K_*`$ is assumed. Using the uncalibrated difference $T-S$ at this new slope would already introduce a background offset.

## 6. A finite check that the cubic coefficient survives

Here is a separate sign proof for (6). It uses the sixteen rational cells in [the frozen-energy estimate](../Autonomous-Reader/Price.md), with their definitions of $v_-,v_+,D_c,H_c,M,P,w,G,K_i,\beta=m^{-2}$ and the spatial target density $\rho$. All waves in this section are the flat frozen ones. Write

```math
F=\mathbf g\Psi_0,\qquad L=\mathbf g\cdot(C_0-\beta F),\qquad
a(t)=\|F(t)\|_{L^2_y},\quad b(t)=\|L(t)\|_{L^2_y} .
```

The norm of $F$ uses both probe species together. Define $\Omega_m=\sqrt{-\Delta+m^2}$. The free part of the instantaneous energy of a field forced by $F$ with zero incoming disturbance equals

```math
\int_{s<t'<t}\langle F(t'),\cos((t'-s)\Omega_m)F(s)\rangle\,ds\,dt' .
```

This follows from the sine and cosine evolution of the displacement and velocity. Include the corresponding massless expression for $L$. The remaining interaction energy is $\beta a(t)^2/2-\langle F(t),C_0(t)\rangle$, with $C_0$ the sine propagator applied to $F$. In (6) the free-energy pairs therefore carry weight $-(3+t')$. The sine operator has norm at most $t'-s$ and the cosine has norm at most one. For the probe pairs together the absolute negative contribution is bounded by the kernel $3+2t'-s$ times $a(t')a(s)$ for $t'>s$. For $L$ use $3+t'$ times $b(t')b(s)$. There is a further reduction for probe pairs spanning different windows, derived next.

Index the sixteen time cells by $j$. Write $[a_j,c_j]$ for a cell, $i=1,2$ for its window, and $d_j=D_c$. Define

```math
\begin{aligned}
r_j&=\begin{cases}
GK_1/(v_--GK_1)&i=1,\\
0&i=2 ,
\end{cases}\\
B_j&=\frac{M(1+r_j)}{2-H_c}+\beta\min(G,0.625/d_j),\\
l_j&=\frac{w(2-H_c)(1-0.134G/d_j)}{v_+},\qquad
u_j=\frac{wP}{d_j}.
\end{aligned}
```

For an early cell the second row of the inverse gives $`v_-|g_2|\le GK_1|\mathbf g|_1`$. Hence $|g_2|\le r_j |g_1|$. In late cells $g_1=0$ exactly. In either case $`|\mathbf g|_1\le(1+r_j)|\mathbf g|_2`$, so $b(t)\le B_j a(t)$ by the pointwise bounds on the probes and signal. Probe pairs from different windows share only species two, giving the factor $r_j$ of the early cell. Finally the pointwise upper and lower switch estimates imply

```math
l_j\le z_j=\frac{1}{\|\rho\|_2}\int_{a_j}^{c_j}a(t)\,dt\le u_j .
```

Here the lower estimate keeps just the principal probe in each window. It uses $2-H_c\le\Psi_0\le P$.

Put $c=\max(c_j,c_k)$ and $a=\min(a_j,a_k)$ just in the following matrix. Take $R_{jk}=1$ in the same window and $R_{jk}=r_j+r_k$ across windows. Define

```math
N_{jk}=\tfrac12[(3+2c-a)R_{jk}+(3+c)B_jB_k],\qquad
D=8\beta\,\mathrm{Id}-N .
```

Symmetrizing the pair bounds and applying Cauchy–Schwarz to $\int a(t)^2dt$ on cells of length $1/16$ give $`J_*/\|\rho\|_2^2\ge z^\top D z`$. With $p=(l+u)/2$ and $d=(u-l)/2$ componentwise, a rational lower bound is
$$
p^\top Dp-2d^\top|Dp|-d^\top N d .
$$
For the remainder this drops the positive diagonal $`8\beta\|z-p\|^2`$ and uses entrywise nonnegativity of $N$. The table gives outward bounds from the finite sums. Use the exact cell formulas of [prices.py](../../collection/Autonomous-Reader/prices.py), with $G=0.135,0.095$ respectively. No quadrature of an evolved wave is involved.

| Mass | First term above | Second magnitude below | Third magnitude below | Lower bound for $`J_*/\|\rho\|_2^2`$ |
|---|---:|---:|---:|---:|
| $1/2$ | 0.0566041 | 0.0091481 | 0.0008608 | 0.04659 |
| $2/3$ | 0.0041773 | 0.0015790 | 0.0002577 | 0.00234 |

Since $`\|\rho\|_2^2\ge3/(4\pi)`$ by normalization on the unit ball, $`J_*>0.0111`$ and $`J_*>0.00055`$ respectively. These one-sided estimates certify the sign. They do not separate the two designs at the degenerate slope.

The conclusions concern classical solutions over one finite experiment. The central observables require an apparatus able to compare the clocks at the stated precision and to collect the specified smearing. Neither the initial correlation of the two clocks nor the resolution of such an apparatus follows from this propagation argument.

## Reproduce the two strict inequalities in section 6

This standalone Python calculation uses exact fractions throughout. The end cells have probability $(1/16-0.025)/0.45=1/12$ and the inner cells have probability $5/36$.

```python
from fractions import Fraction as Q

def certify(m, G):
    beta = 1/m**2
    K = [Q('.134')+beta*Q(z) for z in ('.5475', '.09125')]
    cells = []
    for i in range(2):
        for j in range(8):
            a = i+Q(j,16)
            c = a+Q(1,16)
            w = Q(1,12) if j in (0,7) else Q(5,36)
            z = m*m*(3-a)**2
            v = 27*m*m*(1-z/8+z*z/192-z**3/9216)
            z = m*m*((3-c)**2-Q(25,16))
            top = 27*m*m*(1-z/8+z*z/192)
            d = v-G*K[i]
            r = G*K[0]/d if i == 0 else Q(0)
            t = c*c/2 if i == 0 else c/2-Q(1,8)+(c-1)**2/2
            q = Q('1.23')*t
            H = 1/(1-t*(beta+q)*G**2)
            M = q*G*H
            B = M*(1+r)/(2-H)+beta*min(G,Q('.625')/d)
            lo = w*(2-H)*(1-Q('.134')*G/d)/top
            hi = w*(1+t*G*M)/d
            assert 0 < lo <= hi
            cells.append((i,a,c,r,B,(hi+lo)/2,(hi-lo)/2))
    value = Q(0)
    for i,a,c,r,B,p,d in cells:
        Dp, Nd = 8*beta*p, Q(0)
        for k,b,e,s,C,u,v in cells:
            R = 1 if i == k else r+s
            N = ((3+2*max(c,e)-min(a,b))*R+(3+max(c,e))*B*C)/2
            Dp -= N*u
            Nd += N*v
        value += p*Dp-2*d*abs(Dp)-d*Nd
    return value

assert certify(Q(1,2), Q('.135')) > Q('.04659')
assert certify(Q(2,3), Q('.095')) > Q('.00234')
```
