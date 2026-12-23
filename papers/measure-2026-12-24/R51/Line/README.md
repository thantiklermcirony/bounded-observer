# A receiver that gives the light its energy back

**R51 · Classical local line model**  
R50 polarization controls · [Replay](check.py) · [Results](results.txt)

A finite transmission line looks resistive until its first reflection returns. This gives a test of where the lost field energy went. In the construction below, **half of a beam's energy is inside two lines at the deadline**. Their end displacements hold the two signs. One lap later the lines can return every bit of that energy to the light and erase their records.

This is a conformal-time analogue with prescribed settings. The exact return uses an ideal lossless transformer law. Section 4 gives a separate action for the receiving interval and explains a difficulty with extending it to the echo.

## 1. The local device

Work per unit normalized spatial volume. Each independent Maxwell species has two vector strings at each material point $x$, one per slot, with internal coordinate $0\le y\le L=\pi$. Different $x$ have no direct connections. Each string obeys $q_{ss}=q_{yy}$, starts at rest at zero, and has a fixed far end $q(s,L)=0$. Use $E_i=F_{0i}$, $B=\nabla\times A$ and
$$
(QE)'=-Q\nabla\times B-\sum_j J_j,\qquad B'=\nabla\times E .
$$
The transformer at $y=0$ imposes
$$
q_{j,s}(s,0)=\gamma_j(s)E(s,x),\qquad J_j=-\gamma_j(s)q_{j,y}(s,0).
$$
For $a_1=0,\ a_2=2.3,\ T=0.3$, put $t=(s-a_j)/T$ and $g_j=5t(1-t)$ on $0\le t\le1$, zero elsewhere. Then

```math
g_j^2=\kappa_j=\frac{0.25}{T}\,30t^2(1-t)^2,\qquad
\int g_j\,ds=\int g_j^2\,ds=\frac14 .
```

The second equality of areas uses this specific duration and the unit line impedance. For the first lap take $\gamma_j=g_j$ and $Q'= -\sum_j\kappa_j,\ Q(0)=1$.

Before the round-trip delay $\tau=2L$, an outgoing characteristic gives $q_{j,y}(s,0)=-g_j(s)E(s,x)$. Hence $J_j=\kappa_j E$ exactly. The term $Q'E$ cancels the extracted current and the traveling Maxwell waves remain solutions. With $\gamma_j=0$ the end is clamped at its attained position. No signal from the far end can alter the record before $\tau$.

## 2. What stores the answer and what it costs

Let $\hat e$ be the selected polarization axis. On the two R50 plateaus in the aperture, $\hat e\cdot E=d_j V$, with $d_1,d_2$ independent signs. After the corresponding gate and before the echo,

```math
\hat e\cdot q_j(s,0)=\int g_j\,\hat e\cdot E\,ds
=d_j V/4=\int \hat e\cdot J_j\,ds .
```

The voltage integral at the end gives the requested signed current integral **on these plateaus**. For general signals the two weights differ. If $|\hat e\cdot E-d_jV|\le\epsilon V$ during the slot, both quantities lie within $\epsilon V/4$ of the target. A readout with absolute error $\eta V$ keeps the sign if $\epsilon+4\eta<1$. For example a 4-bit uniform quantizer spanning $[-V/2,V/2]$ has $\eta=1/32$ and works at $\epsilon=1/4$. This assumes an available transducer. The script also checks a finite quadrature of the smooth drive. For $n$ midpoint samples of a unit plateau, the approximations are $1/4+1/(8n^2)$ for displacement and $1/4+7/(32n^4)$ for energy. Sampling a calculation does not discretize the physical line.

The string energy and boundary power are

```math
H_j=\frac12\int_0^L(|q_{j,s}|^2+|q_{j,y}|^2)\,dy,\qquad
H_j'=-q_{j,s}(s,0)\cdot q_{j,y}(s,0)=E\cdot J_j .
```

In particular $|\hat e\cdot\Delta q|^2\le T H_j$ for an outgoing write by Cauchy–Schwarz. A displacement $V/4$ in this time needs at least $5V^2/24$. The given drive spends $V^2/4$ per line for the full unit-polarization beam. With $V=1200/R^2$ this is $360000/R^4$ per slot per beam, in conformal units.

