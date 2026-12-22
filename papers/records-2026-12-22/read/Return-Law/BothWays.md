[All studies](../../ORDER.md) · [Original source](../../collection/Return-Law/BothWays.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Does the number of fields matter when the two directions behave differently?

[Guide](README.md) · [Handed interactions](Handed.md) · [Return theorem](Return.md) · [Numerical checks](../../collection/Return-Law/bothways.py)

**Result.** A kinetic law driven by geometric area may include the antisymmetric term of [Handed §1](Handed.md). Even with this term and any finite number of fields, a complete turn in one propagation direction with all material coefficients restored still needs $\log T\ge\pi\sqrt5$. A return of the other propagation direction is a different requirement. When only two channels are watched, two hidden channels can carry away a rotation in the opposite direction. Watching the whole material gives a stricter test.

## 1. Two directions are parts of one symmetric problem

Adopt the oriented area model and conventions of [Handed](Handed.md). Normalize $M(0)=I$ and subtract the starting constant antisymmetric coefficient so $B(0)=0$, retaining any later difference. This is a reference choice for the path. Use $s=\log(R/R_0)$. For any finite number $n$ of fields take $M=M^T>0$ and $B=-B^T$. The energy condition and direct transport laws are

```math
 \|M^{-1/2}(\dot M-\dot B)M^{-1/2}\|\le1,\qquad
 \dot U_\epsilon=-\tfrac12 M^{-1}(\dot M-\epsilon\dot B)U_\epsilon,\quad \epsilon=\pm1 .
```

Here and throughout this paper the matrix norm is the Euclidean operator norm in kinetic-normalized frames. The largest singular value appears because the two free gradient combinations in the transverse pressure can be chosen independently.

Double the dimension as a calculation, without adding physical fields. Put

```math
 \eta=\begin{pmatrix}0&I\\I&0\end{pmatrix},\qquad
 \mathcal M=\begin{pmatrix}
 M-BM^{-1}B&BM^{-1}\\
 -M^{-1}B&M^{-1}
 \end{pmatrix}.
```

The positive quadratic form is $v^T Mv+(p-Bv)^TM^{-1}(p-Bv)$, twice the Hamiltonian on a spatial gradient and its conjugate momentum. It obeys $\mathcal M\eta\mathcal M=\eta$. For background on the use of a metric and antisymmetric form in such a block matrix, see [Hohm, Hull and Zwiebach](https://arxiv.org/abs/1006.4823). The application here involves a change of variables in a classical wave calculation. The following direct calculations suffice.

For $E_\epsilon v=(v,(B-\epsilon M)v)$,
$$
 \mathcal M E_\epsilon=-\epsilon\eta E_\epsilon,\qquad
 E_\epsilon^T\mathcal M E_\epsilon=2M,\qquad
 E_\epsilon^T\mathcal M E_{-\epsilon}=0.
$$
Differentiate the first identity and use the block inverse to get
$$
 \mathcal M^{-1}\dot{\mathcal M}E_\epsilon
 =E_{-\epsilon}M^{-1}(\dot M-\epsilon\dot B).
$$
Thus in the instantaneous orthonormal frames $E_\epsilon M^{-1/2}/\sqrt2$ the logarithmic derivative has zero diagonal blocks and transpose off-diagonal blocks. Its operator norm in the $\mathcal M$ metric equals exactly the single energy bound above. In particular
$$
 -\mathcal M\preceq\dot{\mathcal M}\preceq\mathcal M .
$$
This is precisely the [symmetric class](Return.md). The solution $\dot{\mathcal U}=-\mathcal M^{-1}\dot{\mathcal M}\mathcal U/2$ with identity initial data obeys
$$
 \mathcal U(s)E_\epsilon(0)=E_\epsilon(s)U_\epsilon(s).
$$
Indeed $\dot E_\epsilon=\binom{0}{\dot B-\epsilon\dot M}$ in block-column notation. Adding its contribution to $E_\epsilon \dot U_\epsilon$ reproduces the first-order equation. When both coefficients are restored, the two fixed orthogonal subspaces at the start therefore carry exactly $U_+,U_-$ at the end. The area speed bound holds once for the doubled problem. It is not doubled.

By [Return §1](Return.md) a real input and orthogonal output in either sector require $\log T\ge\pi\sqrt5$ for full transfer. The complete upper curve of normalized cross response is unchanged. The bound is attainable by the two-field symmetric example with $B=0$ and any additional channels left idle. This proves the claim for all finite $n$, including noncommuting $B$ at different times.

## 2. A hidden reverse rotation

Here is the converse used to build examples. In the initial plus and minus basis, $\eta$ becomes $\mathrm{diag}(-I,I)$. Let $\mathcal C'=\mathcal A\mathcal C$ with $\mathcal C(0)=I$, $\mathcal A$ symmetric, off-diagonal between these two subspaces and of operator norm at most $1/2$. Then $\mathcal C^T\eta\mathcal C=\eta$ by differentiation. Return to the original block coordinates. The symmetric matrix $\mathcal M=(\mathcal C^T\mathcal C)^{-1}$ is positive and satisfies $\mathcal M\eta\mathcal M=\eta$. Every such matrix arises in §1. Indeed with lower-right block $D$ and upper-right block $E$ take $M=D^{-1}$ and $B=ED^{-1}$. The lower-right product equation implies $B=-B^T$ and the off-diagonal equation determines the upper-left block. The derivative cost is the one of §1 since $\mathcal U=\mathcal C^T$. Thus these examples correspond to actual coefficient paths in the area law.

Take four fields. Monitor the first two in both directions. In the plus subspace couple only fields 1 and 2, and in the minus subspace only fields 3 and 4. On those four coordinates put

```math
 \mathcal A(s)=\frac12\begin{pmatrix}0&D(s)\\D(s)&0\end{pmatrix},
 \qquad D(s)=Q(\mu s/2)\mathrm{diag}(1,-1)Q(-\mu s/2),
 \qquad \mu=3/\sqrt5 ,
```

and set the other entries to zero. Run to $S=\pi\sqrt5$. Adding and subtracting the active pairs diagonalizes the generator into $D/2,-D/2$. Each gives the same final rotation $Q(\pi/2)$ for $\mathcal C$, by the rotating-frame calculation in [Return §4](Return.md) at the two opposite signs. Both $M$ and $B$ return. In the original plus and minus basis
$$
 U_+=Q(-\pi/2)\oplus I_2,\qquad
 U_-=I_2\oplus Q(-\pi/2).
$$
The monitored channels therefore show a quarter turn in one direction and no turn in the other, even though full calibration comes back. If only two fields existed, producing those two signed readings would require $S=3\pi$ by [Handed §2](Handed.md). Allowing two additional fields reduces the minimum for this **partial observation** to $\pi\sqrt5$. For reverse propagation the same signed quarter turn occurs on the other pair. There is no nonlocal interaction or disappearance of the reverse effect.

## 3. Why a full reverse identity is different

Suppose a full return saturates the one-direction cost at a right angle. Set $O=\mathcal C(S)$. Its symmetric part is positive semidefinite since [Return](Return.md) bounds every displacement angle by $\pi/2$. A unit vector $b$ in the plus subspace attaining that angle lies in the kernel of the symmetric part. Hence $O^2b=-b$. Both $b$ and $Ob$ are in the plus subspace. The isometry onto this plane will be denoted by $P$ with $OP=P Q(\pi/2)$.

In cost time $\tau=s/2$, the equality argument in [Geometry §4](Geometry.md) gives an isometric partner plane $D$ with
$$
 2\mathcal A(s)P=D Q(-2\mu\tau),\qquad
 2\mathcal A(s)D=P Q(2\mu\tau)
$$
in the orientation where $P$ carries the positive quarter turn. For clarity, these relations also follow directly. The half-sum on this plane is $`p=\cosh r\,P Q(\beta)`$ and $`p'=\sinh r\,P Q(\mu\tau)`$ by the equality trajectory. With $q$ the half-difference, $`\|2\mathcal A q\|=\|q\|`$ on each column implies $2\mathcal A p'=q$ by the spectral theorem for a symmetric contraction. On $0<\tau<\ell$ put $D(\tau)=q Q(\mu\tau)/\sinh r$. Its columns are orthonormal, since the common equality trajectory holds on every unit vector of this plane. Writing $q'=2\mathcal A p$ and using $2\mathcal A P=D(\tau)Q(-2\mu\tau)$, the equation $D'=0$ follows from $\mu\tau-\beta=\varphi$, $\cos\varphi=r'$ and $\sin\varphi=\mu\tanh r$. This gives the fixed partner and the second equation by saturation.

The partner must lie in the minus subspace by the off-diagonal form. Evolution on these two orthogonal planes is exactly the four-coordinate example above with a fixed choice of axes. In particular $O$ turns the partner plane through a quarter turn too. If the generator is written with the rotation convention in §2, one may reverse the orientation of the partner basis to match these displayed identities. Therefore $U_-=I$ on **all** fields is impossible at this cost. This statement does not determine the optimum at a larger cost for arbitrary $n$. The distinction between monitoring one pair and testing the full reverse transformation is operationally necessary.

All claims here concern a closed area-driven loop in field coefficients. [Handed §§3–5](Handed.md) explains which conclusions change when a constant offset is unobserved or a separate material clock controls the interaction.
