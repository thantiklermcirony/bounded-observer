[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R121/Stability/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# How much must a density switch gravitate?

**Daniel John Murray · Bounded Observer R121 · Research draft**

[Calculation](../../../../papers/records-2026-12-25/Inside-R121/Stability/check.py) · [Output](../../../../papers/records-2026-12-25/Inside-R121/Stability/check.txt) · [Lean algebra](../../../../papers/records-2026-12-25/Inside-R121/Stability/Cone.lean) · [Axiom report](../../../../papers/records-2026-12-25/Inside-R121/Stability/Cone-log.txt)

In the R120 meter, the winding density tells us when to look. Could it also turn off the interaction and preserve the record automatically? At the homogeneous level this takes one multiplication. The fields that measure expansion can ripple, though. **Even the charge sector whose homogeneous energy never changes develops a split wave cone.** At the old calibration a mode has negative squared speed. The other sector loses positive kinetic energy.

Three results delimit this route.

* With the same fields and homogeneous action, the isotropic first-gradient completions studied below cannot keep every characteristic on the metric light cone during an active switch.
* If slower waves are acceptable, the required winding contribution to the rescaled constraint grows as the inverse **square** of the switch width. A covariant elastic completion attains that scaling. A retuned, highly loaded example still separates the two candidate couplings in 50 independent preparations in the reduced quantum model.
* An extra ordinary scalar can instead follow the winding density within a certified interval while retaining a common principal cone. This last result concerns classical homogeneous tracking. Quantizing the extra degree of freedom changes the measurement problem.

These are model results. A principal-symbol test addresses short waves near the specified backgrounds. It cannot certify global stability or quantize the waves.

## 1. Homogeneous dynamics and stress

Use Einstein gravity with coupling $\kappa>0$, signature $(-,+,+,+)$ and zero cosmological constant. Use a unit coordinate three-torus and three period-one scalars $Z^i$ with one winding each, $Z^i=z^i$. Define

```math
 B_{ij}=\partial Z^i\cdot\partial Z^j,\qquad
 J=\sqrt{\det B},\qquad u=\log(J_*/J).
```

Work where $B$ is positive definite. In the homogeneous flat isotropic background, $V$ is physical volume, $b=V^{-1/3}$, $B=b^2 I$, $J=1/V$ and $`u=\log(V/V_*)`$. In general $u$ is a local scalar. For material coordinates and the distinction between compressions and shear, see [Ballesteros and Bellazzini](https://arxiv.org/abs/1210.1561) and [Endlich, Nicolis and Wang](https://arxiv.org/abs/1210.0569). The coupled apparatus and estimates below are derived here.

Take a scalar clock $r$ and four period-$`2\pi`$ angles $\Phi=(\theta_1,\theta_2,\chi_1,\chi_2)$. The direct matter Lagrangian per invariant volume is

```math
 {\cal L}_0=-\epsilon\,\mathrm{tr}\, B/2
 -(\partial r)^2/2-\partial_\mu\Phi^T G(r,u)\partial^\mu\Phi/2,
 \qquad G=K^{-1}.
```

Keep the R120 kinetic matrix, replacing the well by
$$
 w=F(u)W(r),\qquad W=-2\lambda^2\mathrm{sech}^2[\lambda(r-R)].
$$
The switch $F$ goes from 1 to 0 on $[a,b_e]$ of width $\Delta$, constant on each exterior. Use $0\le F\le1$. With $e=(1,-1)^T$,

```math
 K_\theta=3\lambda^2 I/2+c\,\mathrm{diag}(1,-1)+w ee^T/4,\quad
 c=\sqrt{3\lambda^2(3\lambda^2+w)/4-\lambda^4/2},\qquad
 K_\chi=\lambda^2 I/2 .
```

Both blocks are positive, with $\det K_\theta=\lambda^4/2$. Write $v=\dot\Phi$ in proper time, $P=VGv$ and $m=P^T K P$. For $P_\pm=n(1,\pm1,-1,\mp1)^T$, $M=n^2\lambda^2$,
$$
 m_+=4M,\qquad m_-=4M+n^2w .
$$
Each charge and its negative have identical costs. Primes below mean partial derivatives in $u$ at fixed $P,r$. Both charges separately allow the exact homogeneous trajectory $r=R$, $\dot r=0$ since $W_r(R)=0$. These are classical tests of the same action. A coherent superposition of charges is a separate quantum question.

Let

```math
 s=\epsilon b^2,\quad S=sV^2=\epsilon V_*^{4/3}e^{4u/3},\quad
 B_v=G_u v,\quad A=B_v^T K B_v=P^TK_u G K_uP/V^2,
```

$$
 h=\tfrac12 v^TG_u v=-m'/(2V^2),\qquad
 h_2=\tfrac12 v^TG_{uu}v=A-m''/(2V^2).
$$
The last identities follow by differentiating $GK=I$. For the spatial projector
$`\mathcal P_{\mu\nu}=\partial_\mu Z^i(B^{-1})_{ij}\partial_\nu Z^j`$, metric variation gives $\partial u/\partial g^{\mu\nu}=-\mathcal P_{\mu\nu}/2$. Hence
$$
 \rho_0=(\dot r^2+m/V^2)/2,\qquad
 \rho=\rho_0+3s/2,\qquad p=\rho_0-s/2+h .
$$
The winding equations hold since their currents have vanishing temporal component and spatially uniform spatial components. The extra pressure $h$ is required by stress conservation. The winding term adds $3S$ to the lapse constraint multiplied by $2V$.

## 2. A wave invisible in the homogeneous calculation

Freeze coefficients in a local orthonormal frame. Write $Z^i=b(x^i+\pi^i)$, $\eta=\delta\Phi$. Expanding the logarithm gives
$$
 \delta u=-\nabla\cdot\pi+
 \tfrac12\big[\mathrm{tr}((\nabla\pi)^2)+|\dot\pi|^2\big]+O((\partial\pi)^3).
$$
In the principal quadratic form, the trace term equals $(\nabla\cdot\pi)^2$ up to a divergence. Thus

```math
\begin{aligned}
 2{\cal L}_2={}&(s+h)|\dot\pi|^2-s|\nabla\pi|^2+(h+h_2)(\nabla\cdot\pi)^2\\
 &+\dot\eta^TG\dot\eta-\sum_i\partial_i\eta^TG\partial_i\eta
 -2 B_v^T\dot\eta\,\nabla\cdot\pi .
\end{aligned}
```

The $r$ equation has its ordinary wave principal part, as do the Einstein equations in wave gauge. Their couplings to the other blocks involve at most first derivatives in this linearization.

For squared phase speed $z$, the transverse rods have $z=s/(s+h)$. After eliminating the angular variables the coupled longitudinal pair obeys
$$
 ((s+h)z-(s-h-h_2))(z-1)-Az=0 .
$$
The remaining angular waves are luminal. At $z=1$ this polynomial is $-A$. If $s+h>0$ and $G_u v\ne0$, one root exceeds one. Increasing $\epsilon$ alone can shrink this excess but can never remove it.

At $r=R$ the minus charge gives $h=MF'/V^2$. The plus charge has $h=h_2-A=0$, yet
$$
 A V^2=\frac{27M(F')^2}{14-12F},\qquad z=1\pm\sqrt{A/s}.
$$
Indeed $K_uP_+$ in the first block is $nc'e$, and $e^TG_\theta e=3\lambda^2/\det K_\theta$. This is the failure of a test using only derivatives of the homogeneous scalar $m$.

Example with $\lambda=1000$, $`n=V_*=\epsilon=1`$, $b_e=2$ and $\Delta=0.1$. The quintic $F=1-10t^3+15t^4-6t^5$ at $t=(u-a)/\Delta=1/2$ gives $(s+h)/s\simeq-1.39\times10^6$ on the minus charge. On the plus charge $A>s$, giving a negative squared speed. The original R120 calculation with externally specified inspection has no such switch.

## 3. A lower bound independent of the elastic coefficients

Consider minimally coupled first-gradient corrections using the same fields, invariant under shifts and rotations of rod labels. Require identical Lagrangians on **all** homogeneous isotropic jets including all scalar velocities. In the rod rest frame, the independent departures at first order are traceless distortions of $B$ and projected scalar gradients. Neither has a linear rotational invariant. The tensor and vector admit no rotationally invariant bilinear pairing. The trace, scalar values and normal velocities already vary freely within the matching data. Therefore the remaining quadratic principal terms have form

```math
 2\Delta{\cal L}_2=
 \sum_i(\partial_i\eta-v\dot\pi_i)^T E(\partial_i\eta-v\dot\pi_i)
 +\frac{\chi}{2}\|\nabla\pi+(\nabla\pi)^T-\tfrac23 I\nabla\cdot\pi\|^2 ,
```

where $E$ is symmetric and $\chi$ is a shear coefficient. Here $\eta,v,G$ may also include $\delta r,\dot r,1$ as an extra block. The projected derivative combination follows by going to the rod rest frame to first order. The claim excludes extra fields, a changed homogeneous action, anisotropic material laws and higher gradients.

Write
$$
 T=s+h+v^TEv,\quad U=s-\chi,\quad D_L=s-h-h_2-4\chi/3 .
$$
The transverse symbol at signed speed $\xi$ is $T\xi^2-U$. The coupled longitudinal symbol is

```math
 \mathcal D(\xi)=
 \begin{pmatrix}
 T\xi^2-D_L & \xi(B_v+Ev)^T\\
 \xi(B_v+Ev) & G\xi^2-(G-E)
 \end{pmatrix}.
```

Require positive kinetic and gradient forms on plane waves, $T,U,D_L>0$ and $G,G-E>0$. These conditions ensure a complete set of real speeds. Indeed for $M_0\xi^2+2N\xi-D_0$ the generalized symmetric pencil with matrices

```math
 \begin{pmatrix}0&D_0\\D_0&-2N\end{pmatrix},
 \qquad \mathrm{diag}(D_0,M_0)
```

has eigenvectors $(z,\xi z)$ and the second matrix is positive. Speeds lie in $[-1,1]$ exactly when each symbol is positive semidefinite at both endpoints. Necessity follows by continuity from large $|\xi|$. Sufficiency follows by testing any vector, since each scalar quadratic has opposite-sign roots.

**Common cone.** If every speed is $\pm1$, the eigenvalues come in opposite pairs by sign reversal of the off-diagonal blocks. Completeness forces the kernel at $+1$ to have the full block dimension. Thus $\mathcal D(1)=0$, implying $E=0$ and $G_u v=0$. An active switch with $m'\ne0$ violates this. Even the plus charge fails for the explicit $K$ above.

**Causal speeds.** Put $z_0=K B_v$. Test $\mathcal D(1)$ on $(1,-v-z_0)$. Using $v^TB_v=2h$ and $z_0^TGz_0=A$ gives
$$
 0\le \frac{2m'-m''}{2V^2}+\frac{4\chi}{3}-z_0^T(G-E)z_0.
 \tag{1}
$$
Without a shear term, $(e^{-2u}m')'\le0$. Zero slopes at both ends force $m$ constant throughout. With shear, $U>0$ implies
$$
 m''-2m'<8S/3 .
$$
Hold $r=R$ and use the minus charge. Put $t=u-a$, $S_a=S(a)$, $S_b=S(b_e)$. Multiplying by $e^{-2t}$ and integrating from $m'(a)=0$ gives $m'<4S_a(e^{2t}-e^{4t/3})$ for $t>0$. A second integration yields
$$
 2M=m(b_e)-m(a)< S_b\big(2e^{2\Delta/3}-3+e^{-4\Delta/3}\big).
 \tag{2}
$$
The leading required cost is at least $3M/(2\Delta^2)$ as $\Delta\to0$. This bound uses only the change in charge energy and the assumed winding law.

For the particular $K$ the plus charge imposes a stronger condition at short widths. Equation (1) gives $\chi\ge0$ there. Then $D_L>0$ forces $s>A$. Integrating $`\sqrt S>\sqrt{27M/(14-12F)}\,|F'|`$ gives
$$
 \frac32\sqrt{S_b}(1-e^{-2\Delta/3})>
 \frac{\sqrt{27M}}{6}(\sqrt{14}-\sqrt2).
 \tag{3}
$$
At width $0.1$ in the old calibration, $S_b=14.39$ while (3) requires over $4.34\times10^8$. An inexpensive marker in that calibration cannot be made into this causal switch by adjusting elastic coefficients alone.

## 4. A completion at the same order of cost

Let $`t_B=\mathrm{tr}\,B/3`$ and add
$$
 \Delta{\cal L}=\tfrac14\mathcal P^{\mu\nu}\partial_\mu\Phi^T G\partial_\nu\Phi
 +\frac{\epsilon}{8t_B}\mathrm{tr}\big[(B-t_B I)^2\big].
$$
Both terms are quadratic in quantities vanishing on the homogeneous background. Their first variations, including their stress there, vanish. Inhomogeneous excitations do carry stress. Keep $r$ outside this correction. It gives $E=G/2$ and $\chi=s/2$. Set $X=m'/2$, $Y=m''/2$, $a_0=A V^2$. Then
$$
 V^2T=S-X+m/2,\quad V^2U=S/2,\quad V^2D_L=S/3+X+Y-a_0 .
$$
The Schur complement of $E$ in $\mathcal D(1)$, times $V^2$, is $2S/3+2X-Y-a_0$. Thus $S>3(|X|+|Y|+a_0)$ suffices for positive principal energy and strictly subluminal rod and angular waves. The terms may both be tapered by a common coefficient $d(u)\in[0,1]$ equal to one through the switch. Where $K_u=0$, the same Schur complement for $d>0$ is $2dS/3$, $V^2D_L=S(1-2d/3)$ and $T\ge s\ge U>0$. At $d=0$ the original luminal principal part returns.

For $0<\Delta\le1$ take $|F'|\le2/\Delta$, $|F''|\le6/\Delta^2$. The quintic extended by constants is $C^2$ and meets these bounds. For a $C^\infty$ version put the quintic on the central $`99\%`$ of the interval and convolve with a positive smooth unit-mass bump supported within $\pm0.005\Delta$. The original derivative maxima in unit width are $15/8$ and $10/\sqrt3$, so the bounds survive. Uniformly in $r$ and both specified charges,

```math
 |X|\le2M/\Delta,\quad |Y|\le6M/\Delta^2,\quad
 \|K_{\theta,u}\|\le5\lambda^2/\Delta,\qquad \|G_\theta\|\le6/\lambda^2 .
```

Indeed $c\ge\lambda^2/2$, $|c'|\le3\lambda^2/\Delta$ and the trace bounds the largest eigenvalue. Since the varying block has charge norm squared $2n^2$, $a_0\le300M/\Delta^2$. **Choosing $S_a=925M/\Delta^2$ suffices.** Equations (2) and (3) show that the inverse-square rate is necessary in this class. The constant 925 is conservative. The bounds are for the selected charged backgrounds. Arbitrarily high harmonics at fixed $S$ are outside this guarantee.

## 5. Does paying the price erase the measurement?

Here is one finite counterexample to that worry. It requires extreme scales. As in R120, first truncate to homogeneous modes with fixed winding and then quantize the expanding branch, with $\hbar=1$. Use the first harmonic and

```math
 i\partial_u\Psi=C\sqrt{H_F(u)}\,\Psi,\quad C=\sqrt{2/(3\kappa)},\quad
 H_F=-\partial_r^2+4\lambda^2+F(u) W(r)\Pi+3S(u).
```

Here $\Pi$ projects on the opposite-sign charge sector. The equal and opposite sign sectors are the sum and difference of the blank and double-flag states, divided by $\sqrt2$. After $u=b_e$ the Hamiltonian acts identically on both components, so every subsequent double-flag probability is **exactly constant**. This statement is restricted to this ideal reduced evolution. No projection, decoherence or readout electronics is generated by degeneracy.

Choose
$$
 b_e=2,\quad\Delta=10^{-6},\quad\lambda=10^{11},\quad
 R=4380/\lambda,\quad S_a=925\lambda^2/\Delta^2=9.25\times10^{36}.
$$
For example at $\epsilon=1$ this requires $`V_*=S_a^{3/4}e^{-a}`$. The large constraint cost is compatible with small local winding energy density $3/(2\sqrt{S_a})$ at $a$ through the huge assumed volume. Both $\kappa$ hypotheses use identical apparatus, volume and initial state.

**Control of switching.** Compare with the same loaded system with the well permanently on through $u=2$. The squared operators differ by at most $2\lambda^2$ in norm and coincide before $a$. The two positive roots $X,Y$ are bounded below by $\sqrt{3S_a}$ during the transition. The identity

```math
 X-Y=\int_0^\infty e^{-tX}(X^2-Y^2)e^{-tY}\,dt
```

follows by differentiating $e^{-tX}(X-Y)e^{-tY}$ on a common core and taking its bounded extension. Here the potentials are bounded and smooth in space, the roots share the first Sobolev domain, and the bounded differences from a common free generator are norm continuous in $u$ by the same estimate. Duhamel's formula bounds the state change at 2 by
$$
 C\Delta\lambda^2/\sqrt{3S_a}= C\lambda\Delta^2/\sqrt{2775}<0.0025
$$
for both candidate couplings. The probability error is below $0.005$. This uses no commutation across the switch.

**Uncut comparison.** Use $x=\lambda r$, $q=p/\lambda$, $d=0.015$, and the normalized amplitude $f(q)=d^{-1/2}\cos(\pi(q-0.5)/(2d))$ on $[0.485,0.515]$, zero elsewhere. Prepare equal incoming amplitudes $f/\sqrt2$ in the free and interacting scattering bases at $u=0$ with zero initial spectral phase. In the latter basis the unit incident solution is
$$
 e^{iqx}\frac{q+i\tanh(x-4380)}{q-i}.
$$
Differentiating verifies the eigenvalue. The operator $D=-i\partial_x+i\tanh(x-4380)$ satisfies $D^\dagger D=-\partial_x^2+1$ and $DD^\dagger=-\partial_x^2+1-2\mathrm{sech}^2(x-4380)$, giving the isometry after division by $q-i$. Subtracting the two components gives the uncut double-flag amplitude at $u=2$,
$$
 H(x-4380)\mathcal F^{-1}[g(q)e^{-i\phi(q)}],\quad
 H(t)=(1+\tanh t)/2,\quad g=-if/(q-i),
$$

```math
 \phi=C\int_0^2\sqrt{\lambda^2(q^2+4)+3S(u)}\,du .
```

The exact initial state has tails, including a small initial double-flag component. No finite support or perfectly blank initial state is assumed.

Put $`z=\|g\|^2`$, bounded between $1/(1+0.515^2)$ and $1/(1+0.485^2)$. Draw $X_0$ from the normalized squared Fourier amplitude without the $H$ factor and $U_0$ independently from density $(H^2)'$. Then $P_{11}/z=\Pr[X_0-U_0\ge4380]$ in the uncut comparison. The density is $2HH'$. Since $H'$ is even and $H(t)+H(-t)=1$, the second moment equals that of $H'$, at most 1 by $\Pr_{H'}(|t|>x)\le2e^{-2x}$ for $x\ge0$.

On the full support, $\phi'/q$ lies between $L$ and $H_1$ as tabulated below. Dropping the small denominator correction gives the upper approximation $C\lambda\Delta(3/2)(e^{2a/3}-1)/\sqrt{2775}$. Dividing it by $\sqrt{1+10^{-12}}$ gives a lower bound since $\lambda^2(q^2+4)/(3S(0))<10^{-12}$. Define $c_0=(0.515 H_1+0.485 L)/2$ and $r_0=(0.515 H_1-0.485 L)/2$. By Plancherel and the triangle inequality,

```math
 \|X_0-U_0-c_0\|_{L^2}\le 1+\|g'\|/\sqrt z+r_0
 \le1+(\pi/(2d)+1)/\sqrt z+r_0<120+r_0 .
```

The mass across the threshold from the center is at most $[(120+r_0)/(c_0-4380)]^2$. The last column includes the switching error.

| $\kappa$ | $[L,H_1]$ | Wrong side, upper bound | Uncut synthesis | Switched $P_{11}$ |
|---|---|---|---|---|
| 0.8 | [7250, 7270] | 0.09730 | 0.000178 | below 0.09 |
| 0.4 | [10260, 10280] | 0.13656 | 0.799795 | above 0.66 |

Select $0.4$ at 17 or more double flags in 50 independent repetitions. The exact binomial tails at $0.09$ and $0.66$ are each below $10^{-6}$. The Fourier synthesis checks the uncut comparison numerically. The switched conclusion comes from inequalities. This is a conditional decision between specified hypotheses with a fixed calibration. No experimental data, realistic preparation cost, finite bandwidth of a detector, or second-order quantum constraint prescription enters this bound.

## 6. An alternative if the common cone is essential

Change the field content. Introduce one ordinary scalar $y$, use $F(y)$, set $`V_*=1`$ and replace the winding kinetic coefficient by $\epsilon e^{y/3}$. Add
$$
 -f^2(\partial y)^2/2-\tfrac32\epsilon e^{-y/3},\qquad f^2>0 .
$$
Now all kinetic coefficients depend only on fields. The principal block is the positive field metric times the spacetime wave operator on every background. The following classical estimate puts a price on tracking the density with this field.

In this section primes mean derivatives in $\tau$ defined by $d\tau=dt/V$ with proper time $t$. Define
$$
 D=y-u,\qquad L=\epsilon e^{5u/3},\qquad w_0=L e^{D/3},\qquad h_0=\tfrac32 L e^{-D/3}.
$$
The winding and potential terms in the rescaled constraint are $3w_0$ and $2h_0$. The homogeneous equations on the expanding branch are

```math
 \begin{aligned}
 u'^2&=\tfrac{3\kappa}{2}(r'^2+m+f^2 y'^2+3w_0+2h_0)\ge9\kappa L,\\
 u''&=3\kappa(w_0+h_0),\\
 f^2 y''&=-m_y/2-w_0/2+h_0/3.
 \end{aligned}
```

The last equation follows by differentiating the matter Hamiltonian with respect to $y$. The second follows by differentiating the constraint and using the matter equations. Set $a_1=1/2+3\kappa f^2$, $d_1=1/2-9\kappa f^2/2>0$. Then
$$
 f^2D''=-m_y/2-L(a_1e^{D/3}-d_1e^{-D/3}).
$$
For $`D_*=1.5\log(d_1/a_1)`$ and $\gamma=5/3$ the energy

```math
 E=\frac{f^2D'^2}{2L}+3(a_1e^{D/3}+d_1e^{-D/3}-2\sqrt{a_1d_1})
 \ge\frac{\sqrt{a_1d_1}}3(D-D_*)^2
```

uses the quadratic lower bound for the hyperbolic cosine. Its derivative satisfies
$$
 \frac{dE}{du}=-\frac{m_yD'}{2Lu'}-\frac{\gamma f^2D'^2}{2L}
 \le\frac{m_y^2}{8\gamma f^2L u'^2}.
$$
Apply $|m_y|\le2M\sup|F_y|$ and integrate from 0 to obtain
$$
 E(u)\le E(0)+\frac{M^2\sup|F_y|^2}{36\kappa\gamma^2 f^2\epsilon^2}.
$$
Take $n=1$, $u=y=y'=0$ initially, $r'^2+m\le9\lambda^2$ initially, $\kappa\in[0.4,0.8]$, $f^2=10^{-6}$ and $\epsilon=10^8\lambda^2$. Use a switch on $y\in[1.975,2.025]$ with $\sup|F_y|\le40$. The initial energy is at most $3.601\times10^{-6}$ and the force adds at most $4\times10^{-9}$. Hence $|y-u|<0.005$ throughout expansion. At every finite $u$ this estimate bounds $y$ and $y'$ locally, and the smooth bounded force on $r$ at fixed charge prevents a finite-$`u`$ obstruction. The switch is fully on through $u=1.97$ and permanently off by $2.03$ in these classical solutions.

This route retains the common cone by allowing a dynamical field to respond to the winding stress. It introduces a potential, a new mode, and substantial stress. It supplies no quantum localization bound for $y$. Section 5's discrimination theorem concerns the elastic completion only.

## Reproduction and limitations

Run `python check.py` with NumPy. The script checks 250 direct Hessians of the Lagrangian on random plane-wave jets, 62 stress variations, 198 charge cases and 1,818 completed symbols, including independent companion-matrix speeds. The Hessians and speeds include all four angles. The script also encloses the packet and tracking estimates by rational arithmetic, checks the binomial tails and compares two Fourier grids. The nine Lean statements check scalar polynomial and inequality steps in the wave, cost and tracking arguments. The action variation, PDE interpretation, analytic bounds, chosen quantization and physical assumptions remain outside Lean.

The price bound applies to exact matching of the specified homogeneous action. A different mechanism, including a gradual freeze without any density-dependent kinetic metric, need not pay this particular price. Late angular degeneracy in the homogeneous model gives no general protection against inhomogeneous excitations, later interventions or imperfect charge preparation.
