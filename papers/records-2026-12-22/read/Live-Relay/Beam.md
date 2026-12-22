[All studies](../../ORDER.md) · [Original source](../../collection/Live-Relay/Beam.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# What a finite pulse measures while it gravitates

[Guide](README.md) · [Homogeneous background](../Reading-Law/Dynamics.md) · [Spatial transport](../Reading-Law/Returns.md) · [Exact Taylor checks](../../collection/Live-Relay/beam.py)

This is the comparison with zero axion coupling $h=0$. Two independent light pulses traverse a dynamical solution of the Einstein equations. Their transverse electric amplitude and polarization rate measure the change of the transverse length scale along each ray. At short range the sum of the two readings gives expansion and the difference gives a spatial connection coefficient. **The effect of loading the pulses depends on which endpoints are compared.** It enters at third order for fixed flight time. For fixed receiving stations the cubic contribution cancels and a fourth-order term remains.

## 1. An exact solution sector

Use $8\pi G_{\rm Newton}=1$ and the [shifted magnetic action](../Sourced-Room/Dynamics.md) with reading metric $dz^2+e^{Pz}(dx^2+dy^2)$, $P=2p>0$, and $L_B=(g/P)e^{Pz}dx\wedge dy$. The ordinary field of that sector stays zero. Add two ordinary, independent Maxwell fields with Lagrangian $-F_{\mu\nu}F^{\mu\nu}/4$ each. The spatial coordinates are $Z\in\mathbb R$ and periodic $x,y$ of coordinate area $\mathcal A$. The two transverse readings are the corresponding circle-valued coordinates with the same periods. This changes the global topology of the earlier example. No finite total background energy is assumed.

Set $u=t-Z,\ v=t+Z$ and

```math
 ds^2=-e^{2\lambda}du\,dv+r^2(dx^2+dy^2),\qquad
 T=T(u,v),\qquad z=z(u,v).
```

Write $l^2=e^{Pz}/r^2$, $b=(g/P)l^2$. The dual of $\widehat F=(g/P)e^{Pz}dx\wedge dy$ is a multiple of $du\wedge dv$ depending only on the base, hence closed. Take vector profiles with two real components and set
$$
 F_+=du\wedge(f_{+x}(u)dx+f_{+y}(u)dy),\qquad
 F_-=dv\wedge(f_{-x}(v)dx+f_{-y}(v)dy).
$$
The Hodge dual rotates the transverse one-form by a constant quarter-turn with a sign depending on direction. The factors of $r$ and $e^\lambda$ cancel. Both source-free Maxwell equations hold for arbitrary smooth profiles. Their only stress components are $|f_+|^2/r^2$ in $uu$ and $|f_-|^2/r^2$ in $vv$. Using distinct fields removes interference stresses. Directly adding a transverse wave to the background magnetic field would generally produce mixed transverse stress.

If both directions share one Maxwell field, a useful alternative is a pair of copies at $1/\sqrt2$ amplitude each, the second rotated by $90^\circ$ in the screen. For the two direction profiles $f,g$ the unwanted transverse stress is proportional to $f\otimes g+g\otimes f-(f\cdot g)I$. A common quarter-turn negates this traceless symmetric matrix, while preserving the two null intensities before rescaling. This yields the same gravitational source at $h=0$. The direct optical readout below uses separate species.

For $D_r f=f_{uv}+(r_u f_v+r_v f_u)/r$, the complete mixed evolution is

```math
\begin{aligned}
 D_r T&=0,& D_r z&=-\tfrac14 e^{2\lambda}P(l^2+b^2),\\
 r_{uv}&=-r_u r_v/r+\tfrac14 e^{2\lambda}r(l^2+b^2/2),\\
 -2\lambda_{uv}-2r_{uv}/r&=T_u T_v+z_u z_v+e^{2\lambda}b^2/4 .
\end{aligned}
```

These follow from the wave-map equation, $R_{xx}=R_{yy}=4e^{-2\lambda}(r r_{uv}+r_u r_v)$ and the base Ricci tensor. The transverse reading equations vanish by index structure. The other Einstein equations are
$$
 C_u=-2(r_{uu}-2\lambda_u r_u)/r-T_u^2-z_u^2-|f_+|^2/r^2=0
$$
and $C_v=0$ with $u,+$ exchanged for $v,-$. Once the mixed equations hold the Einstein residual has only these two null components and zero trace. Stress conservation and the contracted Bianchi identity yield $\partial_v(r^2C_u)=\partial_u(r^2C_v)=0$. Thus satisfying both constraints at launch suffices. Locally where $r>0$ the evolution is a smooth system of wave equations with sources involving at most first derivatives. Standard local wave evolution, or iteration of its characteristic integrals on a short strip, gives a smooth development of the data below. The result concerns a neighbourhood of the rays used.

## 2. Paying for the pulses in the initial constraints

Normalize the initial longitudinal coordinate to proper length. With $J>0,\ U>0,\ l_0=\sqrt{J/U},\ k=pU$ take at $t=0$
$$
 \lambda=0,\quad z=UZ,\quad T=0,\quad
 r_0=e^{kZ}/l_0,\quad
 \lambda_t=r_t/r=H,\quad z_t=0 .
$$
Here $b_0=(g/P)l_0^2$ and $3H^2=(w^2+U^2+2l_0^2+b_0^2)/2+3k^2$ with $H>0$. Choose smooth compact profiles of equal initial intensity
$$
 |f_+(-Z)|=|f_-(Z)|=F(Z),\qquad
 \epsilon(Z)=2 F(Z)^2/r_0^2,\qquad
 T_t=\sqrt{w^2-2\epsilon(Z)} .
$$
Require $`2\epsilon<w^2`$. The clock rate pays exactly for the total added density. Opposite momenta cancel. The spatial metric, extrinsic curvature, total energy density and momentum are unchanged, satisfying both constraints. The pulse energy measured by launch normals is the finite quantity $`2\mathcal A\int F(Z)^2\,dZ`$. This prepares light on the initial surface and changes the clock data there. It supplies neither a pulse generator nor a free external energy source. In particular the uniform initial clock hypothesis of the previous optimization is relaxed.

## 3. Reading a ray

Choose near the marked ray $s=0$ in each profile, with $s=u$ or $v$,
$$
 f_\pm(s)=F(\mp s)(\cos(\omega s),\pm\sin(\omega s)),\qquad F(0)>0,\quad \omega>0 .
$$
For any station moving on the base with unit future velocity $N$, the screen axes $r^{-1}\partial_x,r^{-1}\partial_y$ are parallel along its path. The measured electric magnitude and absolute phase rate in this screen obey
$$
 |\mathcal E|=F(0)N(s)/r,\qquad |\dot\Phi|=\omega N(s).
$$
Use a fixed sign convention for the electric vector. Its phase rate is observable through the two components and their proper-time derivatives. The ratio $|\dot\Phi|/|\mathcal E|$ cancels the Doppler factor, so its reception-to-emission ratio is exactly $r_{\rm rec}/r_{\rm em}$. This requires identifying the same wavefront, separating the two species, calibrated electric gain and proper time, and a nonrotating screen. A constant angular offset is harmless. Finite averaging and timing errors are outside the ideal derivative measurement. Reversing the sign of one entire profile carries a binary distinction at identical stress and geometry if the receiver has a signed phase reference.

To compare endpoints, launch geodesic stations along the initial normals. Locally write their synchronous metric as

```math
 -d\tau^2+a^2d\rho^2+r^2(dx^2+dy^2),\qquad \rho|_{\tau=0}=Z,\quad a(0,\rho)=1.
```

These proper times need independent synchronization. The compensated scalar $T$ is generally inhomogeneous later. Set $e=a^{-1}\partial_\rho$, $A=\partial_\tau\log a$, $B=\partial_\tau\log r$, $K=e\log r$. For rays $\sigma=\pm1$ from the origin, $d\rho_\sigma/d\tau=\sigma/a$. The measured log ratio obeys

```math
 S_\sigma=\log(r_{\rm rec}/r_{\rm em})
 =\int_{\rm ray}(B+\sigma K)\,d\tau .
```

Thus the two initial slopes are $H\pm k$. Distance along the launch slice gives the same first derivatives for fixed stations in the short-distance limit. On a spatial slice $`\nabla^{(3)}_{e_x}e=K e_x`$ and $`\nabla^{(3)}_{e_x}e_x=-K e`$, where $e_x=r^{-1}\partial_x$. For a rectangle with transverse width $\Delta x$ the signed rotation is $`-\Delta x[(rK)_2-(rK)_1]`$ in the orientation going first to station 2 and then along positive $x$. The radial legs preserve the frame. This infers a connection in this symmetry. A radial light ray itself never transports a vector around that spatial rectangle.

### A version inside a finite completion

For the homothetic optimum $U=J^{1/3}$, lift the launch to the transverse plane and put a compact patch in the hyperbolic core of [Finite](Finite.md). Use the unwrapped reading coordinates there. The opposite senses of polarization just chosen make the initial electric fields equal and the magnetic fields opposite. The electric and magnetic spatial flux two-forms of one wave are closed by the two Gauss constraints. On a slightly larger contractible patch write each as $d\alpha$ and replace it by $d(\chi\alpha)$ with a smooth compact cutoff equal to one on the smaller patch. Extend by zero, then copy the electric field and negate the magnetic field for the second species. The two momenta cancel even in the transition region. A common sufficiently small nonzero amplitude keeps their combined density below $w^2/2$ everywhere. Reduce the clock rate there by the same energy rule as above, using the actual combined density. This preserves both initial Einstein constraints and the energy ceiling of the completion.

Local evolution agrees in the smaller patch's domain of dependence by uniqueness. A finite total energy preparation therefore suffices for sufficiently short rays, at the expense of changing the exterior and giving up global plane symmetry. This argument presupposes smooth local Einstein–matter evolution and does not construct apparatus inside the patch.

## 4. Gravitational response and the cancellation

Write $\delta$ for loaded minus unloaded development. In the latter use a reference null ray, equivalently the limit as the profile amplitude tends to zero. The same comparison can subtract two nonzero loads. Evaluate unmarked launch quantities at the origin. Use dots for synchronous time and $\epsilon'=\partial_\rho\epsilon(0)$. The trace-reversed spatial equations give

```math
\begin{aligned}
 \dot A+(A+2B)A
   &=2(eK+K^2)+(eT)^2+(ez)^2-b^2/2+\epsilon_{\rm light},\\
 \dot B+(A+2B)B&=eK+2K^2+l^2+b^2/2,\qquad
 \dot K=eB-AK .
\end{aligned}
```

Here $\epsilon_{\rm light}$ evolves and equals $\epsilon$ at launch. Consequently $\delta\dot A=\epsilon$, $\delta\dot B=0$, $\delta\ddot B=-H\epsilon$ on that slice. The change of ray position at equal $\tau$ starts at $-\sigma\epsilon\tau^3/6$. Combining it with the transverse acceleration gives

```math
 \boxed{\delta S_\sigma\big|_{\tau}
       =-\epsilon(H+\sigma k)\tau^3/6+O(\tau^4).}
```

For stations at $\rho=\sigma L$ with fixed $L>0$, the arrival time changes too. The resulting test is

```math
 \boxed{\begin{aligned}
 \delta\tau_\sigma(L)&=\epsilon L^3/6+O(L^4),\\
 \delta S_\sigma\big|_L
 &=\big[(2l_0^2+b_0^2)\epsilon-(k+\sigma H)\epsilon'\big]L^4/24
    +O(L^5).
 \end{aligned}}
```

For locally constant proper pulse density the fourth-order term is positive in both directions. This preparation uses $F\propto r_0$ near the origin.

To check the quartic coefficient, put $`A_j=\partial_\tau^j A|_0`$ and similarly for $B_j$. The arrival equation $d\tau/dL=a(\tau,\sigma L)$ gives the next term of $\delta\tau$ as $(\delta A_2+7H\epsilon+3\sigma\epsilon')L^4/24$. The spatial connection equation gives $\delta\ddot K=-k\epsilon$, and $\delta\ddot z=0$ by the scalar equation. Twice differentiating the $B$ equation then yields
$$
 \delta B_3=-k\epsilon'-4k^2\epsilon-H\delta A_2+
                    (5H^2-2B_1)\epsilon .
$$
In $\log r(\tau_\sigma(L),\sigma L)$ the two cubic terms are $H\epsilon/6$ and $-H\epsilon/6$. The fourth derivative of the difference is
$\delta B_3+H\delta A_2+(H^2+4B_1)\epsilon-\sigma H\epsilon'$.
Substitute $B_1=2k^2+l_0^2+b_0^2/2-3H^2$ to obtain the stated result.

[beam.py](../../collection/Live-Relay/beam.py) uses exact rational Taylor polynomials in synchronous time and distance. It evolves the individual wave densities by
$\dot\epsilon_\sigma+\sigma e\epsilon_\sigma=-2(A+B+\sigma K)\epsilon_\sigma$,
checks both constraints through total degree four and solves both flight equations. For $U=J=p=1$, $w=b_0=H=3/2$ and locally constant $\epsilon=18/25$, it gives fixed-time third derivatives $-9/25,-9/5$ for the minus and plus directions, and fixed-station fourth derivative $153/50$ for each. The checks cover local coefficients only. The finite pulses gravitate throughout this model. Physical stations, clocks for the proper-time comparison and a detector with finite precision would add further loads.
