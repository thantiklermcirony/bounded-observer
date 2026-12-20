# What a sealed clock can see

[Guide](Where-the-Reference-Goes.pdf) · [Source and receiver](TwoShell.md) · [A moving reference](Reference.md) · [Axial test](Charge.md) · [Proof checks](ClosedRead.lean) · [Arithmetic](Sealed.py) · [Output](Sealed.txt)

Put a clock and its battery side by side. Transfer energy from the battery into the clock. A field that couples equally to both may see no difference at all. Does the effect survive once we count the supports, the reference and the reset?

**[P] A size bound.** Consider complete, conserved stress histories in separate small cells. For a plane wave there is an exact answer in terms of a second spatial moment of the energy crossing each light front. For the spherical signal of [TwoShell](TwoShell.md), even a collection of many cells of radius at most $10^{-4}$, with the specified total energy, gives a signed phase below 0.007 radians if each cell returns to the same stress history by the read. The two-shell comparison asks for **more than 1.12 radians**. At least one premise of this sealed implementation must change.

This is a result about the leading interaction phase of prescribed stress histories in a weak field. It also applies to the difference of their mean stresses under the stated positivity bounds. An arbitrary quantum detector can have other output channels. We give a separate quantum example in [Reference](Reference.md).

## 1. The exact measurement on a plane of light

Use flat reference coordinates with signature $(-,+,+,+)$, speed of light one, $u=t-z$, $v=t+z$ and transverse coordinates $x_1,x_2$. Each branch has a symmetric stress $T$ conserved in these coordinates. Include the supports. Assume each branch stays in a fixed bounded spatial region, with sufficient regularity for integration by parts. The branches have the same total four-momentum $(E,\boldsymbol P)$. Write $\Delta$ for their difference. Superscripts $u,v$ indicate contraction with $du,dv$ with no normalizing factor. Use $dx_1dx_2 dz$ at $t=u+z$ to integrate on the plane.

For any direction $\nu$ and either history,

```math
 \int_{t=u+z} T^{u\nu}\,d^3x=P^\nu .
```

Integrate the conservation equation between the tilted plane and an earlier time slice across the full support. In particular the $uu$ and $uv$ integrals are $E-P_z$ and $E+P_z$. Define

```math
 Q_{ab}(u)=\int_{t=u+z} x_a x_b T^{uu}\,d^3x,\qquad a,b\in\{1,2\}.
```

The derivative of an integral of $b(x)T^{u\nu}$ on this plane is the integral of $(\partial_i b)T^{i\nu}$ for spatial weights independent of time. This follows by differentiating and using the total $z$ derivative on the plane. Thus

```math
 Q'_{ab}=\int(x_a T^{bu}+x_b T^{au})\,d^3x,\qquad
 Q''_{ab}=2\int T^{ab}\,d^3x . \tag{1}
```

The tilt is essential. There is no long-wavelength expansion here. Write $q=\mathrm{tr} Q$ and $\boldsymbol b=(Q_{11}-Q_{22},2Q_{12})$. For a compact smooth profile $F$ of the retarded time, contraction with a conformal perturbation $2F(u)\eta_{\mu\nu}$ gives the branch phase difference

```math
 \int \Delta T^\mu{}_\mu F(u)\,d^4x
   =\tfrac12\int \Delta q(u) F''(u)\,du . \tag{2}
```

Indeed the trace is $T^{11}+T^{22}-T^{uv}$ and the two $uv$ integrals cancel. With a transverse traceless perturbation having entries $h_{11}=-h_{22}=2F_+$ and $h_{12}=h_{21}=2F_\times$, the corresponding $\frac12\int\Delta T:h$ is

```math
 \tfrac12\int\Delta\boldsymbol b\cdot(F_+'',F_\times'')\,du .
```

This also explains the axial ambiguity. If only a single transverse coordinate varies then the varying part of the trace and that of one shear can be identical. The field normalization and polarizations are inputs here.

## 2. The scalar and tensor share one budget

Suppose both branches have nonnegative $T^{uu}$ and transverse radius at most $\ell$. Put $L=(E-P_z)\ell^2$. Then $Q$ is positive semidefinite, $0\le q\le L$ and $|\boldsymbol b|\le q$ by the two by two determinant inequality. For two branches,
$$
 |\Delta q|\le L,\qquad |\Delta q|+|\Delta\boldsymbol b|\le 2L . \tag{3}
