# When must the fields that operate the switch react?

**R61 · Local field equations and energy exchange**  
[Chapter overview](../README.md) · [Exact calculation](check.py) · [Transcript](results.txt) · [Lean algebra](Exchange.lean) · [Axiom log](Lean-log.txt)

A position-dependent rotation can leave gradients in an outgoing field. If two other waves operate that rotation, what changes in those waves?

There is an exact local answer for the proposed model. The stress lost from one sector enters the other with the opposite sign. More strongly, **in a two-coordinate collision wherever the connection has nonzero curvature and the rotated field stays nonzero, both drivers cannot obey their free equations throughout an open patch.** The equations force some reaction there. A pure rotation in a flat part of the connection can occur without that exchange. The statements concern classical fields and a specified interaction law.

## 1. One matter action

Use real scalars $C,K$ and a plane $F=(M,B)$ with $J(M,B)=(-B,M)$. Write

```math
 A=K\,dC,\qquad \Omega=dA=dK\wedge dC,\qquad
 D_\mu=\nabla_\mu-A_\mu J,\qquad G_\mu=D_\mu F .
```

The spacetime metric has signature $(-+++)$ and $\Box=\nabla_\mu\nabla^\mu$. When applied to $G_\nu$, $\nabla$ includes the spacetime covector connection. The plane inner product is denoted by a dot. Set $C_\mu=\partial_\mu C$, $K_\mu=\partial_\mu K$. Take

```math
 S_{\rm matter}=-\frac12\int\sqrt{-g}\,
 (C_\mu C^\mu+K_\mu K^\mu+G_\mu\cdot G^\mu)\,d^4x .
```

This is a wave map with positive target metric $`dC^2+dK^2+|dF-KJF\,dC|^2`$. The triangular change of velocity variables $`(dC,dK,dF)\mapsto(dC,dK,dF-KJF\,dC)`$ is invertible everywhere. In particular the principal cone is the metric null cone on a given smooth spacetime. In fact the real target is complete. Along any finite-length curve the variations in $C,K,|F|$ are bounded by its length, using $F\cdot JF=0$ for the radial estimate. On that bounded region the metric is uniformly equivalent to the coordinate metric. This does not imply global smooth evolution of the spacetime or its wave maps.

The current and field equations are

```math
 \begin{aligned}
 j_\mu&=(JF)\cdot G_\mu=M\partial_\mu B-B\partial_\mu M-A_\mu |F|^2,\\
 D_\mu G^\mu &=0,\qquad \nabla_\mu j^\mu=0,\\
 \Box C &=\nabla_\mu(Kj^\mu)=K_\mu j^\mu,\qquad
 \Box K =-C_\mu j^\mu .
 \end{aligned} \tag{1}
```

Indeed a variation of $F$ gives $D_\mu G^\mu=0$ since $D$ is metric compatible. Differentiating $j$ gives $(JG_\mu)\cdot G^\mu+(JF)\cdot D_\mu G^\mu=0$. For the two remaining variations the terms in the action are
$$
 -(C^\mu-Kj^\mu)\partial_\mu\delta C,\qquad
 -K^\mu\partial_\mu\delta K+j^\mu C_\mu\delta K.
$$
This fixes the signs in (1). When converting to an equation with positive second time derivative, reverse the sign of the source as well as that of $\Box$. For example if $ds^2=e^{2\gamma}(-dt^2+dx^2)+t(dy^2+dz^2)$ with fields depending only on $t,x$, the $C$ equation is $C_{tt}+C_t/t-C_{xx}=K_t j_t-K_x j_x$.

Besides $j^\mu$, the currents $C^\mu-Kj^\mu$ and $K^\mu+Cj^\mu$ are separately conserved. The latter accompanies $K\mapsto K+\lambda$, $F\mapsto e^{\lambda C J}F$ with **constant** $\lambda$. The former accompanies constant translation of $C$. Flux through a boundary must be included when applying any of the three to a finite region.

## 2. Exact exchange of stress

Use

```math
 T^F_{\mu\nu}=G_\mu\cdot G_\nu-\tfrac12g_{\mu\nu}G_\alpha\cdot G^\alpha ,
 \qquad
 T^{\rm drive}_{\mu\nu}=C_\mu C_\nu+K_\mu K_\nu
 -\tfrac12g_{\mu\nu}(C_\alpha C^\alpha+K_\alpha K^\alpha).
```

These sum to the metric variation of the action. The derivatives in $T^F$ are covariant even during the switch. Since $D_\mu G_\nu-D_\nu G_\mu=-\Omega_{\mu\nu}JF$, (1) gives

