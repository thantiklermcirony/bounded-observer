# The collision in the physical twist variables

**Daniel John Murray · The Bounded Observer · R243 · 26 December 2026 UTC**

[Guide](README.md) · [Independent calculation](dual.py) · [Output](dual.txt)

A displacement of the measuring grid depends on the coordinates. A twisting of the metric relative to the grid can carry a physical disturbance. Does the R242 prediction survive when the detector counts these physical disturbances?

**In the isolated vector sector it does, with an exactly calculable finite-mass effect.** Hold the longitudinal metric, area and shape fixed while retaining the two metric connections. Use a blank background and the leading derivative action. The two-signal to four-twist tree amplitude has exactly the same mixture coefficient as in the massless calculation. The apparent collinear exchange singularity cancels before any integration. The total rate in the selected directions approaches the massless result with a first relative correction $-48 M^2/s$, where $M$ is the twist mass in this fixed system and $s$ the squared collision energy.

A second prediction needs no mixture fit. Compare one specified pair of material labels with two pairs of the same label. The ratio of the same-label to different-label yields approaches one for $M^2/s\to0$ and nine at the four-particle threshold. Both yields vanish at the threshold.

**Scope.** This is a well-defined constrained field model. A flat blank of constant area with nonzero material stress is not a solution of the full self-gravitating equations under discussion. The reduction below explains the extra terms when the area changes. Determining actual rates on a changing background requires further work.

## 1 · The exact local elimination

Take the unit-period transverse cell in signature $+---$,

$$
 ds^2=g_{ab}dy^a dy^b-A\sum_{i=1}^2(dx^i+B^i_a dy^a)^2,\qquad
 X_i=x^i+\chi_i(t,z),\qquad W_i=d\chi_i-B^i .
$$

Here $y=(t,z)$, $A>0$ and the superscript on $B^i$ denotes a connection. Introduce constants $a,T>0$, $0<\lambda<1$, $H=a+T$, $B=1-\lambda+\lambda A$, $\beta=\lambda A/B$. The scalar $B$ is the longitudinal signal weight. Write $`Q_i=\sqrt{AH}\,W_i`$ and $`S_i=\sqrt B\,d\psi_i`$. With one index raised by $g$, form $`X^a{}_b=\sum_i Q_i^a Q_{ib}`$ and $`Y^a{}_b=\sum_i S_i^a S_{ib}`$ for the two material and two signal components. The reduced matter scalar, per cell, is

$$
 L=\frac a{2H}{\rm tr}X
 -T\left[\lambda\sqrt{\det(I-X/H)}
 +(1-\lambda)\sqrt{\det(I-X/H-Y/(BT))}
 +\lambda A\sqrt{\det(I-Y/(BT))}\right].
$$

Terms independent of $W,\psi$ have been omitted only for this variation. This is the R242 mixture with $d\chi_i$ replaced by the invariant $W_i$. In the horizontal coframe the material contractions are $I/A-W\cdot W^{\mathsf T}$ and the mixed contractions are $W\cdot d\psi^{\mathsf T}$. Factoring the vacuum blocks in the joint determinant and using $\det(I-UV)=\det(I-VU)$ gives the formula above. The quadratic coefficients for $Q$ and $S$ are each $1/2$.

Let $D=\sqrt{-\det g}$, $Z=A^2/(2\kappa)$ and $F_i=\partial_tW_{iz}-\partial_zW_{it}$. In the transverse translation sector the Einstein action contributes $\sum_i ZF_i^2/(2D)$ to the density. This is the Abelian twist term in R242 Rods. With the horizontal fields fixed the dependence of curvature on the translation connections is quadratic in $dB^i$. In particular the local translation symmetry removes any undifferentiated connection from the purely geometric part, and the two-derivative curvature action admits no higher powers of the field strength. The coefficient is fixed by the quadratic variation.

Replace each twist term by $\pi_i F_i-D\pi_i^2/(2Z)$. The flux equation is $\pi_i=ZF_i/D$. Integrate by parts, taking variations supported in an interior coordinate patch. The exact dual density is the stationary value over the four components of $W$,

```math
 {\cal L}_{\rm dual}=
 {\rm stat}_W\left[D L+
 \sum_i\left((\partial_z\pi_i)W_{it}-(\partial_t\pi_i)W_{iz}
             -D\pi_i^2/(2Z)\right)\right].
```

