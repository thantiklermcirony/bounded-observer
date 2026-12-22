[All studies](../../ORDER.md) · [Original source](../../collection/Structure/Tensor.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# When curvature disappears from expansion, it still acts on waves

[Chapter guide](README.md) · [Field equations](../Return-Field/Dynamics.md) · [Background and constants](../Return-Field/Repair.md) · [Calculation](../../collection/Structure/tensor.py) · [Output](../../collection/Structure/tensor.txt)

**Conditional result.** The spatial field in the closed example cancels the curvature contribution to the expansion rate. Stretch space differently along two directions and the same field resists the stretch. Its restoring force has a coefficient fixed by the curvature measured with distances. Replacing all matter by a pressureless fluid loses this prediction.

With the example's chosen parameters and initial data, the effect is small enough to bound. For every allowed expansion history in the energy envelope used below, the change in today's tensor amplitude is at most **0.0003644956** per unit initial amplitude. The signed difference first reverses between spatial harmonic degrees **190 and 191**. This concerns linear evolution of a specified perturbation. No measured sky spectrum enters this result.

## 1. The background and what a distance can test

Use $U=e^{i\alpha}S$, where the target metric is locally $d\alpha^2+d\Omega_3^2$. The background $S$ is the identity on the unit round three-sphere $(S^3,\gamma)$ and $\alpha$ is spatially homogeneous with the potential in [Repair §1](../Return-Field/Repair.md). Write $c_m=\kappa/(2K)>0$, with $K>0$. In cosmic time $t$, $H=\dot a/a$, $w=a_0^{-2}$, $y=a_0/a=1+z$ and $e=(\dot\alpha^2+m^2\sin^2\alpha)/2$. The spatial map contributes $\rho_S=3\kappa/(2a^2)$ and $p_S=-\kappa/(2a^2)$. Hence

$$
 H^2=\frac{\Lambda}{3}+\frac{c_m e}{3}+B y^2,\qquad
 B=(c_m/2-1)w.
$$

Take light speed and the reference ruler to be one. In this geometry the transverse comoving distance is

```math
 D_M(z)=\frac{1}{\sqrt w}\sin\left(\sqrt w\int_0^z \frac{du}{H(u)}\right),\qquad
 w=\frac{1-(H\,dD_M/dz)^2}{D_M^2}.
```

The second identity holds where $D_M\ne0$, with the usual FLRW light propagation assumptions. See [Clarkson, Bassett and Lu, Eq. (2)](https://arxiv.org/pdf/0712.3457).

Call the extra tensor restoring coefficient in cosmic time $\mu_T^2$. Section 2 gives

$$
 \boxed{\mu_T^2=\frac{2c_m}{a^2}=4(B+w)y^2.} \tag{1}
$$

In [Repair](../Return-Field/Repair.md), $c_m=2$ so $B=0$. A positive distance curvature $w$ then requires $\mu_T^2=4wy^2$ with no further parameter. The same theory predicts a linked transverse matter response in §3. A nonzero tensor mode obeying the zero-stress equation throughout an interval at the same geometry would contradict (1) if other shear sources were excluded. The assumptions include the particular spatial map and its derivative action. A varying background component could complicate inferring $B$, and another elastic medium could also generate shear.

## 2. Tensor equation

Write $d\eta=dt/a$, $\mathcal H=a'/a$ with prime denoting conformal time differentiation. Use the spatial connection $D$ of $\gamma$, and $D^2=D_iD^i$. The needed unit-sphere harmonics are as follows. The index $n$ is the spatial degree, written $k$ in [Lindblom, Taylor and Zhang, Table 1 and Eqs. (15)–(20), (35)–(47)](https://arxiv.org/pdf/1709.08020).

| Harmonics | $-D^2$ eigenvalue | Degrees | Multiplicity |
|---|---|---|---|
| Transverse vectors | $n(n+2)-1$ | $n\ge1$ | $2n(n+2)$ |
| Transverse traceless tensors | $n(n+2)-2$ | $n\ge2$ | $2(n-1)(n+3)$ |

Perturb the spatial metric to $a^2(\gamma_{ij}+h_{ij})$ with $D^i h_{ij}=0$ and $`h^i{}_i=0`$. The variation of $`S^*d\Omega_3^2`$ due to a displacement $X$ is $D_iX_j+D_jX_i$. Its contraction with every such tensor integrates to zero by parts. But the mixed spatial stress also varies when the metric raises an index. Since the unperturbed pullback is $\gamma$, this gives

```math
 (\delta T^i{}_j)_{\rm TT}=-\frac{\kappa}{a^2} h^i{}_j.
```

All isotropic terms, including those from the homogeneous phase and potential, drop out of this mixed trace-free projection. The linear Hamiltonian and momentum constraints have no tensor source by trace and divergence. The perturbed map equation has no tensor source either, since the connection variation contracted on its two lower spatial indices is zero.

For the unit sphere, commuting the derivatives in the spatial Ricci variation gives $(-D^2+6)h_{ij}/2$ with both indices down. Raising the first index subtracts $`2h^i{}_j`$. The time contribution to the mixed spacetime Ricci variation adds $(h''+2\mathcal H h')/(2a^2)$, with the spatial variation scaled by $a^{-2}$. Thus each real unit-normalized tensor amplitude $T$ satisfies

```math
 T''+2\mathcal H T'+\underbrace{[n(n+2)+2c_m]}_{\lambda_T}T=0,
 \qquad
 \ddot T+3H\dot T+\left[\frac{n(n+2)}{a^2}+\mu_T^2\right]T=0 . \tag{2}
```

Its quadratic action is $`(K/4)\int a^2[(T')^2-\lambda_T T^2]\,d\eta`$, with the kinetic normalization from the extrinsic-curvature term. Equation (1) follows. The correction vanishes as $a^{-2}$ and leaves the characteristic speed unchanged. It cannot be read as a constant vacuum particle mass.

## 3. The constrained vector equation

Let $X$ be a transverse displacement of the spatial map. For the metric choose lapse $a$, transverse shift $s^i$ and unperturbed spatial metric. Thus $g_{0i}=a^2s_i$ and $g_{00}=a^2(-1+s_is^i)$ through the required order. With a spatial metric vector perturbation $D_iF_j+D_jF_i$ one would use $X-F$ and $s-F'$ after fixing the spatial coordinates. The exceptional Killing modes are treated below. The scalar lapse constraint has no transverse linear source.

For a unit-normalized real vector harmonic set $d=n(n+2)-3$. Use $X,s$ also for its two amplitudes. The quadratic action is

```math
 I_V^{(2)}=\frac12\int a^2\left\{\kappa[(X'-s)^2-dX^2]+K d s^2\right\}\,d\eta.
```

Three contributions fix the signs and factors.

* The normal derivative of the map is $(X'-s)/a$ at first order. The homogeneous phase has no spatial derivative for the shift to act on.
* The spatial Dirichlet energy Hessian at the identity is $\int (|DX|^2-2|X|^2)$ with unit-sphere volume measure. To see the curvature term, embed both spheres in $\mathbb R^4$ and perturb a unit position $x$ to $x+\epsilon X-\epsilon^2|X|^2x/2$. The ambient derivative of tangent $X$ contributes $|DX|^2+|X|^2$. Normalization subtracts $3|X|^2$ at order $\epsilon^2$. Thus the integrated result is $dX^2$ per harmonic.
* The transverse shift contributes $(K a^2/4)\int |D_i s_j+D_j s_i|^2$ to the Lagrangian. Integration by parts uses $D^i D_j s_i=2s_j$ and gives the factor $2d$ inside this integral.

The momentum constraint and map equation are

$$
 (d+2c_m)s=2c_m X',\qquad
 [a^2(X'-s)]'+a^2 dX=0.
$$

At $n=1$, $d=0$. The six harmonics are Killing fields, as the integrated symmetric derivative just showed. The constraint requires $s=X'$. A time-dependent spatial isometry removes the pair. There is no independent rotation relative to the geometry in this single spatial medium. Dividing by $d$ here would introduce a spurious mode.

For $n\ge2$ elimination of the shift gives

```math
 I_{\rm red}^{(2)}=\frac{\kappa}{2}\int a^2
 \left[\frac{d}{d+2c_m}(X')^2-d X^2\right]d\eta,\qquad
 X''+2\mathcal H X'+\underbrace{(d+2c_m)}_{\lambda_V}X=0. \tag{3}
```

The spatial vector Einstein equation $s'+2\mathcal Hs=-2c_mX$ follows by differentiating the shift solution and using (3). The map's anisotropic stress is $\kappa(D^i X_j+D_j X^i)/a^2$ in this gauge. An unsourced dust shift instead obeys $(a^2s)'=0$ because a perfect fluid has no linear shear stress. Enforcing both on an interval forces $X=s=0$ for $n\ge2$.

The closed example gives $\lambda_V=(n+1)^2$, $\lambda_T=(n+1)^2+3$. The difference of three at equal degree persists for arbitrary positive $c_m$. These are distinct harmonic families. Their multiplicities differ. Both have positive kinetic and restoring coefficients. For either amplitude $q$,

$$
 \frac{d}{d\eta}\frac{(q')^2+\lambda q^2}{2}
 =-2\mathcal H(q')^2\le0 .
$$

This proves a linear bound on an expanding branch through all phase reversals. It says nothing about nonlinear or scalar stability. [Chen et al., §§IV–V](https://arxiv.org/pdf/astro-ph/9702006) studied the identity map on a prescribed background. Their negative mode is a longitudinal $n=1$ perturbation. Their zero modes and our constrained rotations also require different treatment of the metric. A related flat-space calculation with three canonical spatial scalars is [Lin, Eqs. (19)–(26)](https://arxiv.org/pdf/1307.2574), where spatial gradients likewise affect vector and tensor propagation.

## 4. Three predictions tied together

The zero tensor stress control has a second interpretation **inside the same theory**. For $n\ge2$ the longitudinal rod displacement $r$ in [Scalar, Eq. (1)](Scalar.md) obeys the same equation as that control when $c_m=2$. Write $j=0,1,2$ for the scalar rod, transverse rod and metric tensor sectors, respectively. Their restoring coefficients in conformal time satisfy

$$
 \boxed{\lambda^{(j)}=n(n+2)+j^2\qquad(c_m=2).}
$$

In fact the three coefficients all gain $2c_m-4$ if the coupling is changed on the same identity-map branch, with the background adjusted accordingly. For the scalar this follows because the trace-free Einstein equation then gives $\Psi-\Phi=2c_m r$ in the notation of [Scalar §1](Scalar.md). The Jacobi operator on the identity map is unchanged. The phase density perturbation is a separate variable. This relation imposes no equality between the actual initial amplitudes in the three sectors.

### A transfer prediction with the rapid oscillations left in

Keep the geometry fixed. Compare the solution of (2) with a zero tensor stress control on exactly the same expansion history. The latter is obtained by setting only the extra tensor restoring term to zero. One possible control replaces the spatial map by an isotropic perfect fluid with the same background density and pressure. Dust alone would generally alter the expansion. Normalize both modes to $T=1,T'=0$ at $Y=1+z=10600$ as a choice of transfer basis. A physical linear amplitude would be much smaller. Define

$$
 \Delta_n=T_{\lambda_0}(\text{today})-T_{\lambda_1}(\text{today}),
 \qquad \lambda_0=\lambda^{(0)}=n(n+2),\qquad \lambda_1=\lambda^{(2)}=\lambda_0+4 .
$$

Use [Repair, Eqs. (1)–(2)](../Return-Field/Repair.md) on $1\le y\le Y$ in the form

$$
 H^2=A+C y^3(1+\delta),\quad |\delta|\le 0.00003,\quad
 A=0.00080594,\quad C=0.00034124,\quad w=10^{-7}.
$$

No bound on derivatives of $\delta$ is required.

**Uniform estimate.** Define the retarded integral

```math
 (Vg)(\eta)=\int_{\eta_i}^\eta\frac{du}{a(u)^2}
           \int_{\eta_i}^u a(v)^2g(v)\,dv .
```

For the damped oscillator with $\lambda>0$ the absolute impulse response at $u$ to a unit initial derivative at $v$ is bounded by the zero-frequency response $a(v)^2\int_v^u a(s)^{-2}ds$. Until the first stationary point the solution is positive and $(a^2T')'=-\lambda a^2T\le0$. Thereafter the energy inequality bounds its magnitude by its first maximum, while the zero-frequency response keeps increasing. The difference equation has forcing $4T_{\lambda_1}$ and zero initial data. Since $|T_{\lambda_1}|\le1$,

$$
 |\Delta_n|\le 4(V1)(\text{today})\le 0.0003644956 \quad(n\ge2). \tag{4}
$$

The final numerical bound comes from the first integral computed below. For a looser hand estimate use $H^2\ge C(1-0.00003)y^3$ and extend the lower limit of the next integral to zero. This gives $8w/[5C(1-0.00003)]<0.000469$.

**Three transfers.** Denote today's responses to the same unit normalization and zero initial derivative by $r_n,X_n,T_n$ for the three sectors. Thus $\Delta_n=r_n-T_n$. The transfer of the transverse displacement is one quarter of the way from the scalar to the tensor transfer, with a controlled error. More precisely,

$$
 |T_n-4X_n+3r_n|\le 12(V^2 1)(\text{today})\le 0.00000003632572 \qquad(n\ge2).
$$

Indeed let $R_b$ be the forced oscillator response with coefficient $b$ and zero initial data. Then $|R_b g|\le V|g|$ by the impulse argument. Put $b=n(n+2)+1$, $c=b+3$. As functions of time, $X-r=-R_b r$ and $T-r=-4R_c r$. Subtracting the two forced equations gives $R_b-R_c=3R_bR_c$. Therefore $T-4X+3r=12R_bR_c r$. The second integral below bounds the result since $|r|\le1$. These normalized responses compare different excitations. They would require a model of initial conditions to become a test of measured amplitudes.

**The sign.** For these same initial conditions the bounds in [the output](../../collection/Structure/tensor.txt) give the first sign change on the discrete spectrum. All differences are signed, in units of the initial amplitude. This avoids dividing by a control that can cross zero.

| Spatial degree $n$ | Lower bound on $\Delta_n$ | Upper bound |
|---:|---:|---:|
| 2 | 0.0003641687 | 0.0003642536 |
| 106 | 0.0001577426 | 0.0001578827 |
| 190 | 0.0000000504 | 0.0000005201 |
| 191 | −0.0000007138 | −0.0000002340 |
| 200 | −0.0000064923 | −0.0000059075 |

Every integer $2\le n\le190$ gives a positive difference and every $191\le n\le200$ a negative one. No sign claim is made above 200. A stronger restoring term can advance the oscillation to the other side of a minimum. The spatial degree labels a three-dimensional eigenfunction, distinct from a multipole on our two-dimensional sky. Adjacent degrees here need not be separately measurable. The mode spacing, initial data, propagation of light, other sources of anisotropic stress and observational errors all matter for any sky test. Even the sign change can move if the initial derivative, curvature radius or background parameters change.

## 5. How the bounds can be checked

Run `python tensor.py` with Python 3.9 or later. The script uses integers and rational numbers. It checks the vector elimination identities on sample parameters, an analytic integral with known value and two enclosures of the transfer. These computations assume the equations derived above.

**Positive integrals.** Write $x=y^{-1/2}$, $x_i=Y^{-1/2}$, $a=a_0 x^2$,

```math
 F(x)=[1+\delta(x)+(A/C)x^6]^{-1/2},\qquad
 f(x)=\frac{d\eta}{dx}=2\sqrt{w/C}\,F(x).
```

For $L=10000$ let $u_k=(LV)^k1$ with $u_0=1$. Then

```math
 u_k(x)=\frac{4wL}{C}\int_{x_i}^x t^{-4}F(t)J_k(t)\,dt,\qquad
 J_k(t)=\int_{x_i}^t r^4 F(r)u_{k-1}(r)\,dr.
```

Both $u_k$ and $J_k$ are nonnegative and nondecreasing. The upper and lower envelopes for $F$ decrease, even if $F$ itself does not. On a grid of $N$ intervals, use the upper envelope at the left edge and moments at the right edge to bound each increment above. Use the other edges and lower envelope to bound below. Extend the upper integral down to $\lfloor N x_i\rfloor/N$ and shorten the lower to $\lceil N x_i\rceil/N$. Integrate $t^{-4}$ and $r^4$ exactly on each cell. Integer square roots and division round outwards at scale $10^{26}$. For $F=1$, $x_i=1/2$, the check is $u_1(1)=(4wL/C)(1/10-1/24+1/480)$.

Since $T_\lambda=1-\lambda VT_\lambda$ and $|T_\lambda|\le1$, iteration gives

$$
 \Delta_n=\sum_{k=1}^{13}
 [(-\lambda_0/L)^k-(-\lambda_1/L)^k]u_k(1)+R,\qquad
 |R|\le[(\lambda_0/L)^{14}+(\lambda_1/L)^{14}]u_{14}(1).
$$

Subtract the coefficients before multiplying by the common moments. At $N=65536$ this direct method gives (4) but fails to determine the signs at 190 and 191.

**A bound on the error of the difference itself.** Use the same integral calculation for the smooth reference $\delta=0$ at $N=393216$. A separate estimate controls the change to every allowed history. For $\omega=\sqrt\lambda$, let $`Z_\omega=(T_\lambda,T'_\lambda/\omega)^\top`$, retaining the conformal derivative in this definition. Then

```math
 \frac{dZ_\omega}{dx}
 =\left[\omega f(x)
 \begin{pmatrix}0&1\\-1&0\end{pmatrix}
 -\frac4x\begin{pmatrix}0&0\\0&1\end{pmatrix}\right]Z_\omega .
```

The homogeneous evolution never increases the norm of this two-component state because the rotation contributes zero to its derivative. The squared norm is proportional to the oscillator energy. Its use here imposes no flatness condition on the spatial geometry.

Mark reference solutions with a star. The energy envelope and the derivative of the inverse square root imply $`f,f_*\le M=0.0343`$ and $`|f-f_*|\le E=5.16\cdot10^{-7}`$. Write $p=\sqrt{\lambda_0}$, $q=\sqrt{\lambda_1}$, $D=Z_p-Z_q$, $\ell=x-x_i$. Integrating the forced differences against a contraction gives

```math
 \|Z_q-Z_{q*}\|\le qE\ell,\qquad
 \|D_*\|\le(q-p)M\ell.
```

In the evolution of $`D-D_*`$ the three forcing terms have norm bounded in sum by

```math
 pE\|D_*\|+(q-p)(E+M\|Z_q-Z_{q*}\|).
```

Integrate over $\ell\le1$ and use $q-p=4/(p+q)$ to obtain

```math
 |\Delta_n-\Delta_{n*}|
 \le (q-p)E[1+(p+q)M/2]\le E(2/n+2M).
```

Intersect this widened enclosure with the direct one. It separates the adjacent signs without simulating a phase of mass $10^{11}$ or assuming that the phase exactly equals an averaged fluid. The remaining task for observations is to project the perturbations through a specified source and measurement model. Neither this conditional effect nor the background fit identifies dark matter.