```math
 \boxed{
 \begin{aligned}
 \nabla^\mu T^F_{\mu\nu}
   &=G^\mu\cdot(D_\mu G_\nu-D_\nu G_\mu)=-\Omega_{\mu\nu} j^\mu,\\
 \nabla^\mu T^{\rm drive}_{\mu\nu}
   &=C_\nu\Box C+K_\nu\Box K=+\Omega_{\mu\nu} j^\mu .
 \end{aligned}}
 \tag{2}
```

In a flat chart $\rho_F=(|G_t|^2+\sum_i|G_i|^2)/2$ and $S^i_F=-G_t\cdot G_i$. The energy equation is
$$
 \partial_t\rho_F+\partial_i S^i_F=\Omega_{it}j^i .
$$
For a sign check, at $K=0$, $F=(1,0)$ take $dC=dt$, $dK=dx$, $dM=0$, $dB=dx$. Then $\Omega_{tx}=-1$, $j_x=1$, $\Box C=1$ and $\Box K=0$. The instantaneous power into $F$ is $+1$. Equations (1) fix the corresponding second time derivatives. These data test the local equations only.

In an orthonormal frame the canonical momenta per unit spatial volume are $\Pi_F=G_t$, $\Pi_K=K_t$ and $\Pi_C=C_t-Kj_t$ with $j_t=(JF)\cdot\Pi_F$. The kinetic energy becomes
$$
 \tfrac12\big[(\Pi_C+Kj_t)^2+\Pi_K^2+|\Pi_F|^2\big].
$$
The spatial contribution is the positive sum of the corresponding gradient squares. Keeping the cross term without its square completion would change the law. On a curved spacetime a vector field $\xi$ gives the additional term $T^{\mu\nu}\mathcal L_\xi g_{\mu\nu}/2$ in $`\nabla_\mu(T^\mu{}_\nu\xi^\nu)`$, even when the total divergence vanishes. A difference of energies on two expanding slices need not equal the integrated drive power.

## 3. Which rotation can be removed?

Changing the plane frame by $F'=e^{\chi J}F$ and $A'=A+d\chi$ gives $D'F'=e^{\chi J}DF$. Thus $T^F$ and $j$ are frame invariant. An arbitrary $\chi$ changes the representation of the composite connection. It is not an additional local gauge freedom that lets the operator change $F$ while retaining the same $C,K$ and calibration.

* If $\Omega=0$ on a simply connected patch, use $A=d\lambda$ to remove the connection from the field equation there. Globally the periods of $A$ also matter. On a flat patch $T^F$ has zero exchange, although (1) need not make both drivers separately free. A read of an individual component still needs a specified basis.
* A contractible loop with flux $`\Phi=\int\Omega=\oint K\,dC`$ has plane holonomy $e^{J\Phi}$. Nonzero curvature gives nontrivial holonomy on sufficiently small suitable loops. The flux on one chosen loop might be an integer multiple of $2\pi$. An open path rotation by itself depends on the endpoint frames.
* Even before choosing a spacetime solution, the target is curved. Take unit horizontal vectors $X=\partial_C+K W$, $Y=\partial_K$, with $W=-B\partial_M+M\partial_B$. Their bracket is $-W$. The Koszul formula gives $\nabla_XY=-W/2$, $\nabla_YY=0$, $\nabla_YW=\nabla_WY=-|W|^2 X/2$ for the target connection. With $R(X,Y)=[\nabla_X,\nabla_Y]-\nabla_{[X,Y]}$ this yields
$$
  \langle R(X,Y)Y,X\rangle=-3|F|^2/4 .
$$
Thus the entire target interaction cannot be a flat four-field theory in disguised coordinates. This target curvature and the pulled-back two-form $\Omega$ are distinct quantities.

## 4. An obstruction to two unaffected drivers

On any patch with $R=|F|^2>0$, use a local phase to obtain
$$
 j/R=d\arg F-A,\qquad d(j/R)=-\Omega. \tag{3}
$$
The differential identity needs no global argument function. In a two-coordinate collision where the metric splits into a Lorentzian two-plane and transverse directions and the fields depend only on the two-plane, $dK\wedge dC\ne0$ makes the two driver gradients independent. If $\Box C=\Box K=0$ on an open patch there, (1) forces $j=0$ throughout the patch. That contradicts (3) wherever $F\ne0$. Equivalently, a curvature patch on which both drivers remain free must have $F$ identically zero. Even zero *exchange covector* throughout such a patch has the same consequence by (2).

