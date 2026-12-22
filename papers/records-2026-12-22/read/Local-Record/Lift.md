[All studies](../../ORDER.md) · [Original source](../../collection/Local-Record/Lift.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A four-dimensional recorder with a clock that pays for its own readout

[Guide](README.md) · [Earlier shear](../Return-Law/Meter.md) · [Calculation](../../collection/Local-Record/lift.py) · [Results](../../collection/Local-Record/lift.txt)

**Classical result.** A compact pulse in one real scalar writes a sign into another. After the writing interaction has ended, a third scalar acting as a clock excites a fourth field at rates that distinguish the signs. At a specified clock reading **both interactions have switched off**. The ratio of the fourth field's rate to the clock rate is above 0.84 for one sign and below 0.23 for the other. This is a local scalar measurement. A persistent difference of accumulated readings remains at arbitrarily late times.

The example uses Einstein gravity, positive scalar kinetic terms, a common causal cone and a prescribed metric on the scalar fields. The equations are four-dimensional. The quantitative solution has two spatial symmetries. It supplies the initial state, the clock calibration and the functions specifying the interactions. No quantization of this system or derivation of these functions from the premise of bounded observation is claimed.

## 1. A fixed covariant theory

Use signature $(-,+,+,+)$ and four real fields $\Phi=(\chi,X,q,W)$. All numbers are in reduced units, with the common transverse coordinate volume divided out. Take the action

```math
 I=\int\sqrt{-g}\left[K{\cal R}_g-\tfrac12
 G_{AB}(\Phi)\partial_\mu\Phi^A\partial^\mu\Phi^B\right]d^4x ,
 \qquad K=k=10^{12},
```

with target line element

```math
 d\ell_G^2=k a^2 d\chi^2+dX^2+(dq+l\,dX)^2+dW^2 .
```

The writing coefficient is $l(\chi)=\sin^4(\pi\chi/2)/5$ on $[0,2]$, zero otherwise. For reading let

```math
 \chi_*=\log(100000),\quad z=\chi-\chi_*,\quad
 h=U(z/0.001)U((0.014-z)/0.002),\qquad
 H(q)=(1+\tanh q)/2,\qquad
 a=1+(100/k)h H(q)\sin W .
```

Here $U$ rises from zero to one on $[0,1]$ with $U'(y)=630y^4(1-y)^4$ there and is constant outside. Thus $|l_\chi|<0.41$, $|h'|<5000$ and $|a-1|\le10^{-10}$. The joins of $l$ are $C^3$ and those of $U$ are $C^4$. This regularity suffices for the classical estimates. The long delay makes the estimates elementary. It is not an optimized design.

Everywhere the kinetic form is positive. In an orthonormal target frame the stress is a sum of ordinary positive massless scalar stresses, hence satisfies the dominant energy condition. In wave coordinates the Einstein equations and the field equations have the same metric wave operator as principal part after raising a target index. Target connection terms are quadratic in first derivatives. The example does not require holding any ambient matter fixed in the field equations. For the Einstein wave reduction and related scalar Cauchy reasoning see [the earlier lift §1](../Area-Detector/Lift.md). We give explicit continuation estimates on the symmetric solution below. We do not claim stability over infinite time for perturbations that break its symmetries.

**Why a scalar receiver matters.** The potential of a Maxwell field can acquire a constant shift with no local change in field strength. Even a real scalar with exact shift symmetry raises a calibration problem. In this theory the response $H(q)$ supplies a physical reference. Translating $q$ while retaining the apparatus changes its equations. The response differs on the two sides of $q=0$, and the final reading needs neither the numerical value of a gauge potential nor an absolute origin for $W$. Removing this reference changes the result. For example if $H$ is even, the transformation $(X,q)\mapsto(-X,-q)$ leaves the complete clock, metric and $W$ histories unchanged for the opposite preparations below.

## 2. Local equations and launch

Use [the marked glide geometry](../Area-Detector/Room.md) with base $0\le x\le\pi$ and smooth even extension to the $2\pi$ cover, allowing the finite regularity above. Work on the increasing area branch
$$
 g=e^{2\sigma}(-dt^2+dx^2)+t(dy^2+dz^2), \quad t\ge1.
$$
The transverse scalar stresses are isotropic with no mixed orbit terms. The base stress has zero trace, making the area harmonic. These properties close the reduction. In this gauge the reduced matter kinetic matrix is **$tG$**. It includes the triangular shear of [Meter](../Return-Law/Meter.md), with an additional area weight from ordinary four-dimensional scalar matter. The writing coefficient is set by a physical scalar. This realizes a different material law and does not import the quantum bounds of that chapter.

Let $\nabla^G$ denote the pulled-back target connection. The exact equations are

```math
 \nabla^G_t\Phi_t-\nabla^G_x\Phi_x=-\Phi_t/t,\quad
 \sigma_t=\frac{t}{4K}(|\Phi_t|_G^2+|\Phi_x|_G^2)-\frac1{4t},
 \qquad \sigma_x=\frac{t}{2K}\langle\Phi_t,\Phi_x\rangle_G.
```

The wave equation gives $\partial_t\sigma_x=\partial_x\sigma_t$. Reflection supplies zero integrated momentum on the cover. The remaining area equation follows from the base diffeomorphism identity since $dt$ is nonzero. With $D_\pm=\partial_t\pm\partial_x$ put $Y_\pm=D_\mp\Phi$. Then $\nabla^G_{D_\pm}Y_\pm=-(Y_++Y_-)/(2t)$. At a maximum of either norm across space and signs the right side cannot increase that norm. The spatial supremum of both is nonincreasing. This argument also bounds the supremum in a forced system by the initial maximum plus the integral of the force supremum. One can use the integrating factor $\sqrt t$ along each characteristic and take the maximum, avoiding differentiation at vanishing norm.

The target metric is uniformly comparable to a fixed positive diagonal matrix. Hence on every finite interval first derivatives remain bounded. The coordinate characteristic equations are semilinear, with bounded coefficients on the attained range. Their integral equations give local solutions by contraction, and differentiating in space gives linear bounds for the next derivatives on finite intervals. The constraints reconstruct the metric. This gives continuation in the regularity used here. The inequality $\sigma_t-|\sigma_x|\ge-1/(4t)$ gives future causal geodesic completeness on the symmetric branch by [the geodesic estimate in §5](../Area-Detector/Lift.md).

At $t=1$ put all fields equal to zero and
$$
 \chi_t=1,\qquad X_t=s g(x),\qquad q_t=W_t=0,\qquad
 g=80(1-U(x)),\quad s=\pm1 .
$$
Take $\sigma=0$ initially and its derivative from the constraint. The launch is supported in $[0,1]$, $0\le g\le80$ and $\int_0^\pi g=40$ by reflection of $U'$ about $1/2$. The initial reduced wave energy is at most 1,600. The initial clock energy is $\pi k/2$. The clock is an expensive physical input. Before read activation, if only the homogeneous clock is present its contribution cancels the $-1/(4t)$ in $\sigma_t$ exactly for $K=k$. This cancellation in one metric rate does not cancel its stress. The two signs have identical initial gravitational data. No local signal distinguishes them at $x=\pi$ before $t=\pi$ by the metric characteristics. The marked worldline there at fixed transverse coordinates is geodesic since $\sigma_x=0$ there.

## 3. A finite write with clock feedback

Until the read gate, $a=1$ and $W=0$ along the solution. We check that the gate stays closed up to $t=99999$. Set $\phi=(X,q)^T$,

```math
 T=\begin{pmatrix}1&0\\l&1\end{pmatrix},\quad M=T^TT,
 \quad N=\begin{pmatrix}0&0\\1&0\end{pmatrix},\quad
 d_\pm=D_\mp\chi,\quad z_\pm=T D_\mp\phi,\quad
 A_\pm=l_\chi d_\pm N .
```

The exact matter equations during the write are

```math
 \begin{aligned}
 \partial_t(tM\phi_t)&=\partial_x(tM\phi_x),\\
 D_\pm z_\pm &=-\frac{z_++z_-}{2t}
            +\mathrm{skew}(A_\mp)z_\pm-\mathrm{sym}(A_\pm)z_\mp,\\
 D_\pm d_\pm &=-\frac{d_++d_-}{2t}
             +\frac{l_\chi}{2k} z_+^T(N+N^T)z_- .
 \end{aligned}
```

The skew term has zero contribution to the derivative of the norm. Let $Z$ be the supremum of both $|z_\pm|$ in space and let $\delta$ bound $|d_\pm-1/t|$. Start with the temporary bound $\delta\le0.001$ through $t=8$. The symmetric part of $N$ has norm $1/2$. The characteristic estimate gives
$$
 Z\le80\exp[0.205(\log8+0.007)]<125,\qquad
 |d_\pm-1/t|\le 7(0.41)125^2/(2k)<\delta_0:=2.3\cdot10^{-8}.
$$
This improves the temporary bound. In particular $|\chi-\log t|\le(t-1)\delta_0$ and the write has ended by 8. The read gate is far away. For the wave energy without the area factor,

```math
 E_\phi=\tfrac12\int (|T\phi_t|^2+|T\phi_x|^2)dx,\qquad
 E_\phi'\le0.41\|\chi_t\|_\infty E_\phi.
```

Indeed the damping term is $-\int |T\phi_t|^2/t$ and the remaining terms are half the difference of spatial and temporal quadratic forms in $M_t$. Thus $E_\phi(8)<3800$.

Write $\langle f\rangle=\pi^{-1}\int_0^\pi f(x)dx$. The two momenta $p=tM\phi_t$ have constant spatial integrals $40s,0$. With $l_0=l(\log t)$ and $v=T\phi_t$ one has exactly
$$
 q_t=(1+l_0^2)p_q/t-l_0p_X/t+(l-l_0)(l_0 v_q-v_X).
$$
The last term has spatial mean bounded in magnitude by
$0.41(t-1)\delta_0(1.02)\sqrt{2(3800)/\pi}$. Since $`\int_1^8 l_0\,dt/t=3/20`$,
$$
 \boxed{\left|\langle q(8)\rangle+6s/\pi\right|<0.000012 .}
$$
This is a bound for the nonlinear evolution. The field driving the shear experiences the full launch.

## 4. Settling and a local way to isolate the displacement

Between the gates every scalar $f$ obeys $f_{tt}+f_t/t=f_{xx}$. Its mean is affine in $\log t$. The receiver mean is constant because its mean momentum vanishes. For $V=\sqrt t(f-\langle f\rangle)$,
$$
 V_{tt}-V_{xx}+V/(4t^2)=0,\qquad
 \mathcal E=\tfrac12\int (V_t^2+V_x^2+V^2/(4t^2))dx,\qquad
 \mathcal E'=-\int V^2/(4t^3)dx .
$$
At an initial free time $T_0$, Poincaré's inequality and the triangle inequality give
$$
 \sqrt{2\mathcal E(T_0)}
 \le\sqrt{T_0}\big(1+1/(\sqrt2 T_0)\big)
 \left(\int[(f_t-\langle f_t\rangle)^2+f_x^2]dx\right)^{1/2}.
$$
The two extra entries each have norm $`\|f-\langle f\rangle\|_2/(2T_0)`$ inside the factor $\sqrt{T_0}$. The cosine expansion and $\sum_{n\ge1}n^{-2}=\pi^2/6$ give $`\|V\|_\infty\le\sqrt{\pi/3}\|V_x\|_2`$. Hence
$$
 |q(t,x)-\langle q(8)\rangle|<275/\sqrt t .
$$
For $\chi$ its fluctuating derivative norm in the preceding integral is at most $\sqrt\pi\delta_0$ at 8. This follows by subtracting the homogeneous clock and using both null derivative bounds. Its spatial deviation from the mean is at most $2.1\delta_0$ thereafter during free motion. Its mean differs from $\log t$ by at most $(7+8\log(t/8))\delta_0$. Thus $|\chi-\log t|<2.1\cdot10^{-6}$ through 99999. The free solution stays above the writing gate and below the read gate there. By uniqueness it is the actual solution. Also $|d_\pm-1/t|\le\delta_0$ and $|D_\pm q|\le125$ throughout by the same maximum argument.

**An optional earlier comparison.** A calibrated local history of $q$ can recover its mean well before pointwise settling. For $c-\pi\ge8$ and $c+\pi\le99999$,
$$
 \langle q(8)\rangle=\frac1{4\pi}\int_{S^2}
 q\left(\sqrt{(c+\pi n_1)^2+(\pi n_2)^2},x\right)d\Omega(n).
$$
To see this, extend each cosine coefficient of index $j$ as a radial function of two auxiliary coordinates, constant in a third. Its Laplacian is $-j^2$ times itself by the free equation. The sphere of radius $\pi$ centred at $(c,0,0)$ misses the axis. The spherical mean $m(r)$ satisfies $(rm)''=-j^2rm$ by integrating the Laplacian. Thus at radius $\pi$ all positive integer modes vanish, while the constant mean survives. The sphere represents positive weighting of samples on **one** worldline. It is not a sphere of remote detectors. This optional identity assumes exact sampling in area time. It is not used by the gravitating instrument below.

## 5. The clock itself powers a separate reading

The role of the fourth field is to turn the displacement into motion of another part of the system. No control function of coordinate time appears in the action. Use the interval $A=99999$ to $B=101600$ of length 1601. On this interval $l=0$ as the following bounds check. Put
$$
 r_\pm=D_\mp W,\qquad b_\pm=D_\mp q,\qquad
 C(f,g)=f_tg_t-f_xg_x,\quad
 Lf=f_{tt}+f_t/t-f_{xx}.
$$
The equations following from the target metric are

```math
 \begin{aligned}
 LW&=100a h H(q)\cos W\,d_+d_-,\\
 Lq&=100a h H'(q)\sin W\,d_+d_-,\\
 L\chi&=-(a_\chi/a)d_+d_--2(a_q/a) C(q,\chi)-2(a_W/a) C(W,\chi),\\
 LX&=0 .
 \end{aligned}
```

In particular the apparent drive of $W$ comes with both reaction terms. The stress of $W$ and the changed clock coefficient enter the constraints in §2 at every event. The equations have the area damping of §4, with the right sides as sources.

Temporarily take $|d_\pm-1/t|\le10^{-7}$, $|b_\pm|\le126$ and $|r_\pm|\le2\cdot10^{-5}$. Then
$9.7\cdot10^{-6}\le d_\pm\le1.02\cdot10^{-5}$. In particular the scalar clock is timelike. Since $|H'|\le1/2$, the absolute source for $W$ is below $1.1\cdot10^{-8}$ and for $q$ it is at most $1.1\cdot10^{-8}|\sin W|$. For $\chi$ use $|a_\chi|\le5\cdot10^{-7}$, $|a_q|,|a_W|\le10^{-10}$ and $C(f,g)=(D_+f D_-g+D_-f D_+g)/2$. The resulting bound is
$$
 |L\chi|\le
 \frac{5\cdot10^{-7}(1.02\cdot10^{-5})^2
 +2\cdot10^{-10}(126+2\cdot10^{-5})(1.02\cdot10^{-5})}{0.999}
 <2.6\cdot10^{-13}.
$$
The maximum estimate now gives
$$
 |r_\pm|<1.77\cdot10^{-5},\quad |W|<0.015,\quad
 |b_\pm|<125.001,\quad |d_\pm-1/t|<2.4\cdot10^{-8}.
$$
For $|W|$ integrate the bound $|r_\pm|\le1.1\cdot10^{-8}(t-A)$. These inequalities improve all temporary assumptions. They also show that $|\chi-\log t|<0.000041$ throughout the interval, so $l=0$. Relative to continuing the free $q$ motion from $A$ the change of $q$ is at most
$1.1\cdot10^{-8}(0.015)(1601)^2/2<0.00022$.
By §§3–4, throughout this entire read window
$$
 s=-1\ \Longrightarrow\ q>1,\qquad
 s=+1\ \Longrightarrow\ q<-1 .
$$
In fact $6/\pi-0.000012-275/\sqrt{99999}-0.00022>1$. The receiver need not evaluate that formula.

The clock bounds imply $h=1$ on $[100110,101200]$. For each fixed position the reading $`\chi=\chi_*+0.015`$ is crossed once in $[101500,101600]$ during the experiment. **At this reading $h=0$ and $a=1$.** The ready state had $W\equiv0$. Along either null characteristic the equation for $r_\pm$ now has the following consequences.

* For $q>1$, $H>7/8$ and the $W$ source is nonnegative throughout, exceeding $8.2\cdot10^{-9}$ on the whole plateau of length 1090. The damping term in $D_\pm r_\pm$ has magnitude at most $2\cdot10^{-5}/99999$. Thus $r_\pm>1090(8.2\cdot10^{-9})-1601(2\cdot10^{-5})/99999>8.6\cdot10^{-6}$.
* For $q<-1$, $H<1/8$ and the maximum bound gives $|r_\pm|\le1601(1.1\cdot10^{-8})/8<2.21\cdot10^{-6}$.

These estimates hold on the whole last strip $101500\le t\le101600$. The local rate of $W$ relative to $\chi$ along the unit normal to its clock surfaces is
$$
 \mathcal Q=\frac{|\nabla W\cdot\nabla\chi|}{|\nabla\chi\cdot\nabla\chi|}
          =\tfrac12\left|\frac{r_+}{d_+}+\frac{r_-}{d_-}\right|.
$$
The lapse cancels. Equivalently, along the marked geodesic at $x=\pi$ the gradients are purely temporal by reflection, giving $|dW/d\chi|$ there. In particular
$$
 \boxed{ \mathcal Q>0.84\quad(s=-1),\qquad
              \mathcal Q<0.23\quad(s=+1). }
$$
A threshold of 0.53 tolerates absolute error 0.29. There is no need to differentiate a noisy record to formulate the comparison. At the marked endpoint use the absolute ratio of **increments** of $W$ and $\chi$ between $`\chi_*+0.015`$ and $`\chi_*+0.0155`$. Both crossings lie in the same last strip by the clock bounds. The slope bounds give the same separation by integration. The margin of 0.29 refers to total error in the resulting ratio. With exact clock endpoints the allowed absolute error in the $W$ increment alone would be $0.000145$. This is a required resolution, not an experimental accuracy claim.

## 6. What remains after both couplings return?

At $B=101600$ continue the free solutions. The mean clock advances with slope in $\log t$ of at least $1-B(2.4\cdot10^{-8})>0$. Its spatial deviation from its mean is below $2.1(2.4\cdot10^{-8})$ by the energy estimate of §4 starting at $B$. Its mean at $B$ exceeds $`\chi_*+0.0158`$. It thus stays beyond both gates forever and the free continuation is exact. The final kinetic matrix returns to the initial one. The fields and gravitational solution do not return to their initial values.

The free means of $W$ and $\chi$ grow with slopes $B\langle W_t(B)\rangle$ and $B\langle\chi_t(B)\rangle$. All nonconstant modes decay uniformly by §4. Hence for any fixed worldline in these coordinates and any fixed reference slice $t_r$
$$
 \lim_{t\to\infty}
 \left|\frac{W(t,x)-W(t_r,x)}{\chi(t,x)-\chi(t_r,x)}\right|
 =\frac{|\langle W_t(B)\rangle|}{\langle\chi_t(B)\rangle}.
$$
The same inequalities $>0.84$ and $<0.23$ hold for the respective limits by the uniform bounds at $B$. This is a retained difference of cumulative readings. Instantaneous gradients need not have limits and we do not assume that $\chi$ stays timelike arbitrarily late. The gate perturbs the mean momentum of $q$, so permanence here is proved for the output rate encoded by $W$, not for the sign of $q$ at infinite time.

The protocol supplies a local dynamical amplifier but no electronics for turning a continuous rate into a discrete decision. It assumes a fixed clock origin, a large ratio of clock energy to pulse energy, a delayed gate and a specifically asymmetric interaction. The quantitative estimates concern a classical symmetric sector. The weak result of simply writing a scalar displacement would have survived even with no physical coupling to distinguish its sign. The additional read interaction makes that distinction enter another field's motion, at a real cost in assumptions. A nonlinear quantum analysis, a mechanism selecting the action and a comparison to physical data remain open.

## 7. Local energy exchange and the gravitational bill

During the read define $E_\chi=kt a^2(\chi_t^2+\chi_x^2)/2$, $J_\chi=kt a^2\chi_t\chi_x$, and $E_f=t(f_t^2+f_x^2)/2$, $J_f=tf_tf_x$ for $f=X,q,W$. The equations give the local identities

```math
 \begin{aligned}
 \partial_t E_f-\partial_x J_f
 &=\tfrac12(f_x^2-f_t^2)+t f_t Lf,\\
 \partial_t E_\chi-\partial_x J_\chi
 &=\tfrac12 k a^2(\chi_x^2-\chi_t^2)-t(q_tLq+W_tLW).
 \end{aligned}
```

Indeed the term involving $a_\chi$ cancels the corresponding part of the derivative of the clock kinetic coefficient. The interaction terms cancel point by point when the balances are added. There is still expansion work. We do not assume a conserved total energy for the time-dependent geometry.

Even with the full apparatus the lapse is controlled through the read. Let $\mathcal H$ be the spatial integral of the area-weighted energy of all fields except $\chi$, using $M$ for the two writing fields when $l\ne0$. We have $\mathcal H<42000$ up to $B$. This follows up to 8 from §3. For free continuation of the two writing fields from 8 use §4 in both channels. For each channel the norm of its pair of nonconstant time derivative and spatial derivative is bounded by $(1+1/(2t))\sqrt{2\mathcal E(8)/t}$ since $`\|V\|_2\le\|V_x\|_2`$. Thus their combined nonconstant contribution is below
$$
 (1+1/16)^2(1+\sqrt2/16)^2(8)(3800)<41000.
$$
Their free mean energy is $800/(\pi t)<32$. The correction in the read window has $|D_\pm(q-q_{\rm free})|<2.65\cdot10^{-7}$ by the source bound of §5 and $|D_\pm W|<1.77\cdot10^{-5}$. Its integrated energy is below 0.000051. The triangle inequality on square roots of energies gives the stated bound.

Set $\eta=2.4\cdot10^{-8}$ so that $|d_\pm-1/t|\le\eta$ throughout. The clock contribution to either $\sigma_t$ (including the subtracted $1/(4t)$) or $\sigma_x$ is bounded in magnitude by
$$
 \frac{|a^2-1|}{4t}+a^2\big(\eta/2+t\eta^2/4\big)<1.22\cdot10^{-8}.
$$
This follows by taking the half-sum or half-difference of the clock contributions to $\sigma_t\pm\sigma_x$. For both derivatives the spatial mean of the absolute contribution of all other fields is at most $\mathcal H/(2K\pi)$. Integrate the spatial mean in time, then control the difference from that mean by $\int_0^\pi|\sigma_x|dx$. At every point through $B$,
$$
 |\sigma|\le(B+\pi)\left(1.22\cdot10^{-8}+42000/(2K\pi)\right)<0.002 .
$$
The small change of lapse comes with large chosen constants $k=K$ and near cancellation of the clock and area terms. The orbit area still changes by five orders of magnitude. This estimate neither removes the energy of the clock nor shows such readings are inexpensive.