Adding the line energies to the electromagnetic density gives
$$
\partial_s\left[\tfrac Q2(|E|^2+|B|^2)+\sum_j H_j\right]
= Q\nabla\cdot(E\times B)+\tfrac{Q'}2(|B|^2-|E|^2).
$$
For each unit-polarization traveling beam, $|B|=|E|=V$ and the flux is constant. Thus the balance is pointwise, including when $Q$ changes. More general fields can exchange work with the prescribed $Q$. Six independent equal beams multiply all these energies by six.

## 3. An exact delayed return

The light traverses a torus of period $2\pi=\tau$, so $E(s-\tau,x)=E(s,x)$. Program a second transformer pulse with reversed polarity and raise $Q$ during it,

```math
\gamma_j(s)=g_j(s)-g_j(s-\tau),\qquad
Q(s)=1-\sum_j\int_{s-\tau}^s\kappa_j(v)\,dv .
```

The delay exceeds the whole writing schedule. With $f_j=g_j E$ extended by zero outside its gate and $`F_j(r)=\int_{-\infty}^r f_j(v)\,dv`$, the full string is
$$
q_j(s,y)=F_j(s-y)-F_j(s+y-\tau).
$$
It obeys both ends, including the reflected sign at $L$. Direct differentiation gives

```math
J_j=(\kappa_j(s)-\kappa_j(s-\tau))E,\qquad
H_j=\int_{s-\tau}^s |f_j(v)|^2\,dv .
```

This proves the assumed Maxwell wave remains a solution throughout both laps. During return $E\cdot J_j<0$ inside each pulse. At $s=\pi$ the energy split per beam is $(V^2/2,V^2/4,V^2/4)$ in light and the two lines. By $s=\tau+2.6$ the light has $V^2$, both lines are blank and $Q=1$. An independent copy of the answer would need its own memory. The return uses exact timing, equal impedances and periodic light. A nonperiodic signal generally launches another reflected wave.

## 4. An action check for the write

The transformer above is an imposed power-preserving boundary condition. Simply adding $\gamma q(0)\cdot E$ to a Lagrangian gives the field current $(\gamma q(0))'$, including $\gamma' q(0)$. Dropping that term would invalidate a variational derivation.

There is a different receiving device with an explicit action before any echo. Use strings $u_j$ of length greater than $\pi$ and append to the Maxwell Lagrangian $Q(|E|^2-|B|^2)/2$ the terms

```math
\sum_j\left[
\frac12\int K_j(s-y)(|u_{j,s}|^2-|u_{j,y}|^2)\,dy
+P_j\cdot(E-u_{j,s}(s,0))\right],\qquad K_j(v)=\kappa_j(v)+\delta .
```

Here $P_j$ is a boundary variable, initially zero. Variation yields displacement field $QE+\sum P_j$, boundary equations $u_{j,s}(s,0)=E$, $P_j'=-K_j(s)u_{j,y}(s,0)$ and bulk equation $\partial_s(K_j u_{j,s})=\partial_y(K_j u_{j,y})$. The Gauss constraint is preserved for the transverse beams. An outgoing $`u_j(s,y)=\int_0^{\max(0,s-y)} E(v,x)\,dv`$ solves the bulk equation, including the launch front in the weak sense. This works because $K_j$ travels with the characteristic. Therefore $P_j'=K_j E$. The prescribed modulation work vanishes on this wave since $|u_{j,s}|^2=|u_{j,y}|^2$.

At $\delta=0$, $P_j$ freezes exactly and stores the integrated current for arbitrary drives. The line action is then degenerate outside the pulse. For $\delta>0$ take $Q'=-\sum K_j(s)$ through $\pi$. The coefficients stay positive if $2\pi\delta<1/2$. A beam of norm $V$ gives at most $\pi\delta V$ extra displacement of $P_j$ and $\pi\delta V^2$ extra line energy per slot by the deadline. This regularized device has residual current. Its moving coefficients would interact with a reflected wave, so the return in Section 3 belongs only to the first device.

Both versions assume continuous internal lines, synchronized settings and ideal interfaces. Neither derives a covariant material stress tensor, pays for control hardware or establishes a finite-dimensional quantum implementation.
