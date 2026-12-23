# The receiver that pushes back

**R67 · Constrained classical gravity, a stored angle and an exact ambiguity**  
[Previous array](../../../R66/Patch/README.md) · [Previous detector](../Exposure/README.md) · [Calculations](check.py) · [Output](results.txt) · [Lean](Gravity.lean) · [Compiler output](Lean-log.txt)

Can gravity tell an instrument how hard the surrounding fields pull along two axes, even while the instrument changes the pressure? Yes in the following classical model, with an explicit angle error below $0.002$ radian for a very large apparatus. Can it tell which field caused the pull? **Even a perfect history can leave that question open.** Section 6 transfers the entire signal from the angular sector to the material and identifies a separate measurement that breaks the ambiguity.

One action evolves the clock, material, memory, fields and Einstein metric. Different memory momenta source different gravitational histories. The result assumes a marked reference, specific matter laws and ideal classical storage. It concerns the three-way decision and supplies neither nine angular readings nor a quantum success probability.

## 1. Local pressure and constraints

Use signature $(-+++)$ and $8\pi G=c=\hbar=1$. Physical lengths are $L$ times dimensionless lengths. Four labels $X^A$ include a clock $Z=X^0$ and spatial markings $X^i$. The apparatus carries a flat reference matrix $\eta$ by design. Spacetime metric $g$ is dynamical. Write $C^{AB}=g^{\mu\nu}\partial_\mu X^A\partial_\nu X^B$.

On label space take a tensor $H$ with only $H_{11}=-H_{22}=W(Z)F_s(X^i)$ nonzero. The mask $F_s$ is one inside radius 3 and zero outside radius 4, with a smooth enough transition specified below. Use a torus of period $4\pi$ on each axis and

```math
 W(t)=[4t(1-t)]^8\quad (0<t<1),\qquad W=0\quad\text{elsewhere}.
```

In the shell at radius $r$, take $`F_s(r)=\int_{r-3}^1 W(t)\,dt/\int_0^1 W(t)\,dt`$. The integral in the denominator exceeds $0.14$ by restricting to $[3/8,5/8]$. Thus $|F_s'|<8$ and $|F_s''|<256$ since $|W'|\le32$. With $|W''|\le960$ this puts every component of $B$ below 2000 in absolute value. In particular the small-loading range of §4 is inside the positivity margins in (1).

Program $`B=G^{(1)}_\eta[H]`$, the linearized Einstein tensor on the **reference** space. This table uses no gravitational reading. With $d_{ab}=\partial_a\partial_b(WF_s)$,

```math
 2B=\begin{pmatrix}
 d_{11}-d_{22}&d_{01}&-d_{02}&0\\
 d_{01}&d_{00}-d_{33}&0&d_{13}\\
 -d_{02}&0&d_{33}-d_{00}&-d_{23}\\
 0&d_{13}&-d_{23}&d_{22}-d_{11}
 \end{pmatrix}.
```

Commuting derivatives gives $\partial^A B_{AB}=0$. The outer shell carries energy and momentum differences needed to support the central pressure.

For fields $\sigma$ and angles $\chi_i$ use $f_K=\cosh,1,\cos$ for $K=-1,0,1$. Let $\delta>0$ control matter loading. Set

```math
\begin{aligned}
 {\cal L}_{\rm f}&=-\tfrac12[(\partial\sigma)^2+
 f_K(\sigma)^2(\partial\chi_1)^2+(\partial\chi_2)^2+(\partial\chi_3)^2],\\
 {\cal L}_{X}&=-1-\tfrac12\sum_A C^{AA}
       -\tfrac12\delta b(j)B_{AB}(X)(C^{AB}-\eta^{AB}),\\
 S &= L^2\int\sqrt{-g}\,[R/2+\delta({\cal L}_{\rm f}+{\cal L}_X)]\,d^4y
       +\int j\,d\varphi\wedge dX^1\wedge dX^2\wedge dX^3 .
\end{aligned} \tag{1}
```

The kinetic sum uses a positive target metric. Choose smooth $b(j)=j$ on $[-1,1]$ with $|b|\le2$ globally. For small enough $\delta$ the matrix $I+\delta b B$ is positive definite and $1-\delta b B_{AB}\eta^{AB}/2$ stays positive. The $L^2$ factor scales the Einstein and derivative terms. The potential in physical units scales as $L^{-2}$. The family changes physical parameters with size.

