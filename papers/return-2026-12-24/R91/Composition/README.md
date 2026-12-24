# What survives when a clock controls only relative phases?

[Overview](../README.md) · [Earlier clock](../../R90/README.md) · [Tests](check.py) · [Results](results.txt)

**The quadratic energy law survives removal of the overall phase. The four-coordinate frame of a single two-level system does not.** In the particular canonical gravity model of the earlier Return-Field chapter, even the three-dimensional projective target still permits enough local data to run the constraint argument. This requires a different construction of those data.

There are three separate steps. Controllability specifies which directions can be produced. Comparing the energy of controls in different finite assemblies adds physical assumptions. Treating the resulting energy as a local field Hamiltonian adds further assumptions. None of the latter steps is guaranteed by a measured transition probability.

## 1. The input from control

For a projective unitary return, $U$ and $e^{i\alpha}U$ define the same channel. Its tangent matrix is Hermitian modulo scalar multiples of the identity. Use the unique representative $X^\circ=X-\tau(X)I$ where $\tau=\mathrm{Tr}/d$. Arbitrary projective special-unitary control supplies all these generators. Simultaneous basis changes by special unitaries already realize every unitary conjugation. Generating the real rotations alone would not supply the required controls.

There is a two-level check on the transition out of real control. In the basis where the delay generates real rotations, its Hermitian axis is the Pauli matrix $\sigma_y$. The two energy rays are conjugate and have equal probabilities at a real launch vector. If a unitary $G$ preserves the axis up to sign, it permutes these rays up to phases and cannot split the probabilities. A split therefore supplies two nonparallel axes $\sigma_y,G\sigma_yG^\dagger$. Their commutator times $i$ supplies the third axis by the Pauli multiplication law. With continuous delays, reversals and conjugations the connected controls then contain all three traceless directions. The split is sufficient. This argument says nothing about the common phase.

## 2. A composition theorem entirely on traceless controls

For each finite size $d$ consider $m$ traceless Hermitian generators $X_i$. Let $E_d(X)$ be continuous, nonnegative, zero at zero and invariant under simultaneous unitary conjugation. Assume all of the following.

* **Centered flags.** For tuples on two blocks, each separately traceless in every slot, $E_{d+e}(X\oplus Y)=(dE_d(X)+eE_e(Y))/(d+e)$.
* **Erasure.** Keeping only the diagonal blocks in any common orthogonal split cannot raise cost. Only the total trace of the pinched tuple must vanish.
* **Independent composition.** With $`(X\boxplus Y)_i=X_i\otimes I+I\otimes Y_i`$, $E_{de}(X\boxplus Y)=E_d(X)+E_e(Y)$.

Then one real positive semidefinite slot matrix $C$ gives the cost on arbitrary representatives,

$$
E_d(X^\circ)=\sum_{i,j}C_{ij}
   \left[\tau(X_i X_j)-\tau(X_i)\tau(X_j)\right].
$$

Conversely every such cost works. Decomposing $C$ into a sum of squares reduces erasure to deletion of squared off-block entries. The cross terms in tensor composition vanish by centering. Relative phases **between** blocks are traceless directions of the larger apparatus. Their cost is fixed even though the price of a global scalar generator is absent.

### The missing scalar experiment can be replaced by three levels

For commuting tuples use a diagonal list of vectors $x_a\in\mathbb R^m$ summing to zero. Set $q(x)=E_2(x,-x)$. Tensoring two such pairs and regrouping into pairs gives

$$
q(x+y)+q(x-y)=2q(x)+2q(y).
$$

Continuity makes $q$ a nonnegative quadratic form with coefficient matrix $C$. Indeed its polarization $[q(x+y)-q(x-y)]/4$ obeys the midpoint equation by the parallelogram identity, vanishes at zero in either argument and is symmetric.

For a centered list $T$, flag it with $-T$ and regroup the entries in opposite pairs. Hence

$$
E_d(T)+E_d(-T)=\frac2d\sum_a q(x_a).
$$

The issue is the odd part. Take a centered **triple** $T=(x,y,-x-y)$. The nine entries of $T\boxplus T$ consist of $2T$ once and $-T$ twice. They are three separately centered blocks. Thus

$$
6E_3(T)=E_3(2T)+2E_3(-T).
$$

Writing $O(T)=E_3(T)-E_3(-T)$ gives $O(2T)=8O(T)$. But nonnegativity and the even identity bound $|O(2^r T)|$ by a constant times $4^r$. So $O(T)=0$.

This settles longer lists by induction. Append $(s,-s)$ with $s=x_1+x_2$. Regroup into $(x_1,x_2,-s)$ and $(s,x_3,\ldots,x_d)$. Both are centered. The weighted flag equations and the already known pair and triple costs cancel the inserted pair exactly. We have the quadratic formula on all commuting tuples **without any observable one-dimensional phase velocity**.

