# Can the law secretly depend on the angle between signals?

**Daniel John Murray · The Bounded Observer · R240 · Extension of the main theorem for review**

[Guide](README.md) · [One-variable theorem](Selection.md) · [Principal symbol](Cones.md) · [Checks](matrix.py)

## 1 · Remove the trace assumption

The first proof uses one scalar $Q$. Here allow an arbitrary twice continuously differentiable response to the **whole symmetric matrix**

```math
 C_{rs}=\nabla\psi_r\cdot\nabla\psi_s,\qquad
 \mathcal L=-\frac a2\,{\rm tr}\,M-b V(C),\qquad
 b=\sqrt{\det M},\quad M^{ij}=-\nabla X^i\cdot\nabla X^j .
```

There are three independent entries. Dependence on the determinant and on preferred signal axes is allowed. No invariance under rotation of $C$ is assumed. The material label factor $b$, the absence of direct signal–rod gradient contractions and the two-derivative action remain restrictions. Use the calibrated local signal coordinates, with positive vacuum kinetic metric normalized by a constant linear transformation so $V(0)=T>0$ and $DV(0)=-I/2$ in the Frobenius pairing. This change of variables makes no assertion about globally equivalent circles or spatial geometry.

The cost of this extension is a stronger set of **preparations**. The two senders must be able to excite every pair of orthogonal internal directions in the calibrated local coordinates, with both orders allowed. This is a local propagation test and does not require full turns at irrational angles on a torus.

### Result

Fix a guaranteed balanced load $`0<L\le T`$ and consider the mixed-sign matrices

```math
 C=O\,{\rm diag}(E,-Z)\,O^{\mathsf T},\qquad
 0<E<L,\quad Z>0,\qquad -L<q=E-Z<L .
```

The two eigenvectors can be any orthonormal pair. Assume $V>0$ and the following tests across this range, with continuous extension across the zero eigenvalue boundaries.

1. Exactly transmitted opposite null profiles of arbitrary shapes on all calibrated pairs impose $V=T$ and $DV=-I/2$ on the traceless matrices with eigenvalues $\pm E$. Section 2 gives the needed local freedom.
2. The principal symbol is positive on time covectors and nonnegative on metric-null covectors for the balanced longitudinal backgrounds below.
3. The purely spatial principal symbol in the balanced frame is negative on nonzero signal variations in the axial direction. This is a positive spatial energy test. It is stated explicitly since a general anisotropic constitutive law could mix frequencies and wave numbers.

For $L=T$ these tests force

```math
 \boxed{V(C)=\sqrt{T(T-{\rm tr}\,C)}}
```

on the indicated sector. This includes matrix dependence that cannot be written in terms of the two eigenvalues alone. The selected law itself passes these tests by [Cones](Cones.md). For $`L<T`$ the same lower curve as in the one-variable theorem still bounds every orientation. The upper curve holds pointwise for $`Z<L`$ and in squared angular average throughout. These last two statements should be distinguished.

## 2 · What calibration requires

Write $P(C)$ for the symmetric matrix representing $DV$ by the trace pairing. For a pair of arbitrary opposite profiles in fixed orthogonal directions $e_1,e_2$, the derivative columns in the null chart are $p(u)e_1$ and $r(v)e_2$. The material and volume factors cancel as in Gravity. On this profile $C=c(e_1e_2^{\mathsf T}+e_2e_1^{\mathsf T})$ with $c=2e^{-2\sigma}pr$. The signal equations reduce to

$$
 \partial_u(rP e_2)+\partial_v(pP e_1)=0 .
$$

Test arbitrary instantaneous changes of $p'$ and $r'$ at the same nonzero slopes and fixed local metric first derivatives. The coefficients force $(dP/dc)e_2=(dP/dc)e_1=0$. Such freedom may alternatively be imposed as a fixed-background carrier test. In the aligned gravitational solution the constraints involve the slopes themselves and allow a null coordinate frame affine at the event. We require this local freedom, without claiming every coupled system has it. By continuity $P=-I/2$ along this axis from the vacuum. Its contraction with an off-diagonal differential is zero so $V=T$ there. Rotating the calibrated **input pair** covers the entire traceless disk. No rotation symmetry was used for the law.

## 3 · The wave cone gives curvature inequalities in matrix space

For $G=V^2$, a null covector $k$ and a material polarization as in Cones, put $\Gamma_s=\nabla\psi_s\cdot k$ and $H=v\Gamma^{\mathsf T}+\Gamma v^{\mathsf T}$ for an arbitrary signal polarization $v$. On a null covector the second variation of $C$ itself vanishes. With $p$ the transverse part of $k$ and $U$ the normalized label variation, the principal form divided by $b$ is

```math
 V |p|^2|U|^2 -2(p\cdot U)\,DV[H]-D^2V[H,H] .
```

For $|p|>0$ minimize over $U$. Nonnegativity gives

$$
 D^2G[H,H]\le0 .
$$

This is a restricted Hessian test. We need two specific directions only. Realize $C$ using time derivative $`\sqrt E\,e_1`$ and axial derivative $`\sqrt Z\,e_2`$ in its current eigenbasis, with no transverse signal derivatives. Choose the null covector with spatial part purely transverse. Then $`\Gamma=\sqrt E\,e_1`$. By choice of $v$ we can test both the first diagonal entry and the off-diagonal direction of $C$.

* Varying the first diagonal entry gives $G_{EE}\le0$ at fixed $Z$ and orientation. For $`Z<L`$, the tangent at $E=Z$ is available and gives $G\le T^2-Tq$.
* The off-diagonal direction is tangent to a circle of orientations. Write