$$
Indeed $|\Delta\boldsymbol b|\le q_1+q_2$. At one plane these are the exact moment constraints given just positivity, radius and total flux. For $0\le\Delta q\le L$ choose traces $L,L-\Delta q$ and take the difference of two disks with those radii. Any point of either disk comes from a positive matrix with that trace. Its eigenvectors give pairs of opposite transverse points at radius $\ell$ with weights proportional to the eigenvalues, and leftover mass at the origin. Interchange the branches for negative $\Delta q$. This construction concerns one plane. It does not assert that an arbitrary sequence of such points can be reached dynamically.

For a common waveform $F$ and fixed scalar and shear amplitudes $p,\boldsymbol d$, the absolute phase is bounded by
$$
 \frac{L}{2}\big(|\boldsymbol d|+\max(|p|,|\boldsymbol d|)\big)\int |F''|du .
$$
There is also a speed restriction. Impose the dominant energy condition, so the current with components $T^{u\nu}$ is future causal. Then $\sum_a (T^{ua})^2\le T^{uu}T^{uv}$. Cauchy–Schwarz in (1) gives
$$
 |q'|\le 2\sqrt{q(E+P_z)} .
$$
For a lab at rest this bounds the absolute value in (2) also by $2E\ell\int |F'|du$. A permanent change of the material arrangement can matter through the endpoints. If $F$ is sharply cut, its distributional derivatives must include the edges.

**One number.** Take the scalar test $F(u)=\sin^4(\pi u)$ on $[0,1]$ and zero elsewhere. Its integral is $3/8$ and $\int|F''|=3\sqrt3\pi$, from the extrema of $F'$. A coupling $\beta$ and a nominal static charge difference $1.4/\beta$ would give 0.525 radians. A complete laboratory at rest with $\beta E\le1.7$ needs transverse radius greater than 0.19 to reach that phase by this route. The unit of radius is the light travel distance in the pulse duration.

**The power of the radius can actually occur.** Take $`0<d\le0.1`$, a nonnegative unit density $b(y,z)$ in $|y|,|z|\le d$ and $H(x)=\cos^4(\pi x/(2d))$ on $[-d,d]$, zero elsewhere. Add to the static density $T^{00}=E b(y,z)1_{|x|\le d}/(2d)$ the following entries with either overall sign, using the same $F$ as above,
$$
 W=\frac{E d}{100}b(y,z)H(x)F(t-z),\qquad
 \delta T^{00}=W_{xx},\quad
 \delta T^{01}=\delta T^{10}=-W_{tx},\quad
 \delta T^{11}=W_{tt}.
$$
This is the conserved axial form of [Charge](Charge.md). Each branch has energy $E$ and zero momentum. Both obey the dominant energy condition since $|\delta T^{00}|+2|\delta T^{01}|+|\delta T^{11}|$ is below the static density wherever $b$ is positive in the box. For this use $|H''|\le\pi^2/d^2$, $|H'|\le2\pi/d$, $|F'|\le4.1$ and $|F''|\le4\pi^2$. The null trace moment difference is $3Ed^2 F/100$ since $\int x^2 H''=2\int H=3d/2$. Equation (2) therefore gives $-3Ed^2(5\pi^2/8)/200$ for the branch difference. This construction establishes the power $d^2$, without claiming an optimal coefficient or specifying the actuator that realizes these stresses.

## 3. A local bound for a curved front

A plane approximation could hide a term linear in the cell radius. We give an independent bound for a general smooth scalar profile $\phi(t,x)$, with the cell centre at $x=0$. Suppose now that $\Delta T$ has support within the cell of radius $\ell$ during $`[0,T_*]`$ and vanishes outside this time interval, with conservation **including both endpoints**. The two complete stress histories have equal energy $E$ and obey the dominant energy condition. For this estimate we use only the Euclidean length bound $|(T^{01},T^{02},T^{03})|\le T^{00}$ on the energy flux and $|T^{ii}|\le T^{00}$ for each diagonal stress in the specified rest coordinates. Take $M$ to bound the spatial Hessian in operator norm, the magnitude of $\nabla\dot\phi$ and $|\ddot\phi|$ on the cell.

Write $A(t)=\phi(t,0)$ and $\boldsymbol B(t)=\nabla\phi(t,0)$. Choose $J'=A$, $\boldsymbol L''=\boldsymbol B$ and use the covector
$$
 \xi_0=-J-x\cdot\boldsymbol L'-\frac{|x|^2}2\dot A,\qquad
 \boldsymbol\xi=x A+\boldsymbol L+
        x(x\cdot\boldsymbol B)-\tfrac12|x|^2\boldsymbol B .
