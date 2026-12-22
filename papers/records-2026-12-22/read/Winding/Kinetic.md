[All studies](../../ORDER.md) · [Original source](../../collection/Winding/Kinetic.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A moving internal reference from the kinetic law

[Guide](README.md) · [Earlier four-channel device](../Inside-Forecast/Carrier.md) · [Conditional field law](../Return-Field/Dynamics.md)

**One conserved motion competes with a spatial gradient.** As space expands, their energy costs fall at different rates. The same four-channel field can therefore change which configurations minimize its energy without a programmed change in the force. The timing and the fate of a perturbation are separate questions.

## 1. Field and geometry

Keep the classical action density per metric volume
$$
 K(\mathcal R-2\Lambda)-\frac{\kappa}{2}g^{\mu\nu}\tau(A_\mu A_\nu)-V(U)+\mathcal L_{\rm bath},
 \qquad A_\mu=-iU^\dagger\partial_\mu U,\qquad\tau=\tfrac14\mathrm{Tr}.
$$
Use $\kappa/(2K)=2$, $U\in U(4)$, and the determinant potential $`V/\kappa=m^2(1-\mathrm{Re}\,\det U)/16`$. This removes the preferred block force of the previous device. The four channels, coupling, mass, spatial geometry, matter bath and choice of prepared fields remain inputs.

Take $ds^2=-dt^2+a^2(t)\gamma$, where $\gamma$ is the unit round three-sphere metric. For the identity map $S:S^3\to SU(2)$ define

```math
 T=e^{ir(t)}S,\qquad J=\begin{pmatrix}0&T\\-T^\dagger&0\end{pmatrix},
 \qquad X=cI+sJ,\qquad U=e^{i\alpha(t)}X,\qquad c=\cos q(t),\quad s=\sin q(t).
```

Since $J^\dagger=-J$, $J^2=-I$ and $`\mathrm{Tr}\,J=0`$, we have $X=\exp(qJ)\in SU(4)$. Thus $\det U=e^{4i\alpha}$. The central potential is $m^2\sin^2(2\alpha)/8$ in units of $\kappa$. It gives the same small-amplitude mass as in the two-channel model. The exact energy normalization changes when using $2\alpha$ as a variable.

The trace kinetic metric on this family is

```math
 \tau(A_\mu A_\nu)\,dx^\mu dx^\nu
 =d\alpha^2+dq^2+s^2(dr^2+d\Omega_3^2).
```

Indeed $\tau(dX^\dagger dX)=dq^2+s^2\tau(dJ^\dagger dJ)$ by $J^2=-I$ and tracelessness. The last trace reduces to $\mathrm{Tr}(dT^\dagger dT)/2$. The mixed term vanishes since $\mathrm{Tr}(S^\dagger dS)=0$. The central cross term also vanishes since $\det X=1$. There is no energy flux in the comoving frame and the spatial stress is isotropic.

## 2. Check the unrestricted matrix equation

The central equation is $\ddot\alpha+3H\dot\alpha+(m^2/4)\sin(4\alpha)=0$ with $H=\dot a/a$. All traceless variations leave the potential unchanged. To verify every traceless equation, use the full matrix current

```math
 X^\dagger dX=J\,dq+sc\,dJ-s^2J\,dJ.
```

The coordinate entries of $S$ are degree-one harmonics, so $\Delta_\gamma J=-3J$. Also $J_{rr}=-J$. With $\Box=\nabla^\mu\partial_\mu$, write $R_r=\ddot r+3H\dot r$. Then
$$
 \Box J=(\dot r^2-3/a^2)J-R_rJ_r,\qquad
 (\partial^\mu J)(\partial_\mu J)=(\dot r^2-3/a^2)I .
$$
The second identity follows by differentiating $J^2=-I$ twice and using $JJ_r+J_rJ=0$. Direct substitution gives
$$
 \nabla^\mu(X^\dagger\partial_\mu X)
 =-J\left[\ddot q+3H\dot q+sc(3/a^2-\dot r^2)\right]
 +(sJJ_r-cJ_r)\left[sR_r+2c\dot q\dot r\right].
$$
Consequently on $s\ne0$ the following solve the full field equation, including variations outside this ansatz,
$$
 \boxed{\ddot q+3H\dot q+sc(3/a^2-\dot r^2)=0,\qquad P_r=a^3s^2\dot r=\text{constant}.}
$$
The constant is the angular momentum per normalized volume and per $\kappa$. For nonzero $P_r$ the energy diverges at $s=0$ at any finite positive scale factor. With zero charge one may instead take $r$ constant through a coordinate degeneracy.

## 3. Gravitational effect and transition

Let $e_\alpha=\dot\alpha^2/2+V/\kappa$, $v^2=\dot q^2+s^2\dot r^2$. In units of $\kappa$ the field density and pressure are $e_\alpha+v^2/2+3s^2/(2a^2)$ and $\dot\alpha^2-e_\alpha+v^2/2-s^2/(2a^2)$. With $y=a_{\rm ref}/a$, $A=\Lambda/3$ and the earlier comoving baryon and radiation terms, the equations are
$$
 H^2=A+\tfrac23 e_\alpha+B y^3+R y^4+\tfrac13v^2-\frac{c^2}{a^2},\qquad
 \dot H=-\dot\alpha^2-\tfrac32B y^3-2R y^4-v^2+\frac{c^2}{a^2}.
$$
At $q=\pi/2$ the spatial gradient cancels the curvature term exactly. Away from that setting the residual curvature and the moving reference both affect the expansion.

At fixed $a$ and $P_r\ne0$ the part of the energy per $\kappa$ other than $\dot q^2/2$ and $e_\alpha$ is
$$
 F(z)=\frac{P_r^2}{2a^6z}+\frac{3z}{2a^2},\qquad z=\sin^2 q\in(0,1].
$$
It is strictly convex in $z$. Put $`a_*^2=|P_r|/\sqrt3`$. Up to $`a_*`$ the minimum is at $z=1$. For $`a>a_*`$ it moves to $`z=a_*^2/a^2`$, giving two nearby minima in $q$ around the old location. The squared frequency at $q=\pi/2$ is $P_r^2/a^6-3/a^2$. It changes sign there, vanishing at $`a_*`$ where the leading change of energy in $q$ is quartic.

The exact trajectory $q=\pi/2,\ \dot q=0$ persists on both sides. A negative squared frequency need not produce a large response within the available time. The moving minimum is an instantaneous energy comparison. Following it would require a dynamical check.

**Visibility.** In the prepared frame $|\tau(U)|^2=c^2$. Independent left and right recalibrations need not preserve this value. The normalized spatial gradient measured in a comoving orthonormal frame has sum of squares $3s^2/a^2$, invariant under the constant frame changes, and it contributes to stress. Neither of these readings distinguishes the two signs of $c$. Assigning a physical bit to the sign would require further structure.

**Control.** Taking $X=\mathrm{diag}(S e^{iq\sigma_3},S e^{-iq\sigma_3})$ instead makes the mixed currents cancel while the spatial gradient stays fixed. Each block has harmonic spatial map and constant internal direction of rotation. Its equation is $(a^3\dot q)^{\cdot}=0$. Reversing that rotation leaves its future energy unchanged. Expansion alone damps the rate without recovering its sign.