The stationary point is locally unique about the blank because the $W$ Hessian there is $DAH g^{ab}$ per label. Varying $\pi$ after elimination reconstructs the flux equation. Conversely a local solution reconstructs the connections, for example in the gauge $\chi=0$. This argument makes no assertion about global zero modes or the path integral measure. It suffices for the classical vertices used at tree order.

In flat longitudinal coordinates with fixed $A$ define

```math
 \theta_i=\frac{\pi_i}{\sqrt{AH}},\qquad
 \varphi_i=\sqrt B\,\psi_i,\qquad
 M^2=\frac{AH}{Z}=\frac{2\kappa H}{A}.
```

The twist variables have standard kinetic terms and mass $M$. The signals remain massless. This mass is physical in the isolated model. No common regulator mass is being assigned to the external particles.

## 2 · Which six-field terms change?

Use the null coordinates $u=t-z$, $v=t+z$. For a material label let $R_i,D_i$ denote the $u,v$ components of $Q_i$ before elimination, or of $d\theta_i$ in the final dual action. For signals use those of $d\varphi_i$ throughout. The notation $D_i$ here is separate from the volume factor $D$. Define weights for each determinant,

| Block | Prefactor $\tau$ | Each material $c_i$ | Each signal $c_i$ |
|---|---|---|---|
| Material | $\lambda T$ | $1/H$ | $0$ |
| Joint | $(1-\lambda)T$ | $1/H$ | $1/(BT)$ |
| Signal | $\lambda A T$ | $0$ | $1/(BT)$ |

Put $d_{ij}=\sum\tau c_i c_j$ and $e_{ijk}=\sum\tau c_i c_j c_k$, sums over rows. In a single row the square root is

$$
 \sqrt{\left(1-2\sum_i c_iR_iD_i\right)^2
       -4\left(\sum_i c_iR_i^2\right)\left(\sum_i c_iD_i^2\right)}.
$$

Before elimination the interactions of degree four and six are

$$
 L_4=2\sum_{ij} d_{ij}R_i^2D_j^2,\qquad
 L_6=4\sum_{ijk} e_{ijk}R_iD_i R_j^2D_k^2.
$$

The linear stationary solution for the material is $Q_{iu}=\partial_u\theta_i$, $Q_{iv}=-\partial_v\theta_i$. Indeed the quadratic form and the source are $2Q_{iu}Q_{iv}+2(\partial_v\theta_i)Q_{iu}-2(\partial_u\theta_i)Q_{iv}$. Denote this solution by $Q_0$. The stationary shift starts at degree three. Completing the quadratic form about $Q_0$ gives the sixth-order dual interaction

$$
 L_6(Q_0)-\tfrac12\sum_{i\ {\rm material}}
       (\partial_{Q_{iu}} L_4)(Q_0)(\partial_{Q_{iv}} L_4)(Q_0).
$$

The inverse Hessian has off-diagonal entries $1/2$, which fixes this correction. Thus $d$ is unchanged. The new six-field coefficient, with its distinguished first index, is

```math
 e^*_{ijk}=
 \begin{cases}
 e_{ijk} & i\text{ a signal},\\
 2d_{ij}d_{ik}-e_{ijk} & i\text{ a material label}.
 \end{cases}
```

This includes the pure material and mixed terms. Simply changing a sign for the material derivatives would miss the second term from eliminating $Q$. The script solves the stationarity equations in a truncated series from the original roots and checks the expanded action through degree six.

## 3 · The exact on-shell amplitude

Send in two signals of the same species with null momentum components $(P,0),(0,Q)$ and $s=4PQ$. Mark four outgoing twist legs with labels $\ell_i$ and future momenta $(U_i,V_i)$, where

$$
 U_i V_i=M^2/4,\quad \sum_iU_i=P,\quad\sum_iV_i=Q .
$$

A particle moving toward positive $z$ in the centre of momentum has $U_i/P>V_i/Q$. Both components of every twist momentum are strictly positive for $M>0$. A nonzero six-field contact requires the incoming signals on the distinguished $R_iD_i$ pair, since their derivatives have opposite chirality. The other possibility would place them in the same squared derivative and vanish. Therefore the contact uses $`e^*_{ijk}=e_{ijk}=(1-\beta)/H^2`$ with both $j,k$ material. The two four-field vertices have $d_{ij}=d_{ik}=(1-\beta)/H$.

