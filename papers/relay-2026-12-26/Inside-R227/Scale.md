> **Earlier paper from R226.** Included for context. Navigation is local and separate R226 calculation links have been removed. [R227 guide](README.md)

# How many rulers can give identical wave readings?

**Daniel John Murray · The Bounded Observer · R226 · Analytical draft for independent review**

[Guide](README.md) · Local geometry (R226) · Amplitude test (R226) · Calculations (R226)

A cone tells us which trajectories can carry a signal. Multiplying the metric by any positive function preserves the cones. Could a pair of waves inside the system distinguish these different rulers if even the gains of the instruments are unknown?

**In the four-dimensional scalar model below the answer can be unique, finitely ambiguous or continuously ambiguous. The sharp finite maximum is four metrics up to an overall unit.** This is a statement about exact local equations at labelled events, with a model class restriction. There is no assumption that the universe contains the required probes.

## 1 · What is observed

Work on a connected open region with a smooth representative $h$ of the Lorentz conformal class, signature $(+---)$. The unknown metric is $g=s h$, $s>0$. The event labels are shared by the measurements. A common relabelling just pulls back every field. We use $\Box_h=\nabla^a\nabla_a$ and $`R^\rho{}_{\sigma\mu\nu}=\partial_\mu\Gamma^\rho_{\nu\sigma}-\partial_\nu\Gamma^\rho_{\mu\sigma}+\cdots`$, with $`R_{\sigma\nu}=R^\rho{}_{\sigma\rho\nu}`$. Write $Y_h=\Box_h-R_h/6$.

Each carrier is assumed to satisfy, on regions where no source is acting,

$$
 (Y_g+m_i^2+b_iR_g)\phi_i=0 . \tag{1}
$$

The nonnegative $m_i^2$ and real $b_i$ are constants, not necessarily known. For this sign convention $b_i=1/6$ gives minimal coupling. A detector reports $u_i=a_i(x)\phi_i$ with any unknown nowhere-zero smooth gain. We can also multiply each equation by an arbitrary nowhere-zero function. Only the source-free solution germs are needed. An independently calibrated source or absolute field value could add information.

Assume enough different preparations to identify the equation on the patch. With a known principal cone a linear scalar equation normalized to unit $\Box_h$ has just five other coefficients in four dimensions,

$$
 \Box_h u_i+2 B_i^a \partial_a u_i+C_i u_i=0 .
$$

At each event the measured second derivatives give the leftmost term. Five independent rows of value and first derivatives determine $B_i,C_i$ and further rows test consistency. This is possible for unrestricted local Cauchy data for (1) on a smooth spacelike slice. It is an access hypothesis for a bounded apparatus. Tangent (R226) explains when the principal part can itself be inferred. We need spatially and temporally resolved coefficient fields, including derivatives where used. Counting events below does not count individual pulses.

## 2 · Remove the gains

Put $\sigma=\frac12\log s$. Substituting the connection difference $\delta^a_b\sigma_c+\delta^a_c\sigma_b-h_{bc}\sigma^a$ into the Ricci contraction and the scalar wave operator gives

```math
 sR_g=R_h-6\Box_h\sigma-6|d\sigma|_h^2,\qquad
 s\Box_g\phi=\Box_h\phi+2\,d\sigma\cdot d\phi .
```

Here $`|d\sigma|_h^2`$ denotes the signed metric contraction. Hence $Y_g\phi=s^{-3/2}Y_h(\sqrt{s}\phi)$. Define

```math
 T_h(s)=sR_{sh}=R_h-3\Box_h s/s+\tfrac32 |ds|_h^2/s^2 .
```

Putting $\sqrt{s}\phi_i=\kappa_i u_i$ gives $B_i^\flat=d\log|\kappa_i|$ and the observed scalar

$$
 U_i=C_i-\nabla_a B_i^a-h_{ab}B_i^aB_i^b+R_h/6
     =m_i^2 s+b_i T_h(s). \tag{2}
$$

The one-form must be exact, including zero periods on loops when a global gain is required. Conversely, if it is exact and (2) holds, integrate for $\kappa_i$ and set $a_i=\sqrt{s}/\kappa_i$. This reproduces the entire normalized equation, not just its characteristic directions. In particular (2) is a necessary and sufficient test in this model at the level of these data. It does not equate absolute source normalizations or independently calibrated higher correlations.

Under $h\mapsto d h$ the scale becomes $s/d$ and $U_i\mapsto U_i/d$, with $d$ here a smooth positive function. This follows directly from the normalized conjugation or (2). All conclusions below are independent of the chosen representative.