This conclusion concerns an **open patch**. At a single event $j$ can be zero while its curl is nonzero. Net work can also cancel over a collision. In four independent spacetime directions the two contractions in (1) alone do not determine $j$. An extension holds if the span of the raised gradients is a nondegenerate, integrable two-plane distribution. In that case $j/R$ vanishes on both generators and their bracket if both sources vanish. Its exterior derivative on the generators must then vanish, whereas $\Omega$ there is a nonzero Gram determinant up to sign.

### Size of the reaction

For a concrete bound use flat $(t,x)$ coordinates in the two-direction case, and a bounded domain $D$ with $|F|\ge r>0$, $|\Omega_{tx}|\ge\kappa>0$ and
$$
 C_t^2+C_x^2+K_t^2+K_x^2\le L^2 .
$$
Use ordinary positive sums of squares for the component norms in this **fixed** frame. Write $u=\Box C=-K_t j_t+K_x j_x$, $v=\Box K=C_t j_t-C_x j_x$. The adjugate of this two-component linear system gives
$$
 \Omega_{tx}^2(j_t^2+j_x^2)\le L^2(u^2+v^2).
$$
For any smooth compactly supported real $\psi$ in $D$, (3) and integration by parts give

```math
 \int_D\psi\,\Omega_{tx}\,dt\,dx
   =\int_D(\psi_t j_x-\psi_x j_t)/R\,dt\,dx .
```

Cauchy–Schwarz therefore yields

```math
 \boxed{\quad L^2\int_D (u^2+v^2)\,dt\,dx
 \ \ge\ \kappa^2 r^4
 \frac{\big(\int_D\psi\,\Omega_{tx}\,dt\,dx\big)^2}
      {\int_D(\psi_t^2+\psi_x^2)\,dt\,dx}\quad}
```

for a nonzero test. The same bound holds replacing the left side by the integral of the two squared components of the exchanged covector, since their sum is $\Omega_{tx}^2(j_t^2+j_x^2)$. This is a lower bound on local reaction, not on signed final energy. In a conformal chart $e^{2\gamma}(-dt^2+dx^2)$ with the same two-direction dependence, replace $u,v$ by $e^{2\gamma}\Box C,e^{2\gamma}\Box K$ in the coordinate inequality.

A second estimate needs **no lower bound on the field inside the loop**. Take a closed piecewise smooth curve of length $l$ in the positive chart metric $dt^2+dx^2$, starting at $P$, with flux $\Phi=\oint A$. Compare $F$ in a frame parallel transported along that curve. Its derivative in this frame is the rotated $G$ contracted with the tangent. Its endpoint mismatch has length $2|F(P)||\sin(\Phi/2)|$. By Cauchy–Schwarz in flat coordinates,

```math
 \oint \rho_F\,dl\ \ge\ \frac{2|F(P)|^2\sin^2(\Phi/2)}{l}.
```

This integral along a spacetime curve is not an energy on a Cauchy surface or a communication protocol. It quantifies the obstruction to keeping a nonzero plane vector covariantly constant around a loop.

## 5. What the sign can and cannot reveal

The simultaneous reversal $F\mapsto-F$ also reverses $G$, leaving $j$, both stress tensors and both driver equations unchanged. Whenever the complete initial plane data differ only by this reversal, stress and gravity alone cannot discriminate the signs under unique evolution. A calibrated component, another field or some other symmetry-breaking comparison is required. Reversing only one of two nonzero components need not preserve these quantities. The same caveat applies to shifting a background offset.

The exchange law supplies an on-shell conserved total stress for this particular classical action. It does not select this action, establish that arbitrary prescribed switch profiles solve it, or quantize the drives. Global pulse preparation, causal delivery, the availability of a stable output basis and the gravitational Cauchy constraints are separate tasks in the [chapter](../README.md).

## Reproduction

Run `python -B check.py` with assertions enabled. The [script](check.py) uses rational first derivatives of the target metric and connection, computes the Levi-Civita symbols, sets the pure second time derivatives by the target wave-map equation, and tests the current, curvature and stress formulas independently. It checks a power-sign example, 64 rational choices of local data and their reversals. These local jets are not purported global solutions.

The [Lean file](Exchange.lean) contains 12 scalar theorems for the Legendre identity, rotating-frame algebra, current derivative, commutator, exchange signs, source bound, curl identity and plane estimates. It takes spacetime derivative components as inputs. The geometry, variational calculus, integral estimates and interpretation are given above. The [compiler log](Lean-log.txt) records warnings-as-errors and the axiom dependencies.
