# Can negative quantum energy hide a correction to gravity?

**Daniel John Murray · The Bounded Observer · R232 · Conditional mathematical result for review**

[Overview](README.md) · [Calculation](quantum.py) · [Output](quantum.txt)

Imagine two preparations of an expanding recorder. At the instant we compare them, both have the same density, pressure and scalar curvature. In both, the curvature is momentarily stationary. In one it is about to rise, in the other it is about to fall. A nonlinear curvature correction can demand a different sign of hidden stress in each. Quantum light can have negative local energy. Can it supply whichever sign we need?

There is a precise case where the answer is **no**. For free Maxwell fields in four dimensions, changing the state can change the energy while leaving the stress tensor's trace fixed at a given geometry. Massive collisionless particles can only add a nonnegative trace. This gives a test with a fixed, finite range of wave numbers. It needs a continuum of possible preparations and exact local histories.

## 1 · Comparison and conclusion

Use the R231 recorder, signature $+---$, $8\pi G_N=1$, and the convention $R=-6(\dot H+2H^2)$ on a spatially flat expanding Friedmann metric. The reference and trial equations are

$$
G=T^r+Q_0,\qquad G+F[f]=T^r+Q_\omega+P,
$$

```math
F[f]_{ab}=f'(R)\mathrm{Ric}_{ab}-\tfrac12 f(R)g_{ab}
 +(g_{ab}\Box-\nabla_a\nabla_b)f'(R).
```

Here $f$ is a $C^3$ **addition** to the Einstein action density in the same normalization. The reference uses the conformal vacuum of a fixed set of free Maxwell fields. The trial may change their Hadamard state arbitrarily and add a separately conserved source $P$ of nonnegative trace. A nonnegative particle distribution on the mass shell has trace $`\int m^2 F_{\rm part}\,d\mu\ge0`$ in this signature. No energy inequality is assumed for $Q_\omega$. Use the same prescription for stress in both equations. The reference vacuum prescription is specified below.

**Claim.** Suppose the trial admits every local regular recorder history constructed in sections 2 and 3. If $f(0)=0$, then $f$ vanishes identically on an open interval about zero. The tested wave numbers can be kept at two fixed values. In particular, the correction $f(R)=\beta R^2$ requires $\beta=0$. If arbitrarily large wave numbers are also admitted, the conclusion without flat calibration is that $f$ is affine on an interval about zero.

The scalar test does not determine a Weyl curvature coupling, a general tensor law, an arbitrary hidden quantum sector or a global extension of a smooth function. The assumption $f(0)=0$ keeps the cosmological term fixed. The reference choice of the net local fourth-order coupling is a further physical input.

### Why the quantum state drops out

Equal records here determine the same $g$ and $T^r$. In a common renormalization prescription the difference of the Maxwell two-point functions is smooth at coincidence. Its stress difference uses the ordinary bilinear Maxwell expression, whose trace vanishes in four dimensions. The geometric anomaly cancels even if the trial state is inhomogeneous. Thus

```math
R f'-2f+3f''\Box R+3 f'''(\nabla R)^2
=\mathrm{tr}\,P\ge0. \tag{1}
```

The trace condition on $P$ matters. A stiff fluid has $p=\rho>0$ and negative trace despite satisfying the weak energy condition.

## 2 · Actual reference solutions