## 3 · The easy cases and the hard case

If two species share a common curvature coupling and have distinct masses, $U_i-U_j=(m_i^2-m_j^2)s$. This fixes the relative ruler everywhere. A known nonzero gap in fixed units supplies its normalization. Even an arbitrary common additive scalar background in (1) cancels in this difference. If two coefficient pairs $(m_i^2,b_i)$ are independently known and linearly independent, invert the two-by-two matrix instead, then test the curvature formula.

Now let all parameters be unknown. The span of the $U_i$ **over real constants**, as functions on the patch, has dimension at most two. Rank above two rejects the model. The following count concerns rank exactly two. At rank one a separate calibration can be necessary. For example for a single conformally coupled channel of unknown positive mass but known $b=0$, $U=m^2s$ suffices. With unknown coupling this inference is unavailable. A massless conformally coupled channel gives $U=0$ for every scale.

Choose any basis $f,g_0$ of the measured two-dimensional span. Then every candidate has

$$
 s=A f+B g_0>0,\qquad T_h(s)=C f+D g_0 ,\qquad AD-BC\ne0 . \tag{3}
$$

A constant positive rescaling of $s$ leaves $T_h$ unchanged and rescales the inferred masses. We count projective directions $[A:B]$, oriented to make the scale positive, and require nonnegative mass squares on substitution in (2).

## 4 · A four-event rejection test

For a proposed $s$ form

```math
 N(s)=s^2 R_h-3s\Box_hs+\tfrac32 |ds|_h^2.
```

This is quadratic in $(A,B)$. Choose four events $x_j$ with distinct projective ratios $[f(x_j):g_0(x_j)]$. Such events exist if the rank-two data admit any solution. In fact a positive scale belongs to the span, and division by it gives a nonconstant continuous ratio on the connected patch. At a simultaneous zero no positive scale is possible.

Interpolate the unique homogeneous cubic $P_{A,B}(X,Y)$ taking values $N(s)(x_j)$ at the four pairs $(f(x_j),g_0(x_j))$. Uniqueness follows because a nonzero binary cubic has at most three distinct projective zeros. The coefficients are homogeneous quadratics in $A,B$. For (3) to hold,

$$
 P_{A,B}(X,Y)=(AX+BY)^2(CX+DY).
$$

Consequently the two homogeneous quartics

$$
 \partial_XP_{A,B}(-B,A),\qquad \partial_YP_{A,B}(-B,A) \tag{4}
$$

must vanish. Conversely these two tests give the squared factor on the selected four events, by changing variables to take $AX+BY$ as first coordinate and checking the two low powers. Unless both quartics vanish identically this leaves at most four real projective directions, counting the direction at infinity. Check the candidates on the **entire** patch with (2) and (3). Four events can reject candidates. They cannot certify a differential equation everywhere.

An error check is possible in a chart $A=1$. If each coefficient of an estimated quartic differs from its true value by at most $\epsilon$, any true candidate $B=t$ must have estimated absolute residual at most $\epsilon\sum_{j=0}^4|t|^j$. Use the other chart for large ratios. Near coincident interpolation ratios, small errors in field derivatives can amplify into large coefficient errors. Such a bound needs independent control of the full interpolation, including the nodes.

## 5 · Why the only larger ambiguity is exceptional

Assume a solution exists and use its own metric as representative for the proof. By rank two the observed span is now exactly $`\mathrm{span}\{1,R\}`$ where $R$ is that metric's nonconstant scalar curvature. Any other scale is $s=A+BR$. Write $L=\Box R$ and $Z=|dR|^2$ in this representative. The interpolation values become

$$
 N(A+BR)=R(A+BR)^2-3B(A+BR)L+\tfrac32 B^2Z. \tag{5}
$$

If there are five distinct projective solutions, the quartics (4) vanish identically at **every** choice of four distinct curvatures. To see what this entails let $A=1$, $B=t$ and expand the interpolant as $a(t)X^3+b(t)X^2Y+c(t)XY^2+d(t)Y^3$, with each coefficient of degree at most two. For all $t$ it is

$$
 (X+tY)^2\big(a(t)X+e(t)Y\big),\qquad e=b-2ta .
$$

Since $d=t^2e$ has degree at most two, $e$ is constant. Likewise $c=t^2a+2te$ makes $a$ constant. At $t=0$ the interpolant is $X^2Y$, fixing $a=0,e=1$. Comparing the linear and quadratic coefficients in (5) therefore gives $L=Z=0$ at all four events. Any point can be included with three others, so