Varying $\varphi$ gives $dj\wedge dX^1\wedge dX^2\wedge dX^3=0$. Prepare $j$ constant in $[-1,1]$ on the support of $F_s$, optionally tapering farther out as a function of the labels. This momentum is transported unchanged. The last term of (1) is metric independent. Its marker variation contains $dj\wedge d\varphi$, zero since $\varphi$ stays at its initial value zero outside the controlled region. Inside, varying $j$ writes the angle. The material control simultaneously changes the clock and pressure. A cell has canonical momentum proportional to its label volume.

## 2. An exactly constrained core

In the homogeneous interior take
$$
 ds^2=-dt^2+\sum_i a_i^2(dy^i)^2,\quad X^i=y^i,\quad
 \chi_i=e y^i,\quad e=1/2,\quad Z(0)=\sigma(0)=0,\quad
 \dot Z(0)=1,\quad\dot\sigma(0)=e .
$$
The windings fit the torus. Put $q_i=a_i^{-2}$, $V=\prod_i a_i$, $h_i=\dot a_i/a_i$, $\Theta=\sum_i h_i$, $d=(1,-1,0)$ and
$$
 F=(f_K^2,1,1),\qquad r_i=1+j\delta W''(Z)d_i/2,\qquad
 Q_i=q_i(r_i+e^2 F_i).
$$
On the plateau $B_{11}=-B_{22}=W''/2$ and other components vanish. Spatial labels and angles solve their equations by current conservation. Density divided by $\delta$ is $\rho=1+(\dot Z^2+\dot\sigma^2+\sum_i Q_i)/2$. Variation gives

```math
\begin{aligned}
 \sum_{i<l}h_i h_l &= \delta\rho,\qquad
 h_i(0)=\sqrt{\delta(3+2e^2)/3},\qquad a_i(0)=1,\\
 \dot h_i &=-\Theta h_i+\delta(1+Q_i),\\
 \ddot Z &=-\Theta\dot Z-j\delta W'''(Z)(q_1-q_2)/4,\\
 \ddot\sigma &=-\Theta\dot\sigma-e^2 q_1 f_K f_K',\\
 \dot\varphi &=-L^2\delta^2 V W''(Z)(q_1-q_2)/4 .
\end{aligned} \tag{2}
```

The $V$ factor comes from the material volume form. The clock force cancels the time derivative of the controlled coefficients, giving $\dot\rho=-\Theta(\dot Z^2+\dot\sigma^2)-\sum_i h_i Q_i$. The scalar constraint residual has derivative $-2\Theta$ times itself. Momentum constraints hold pointwise. At launch the control is off everywhere, so the same data satisfy both constraints outside the core.