Of the ten unordered partitions of six legs into two triples, four group the incoming signals together. The mixed quartic vertex then vanishes for the same chirality reason. The internal material momentum is the sum of three future massive momenta up to sign, safely off the one-particle pole. The other six partitions split the signals. Attach legs $a,b$ to the right incoming signal and $c,d$ to the left incoming signal. A contribution requires $\ell_a=\ell_b$ and $\ell_c=\ell_d$. The exchanged signal carries

$$
 K=(U_c+U_d,-V_a-V_b),\qquad K^2=4K_uK_v<0.
$$

Its two derivative factors give $-K_uK_v/K^2=-1/4$ exactly. The contact and exchange together give $16PQ(e-d^2)V_aV_bU_cU_d$ per allowed partition, up to a common overall sign. This includes the configuration in which both components of the exchanged momentum approach zero. The apparent singularity cancels identically at positive $M$.

With hats denoting $\widehat U_i=U_i/P$, $\widehat V_i=V_i/Q$, the result is

```math
 \boxed{|\mathcal M|=\frac{s^3}{4H^2}\beta(1-\beta)\,N,\qquad
 N=\sum_{\{a,b\}}\mathbf 1_{\ell_a=\ell_b}\mathbf 1_{\ell_c=\ell_d}
   \widehat V_a\widehat V_b\widehat U_c\widehat U_d .}
```

The sum has six possible choices for the first pair, with complement $c,d$. The derivative cancellation is exact for this tree amplitude, including arbitrary boosts. It gives no bound on other diagrams when the longitudinal metric or shape is released. The calculation also applies when the zero-signal and two-signal parts of the cell action are unchanged but higher signal interactions differ. A tree with two external signals and only even signal vertices cannot contain a vertex with four or more signal ends. The subgraph of vertices incident to signal lines is a forest, hence has at most one fewer internal signal line than vertices.

## 4 · The labels separate two measurable rates

Require legs 1,2 moving toward positive $z$ in the centre of momentum, both label $j$. Require legs 3,4 moving toward negative $z$, both label $k$. Compare two trials with $j$ fixed. In the first $k$ is the other specified label. In the second $k=j$. Write

$$
 \delta=M^2/s,\quad h=\sqrt\delta,\quad
 x=U_1/(U_1+U_2),\quad y=V_3/(V_3+V_4),\quad
 a_x=x(1-x),\quad a_y=y(1-y),\quad p=\delta/a_x,\quad q=\delta/a_y .
$$

Let $r=(U_1+U_2)/P$ and $t=(V_3+V_4)/Q$. Conservation gives $r+q/t=1$ and $t+p/r=1$. The orientation fixes $r+t>1$. Thus

$$
 \Delta=(1-p-q)^2-4pq,\quad
 r=\frac{1+p-q+\sqrt\Delta}2,\qquad
 t=\frac{1-p+q+\sqrt\Delta}2 .
$$

The allowed set $\mathcal D$ requires $\sqrt p+\sqrt q<1$, $r\min(x,1-x)>h$, $t\min(y,1-y)>h$. It is empty for $h\ge1/4$. For distinct labels only the two oriented pairings contribute. Their weights sum to $a_x a_y[(rt)^2+((1-r)(1-t))^2]$. With equal labels the four cross pairings add. Consequently

$$
 N_{\rm diff}=a_xa_y[1-2(p+q)+p^2+q^2],\qquad
 N_{\rm same}=N_{\rm diff}+pq(1-2a_x)(1-2a_y).
$$

At every interior point the same-label differential probability is strictly between one and nine times the different-label probability. Indeed let $l_i=\widehat U_i/\widehat V_i$. After removing the common product of all four $\widehat V_i$, the distinct-label sum is $l_1l_2+l_3l_4$, and the extra sum is $(l_1+l_2)(l_3+l_4)$. Twice the first minus the extra is

$$
 (l_1-l_3)(l_2-l_4)+(l_1-l_4)(l_2-l_3)>0
$$

since $l_1,l_2>1>l_3,l_4$. Near the threshold all four particles approach rest uniformly in this frame, so every $l_i$ tends to one. The squared ratio tends uniformly to nine. At fixed $x,y$ in the interior and $h\to0$ it tends to one.

**A central comparison.** At equal splits $x=y=1/2$, the differential ratio is

```math
 \boxed{\frac{d^2P_{\rm same}/dx\,dy}{d^2P_{\rm diff}/dx\,dy}
 =\left(1+\frac{64\delta^2}{1-16\delta+32\delta^2}\right)^2 .}
```