### Noncommuting tuples

Here are the details needed to apply the independent-copy argument of Return-Field to the narrower domain.

Mix $X\oplus Y$ on equal blocks with the balanced two-port rotation and erase the cross blocks. Both remaining blocks are $(X+Y)/2$ and remain centered. This proves midpoint convexity and hence convexity. Set $`\|X\|_2^2=\sum_i\tau(X_i^2)`$ and $L=m\max_i C_{ii}$. By averaging $m$ single-slot tuples scaled by $m$, both $E$ and the proposed quadratic $Q$ satisfy $`0\le F(X)\le L\|X\|_2^2`$. On a radius-$`R`$ ball in the traceless subspace,

```math
|F(X)-F(Y)|\le 4LR\|X-Y\|_2.
```

Extend the line segment distance $R$ past the endpoint and use convexity and the bound on the radius-$`2R`$ ball. Reverse the endpoints for the other sign.

For $k$ copies let $S_i=\sum_r X_i^{(r)}$, $B_i=S_i/\sqrt{k}$. Then $E(S)=kE(X)$ and likewise for $Q$. No scaling law for $E(B)$ is used. Product trace gives $`\|B\|_2=\|X\|_2`$ and

```math
\|[B_i,B_j]\|_2^2=k^{-1}\|[X_i,X_j]\|_2^2,\qquad
\tau(B_i^4)=k^{-1}\tau(X_i^4)+3(1-k^{-1})\tau(X_i^2)^2 .
```

Use $`\|Z\|_2^2=\tau(Z^\dagger Z)`$ for commutators. These bounds give commuting Hermitian approximants to $B$ in normalized Hilbert–Schmidt norm by the following elementary construction.

1. Clip each matrix spectrally to $[-M,M]$. The squared error is at most its fourth moment divided by $M^2$. Clipping cannot raise a pair commutator norm. In an eigenbasis of one member each entry of its commutator is multiplied by an eigenvalue difference, and the clipping function is 1-Lipschitz. Apply this first to one member then to the other.
2. At fixed $M$ divide by $M$ to get contractions with pair commutator norms at most $c\to0$. For $c>0$ round the first matrix to bins of width $h=c^{1/3}$ with a uniformly random offset, clipping the centers to the interval. Pinch the other matrices into the same blocks. The first error is at most $h/2$. For another member $Z$, the expected squared error is at most $\sum_{ab}|\lambda_a-\lambda_b||Z_{ab}|^2/(dh)\le c/h$ by Cauchy–Schwarz, with $d$ the current total dimension.
3. Some offset gives combined error at most $\sqrt{(m-1)c/h}$ on the remaining matrices. Their pair commutators increase by at most four times that quantity by expanding differences of products of contractions. Repeat inside the existing blocks with a common offset and the combined normalized trace. Induction on $m$ gives vanishing error at fixed $M$. Zero commutators need no change. Undo the scaling and let $M$ increase after taking the large-copy limit.

Finally **recenter** every commuting approximant by subtracting its own normalized trace. This preserves commutation and only reduces the distance to the centered $B$. Write $`\epsilon_k=\|B-D^{(k)}\|_2\to0`$ for these centered approximants. Compare $S$ to $\sqrt k D^{(k)}$ by the preceding Lipschitz bound and divide by $k$:

```math
|E_d(X)-Q_d(X)|\le 8L(\|X\|_2+\epsilon_k)\epsilon_k .
```

This proves the theorem. Arbitrarily large finite composites and the flag and erasure experiments remain inputs. Full controllability at a single fixed size does not supply them.

### A counterexample if centered flags are unavailable

In one slot use $E_d(X)=\log\tau(e^X)$ on traceless matrices. It is nonnegative by scalar Jensen, basis invariant and tensor additive. For pinching, take an eigenbasis of the pinched matrix adapted to the blocks. Each eigenvalue is an expectation of $X$, so scalar convexity bounds the sum of their exponentials by $`\mathrm{Tr}\,e^X`$. But putting $(2,-2)$ beside $(0,0)$ costs $\log[(\cosh 2+1)/2]$, above $(\log\cosh 2)/2$. Thus even a family with every projective direction available can fail the flag law.

## 3. Which phase does a flag need?

The flag operation is on **infinitesimal traceless generators**. It does not automatically act on finite, uncalibrated channel endpoints. Consider

$$
H=\mathrm{diag}(1,0,\ldots,0)-I/d,\qquad U(t)=e^{itH}.
$$

At $t=2\pi$ the isolated channel has returned to identity, whereas the matrix is $e^{-2\pi i/d}I$. Routing that specified lifted path coherently beside an idle arm gives opposite-port probability $\sin^2(\pi/d)$ for a balanced input. It is 1 at $d=2$ and $3/4$ at $d=3$. The entirely idle path gives zero. This is a test of the relative calibration of the **implemented paths**. The endpoints alone cannot say which path was implemented.