The central event at $T=5/4$ has a bounded backward cone. For $a_i\ge1$ a coordinate radius $5/4$ suffices. For local uniqueness use Einstein wave gauge and the scalar equations with positive kinetic matrix. The principal operators are metric waves with lower-order interactions. The transported $j$ is fixed as a function of the labels and the phase follows by integration. Stress conservation propagates gauge constraints. See [Choquet-Bruhat, chapter VIII](https://doi.org/10.1093/oso/9780199666454.003.0008). Interior uniqueness suffices here. No numerical claim is made on smooth evolution time in the outer shell.

## 3. Why opposite curvatures produce opposite readings

Put $\alpha=\sqrt\delta$. In the limit $\alpha=0$, after dividing the matter equations by their loading, the flat-space solution satisfies
$$
       \dot\sigma_0^2=e^2(2-f_K^2),\qquad \sigma_0(0)=0.
$$
Use $u=\sinh\sigma_0$ in the hyperbolic case and $u=\sin\sigma_0$ in the spherical case. Both obey $f_K^2=1-Ku^2$ and
$$
             \dot u^2=e^2(1-u^4),\qquad u(0)=0,\quad\dot u(0)=e .
$$
The positive root is unique through $T$ since $u\le eT<1$. The two pressure differences are **exactly opposite** in this limit, with the same $u$. The flat difference vanishes identically.

Write $A=(\log a_1-\log a_2)/\delta$. Subtracting in (2),
$$
 A''=-\Theta A'+(q_1-q_2)+j\delta W''(Z)(q_1+q_2)/2
                +e^2(q_1 f_K^2-q_2).
$$
Its limit $A_0$ starts at rest at zero and obeys $A_0''=-Ke^2u^2$. Fix a common calibration before comparing the laws,

```math
 I=\int_0^1 W(t)u(t)^2\,dt,\qquad
 \ell^2=\frac{4\pi}{3e^2 I},\qquad L=\ell\,\delta^{-3/2}.
```

Write $q_1-q_2=-2\delta A Q$ with $Q$ between $q_1$ and $q_2$ by the mean value theorem. The stored angle tends to

```math
 \lim_{\delta\to0}\varphi(T)=
 \frac{\ell^2}{2}\int_0^T W''(t) A_0(t)\,dt
 =\frac{\ell^2}{2}\int_0^T W(t) A_0''(t)\,dt
 =-\frac{2\pi}{3}K . \tag{3}
```

The integrations by parts use zero value and first derivative of $W$ at both ends. At fixed $L$ the angle would vanish as $L^2\delta^3$. Making pressure smaller without budgeting size and duration loses the measurement.

Recoil is real. Subtract the core equations at $j=0$ from those at $j\ne0$. At order $\delta$ in $A$ the direct forcing difference is $j\delta W''(t)$. Changes in $q_i$ due to the drive start at order $\delta^2$, the clock force is also of order $\delta^2$, and expansion damping is $O(\alpha)$. Differentiating the regular core equations twice in $\alpha$ at zero gives $A_j-A_{j=0}=j\delta W+O(\delta^{3/2})$. Hence

```math
 \varphi_j(T)-\varphi_{j=0}(T)
       =-j\delta\,\frac{\ell^2}{2}\int_0^1 (W')^2\,dt+O(\delta^{3/2}).
```

The [replay](results.txt) tests this coefficient for all three labels. Common expansion gives a separate correction of order $\sqrt\delta$.

## 4. A finite error bound

For $0<\alpha\le 2^{-40}$ the following estimates hold until $T=5/4$, uniformly over $|j|\le1$. The polynomial gives $|W''|\le960$, $|W'''|\le26880$. Work until first exit from
$$
 0\le h_i\le2\alpha,\quad |\dot Z|\le1.1,\quad
 |\sigma|\le1,\quad|\dot\sigma|\le1.1.
$$
Then $1\le V\le1+8\alpha$ and $1-5\alpha\le q_i\le1$. The expansion rates have positive derivative at zero and upper derivative below $3\delta$, so they stay inside. Equation (2) gives $|\ddot Z|<8\alpha$, thus $|\dot Z-1|\le10\alpha$ and $|Z-t|\le13\alpha$. Since $|ff'|<1.82$, $|\ddot\sigma|<0.46$. This gives $|\dot\sigma|<1.1$ and $|\sigma|\le eT+0.23T^2<1$. There is no exit, and $Z(T)>1$ switches the memory off.

With $|(ff')'|\le\cosh 2<4$, the sum of absolute differences in $\sigma,\dot\sigma$ from their flat limits has upper derivative at most itself plus $10\alpha$. Thus both errors are below $25\alpha$. The equation for $A$ with damping nonnegative and absolute remaining force below one gives $|A|,|A'|<2$. Since $f^2<2.4$ and $|(f^2)'|<4$, subtracting its limiting equation gives
$$
 |A''-A_0''|\le[12+5+960\alpha+(5\cdot2.4+5+4\cdot25)/4]\alpha<50\alpha .
$$
Thus $|A-A_0|\le40\alpha$. On $[3/8,5/8]$, $W\ge(15/16)^8>0.59$ and $u\ge0.18$ since $\dot u>0.48$ up to time one. Hence $I>0.0047$ and $\ell^2<3600$. Using $|VQ-1|\le8\alpha$,
$$
 |\varphi(T)+2\pi K/3|
 \le \frac54\frac{\ell^2}{2}
 [960(40+16)+2\cdot26880\cdot13]\alpha<0.002.
$$
This guarantees a deterministic margin with the stated preparation and exact calibration. The apparatus is extremely large. There is no prediction of finite quantum error, stability to arbitrary instrument drift or practical construction.

## 5. What can the outgoing metric remember?

The stress added by the controller at $g=\eta$, $X^A=y^A$ is $j\delta^2 B$ including loading. The marker force at this order in the unscaled material control vanishes because $C=\eta$ and $\partial^A B_{AB}=0$. This explains why a compensating shell matters. For the linearized gravitational response to this conserved source the retarded solution is $j\delta^2 H$ up to gauge. It has zero initial data and compact support in time and space. Its linearized curvature returns to zero. Equivalently, the transverse traceless projection of the source vanishes on the free null cone. In a free graviton model with prescribed classical source this removes the displacement of the outgoing modes. It does not determine self phases, matter fluctuations or nonlinear radiation.

The same structure limits the instrument. Formal self-adjointness by integration by parts gives

```math
 \int B^{ab}h_{ab}=\int H^{ab}G^{(1)}_{\eta,ab}[h].
```

Thus every incoming vacuum perturbation gives zero pairing. A matter source overlapping the receiver need not. For related context on vacuum test tensors see [Fewster and Hunt](https://arxiv.org/abs/1203.0261). The cancellation above is a linear statement. Equation (2) treats the classical core nonlinearly, without assuming that the outer waves of the full theory cancel.

## 6. Which field caused the pull?

**Exact countermodel.** In the homogeneous core put $F=f_K^2$ and $r=r_1$. Replace the first angular kinetic coefficient by one, and add $e^2(F-1)$ to the kinetic coefficient of $X^1$ in the marker Lagrangian. Keep the clock, memory and other fields unchanged. Both kinetic metrics stay positive here. Since $\chi_1=eX^1$ on this preparation,
$$
              q_1(r+e^2F)=q_1[r+e^2(F-1)+e^2].
$$
The two spatial currents still have zero divergence, the clock and memory derivatives of the coupling agree, and differentiating the common energy in $\sigma$ gives the identical scalar force. Thus the **full core metric, total stress and recoiling memory agree for the entire trial**. The plane of $\sigma$ and the angular coordinate now has zero intrinsic curvature. The dependence on $\sigma$ has moved to the material. This assumes a different material law, which independent calibration can exclude. No precision increase in the original readout can do that work.

**A discriminating charge test.** Consider the two-channel sector before the pulse or on a known core slice. Prepare the two conserved momenta per coordinate volume in the direction $n=(1,-e)$ with magnitude parameter $p\ne0$. This cancels their momentum flux along the winding vector $w=(e,1)$ because $w\cdot n=0$. A separate preparation must include the new kinetic energy in its Einstein constraint. The calibrated normal angular speed at given volume is $p/(VF)$ versus $p/V$. A single independent reading at $F\ne1$ separates the pair. For an initial slice with $\sigma=0$ both have $F=1$ and the same energy, so the charge can be set before the signal develops. Compare $V$ times the normal velocity on later slices, since the two expansions can then differ. The homogeneous spatial scalars are allowed to acquire time-dependent offsets with the stated momenta. The locality statement requires the offsets to stay in the plateau. A sufficiently small nonzero $p$ suffices over a short interval, or the mask can be widened.

Even the kinetic energies alone differ in general. Dividing them by $p^2/(2V^2)$ and by the common loading in dimensionless units, the difference is
$$
 \frac1F+\frac{e^2}{r}-1-\frac{e^2}{r+e^2(F-1)}
 =-\frac{(F-1)(r-e^2)(r+e^2F)}{Fr[r+e^2(F-1)]}.
$$
Thus $r=e^2$ is a residual swap degeneracy for this energy test. Our nearly unit $r$ avoids it. The independent angular speed still works at $r=e^2$.

**A wider degeneracy.** For a general positive two-channel kinetic matrix $G$ the winding and compensated temporal energies yield, after calibration,
$$
        U=w^TGw,\qquad n^TG^{-1}n=U/\det G .
$$
They leave a full free parameter. In the orthonormal basis obtained by normalizing $w,n$, set

```math
 G_{\rm adapted}=\begin{pmatrix} A&B_*\\ B_*&(D+B_*^2)/A\end{pmatrix},
 \qquad A=U/(1+e^2),\quad D=\det G.
```

Every real $`B_*`$ gives both readings. The absolute angular velocity divided by $p/V$ is $`(A-eB_*)/D`$, fixing the remaining coefficient when $e\ne0$. This is a pointwise inference given a separately identifiable material axis, a known clock frame, calibrated applied momentum and access to the velocity. It identifies the matrix at a state, not its derivatives away from the sampled states.

## 7. Checks and scope

[Gravity.lean](Gravity.lean) contains thirteen statements including conservation and the free-wave symbol, the quartic identity, energy and constraint algebra, integration by parts, the stress transfer, charge comparisons and final error arithmetic. The derivation of the dynamics, estimates and physical interpretation are written arguments. The [Python check](check.py) performs rational transfer tests, compares three flat-limit evolutions and integrates 36 reacting cores. It evolves scaled shear separately to avoid cancellation and checks the constraint at accepted solver steps. Its finite numerical output is a cross-check. The analytical bound above is independent of ODE solver tolerances.

Remaining work includes the quantum state of the pressure controller, localization costs, the overlap of different material histories and any escaped records. The existence of a classical phase margin establishes none of those independently.