```math
 C=\tfrac q2 I+\rho
 \begin{pmatrix}\cos\varphi&\sin\varphi\\ \sin\varphi&-\cos\varphi\end{pmatrix},
 \qquad \rho=(E+Z)/2 .
```

At fixed $q$ the Cartesian second derivative in the direction of unit change of the off-diagonal entry in the instantaneous eigenbasis is $G_\rho/\rho+G_{\varphi\varphi}/\rho^2$. Hence

$$
 \rho G_\rho+G_{\varphi\varphi}\le0 .
$$

Both the angular average and the angular minimum of $G$ are nonincreasing with $\rho$. The first assertion follows by periodic integration. For the second, on any closed radial subinterval minimize $G-\epsilon\rho$ over radius and angle with $\epsilon>0$. At an angular minimum the angular second derivative is nonnegative, so the radial derivative of the modified function is strictly negative. Its minimum must be at the outer radius. Send $\epsilon$ to zero. This proof needs no differentiability of the minimizing angle as the radius varies.

## 4 · An axial test fixes the outer value

Hold $E$ and the eigenbasis fixed. Change only the axial derivative $w e_2$ with $w=\sqrt Z$. The sign of the spatial principal symbol for this signal variation says precisely that

```math
 w\longmapsto V\big(O\,{\rm diag}(E,-w^2)\,O^{\mathsf T}\big)
```

is convex. At $w=\sqrt E$ the value is $T$ and the slope is $\sqrt E$ by calibration. The tangent bound is therefore

$$
 V\ge T-E+\sqrt{EZ}.
$$

At fixed $q$, send $E$ upward to $L$ with $Z=E-q$. The radius increases and this lower bound tends to $T-L+\sqrt{L(L-q)}$, uniformly over the angle. Since the angular minimum of $G$ is nonincreasing and $V>0$, every smaller radius has at least the same lower bound on $V$. No solution at the actual endpoint is needed.

For each $`-L<q<L`$ the inner end of the mixed-sign radial interval has $`Z<L`$. The first diagonal test therefore bounds the angular average there by $T(T-q)$. Its monotonicity propagates this upper bound to the rest of the interval, including $Z\ge L$.

At $L=T$ every orientation now has $G\ge T(T-q)$ but their average is at most that very number. Continuity in the angle proves equality for each orientation. This closes the matrix extension on the tested mixed-sign sector. For a smaller guaranteed load the constant-tension addition in Selection gives the uniform lower endpoint, and the original square root gives the upper endpoint.

### Optional extension to two spacelike signal gradients

In a Lorentzian spacetime with one time direction, $C$ cannot have two positive eigenvalues. The remaining open possibility consists of two negative eigenvalues. If the null test is imposed there too, the full-capacity answer extends to that sector for $`-T<q<0`$. At each such matrix choose one gradient along a transverse axis and the other along the axial direction in its eigenbasis. Use a null covector with its spatial part along the first gradient. Then the same two Hessian tests are available. At fixed trace the angular minimum bound propagates inward from the rank-one boundary. Conversely increase the first eigenvalue to zero with the other held fixed. The mixed-sign result fixes the limiting value and derivative there by smoothness. Concavity in the first entry bounds $G$ above by that same affine tangent. This proves equality, including coincident negative eigenvalues by continuity. This step adds a family of transverse-gradient tests. It is not inferred from the longitudinal experiments alone.

## 5 · Why one choice of polarization is insufficient

Use units $T=1$ and consider, in fixed signal axes,

```math
 G(C)=1-{\rm tr}\,C-\eta(C_{11}-C_{22})^4,\qquad \eta>0
```

on a neighborhood where $G>0$. This is concave in the three matrix entries. For the original two orthogonal input axes a pair of opposite null waves has $C_{11}=C_{22}=0$. Every first and second derivative of the correction vanishes there. All background and linear tests on those waves agree with the square root, over the whole subthreshold strength range. The same holds along the balanced bias family whose two eigenvectors make angles of 45 degrees with those fixed axes. By contrast, rotating the two sender axes by 45 degrees takes a nonzero off-diagonal crossing to a diagonal traceless matrix. Its value now differs by $16\eta E^4$ in $G$. An orientation test that had been omitted is enough to expose the correction.

The difference in $G$ is a constitutive diagnostic. For a more direct comparison set the instantaneous gradients in the rotated test so $C={\rm diag}(E,-E)$ and the time derivative lies in the first component. The channel energy density divided by $b$ is $V-2E V_{C_{11}}=V+E[1+4\eta(2E)^3]/V$. For $\eta=0.1$ and $E=0.25$ it is about $1.26019$ instead of the matched $1.25$. The tested axial coefficient $V_Z+2ZV_{ZZ}$ is still positive there. At $E=0.5$ the same coefficient is negative, roughly $-0.422$. This is a failure of the axial energy requirement. The latter row of the diagnostic should not be interpreted as a stable rotated transmission. These comparisons use prescribed instantaneous gradients. In the alternative law the rotated waves need not remain undistorted.

The theorem assumes the ability to prepare all calibrated pairs. Finite experiments can challenge this assumption and these predictions. They cannot certify the continuum of orientations or loads without additional regularity and error control. A law depending explicitly on the mixed contractions $\nabla X^i\cdot\nabla\psi_s$ changes the null polarization test itself. The proof has no claim on that larger class.

[Symbolic and finite checks](matrix.txt) · [Scope of the Lean proofs](Checks.md)