```math
 \boxed{\Box_g R_g=0,\qquad |dR_g|_g^2=0\quad\text{everywhere}.} \tag{6}
```

Conversely if (6) holds, $T_g(A+BR)=R$. For every $s=1+BR>0$ take $m_i'^2=m_i^2$, $b_i'=b_i-Bm_i^2$ and reset the gains as in section 2. This gives identical measured equations. There is a continuum on any bounded-curvature patch. On a global domain one must retain positivity everywhere, which can restrict this family. In particular an unbounded range in both signs may leave only the original direction.

Thus if (6) fails anywhere, the number is at most four **and some four-event test is nontrivial**. The proof is intrinsic even though the exceptional condition is stated using a true solution. One can use (4) without knowing that solution.

## 6 · Real metrics reaching the bounds

**Four.** Work locally with

$$
 g=dt^2-e^{2F(t)}dx^2-e^{-2F(t)}dy^2-dz^2 .
$$

The spatial expansion rates are $F',-F',0$ and the absolute volume density is one. Direct contraction gives $R=-2(F')^2$ and $\Box R=R''$. For example $R_{tt}=-2(F')^2$ and the mixed spatial Ricci entries sum to zero since the sum of the rates vanishes. Choose $`-3<R<-1`$ increasing by

$$
 (R')^2=P(R)=\tfrac16(R+4)(R+5)(R+6),\qquad F'=\sqrt{-R/2}.
$$

Both are smooth local first-order equations with strictly positive right-hand sides after taking roots. Equivalently integrate $dt=dR/\sqrt{P(R)}$ and then integrate for $F$. We have $Z=P(R)$ and $L=P'(R)/2$. Take the two coefficient rows $(1,0),(2,1)$ in (2), so the measured functions in the true representative are $1,2+R$.

In addition to $s=1$, take $s=R-r_i$ for each of the three roots $r_i=-4,-5,-6$. Writing $P=(R-r_i)H$ gives

$$
 T_g(s)=R-\tfrac32 H'(R)=\tfrac12 R+\tfrac14(r_j+r_k)
$$

for the other two roots $r_j,r_k$. Put $t_i=(r_j+r_k)/4$. To reproduce a measured row $m^2+bR$, use

$$
 m'^2=\frac{m^2/2-t_i b}{-r_i/2-t_i},\qquad b'=2(b-m'^2).
$$

Both new mass squares are strictly positive. The gains compensate as specified above. These four scales are positive and pairwise nonproportional. Since $Z>0$, section 5 excludes a fifth. The comparison fixes the event labels, so the count concerns fields on the same recorded region modulo one constant unit.

**One.** On the same type of region set $R'=1$ and use the same prescription for $F'$. Then $L=0$, $Z=1$. For any $B\ne0$, $T_g(A+BR)=R+3B^2/[2(A+BR)^2]$ cannot be affine in nonconstant $R$. Only a constant multiple of $g$ survives.

**A continuous family.** On $`1<u<2`$ use

```math
 g=2du\,dv-dx^2-e^{2ux}dy^2 .
```

For a one-dimensional flat fibre of radius $a=e^{ux}$ over the flat base $(u,v,x)$, $R=-2\Box_{\rm base}a/a=2u^2$. This follows directly from $`\Gamma^y{}_{iy}=a_i/a`$ and $`\Gamma^i{}_{yy}=a\,\partial^i a`$ for base indices $i$. The gradient of any function of $u$ points along $\partial_v$ and its divergence vanishes. Thus (6) holds with nonconstant $R$ and all $1+BR>0$ give the same linear data after refitting constants.

## 7 · What the calculation does and does not identify

The arbitrary gains are essential. If the gain of one carrier is already known up to a constant, its first-order term determines $d\log\sqrt{s}$ immediately. Conversely independent unrestricted potentials in (1) can absorb any scale into new potentials. Two unknown **constant** mass and curvature coefficients per species are the restriction producing this finite classification. These are conditional spacetime examples. No matter equation for the background or Einstein equation has been used to produce them.

Amplitude (R226) shows how a nonlinear interaction can identify a single ruler even in the exceptional class. Trajectory data offer a different route in Paths (R226). For related inverse problems with different access assumptions see [Kurylev, Lassas and Uhlmann](https://arxiv.org/abs/1405.3386) and [Lassas, Uhlmann and Wang](https://arxiv.org/abs/1606.06261). Their inverse problems use wave sources and observations on part of a spacetime. Here the input includes local equation data at the events whose geometry is being reconstructed.