It is strictly increasing over $0<\delta<1/16$ by differentiation. At $\delta=1/32$ the ratio is $361/289$. The mixture and overall rate calibration cancel. This is a density comparison, interpreted by shrinking bins or by explicitly integrating over the detector's acceptance. The two rates must use matched species efficiencies.

## 5 · Absolute rates including soft ends

Use one-particle normalization $2E(2\pi)\delta_{\rm Dirac}(k-k')$. The four-body measure is the product of $dU_i/(4\pi U_i)$, or its counterpart using $V_i$ for the second pair, times $(2\pi)^2$ and the two-dimensional conservation delta. Transformation from energy and momentum to the two null components contributes $1/2$ to that delta. The Jacobian for the two pair sums in the conservation equations is $1-pq/(r^2t^2)$. Multiplying by $rt$ gives $\sqrt\Delta$. Thus the phase measure on the oriented branch is

```math
 \frac{dx\,dy}{32\pi^2 s\,a_xa_y\sqrt\Delta}.
```

The symmetry factor is $1/(2!2!)$ in either case. For identical labels, selecting which two of four go forward contributes $\binom42/4!$. Dividing by incoming flux $2s$ yields

```math
 P_l=\frac{[s/(4H)]^4[\beta(1-\beta)]^2}{16\pi^2}\ I_l,\qquad
 I_l=\int_{\mathcal D}\frac{N_l^2\,dx\,dy}{a_xa_y\sqrt\Delta},
 \quad l\in\{\mathrm{diff},\mathrm{same}\}.
```

This is the tree yield for the specified orientation. There is no sum over the other polarizations, labels, or directions.

### Integration without a threshold singularity inside the domain

Symmetry reduces the integral to eight times the triangle $`0<x\le y\le1/2`$. Here $p\ge q$ and $1\le r/t\le p/q\le y/x$ by $r=rt+p$, $t=rt+q$. It suffices to enforce $xr>h$. At fixed $y$, $r$ increases with $x$ in the interior, since $r$ decreases with $p$ when $q>0$. At $x=y$ the cut becomes $a_y>h$. The equality $xr=h$ gives $t=1-h/(1-x)$ and then

$$
 a_x=\frac{h(1-h)}{1-q}.
$$

The smaller root in $x$ lies on the positive branch because $r+t-1=h(1-2x)/a_x>0$. With $L(z)=(1-\sqrt{1-4z})/2$ the resulting domain is

```math
 L(h)<y\le\tfrac12,\qquad L\left(\frac{h(1-h)}{1-\delta/a_y}\right)<x\le y.
```

This also establishes vanishing rates as threshold is approached. On the triangle $\sqrt\Delta=r+t-1$ is bounded below by its value at the lower $x$ boundary since both $r$ and $t$ increase with $x$. At that boundary the expression above is at least $4h(1-2y)$. The triangle width in $x$ vanishes at its lower $y$ endpoint. For a uniform threshold estimate write $\epsilon=1/4-h$. Then $1/2-y\le\sqrt\epsilon$ and $1/2-x=O(\sqrt\epsilon)$ by the lower endpoint formula. More directly, $a_x\ge h(1-h)/(1-4h^2)$ throughout the triangle, so $1/2-x=O(\sqrt\epsilon)$. At the lower $x$ boundary $1/2-x\ge\sqrt\epsilon$ for $y\ge L(h)$, since there $a_x\le h$. Hence $\sqrt\Delta\ge 8h\sqrt\epsilon$ on the triangle. With $a_xa_y$ bounded away from zero, each integral is $O(\sqrt\epsilon)$.

### The massless limit without fixing an interior cut

Define $P_0=[s/(4H)]^4[\beta(1-\beta)]^2/(576\pi^2)$, the leading massless prediction. As $\delta\downarrow0$ the full sign-selected rates satisfy

$$
 \boxed{\frac{P_l}{P_0}=1-48\delta+O(\delta^{3/2}),\qquad
 \frac{P_{\rm same}}{P_{\rm diff}}-1
 \ \sim\ 72\delta^2\log^2(1/\delta).}
$$

Here the second statement resolves a much smaller difference than the first error term. It follows by integrating the difference directly.

For the proof, put $S_h=[h,1-h]^2$. The sign cut implies $\mathcal D\subset S_h$. Throughout $S_h$ the quantities $p,q$ are $O(h)$ and $r,t\ge1-3h$ for small $h$. Thus $S_{h+6h^2}\subset\mathcal D$ for sufficiently small $h$. The omitted strips between those two squares have area $O(h^2)$ and there $a_xa_y=O(h)$. Both $N_l/(a_xa_y)$ are uniformly bounded on $S_h$, including the corners, because $\delta^2/(a_x^2 a_y^2)$ is bounded. The resulting integral error is $O(h^3)$.

The different-label integrand on the square is

$$
 a_xa_y[1-3(p+q)+O((p+q)^2)] .
$$

The remainder integrates to $O(\delta^2\log(1/\delta))$. With $F(h)=1/6-h^2+2h^3/3$, the integral is $F(h)^2-6\delta(1-2h)F(h)+O(h^3)=1/36-4\delta/3+O(h^3)$, giving the first formula for distinct labels.

For the difference set $C=\delta^2(1-2a_x)(1-2a_y)/(a_xa_y)$. The integrand difference is $2C[1+O(h)]+C^2/(a_xa_y\sqrt\Delta)$. The last term integrates to $O(\delta^2)$ since $\int_h^{1-h} a_x^{-3}dx=O(h^{-2})$. The integral of $C$ on $S_h$ is exactly

$$
 \delta^2 [2\log((1-h)/h)-2(1-2h)]^2 .
$$

For this finer estimate, the omitted strips change that integral by $O(\delta^2 h\log(1/h))$, since their one-dimensional $1/a_x$ integral is $O(h)$ along the narrow direction. This proves the stated contrast and the same first correction for both rates. Taking a massless limit at fixed interior fractions would miss the endpoint contributions to the correction.

## 6 · How far this gets us toward a gravitating experiment

The stationary formula in §1 holds even when the prescribed $A=R^2$ and $g$ vary. In longitudinal conformal coordinates normalize the fields pointwise. The derivatives entering the local interaction formulas in an orthonormal frame are then

```math
 \frac{d\pi}{\sqrt{AH}}=d\theta+\theta\,d\log R,\qquad
 \sqrt B\, d\psi=d\varphi-\varphi\,d\log\sqrt B .
```

These shifted derivatives appear before any integration by parts in the interactions. Integrating by parts in the free action gives the two scalar wave potentials

$$
 U_\theta=M^2+\frac{\Box R}R-\frac{2(\nabla R)^2}{R^2},
 \qquad U_\varphi=-\frac{\Box\sqrt B}{\sqrt B}.
$$

For the blank Einstein solution with $\Box A=2\kappa H$ this gives $U_\theta=3[\kappa H-(\nabla R)^2]/A$ as required. It can vanish even with $M^2>0$. The fixed-cell answer cannot simply be carried over by substituting the instantaneous wave potential for the mass. That would omit both the derivative shifts and the loss of translation invariance.

A particularly strict scale test follows. In the isolated model the high-energy opening of the selected channel requires $M^2\ll s$. A low-energy comparison also needs $s\ll H$ and the other effective-theory restrictions. A limit with both ratios tending to zero requires $\kappa/A\to0$. At fixed $A,\kappa,H>0$, sending $s$ to zero first closes the channel at $s=16M^2$. The two limits of the normalized coefficient are different. At fixed area with a weak-gravity sequence satisfying $M^2/s\to0$ and $s/H\to0$, the coefficient in this model tends to the R242 value.

The contrast near threshold and its small tail at high energy are diagnostics for the isolated theory. In a changing geometry one still has to bound the area and lapse evolution during preparation, the clock and shape responses, gravitational exchange, additional modes and errors in defining local in and out packets. Even small errors in the separate yields may obscure the much smaller difference between labels. No laboratory data are used here.

## 7 · Replay

[dual.py](dual.py) uses the standard Python library. Its exact rational checks start with the determinant roots and source, solve the stationary equations order by order, and compare the sixth-order answer with the dual coefficients. An independent differentiation of the marked vertices sums all ten exchange partitions at nonzero mass. It checks the angular formula, conservation by construction and the phase Jacobian. The script separately tests the domain against reconstructed momenta. Gaussian quadrature at two resolutions illustrates the asymptotics. Numerical agreement between resolutions is a diagnostic only.

| $M/\sqrt s$ | Different-label yield divided by $P_0$ | Same-label yield divided by different-label yield |
|---|---|---|
| 0.2499 | 0.00068072 | 8.94700726 |
| 0.20 | 0.10674468 | 2.10193411 |
| 0.10 | 0.63559999 | 1.07443608 |
| 0.01 | 0.99528578 | 1.00003790 |
| 0.001 | 0.99995208 | 1.00000001 |

[Transcript](dual.txt) · [Return to the guide](README.md)
