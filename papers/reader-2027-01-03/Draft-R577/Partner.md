# Which hidden walks admit the same opposite wave?

**R577 · An inverse problem for an eight-mark walk**  
[Matrix tests](partner.py) · [Output](partner.txt) · [Independent rest test](Stay.md)

An observer who knows every frequency in the unperturbed three-stop experiment can still confuse nine microscopic laws. Requiring an opposite-handed cone leaves three. Requiring that the opposite cone have the **same speed in every direction** as the one at the origin leaves exactly one. A separate test based on a local rest amplitude selects the same law. These are conditional identifications inside a specified finite-range family.

| Information supplied | Surviving completions |
|---|---:|
| Known marks, homogeneous law, conserved qubit, calibrated complex launch | U(2) |
| Also the full untwisted three-ring spectrum of the reference walk | 9 |
| Also an opposite-handed two-spin zero-phase cone | 3 |
| Also the same squared speed form at that cone | 1 |

The last selection actually works **without** the frequency list if the origin has just the specified four slow modes including the record. It allows an unknown position and arbitrary spin basis at the other cone.

## 1. Family and calibration

Use the completion theorem in R576, Observation Lab, Hidden, sections 1–2. The directions in this family are specified. The argument does not derive the number of directions. Suppress the independent record identity on every matrix. Write $X,Y,Z$ for Pauli matrices, $k=(x,y,z)$ and

```math
 W_+=e^{ixX}e^{iyY}e^{izZ},\qquad W_-=e^{izZ}e^{iyY}e^{ixX},\qquad
 U(k)=\begin{pmatrix}0&W_+\\W_-&0\end{pmatrix}.
```

With $P_\pm$ the branch projections onto $(1,\pm1)/\sqrt2$, the competitors are

$$
 V_D(k)=U(k)C_D,\qquad C_D=P_+\otimes I+P_-\otimes D,\quad D\in U(2).
$$

The assumptions behind this family include unitarity on the full character torus, the eight marks $(\pm1,\pm1,\pm1)$, commutation with all record operations, and matching the entire complex first step on a plus-branch Bell launch at every twist. Only matching first-step probabilities is weaker.

At zero twist in the plus/minus basis, $V_D(0)=\mathrm{diag}(I,-D)$. The origin has exactly two phase-zero states before reinstating the record if $-1$ is absent from $D$. Its first-order Hermitian generator is $u_x X+u_y Y+u_z Z$. By a **matched opposite cone** we mean another twist with exactly two phase-zero states and compressed generators whose squares equal $(u_x^2+u_y^2+u_z^2)I$ for every $u$, with the opposite orientation. Equivalently the triple product on the three axes is $-iI$ there, with the usual Pauli convention at the origin. Twists differing by $\pi$ on two coordinates are equivalent. When searching for another cone we exclude copies of the origin.

## 2. The nine and the three

Take the three-ring momenta $x=0,2\pi/3,-2\pi/3$ with $y=z=0$. The plus blocks are fixed. The minus blocks are $-e^{ixX}D$. Matching the reference spectrum including multiplicities requires all $e^{ixX}D$ to have cube equal to the identity by unitarity. Let $\omega=e^{2\pi i/3}$. In particular $\det D$ is a cube root of unity. Write $D=\omega^m R$ with $R\in SU(2)$. The three $e^{ixX}R$ have traces 2 or $-1$, since they have determinant one and cube one. Their traces sum to zero by the sum of the three rotations. Exactly one matrix is therefore the identity, giving

```math
 \boxed{D=\omega^m e^{-2\pi i n X/3},\qquad m,n\in\{0,1,2\}.}
```

Conversely these nine choices permute the three frequencies for each spin sign separately. The R576 two-tick site-return probability with the second mark at $\pi/2$ is $`p=(1-\mathrm{Re}\,\mathrm{tr}(D)/2)/2`$. It takes the values $0,3/4,3/8$ with respective counts $1,4,4$.

Now consider **any** additional two-spin zero-phase contact away from the origin. Put $A=(W_++W_-)/2$ and $B=(W_--W_+)/2$. In the plus/minus basis

```math
 V_D=\begin{pmatrix}A&BD\\-B&-AD\end{pmatrix}.
```

The matrices $A,B$ have form $a I+i b\cdot\sigma$ with $a,b$ real. This class is closed under addition, multiplication and inversion of nonzero elements. The scalar part of $A$ is $\cos x\cos y\cos z$, so $I-A$ is invertible away from the origin and its equivalents. Eliminate the upper component of an eigenvector of eigenvalue one. Its lower component $h$ must obey

$$
 F(k)D h=h,\qquad F=-A-B(I-A)^{-1}B.
$$

Two independent eigenvectors give independent lower components. Hence $F=D^\dagger$. A unitary of the stated real-coefficient form has determinant one. Thus $\det D=1$ and $m=0$.

A fixed-location shortcut is also available. At $Q=(\pi/2,\pi/2,0)$ the square is $\mathrm{diag}(ZDZ,D)$ in the plus/minus basis, with the step itself off diagonal. The dimension of its **step** eigenvalue-one space equals $\dim\ker(D-I)$. Two states here already force $D=I$.