In particular no continuous group map on projective endpoints can have the usual traceless block embedding as its derivative on one arm. It would have to carry the closed one-parameter loop to a nonclosed one. A laboratory can instead implement the embedded generators directly on a larger controlled system. Access to the entire global central $U(1)$ of that larger system is unnecessary.

## 4. A two-level target loses a coordinate, yet the local bracket still constrains gravity

For a projective field use a local special-unitary lift and the traceless body coframe. Two such lifts differ locally by a constant discrete central factor. Thus the currents are unambiguous. The target has dimension $d^2-1$. The matter pairing is normalized trace on the traceless tangent space.

The earlier Return-Field gravity argument assumes three spatial directions, a canonical metric and momentum, local scalar curvature only, a smooth positive material quadratic form, constant frame calibration, and closure under independent local lapse advances on every local solution of the constraints. Keep these hypotheses. In an orthonormal spatial frame denote the momentum tensor per volume by $X$, the spatial curvature scalar by $R$, the target gradients by $A_i$ and target momentum per volume by $P$. Write

$$
Y_{ij}=\tau(A_i A_j)/2,\quad z=\tau(P^2)/2,\quad
j_i=\tau(PA_i),\qquad
F=z+f(X,R)+D(X,R):Y .
$$

The projective cost theorem applied to the four slots gives this matter form after a positive lapse normalization. Covariance leaves no vector made from one symmetric $X$ to couple $P$ to one gradient, since rotations by $\pi$ about the principal axes would reverse its components. Assume $D>0$. The constraints are $F=0$ and $`j=2\mathrm{div}\,X`$.

Work on the open branch $Y>0$ and $z=-f-D:Y>0$. With $d\ge3$ the target has a spare direction orthogonal to the three $A_i$. One can choose $j$ near zero, solve for the parallel component of $P$ and put the remaining norm into that spare direction.

**New three-dimensional construction.** At $d=2$ the three gradients span the whole projective target. Write $G=2Y$. Then $P$ is fixed by the three inner products and the scalar constraint becomes

```math
\tfrac12 j^\top G^{-1}j+f(X,R)+D(X,R):Y=0,\qquad
j=2\mathrm{div}\,X .
```

The earlier zero-divergence choice fails here. Nevertheless the permitted first derivatives suffice.

1. Fix the values of $X,R,Y$ and choose any first derivatives satisfying $j^\top G^{-1}j=2z$. At the point choose normal spatial coordinates. A conformal metric $h=e^{2u}\delta$ with $u=du=0$ realizes $R,\partial R$ through $-4\Delta u,-4\partial\Delta u$. In normal target coordinates choose first derivatives $v_i$ with Gram matrix $2Y$ and second derivatives $H_{ij}$ with $\langle H_{ij},v_k\rangle=\partial_iY_{jk}+\partial_jY_{ik}-\partial_kY_{ij}$. These are consistent symmetric jets, so local polynomial charts realize the prescribed first derivatives of $Y$.
2. Choose an index $a$ with $`(G^{-1}j)_a\ne0`$, which exists since $z>0$. Prescribe all contravariant momentum components except $X^{aa}$ as smooth functions with the desired jets. In the entire divergence, the only derivative of the unknown $X^{aa}$ is $\partial_a X^{aa}$ in the $a$ component. Connection terms are algebraic. At the point the derivative of the scalar equation with respect to this one derivative is $`2(G^{-1}j)_a\ne0`$.
3. The implicit function theorem solves for $\partial_a X^{aa}$ as a smooth function of position and $X^{aa}$ locally. This is an ordinary differential equation on each coordinate line, with the transverse coordinates as parameters. Give its transverse initial surface the desired value and tangential derivatives. Smooth local dependence supplies actual data with the chosen jet. Recover $P$ from $j$ and the invertible Gram matrix throughout. Both constraints now hold in a neighbourhood.
4. At fixed $X,R,Y$, the ellipsoid of allowed $j$ affinely spans $\mathbb R^3$. The map from the 18 first derivatives of $X$ to $`2\mathrm{div}\,X`$ is surjective. Its entire inverse image of the ellipsoid therefore affinely spans all 18 coordinates, since every nonempty fiber contains every kernel displacement. The other first derivatives are unrestricted. Any identity **linear in these first derivatives** which holds on every realized jet holds on the whole space.

This last observation replaces the open-set argument only for the linear bracket test. It supplies no fourth coordinate on the target and no global initial data theorem.

### What follows in the restricted canonical model