Let $ds^2=d\tau^2-a^2 d\mathbf x^2$, $U=\partial_\tau$, $H=\dot a/a>0$, $n=n_0 a^{-3}$. A dot denotes proper time. Choose a prescription with vanishing flat vacuum energy, the Newton term absorbed in the common normalization and the $\Box R$ anomaly coefficient set to zero. On this conformally flat family the remaining Maxwell trace is a constant times the Euler density $24H^2(H^2+\dot H)$. This follows by writing the curvature terms in the Maxwell anomaly in the Euler and Weyl basis. See [Toms, section V, especially equation 5.35](https://arxiv.org/pdf/1408.0636#page=34). The local subtraction freedom is described in section 5 below.

For a homogeneous conserved vacuum stress, $`\dot\rho_Q+4H\rho_Q=H\mathrm{tr}\,Q`$. The result is $\rho_Q=cH^4+C/a^4$ with a fixed finite $c$. Use the conformal image of the Minkowski vacuum with $C=0$. One can extend the scale factor smoothly to a constant in the past to fix this integration constant, then restrict the conformal vacuum to the solution patch. This extension only defines the state. The field equations are required on the patch. Equivalently, take this conserved vacuum stress as an explicit semiclassical model input. The proof works for either sign of $c$.

Each of seven spatial vectors $\mathbf q$ supplies two real recorder fields, the real and imaginary parts of

$$
 z_j(\tau)e^{i(\mathbf q\cdot\mathbf x+\pi/4)},\qquad
 \ddot z_j+3H\dot z_j+(1+n+q_j^2/a^2)z_j=0 .
$$

The three axis vectors of length $\ell$ form block $A$. The four vectors $(\pm1,\pm1,\pm1)k/\sqrt 3$ with positive sign product form block $T$. Within each block the complex amplitude is common. The axial amplitude stays real. The tetrahedral vectors sum to zero. Each block has isotropic second moment, hence the combined flux vanishes and the pressure is isotropic. With $m_A=3$, $m_T=4$, define

$$
 W_j=m_j|z_j|^2,\qquad K_j=m_j|\dot z_j|^2,\qquad S_j=q_j^2 W_j/a^2,
$$

and let $W,K,S$ be their respective sums. The fluid equation holds because the spatial exchange force is $`n\,\partial_i W/2=0`$, and the energy exchange is $n\dot W/2$. For $B=5n^{4/3}/4$ the conserved total recorder stress has

$$
 \rho=n(1+W/2)+B+(K+S+W)/2,\qquad
 p=B/3+(K-S/3-W)/2.
$$

The low-density expanding branch solves

$$
 3H^2=\rho+cH^4,\qquad
 D=3-2cH^2>0,\qquad
 \dot H=-\frac{3(\rho+p)}{2D}.
$$

The first equation smoothly determines $H$ at positive small density, including $c=0$. Together with $\dot a=aH$ and the wave equations it defines a regular local ordinary differential equation. Stress conservation gives the second gravitational equation by differentiation. Thus these preparations solve the backreacting model.

### Why this highly symmetric stress still records the geometry

At the central event take $z_j>0$, $\dot z_j/z_j=b_j+i\omega_j$, $\omega_A=0$, $\omega_T\ne0$ and $b_A\ne b_T$. All fourteen real fields are nonzero. Rotate each pair back by its central phase and divide by its radius solely to inspect rank. For columns consisting of value, time derivative, spatial gradient, mixed derivatives and spatial Hessian, the two rows are

$$
 (1,b_j,0,-\omega_j\mathbf q,-\mathbf q\mathbf q^\top),\qquad
 (0,\omega_j,\mathbf q,b_j\mathbf q,0).
$$

The seven radial rows span the value and six Hessian columns. Indeed, the three off-diagonal entries force equal weights on all four tetrahedral dyads in any relation. The diagonal entries then give the unique relation equating the tetrahedral sum to $4k^2/(3\ell^2)$ times the axial sum. Their value columns break this relation when $k^2\ne\ell^2$. Among the seven tangent rows, cancellation of both gradient and mixed columns forces the weighted vector sums to vanish separately in each block. Only the tetrahedral sum remains, and its time column is $4\omega_T\ne0$. This proves rank fourteen. Multiplication of each function by the fixed smooth reciprocal of the realized first field is invertible on jets near this point. The first ratio is constant, leaving the required rank thirteen for the other ratios' derivatives.

For clarity, the counter rates are $U(t)=\Phi_0^2$ and $U(\theta_i)=\Phi_i^2$. Their ratios determine the field ratios up to signs. In material coordinates the common wave equation gives the homogeneous system $\partial_a(M^{ab}\partial_b(\Phi_i/\Phi_0))=0$ for the ten entries of $`M=\sqrt{|\det g|}\,g^{-1}/\sqrt{g_{tt}}`$ and its four divergence entries. Rank thirteen fixes these up to a factor. Consistency of the divergence and invertibility of $M$ make the factor constant. A second fit therefore has metric $s^2 g$, fields $\pm s^{-1/2}\Phi_i$ and $1+\tilde n=s^{-2}(1+n)$. Conservation of both number currents gives $(s^{-2}-1)3H=0$. This fixes $s=1$ and the recorder stress.

## 3 · Holding curvature still while reversing its acceleration

At $a=1$ choose a small positive parameter $u$, $n=u^{3/2}$, $3\le r\le5$, $\lambda=1/2$ or $3/2$, and **fix** $k=16$. Set

$$
 W_T=u/k^2,\quad W_A=u(1-k^{-2}),\quad \ell^2=(1-k^{-2})^{-1},
 \qquad K_T=\lambda u,\quad K_A=(r-\lambda)u.
$$

Thus $W=u$, $S_A=S_T=u$ and $K=ru$. The same $r$ gives identical $\rho,p,H,\dot H,R$ for both choices of $\lambda$. Take $b_A=\sqrt{K_A/W_A}$ and $\omega_T=\sqrt{\lambda k^2-b_T^2}$. Adjust $b_T$ to make $\dot R=0$ exactly.

Here are details ensuring that this adjustment exists. The identity

$$
 R=-12H^2+9(\rho+p)/D
$$

gives $R/u\to r-4$ as $u\downarrow0$. At fixed kinetic energies $\dot R$ is affine in $b_T$ because $\dot \rho=-3H(\rho+p)$ and $\dot p$ involves the velocities only through $K_j$ and $\dot W_j=2b_jW_j$. For fixed $k$ the small-density limit gives

$$
 \frac{\dot R}{u}\longrightarrow
 -2\left[(5-3/k^2)b_A+(2+3/k^2)b_T\right].
$$

The limiting slope is nonzero and the root lies strictly between $-6$ and $0$ throughout the chosen range. Hence for small $u$ the exact root is in that interval, with real nonzero $\omega_T$ and unequal radial rates. These limits are uniform over the compact range of $r$ and the two choices of $\lambda$. The normalized wave data stay bounded at fixed $k$, and the displayed equations extend continuously in $\sqrt u$ after division of stresses by $u$.

At leading order $R=K-S-2W+o(u)$ and the modes are harmonic oscillators of squared frequency $1+q_j^2$. These limits also hold through two time derivatives at the event by the smooth normalized equations. Using $\ddot W_j=2[K_j-(1+q_j^2)W_j]+o(u)$ gives

$$
 \frac{\Box R}{u}\longrightarrow
 2(3+2\ell^2)(2-k^{-2}-r+\lambda)
 +2(3+2k^2)(1+k^{-2}-\lambda).
$$

The first term has magnitude below $26$. The second exceeds $500$ for $\lambda=1/2$ and is below $-500$ for $\lambda=3/2$. Consequently for sufficiently small fixed $u$ every $R$ in $J=[-u/2,u/2]$ occurs by continuity, with $\nabla R=0$ and two possible accelerations $\Box R>400u$ and $\Box R<-400u$. This is a finite frequency construction.

## 4 · Consequence for the entire function

Applying (1) twice at each such $R$ yields

```math
 R f'-2f\ \ge\ 1200u\,|f''| .
```

With $f(0)=0$, the left side has a minimum at zero, so $f'(0)=0$. For $M=\max_J |f''|$ integration gives $|f'|\le M|R|$ and $|f|\le MR^2/2$. Hence $1200uM\le u^2 M/2$, forcing $M=0$ for small $u$. This proves the calibrated claim. A real analytic addition then vanishes on the connected analytic interval containing $J$.

**Optional stronger preparation assumption.** Keep the same totals at fixed $u,r$ and allow $k\to\infty$. Even $b_T=0$ suffices. Then $\dot R=O(1)$, $\ddot W=O(1)$ and $\ddot S=2k^2(\lambda-1)u+O(1)$ by the mode equation. Conservation bounds $\ddot\rho$, hence $\ddot K=-\ddot S+O(1)$ and $\ddot p=-2\ddot S/3+O(1)$. Thus $\Box R=-12k^2(\lambda-1)u/D+O(1)$. At fixed $R$ all other terms in (1) remain bounded. The two signs force $f''(R)=0$ without using $f(0)=0$. This does not establish physical access to arbitrarily short wavelengths.

## 5 · What averaging and calibration can settle

Trace inequality (1) survives integration against every smooth nonnegative proper-time weight supported on the record. A strict violation persists on some open interval by continuity. A weight supported there witnesses it. This uses the exact trace identity.

**Two finite windows for a quadratic correction.** Fix $r=4$ and sufficiently small $u$. For each of the two preparations take the same smooth weight $w\ge0$ supported close enough to the marked event that the acceleration signs persist and $|\Box R|>200u$. Normalize $`\int w\,d\tau=1`$. Integrating twice by parts gives

```math
 A=\int w a^3\Box R\,d\tau
 =\int R\,\frac{d}{d\tau}(a^3\dot w)\,d\tau .
```

For $f=\beta R^2$ a fit requires $6\beta A\ge0$. The two signs of $A$ force $\beta=0$. This comparison needs no numerical differentiation of $R$. With exact $a$ and a uniform curvature error $\epsilon$, the error in $A$ is at most $`\epsilon\int |\partial_\tau(a^3\dot w)|\,d\tau`$. This supplies a sign test whenever the measured magnitude exceeds that bound. More generally, if the integrated trace constraint is relaxed to $6\beta A\ge-\delta$ for both gates and both magnitudes exceed $m>0$, then $|\beta|\le\delta/(6m)$. A bound on raw phase errors has yet to be propagated through the inverse problem. No universal gate duration or instrumental precision is inferred.

For comparison, when the Maxwell states are conformal images of Minkowski Hadamard states the usual energy inequality also gives a finite-window test. Let $`d\tau=a\,d\eta`$ along a comoving line and $h$ be real, smooth and compactly supported. For one Maxwell field in units $\hbar=1$,

```math
 \int h^2 (Q_\omega-Q_0)(U,U)\,d\tau
 \ge -\frac{1}{8\pi^2}\int
 \left|\partial_\eta^2\left(a^{-3/2}h(\tau(\eta))\right)\right|^2\,d\eta .
```

The Maxwell field strength as a two-form obeys the same source-free equations under conformal rescaling in four dimensions. In a difference of states the orthonormal energy scales as $a^{-4}$. Substitution and Plancherel give the formula from [Fewster and Pfenning, equations 98–102](https://arxiv.org/pdf/gr-qc/0303106#page=17). Multiply the cost by the number of fields. If $P(U,U)\ge0$ the trial correction must obey the same lower bound. On shrinking normalized gates the cost grows as inverse duration to the fourth power. A negative value at a point alone cannot violate that bound. The trace argument avoids this loss for the stated matter class.

**Prescription obstruction.** Write $I=F[R^2]$ with trace $6\Box R$ and let $L$ be the corresponding action variation of $`\mathrm{Ric}_{ab}\mathrm{Ric}^{ab}`$. For explicit definitions of these conserved local terms in the scalar field setting see [Tichy and Flanagan, equations 1.3–1.5](https://arxiv.org/pdf/gr-qc/9807015#page=1). A finite local change $Q\mapsto Q+\alpha I+\gamma L$ accompanied by exactly the same change of the geometric side leaves all histories unchanged. Flat calibration alone misses both terms. In four dimensions $2L-2I/3$ equals the variation of Weyl curvature squared because the Euler term has zero local variation. This vanishes on conformally flat metrics. Thus these preparations can only test the net quadratic combination multiplying $I$ there. They cannot separate its two origins or distinguish an identical change of convention on both sides. Choosing zero $\Box R$ in $Q$ does not by itself set the net physical coupling to zero.

The [calculation](quantum.py) checks an exact rational rank example and evaluates 54 finite parameter choices by differentiating the evolution equations. The [numbers](quantum.txt) are synthetic checks of the algebra. The proof above is conditional on the semiclassical model, the shared apparatus and the availability of the specified records. It provides no observation of a quantum gravitational effect.