## 3. Opposite handedness alone is insufficient

For any real $t$ take $D=e^{-2itX}$ and $`k_*=(t,\pi/2,\pi/2)`$. Write $c=\cos t$, $s=\sin t$. At this point $A=0$, $B=iX e^{itX}$, $F=-B^2=e^{2itX}$. The isometry $J h=(BDh,h)/\sqrt2$ spans the two phase-zero states. For a coordinate derivative,

$$
 -iJ^\dagger(\partial V_D)J=-\frac i2(\partial F)D.
$$

Indeed $BD=-B^\dagger$ at this point. Substituting in the left side gives the derivative of $-A-B(I-A)^{-1}B$ on the right after using $B^2D=-I$. The three generators are

$$
 X,\qquad (c Z+s^2 Y)D,\qquad(c Y-s^2 Z)D.
$$

For example $A_y=-icZ$, $B_y=isY$, $A_z=-icY$, $B_z=-isZ$. Right multiplication by $D$ acts as a proper rotation on the real $Y,Z$ plane. The squared-speed form and signed determinant are

$$
 G=\mathrm{diag}(1,c^2+s^4,c^2+s^4),\qquad \det_{\rm signed}=-(c^2+s^4).
$$

All three survivors from section 2 thus admit an opposite cone. At $t=\pi/3$ the complete ordinary frequency list matches the reference walk. Yet the transverse speed is $\sqrt{13}/4$, and the two-tick phase-controlled site test gives $`75\%`$ against $`0\%`$. The scalar delay with the same $`75\%`$ reading in R576 has a different determinant and cannot have that second two-spin contact. Counting the return alone fails to distinguish these alternatives.

## 4. An unknown matched opposite cone selects the reference law

Suppose now that there is a matched opposite cone at some $k$. There is no assumption about its location or the three-ring spectrum. Define

$$
 L_j=-i(\partial_j V_D)V_D^\dagger=-i(\partial_j U)U^\dagger.
$$

Each is a Hermitian involution by the product construction. On the contact space their compressions give exactly the first phase derivatives. A compressed involution that still squares to the identity leaves the space invariant, since projection loses zero squared norm on every vector there. Thus all three full generators preserve the two-dimensional contact.

In the upper branch the three generators are

$$
 X,\quad e^{ixX}Ye^{-ixX},\quad e^{ixX}e^{iyY}Ze^{-iyY}e^{-ixX}.
$$

The lower branch exchanges the roles of $x,X$ and $z,Z$ in this formula, listing the axes in reverse order. The anticommutator of the first and last axes is the block diagonal pair $-2\sin(2y) I,2\sin(2y) I$. It must vanish on the invariant contact. Thus $\sin(2y)=0$. In both branches the orientation at such a point is $\cos(2y)$. The opposite sign requires $y=\pi/2$ modulo $\pi$. A simultaneous shift of $x,y$ by $\pi$ lets us take $y=\pi/2$.

Conjugating by $R=\mathrm{diag}(e^{ixX}, e^{izZ}Y)$ now makes the three generators equal to two copies of $X,Y,-Z$. A common invariant space of complex dimension two has the form

```math
 \{(a e^{ixX} f,\ b e^{izZ} Y f):f\in\mathbb C^2\}
```

for fixed scalars $a,b$, not both zero. Indeed its orthogonal projection in the aligned frame commutes with every spin matrix, hence is a rank-one branch projection tensored with the spin identity.

For a contact vector $v$, the equation $C_D v=U^\dagger v$ has a plus projection independent of $D$. Equating coefficients of $I,Y,X$ gives

$$
 \cos x(a+ib)=0,\quad \cos z(ia+b)=0,\quad
 i(\sin x-\sin z)a+(\sin x+\sin z)b=0.
$$

If both cosines are nonzero the first two equations contradict a nonzero pair. If only $\cos x$ vanishes then $b=-ia$ and $\sin z=0$. If only $\cos z$ vanishes then $a=-ib$ and $\sin x=0$. These cases give $D=I$ by the formula for $F$ in section 2, since $A=0$ and $B$ is a signed $iZ$ or $iX$. If both cosines vanish, $A=0$ and $B=\pm I$, giving $D=-I$. The latter adds a full extra zero-phase spin pair at the origin. This proves the selection with the specified origin multiplicity. Conversely $D=I$ realizes the matched opposite cone by section 3 with $t=0$.

This calculation uses the full speed metric at the second cone. Topological charge cancellation by itself does not impose this metric. The common shape of the two cones could also be tested as a necessary condition for a symmetric constant mass coupling in a two-cone first-order model. A Hermitian mass squaring to $m^2 I$ that anticommutes with every momentum generator identifies opposite sectors by an isometry and reverses their generators. Additional modes or different mass equations may evade that requirement.

The [numerical checks](partner.txt) test examples, not the exhaustive proof. They use finite matrices and no physical device.