For clarity, the local test used in Return-Field has $T=F_R$ and $B=F_X-\mathrm{tr}(F_X)I$. Antisymmetrizing two smeared scalar constraints, the second derivatives of the metric lapse give the first two terms below after one integration by parts. The derivative of a matter lapse pairs $P$ with $D^{jk}A_k$. Terms without lapse derivatives cancel. The resulting coefficient is

$$
T\nabla_i B^{ij}-B^{ij}\nabla_i T+D^{jk}j_k=0 .
$$

After inserting $`j=2\mathrm{div}\,X`$ this is linear in the derivatives just realized. Thus at both target dimensions one obtains

```math
T\,dB^{ij}-B^{ij}dT=-2D^{jk}dX^i{}_k .
```

The left side is symmetric, so $D$ commutes with every symmetric variation and is $bI$. Where $T\ne0$, $d(B/T)=-2(b/T^2)dX$. Equality of mixed derivatives across different slots makes $b/T^2$ constant. Since $`T=f_R+b_R\mathrm{tr}\,Y`$, varying $Y$ forces $b_R=0$. Independence of $B$ from $Y$ then gives $b_X=0$. Hence $b,T$ are constant on each such component. Positivity forbids an open zero branch, and a component with nonzero constant $T$ is relatively closed. On a connected accessible domain integrate $B/T=-2(b/T^2)X+\lambda I$ and undo trace subtraction. The linear trace term is absorbed by a constant translation of $X$ by the identity. After a lapse rescaling the constraint per volume is

```math
\frac{\mathrm{tr}(X'^2)-(\mathrm{tr}\,X')^2/2}{K}
-K(R-2\Lambda)+\frac{\tau(P^2)}{2\kappa}
+\frac\kappa2 h^{ij}\tau(A_i A_j),\qquad
\kappa=\sqrt b,\quad K=-T/\sqrt b.
```

This is the same conditional Einstein kinetic and curvature relation, now with projective principal chiral matter. Choosing positive gravitational kinetic energy on trace-free variations requires $K>0$. Neither its magnitude nor $\kappa,\Lambda$ is fixed.

## 5. The frame and a physical distinction

* **One projective two-level field.** Its three traceless unit directions are equivalent under basis changes. It cannot supply four independent coordinates. A positive semidefinite traceless increment is zero. If arbitrary scalar representatives are allowed, every class has a positive representative. Neither prescription recovers the order cone $t\ge|\mathbf x|$ of a calibrated $tI+\mathbf x\cdot\boldsymbol\sigma$. A determinant potential is likewise undefined on a projective class.
* **A projective field with $d\ge3$.** The spare target directions allow four independent derivatives, but all traceless directions are no longer equivalent. The spectra of normalized diagonal lists proportional to $(1,-1,0,\ldots)$ and $(1,1,-2,0,\ldots)$ differ even in rank. The full target does not select one four-dimensional frame.
* **An internal reference.** The map $U\mapsto[U\oplus I_{d-2}]$ embeds $U(2)$ faithfully into $PU(d)$ for $d\ge3$, since a common scalar equality must fix the spectator. For $H=tI+\mathbf x\cdot\boldsymbol\sigma$ the pulled-back cost is
$$
\frac2d|\mathbf x|^2+\frac{2(d-2)}{d^2}t^2 .
$$
At $d=3$ the coefficient of the scalar velocity is one third of the coefficient of a unit traceless velocity. Thus an internal reference restores the coordinate without forcing the old metric calibration. If conjugate routes are also available, $[U\oplus\bar U\oplus1]$ in $PU(5)$ is faithful and recovers $4/5$ of the entire normalized two-level trace square. Specifying a preferred reference block or a determinant potential on a subgroup adds structure to the full calibration symmetry.

One consequence concerns the earlier homogeneous-isotropic field test. Suppose the matter pullback metric is $`u(t)\,dt^2+v(t)\gamma`$ for a three-dimensional positive spatial metric $\gamma$, as required when this is the only material source in the stated Einstein model. The projective two-level target has rank at most three, hence $uv=0$. On any interval with $v>0$, $u=0$ implies a time-independent field, so $v$ is constant. A positive constant component cannot end continuously inside a connected interval. Thus the model cannot have both an active time current and three independent spatial gradients in the same homogeneous-isotropic patch. For $d=3$ the subgroup above already allows the local map $[e^{i\alpha(t)}S(x)\oplus1]$ with $S$ the unit three-sphere identified with $SU(2)$. Its pullback has $u=2\dot\alpha^2/9$ and $v=2/3$ for the unit sphere metric. This is a rank comparison. It does not identify the observed cosmological source.

Run **python -B check.py** with NumPy. The replay checks the finite diagonal identities, a flag counterexample, noncommuting moments, the controlled loop, the relative reference metric and the constrained first-derivative span. The general cost theorem and the local differential-equation argument are written proofs.