$$
Subtract $\partial_{(\mu}\xi_{\nu)}$ from $\eta_{\mu\nu}\phi$, where parentheses include a factor of one half. The integral against $\Delta T$ is unchanged by integration by parts. The spatial residual is a diagonal scalar remainder bounded by $M\ell^2/2$. The temporal residual is bounded by $M\ell^2$ after including the term with $\ddot A$. Twice the mixed residual is
$$
 -x(x\cdot\dot{\boldsymbol B})+\tfrac12|x|^2\dot{\boldsymbol B}.
$$
Its length is $|x|^2|\dot{\boldsymbol B}|/2$ by reflection. Thus the contraction costs at most $3M\ell^2 T^{00}$ on each branch. The complete result, for a perturbation with coefficient $\beta$, is

```math
 \left|\beta\int\Delta T^\mu{}_\mu\phi\,d^4x\right|
   \le 6\beta E T_* M\ell^2 . \tag{4}
```

This derivation uses a fixed background metric. The cancellation of the constant and first spatial derivative terms comes from conservation and the endpoints. It is not an inference of a metric from the presence of a record.

## 4. Apply it to the emitted signal

Take $`T_*=5/4`$ and the actual mean field of [TwoShell](TwoShell.md), with the source sign fixed. Use only the part due to the prepared source. Each cell is at radii $r\ge0.95$, including its full interior, and $\ell\le10^{-4}$. Require $\sum\beta E\le2$ for all the participating cells together, counting **every** energy store. The incident signal splits into a smooth comparison wave $\phi_0$ and the reaction error. We handle the error without differentiating it twice.

On this exterior region the comparison wave is, up to the preparation sign,

```math
 \phi_0(t,r)=\frac{\sqrt\pi\,\Omega}{2r} C(t-r),\quad
 C(u)=\int_{-\infty}^u w(s)\cos(\Omega(u-s))\,ds,\quad\Omega=2\pi .
```

This is the angular integral of the free retarded solution in TwoShell. More explicitly, over source radius $`b<r`$ the path distance has density $D/(2rb)$ on $[r-b,r+b]$. Its factor $D$ cancels the inverse distance in the Green function. Thus $w$ is the axial marginal of the radial source density. It is the convolution of six uniform densities on $[-1/120,1/120]$.

Consequently $`\|w\|_\infty\le60`$, $`\|w'\|_\infty\le3600`$, the latter by differencing two translated nonnegative five-fold convolutions. Therefore
$$
 |C|\le1,\qquad |C'|\le60+\Omega,\qquad
 |C''|=|w'-\Omega^2 C|\le3600+\Omega^2 .
$$
The radial second derivative, mixed derivative, second time derivative and tangential Hessian eigenvalue $\partial_r\phi_0/r$ are all below $M=30000$ in absolute value. For the reaction error use (2) of TwoShell and radial integration from infinity,
$$
 |\phi-\phi_0|\le\frac{0.000325}{\sqrt{0.99\cdot4\pi r}}<10^{-4}.
$$
The absolute trace is at most four times the energy density on each branch. Sum (4) for $\phi_0$ and a direct bound for the error. In radians the total is at most
$$
 6\cdot2\cdot(5/4)\cdot30000\cdot10^{-8}
 +8\cdot2\cdot(5/4)\cdot10^{-4}=0.0065 .
$$
The ideal unscreened relative phase has magnitude $2a\mu>1.12$ with $a=0.7$. Subdividing the receiver into sealed cells with the above conditions cannot implement that phase. The smallness is a consequence of counting the compensating energy **where it actually goes**. The conclusion concerns incident-field coupling on flat conserved test histories, without a bound on omitted higher orders, changes of the incident state or changes in the detector response itself.

The tag branches of TwoShell differ in energy in each shell. They cancel only in the sum. A battery that compensates at the same location can remove the very phase to be measured. Transporting energy across a larger region, leaving a stress difference after the read, increasing the total energy or making use of other interactions changes the hypotheses. [Reference](Reference.md) gives a finite quantum example and explains its open physical costs. [ClosedRead.lean](ClosedRead.lean) checks algebraic pieces of (1)–(4) and the size comparison. [Sealed.py](Sealed.py) checks constants, the example and a direct integral. The conservation and endpoint arguments are written proofs.
