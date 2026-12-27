# Can an interaction hide between the tested directions?

**Daniel John Murray · The Bounded Observer · R241 · Analytical theorem for review**

[Guide](README.md) · [Exact checks](smooth.py) · [Results](smooth.txt)

Imagine calibrating two signals while both travel straight across a measuring grid. Tilting the signals could expose a coupling that every straight run missed. Here is one way to pin down even that coupling. It takes a demanding extra observation. In this model, **two independent disturbances must stay exactly at light speed in every direction**, even as the grid and signals tilt relative to each other.

The result permits arbitrary joint dependence on all ten first-derivative contractions of the four fields. It needs two continuous derivatives. Even interactions with every Taylor coefficient zero at alignment are covered. The result also reveals a precise limit to extrapolation. The light-speed tests propagate a calibration in nine independent directions. A tenth variable needs calibration of its own.

**Sections 9–11 give the strongest version.** Calibration only on aligned, balanced crossings suffices. Undistorted opposite waves under changing transverse area can supply this calibration from a vacuum material law and a signal calibration at one strain. The simpler proof in sections 1–6 develops the tools needed for that result.

## 1 · Statement and physical cost

At one event use a Lorentzian metric of signature $+---$. Let $X$ be the two rows of material gradients and $S$ the two rows of signal gradients. A dot between covectors means a spacetime contraction. Write the Gram matrix in blocks

```math
 G=\begin{pmatrix}-M&J\\J^{\mathsf T}&C\end{pmatrix},
 \qquad M_{ij}=-X_i\cdot X_j,\quad
 J_{is}=X_i\cdot S_s,\quad C_{rs}=S_r\cdot S_s .
```

Take an open domain $\Omega$ in these ten real coordinates on which $M>0$, $G$ has one positive and three negative eigenvalues and $`y=T-\mathrm{tr}\,C>0`$. The gradients are independent. Fix calibrated constants $a,T>0$ and set

```math
 x=\det M,\qquad h=\frac yx,\qquad
 L_0=-\frac a2\,\mathrm{tr}\,M-\sqrt{Txy}.
```

Here $h$ is a ratio of two invariants. The letter has a different meaning in the earlier wave calculation. Signal and material units are fixed throughout.

**Theorem.** Let $L(M,C,J)$ be any real $C^2$ function on $\Omega$. Assume both of the following.

1. On a relatively open set $A$ of the aligned locus $J=0$ in $\Omega$, the value and first derivatives of $L$ agree with those of $L_0$. Equality of values on this set already fixes the $M,C$ derivatives. The additional data are the four derivatives $\partial L/\partial J_{is}$, which must vanish there.
2. At each state in $\Omega$, for each nonzero metric-null covector $k$, form the Hessian with respect to the four real amplitudes $(r,v)$ at zero under $X_i\mapsto X_i+r_i k$, $S_s\mapsto S_s+v_s k$. This is the matter principal symbol on that covector. Require its rank to be **at most two**.

Then $L=L_0$ on every connected component of every level of $h$ in $\Omega$ that meets $A$. In particular there is an open neighborhood of $A$ in the full ten variables where equality holds. The second derivatives on $A$ need no separate calibration. Rank alone suffices in assumption 2. No additional sign, analyticity or internal rotation symmetry of $L$ is needed.

Assumption 1 includes the cost of selecting the aligned response and specifying the material. A single family of exactly balanced pulses at $`\mathrm{tr}\,C=0`$ has too few degrees of freedom for this hypothesis. The mixed derivatives can come from reversal symmetry $L(M,C,-J)=L(M,C,J)$ or from aligned stress data. Indeed the response to a variation of the inverse metric is a linear combination of symmetric products of the four gradients. These form a basis of symmetric tensors at full rank. With the value known, the stress determines all ten first derivatives. If the mixed data are omitted, adding a constant linear functional of $J$ is invisible to both the principal-symbol test and the aligned values.

Assumption 2 is a continuum of exact tests. The speed interpretation needs regular evolution in the tested range. A bound saying all disturbances travel at or below light speed allows fewer than two exactly light-speed polarizations. The theorem itself is algebraic in the principal symbol. It neither ensures stability of every state in $\Omega$ nor constructs apparatus that can prepare every state.

## 2 · The null directions of the reference law

Fix the gradients and $k$. Put

```math
 p_i=-X_i\cdot k,\qquad \Gamma_s=S_s\cdot k,\qquad
 P=p^{\mathsf T}M^{-1}p,\quad
 s=p^{\mathsf T}M^{-1}r,\quad R=r^{\mathsf T}M^{-1}r,\quad
 w=\Gamma\cdot v .
```

Component dot products such as $w$ use the calibrated signal coordinates. A scalar parameter multiplying $(r,v)$ changes $M,C,J$ affinely since $k^2=0$. The derivatives are

```math
 \dot M=rp^{\mathsf T}+pr^{\mathsf T},\quad
 \dot C=v\Gamma^{\mathsf T}+\Gamma v^{\mathsf T},\quad
 \dot J=r\Gamma^{\mathsf T}-pv^{\mathsf T}.
```

Expanding the two by two determinant gives $\dot x=2xs$, $\ddot x=-2x(PR-s^2)$ and $\dot y=-2w$. Consequently the reference null form is

```math
 \mathcal P_0=B\left[PR-s^2+(s+w/y)^2\right],\qquad B=\sqrt{Txy}.
```

For $p\ne0$ this is positive semidefinite of rank two. Its two-dimensional kernel has the following parametrization by an arbitrary signal vector $c$,

```math
 r=\lambda p,\qquad v=\lambda\Gamma-c,\qquad
 \lambda=\frac{\Gamma\cdot c}{|\Gamma|^2+yP}.
```

Thus the change of the mixed matrix is exactly $\dot J=pc^{\mathsf T}$. Along that straight gradient line the null contractions $p,\Gamma$ stay fixed, and

```math
 M(t)=M+2t\lambda pp^{\mathsf T},\qquad
 x(t)=x(1+2t\lambda P),\qquad y(t)=y(1+2t\lambda P).
```

The inverse matrix identity gives $P(t)=P/(1+2t\lambda P)$. Both $\lambda$ and $h$ are constant throughout the segment in $\Omega$. These lines are reversible by negating the parameter. The reference Lagrangian is affine along each line.

## 3 · Aligned calibration fixes even the second derivatives

Write $F=L-L_0$. Since $F$ and its first derivatives vanish on the relatively open aligned set, its Hessian there has only the $J,J$ block $H$. For this calculation take $M=I$ by a fixed change of label basis at the chosen point. This transforms the unknown bilinear form $H$ and the overall positive factor $B$. The linear material term still has zero null Hessian. Normalize $|p|=1$ and let $q$ be a perpendicular unit vector. At alignment $C$ has eigenvalues $E,-Z$ with $E,Z>0$. For every direction of $p$ the allowed $\Gamma$ in a signal eigenbasis satisfy

$$
 \Gamma_1^2/E-\Gamma_2^2/Z=1.
$$

The whole hyperbola is available because the gradients span the spacetime cotangent space. This fact is used only in this section.

For general amplitudes write $r=\alpha p+\mu q$ and $v=\alpha\Gamma-c$. The reference form becomes

$$
 B\mu^2+B\left[(1+|\Gamma|^2/y)\alpha-(\Gamma\cdot c)/y\right]^2.
$$

The correction depends only on $\dot J=pc^{\mathsf T}+\mu q\Gamma^{\mathsf T}$. After isolating the square in $\alpha$, the remaining quadratic form in $(c,\mu)$ has rank at most one,

$$
 H[pc^{\mathsf T}+\mu q\Gamma^{\mathsf T},pc^{\mathsf T}+\mu q\Gamma^{\mathsf T}]
 +B\mu^2 .
$$

In particular $H[pc^{\mathsf T},pc^{\mathsf T}]$ is either zero or $\sigma_p(a_p\cdot c)^2$ for sign $\sigma_p=\pm1$. Suppose it is nonzero. The cross term $H[pc^{\mathsf T},q\Gamma^{\mathsf T}]$ must vanish for $c$ perpendicular to $a_p$, by rank one. The allowed $\Gamma$ span the plane, so this holds for all second arguments of the form $qd^{\mathsf T}$. Interchanging $p,q$ gives the corresponding restriction in $d$. If the diagonal on $q$ were zero the cross term would vanish by rank at most one, leaving two nonzero diagonal blocks in the original order, a contradiction. Otherwise the cross term has the form $\beta(a_p\cdot c)(a_q\cdot\Gamma)$ for a fixed scalar $\beta$. A vanishing minor now gives

$$
 \sigma_p B=(\beta^2-\sigma_p\sigma_q)(a_q\cdot\Gamma)^2 .
$$

No square of a linear functional can be a positive constant on the hyperbola. For example, in scaled coordinates $(1,0),(5/4,3/4),(5/4,-3/4)$ equality of the last two squared values forces one coefficient to vanish, and equality with the first then forces both to vanish. This contradicts $B>0$.

All the diagonals on $pc^{\mathsf T}$ therefore vanish. The cross terms vanish as well by the rank condition and the spanning property. Using two perpendicular row directions and polarizing within each row gives $H=0$. This proves full second-order agreement at alignment.

## 4 · Why a null direction carries a value along a straight line

We need a consequence of a rank condition on a Hessian. Fix $k$ and vary the four amplitudes in assumption 2. Let $\phi$ be the restriction of $L$ to those amplitudes. It has Hessian of rank at most two throughout the open set of amplitudes whose Gram matrices lie in $\Omega$. At a point of rank two, choose linear coordinates $(u,t)$ with two entries each such that $\phi_{uu}$ is invertible.

Locally solve $\xi=\phi_u(u,t)$ for $u$ and form $K(\xi,t)=\xi\cdot u-\phi(u,t)$. This is $C^2$ since $K_\xi=u$ and $K_t=-\phi_t$. Block elimination gives

$$
 K_{tt}=-\phi_{tt}+\phi_{tu}\phi_{uu}^{-1}\phi_{ut}=0,\qquad
 K_{\xi\xi}=\phi_{uu}^{-1}.
$$

Thus $K=A(\xi)+b(\xi)\cdot t$ locally. Both coefficients are $C^2$ by taking values at fixed $t$. For fixed $\xi$, the graph $u=K_\xi$ is an affine plane, and the full gradient $(\phi_u,\phi_t)=(\xi,-b(\xi))$ is constant on it. Its tangent space equals the initial Hessian kernel. In particular $\phi$ is affine on every straight line through that point tangent to the kernel.

This conclusion extends through any finite such segment that stays in the amplitude domain. On the connected interval where the block stays invertible the local affine pieces continue one another. The inverse block $K_{\xi\xi}$ is itself affine along the line by the formula for $K$. At a finite proposed first failure it has a finite limit, and so does $\phi_{uu}$ by continuity. Their product still equals the identity, preventing failure. This argument allows the rank to be smaller elsewhere.

At a state of full second-order agreement, section 2 therefore prescribes exact straight lines of equal values for the two laws whenever $p\ne0$. The argument establishes equality of values along the line. Equality of all ambient derivatives at its endpoint needs a separate step.

## 5 · Two tilts open a neighborhood in ten dimensions

Fix any point of $A$ and work locally around it. At a target state near the point with $J$ of rank one write $J=pc^{\mathsf T}$ with $|p|=1$. We can always choose a null $k$ with the prescribed $-X\cdot k=p$. Its part in the span of the two material gradients is $`\sum_i (M^{-1}p)_i X_i`$. Add a timelike covector of squared norm $P$ orthogonal to that span. Choose it by smoothly projecting and rescaling a fixed timelike covector in a local gradient frame. Local frames exist since the map from independent gradients to their Gram matrix is a submersion. In matrix notation for the four rows $D$, a desired symmetric variation $\delta G$ is realized by $`\delta D=\tfrac12\delta G\,G^{-1}D`$.

Follow the reference line of section 2 backwards one unit from the target. The new $J$ is zero. Since $`\|c\|=\|J\|_F`$ is small and $|p|=1$ ranges over a compact circle, the chosen covector is bounded locally, $yP$ stays away from zero and the whole segment is uniformly short in state space. Its aligned endpoint lies in $A$ after shrinking the neighborhood. Reversibility and sections 3–4 give equality at the target. This works for every nearby rank-one $J$.

To repeat the argument we recover the derivatives at these new states. By orthogonal coordinate changes write $J=\mathrm{diag}(d,0)$ with $d\ne0$. The function $g=\det J$ has nonzero differential here. Since $F$ vanishes on the local hypersurface $g=0$, its differential is $`\mathrm dF=\rho\,\mathrm dg`$ there, and on any two tangent vectors its Hessian equals $\rho$ times the Hessian of $g$. This follows by differentiating tangentially on the hypersurface.

Choose a null probe with $p=e_2$ and $\Gamma_2\ne0$. For this probe the Hessian of the competing law in amplitudes is positive semidefinite sufficiently near alignment. To see both facts, take two independent unit timelike vectors in the material complement, rescale to squared norm $P$ and allow either sign. At least one choice gives $\Gamma_2\ne0$ since $S_2$ lies outside the material span. The probes can all be taken uniformly bounded as the target varies near the aligned point, even when the coordinate rotations vary. On pure rod amplitudes the reference form is $BPR$, uniformly positive definite for $|p|=1$. This persists for the other law by continuity and equality of Hessians at the aligned point. Rank at most two then forces the whole amplitude form to be positive semidefinite.

Take the reference kernel vector with $c=e_1$, inducing $\dot J=pe_1^{\mathsf T}$. This is tangent to $g=0$ and its determinant second derivative vanishes. Its full diagonal entry therefore also vanishes for the competing form. In a positive semidefinite form such a vector pairs to zero with every vector. Pair with a pure rod amplitude $r=e_1,v=0$ giving $\dot J'=e_1\Gamma^{\mathsf T}$, also tangent. The difference of the two cross entries is

```math
 \rho\, D^2g[pe_1^{\mathsf T},e_1\Gamma^{\mathsf T}]
 =-\rho\,p_2\Gamma_2=0 .
```

It follows that $\rho=0$ at every nearby rank-one point. Differentiating the vanishing ambient differential along the hypersurface shows that the only possible Hessian difference is $`\nu\,\mathrm dg\otimes\mathrm dg`$. But on the reference kernel vector with $c=e_2$ one has $\mathrm dg[pe_2^{\mathsf T}]=d p_2\ne0$. Adding a nonzero multiple of a squared functional that acts on the kernel of a rank-two form raises its rank to three. This follows by taking that kernel vector and two independent complementary directions adjusted to annul the functional. Hence $\nu=0$.

Full second-order agreement is now available at every nearby mixed matrix of rank at most one. For an arbitrary sufficiently small $J$ subtract one row $e_1 c^{\mathsf T}$ by the same backward step. The remainder has rank at most one. As above the segment and intermediate endpoint fit inside the previous neighborhood after a further shrinking. Reversing the step proves equality on an open neighborhood of the original aligned point. Two independent row changes have covered all four mixed entries.

## 6 · Exactly how far equality propagates

Where equality holds on an open neighborhood it also holds on an open neighborhood after any finite reference segment within $\Omega$ with $p\ne0$. Indeed lift the starting neighborhood to the space of independent gradients, fix $k,c$ and apply section 4 at every nearby starting point. The whole segment stays in the open domain for sufficiently close starting points by compactness. The endpoint map is a local diffeomorphism since it has the inverse obtained by reversing the parameter. Its projection to Gram matrices is open by the submersion in section 5. This propagates an open neighborhood, so the argument can be repeated.

Here is the dimension count behind the global result. At any state the velocities of section 2 span all nine tangent directions to $h=\mathrm{constant}$. To see this, let a linear functional on variations of $(M,C,J)$ be represented by symmetric matrices $A_1,A_2$ and an unrestricted matrix $N$, using entrywise inner products. Suppose it annihilates all those velocities. Substituting the formulas yields

$$
 2\lambda(p^{\mathsf T}A_1 p+\Gamma^{\mathsf T}A_2\Gamma)
 +c\cdot(N^{\mathsf T}p-2A_2\Gamma)=0 .
$$

Choose $c$ perpendicular to $\Gamma$ so $\lambda=0$. The homogeneous quadratic polynomial

$$
 \det[\Gamma,\ N^{\mathsf T}p-2A_2\Gamma]
$$

vanishes on the nondegenerate null cone $z^{\mathsf T}G^{-1}z=0$, with $z=(-p,\Gamma)$. Every null $z$ comes from a null $k$ by independence of the gradients. Directions with $p=0$ are included by continuity. Any quadratic vanishing on this cone is a scalar multiple of its defining quadratic. To check this, transform to Lorentz coordinates and evaluate at $(1,n)$ and $(1,-n)$ for every spatial unit $n$. The mixed time terms vanish and the spatial quadratic is constant on the sphere, proving proportionality.

The displayed polynomial has no pure $p$ terms. The restriction of the defining quadratic to the $p$ plane cannot vanish identically. In a metric with just one time direction two mutually orthogonal null vectors must be proportional by equality in the spatial dot-product inequality. A two-dimensional totally null plane is therefore impossible. The multiplier is zero. Varying $p,\Gamma$ independently in the resulting polynomial identity gives $N=0$ and $A_2=\beta I$.

The annihilation condition reduces to $2\lambda p^{\mathsf T}(A_1-\beta y M^{-1})p=0$. Any $p\ne0$ is attainable with $\Gamma\ne0$ by varying the timelike part of $k$ as in section 5. Choose $c=\Gamma$. It follows that $A_1=\beta yM^{-1}$. The only annihilators are thus multiples of $\mathrm dh$, establishing the dimension count.

Partition a level of $h$ into classes reachable by finitely many reversible segments, permitting a new null direction at each step. At any point pick nine velocities spanning the tangent space. Compose the corresponding nine short motions with independent times, using fixed covectors in a gradient frame. At zero times the projected derivative has rank nine. The inverse function theorem within the level gives an open neighborhood in that class. Thus every class is open in the level, and each connected component is one class. Section 5 and open propagation prove the theorem.

In the whole algebraic domain of section 1 every level is connected. At fixed $h$ one may choose arbitrary $M>0$ and $J$. The matrix $`C_*=C+J^{\mathsf T}M^{-1}J`$ must have one eigenvalue of each sign by block elimination. Its trace $\tau=T-h\det M+\mathrm{tr}(J^{\mathsf T}M^{-1}J)$ is already fixed. It has the form

```math
 C_*=\tfrac{\tau}{2}I+\rho
 \begin{pmatrix}\cos\theta&\sin\theta\\ \sin\theta&-\cos\theta\end{pmatrix},
 \qquad \rho>|\tau|/2 .
```

These parameters give a connected set. An experimental or stability restriction may cut a level into pieces. The theorem then uses the actual components in the tested domain. A singular Gram matrix can inherit values by continuity at an accessible boundary. No propagation through such a boundary has been used.

## 7 · Why nine directions are the limit

For any twice continuously differentiable function $f$ consider

```math
 L_f=-\frac a2\,\mathrm{tr}\,M+x f(h).
```

The principal form on null covectors is

$$
 -2x(f-hf')(PR-s^2)+\frac{f''}x(\dot y-h\dot x)^2 .
$$

Both terms are multiples of individual squares in two material dimensions. The rank is always at most two. The reference law has $f(h)=-\sqrt{Th}$. Fix a level $h_0>0$ and, in fixed calibrated units, add

```math
 \epsilon\begin{cases}
 0 & h\le h_0,\\
 (h-h_0)^2\exp[-1/(h-h_0)] & h>h_0
 \end{cases}
 \qquad(\epsilon>0).
```

This smooth change leaves every derivative on $h\le h_0$ intact. For $t=h-h_0>0$ the added shape $b=t^2e^{-1/t}$ has $b'=(2t+1)e^{-1/t}$, $b''=(2+2/t+1/t^2)e^{-1/t}>0$ and $b-hb'<0$. Thus $f''>0$ and $f-hf'<0$ still hold, giving nonnegative null form and exactly two null kernel directions for $p\ne0$. Even if the tested lower levels are known perfectly, neither the rank count nor its sign selects the law above them. Where strict time and spatial energy margins hold, small changes preserve those margins locally by continuity.

One way to change levels is to vary the calibrated transverse material area at fixed signal bias. Another is to change the signal bias at fixed area. The identification of these two controls in the ratio $`(T-\mathrm{tr}\,C)/\det M`$ is the reason this extra calibration is meaningful. A finite observer still needs an independent reason or measurement for the two light-speed modes. This result concerns the specified local first-derivative action. Additional fields, higher derivatives and quantum evolution require their own tests.

## 8 · Checks and scope

Run [smooth.py](smooth.py) with ordinary Python 3.12. It uses exact rational arithmetic. The checks test the ten aligned Hessian coefficients, two successive null tilts, the mixed determinant at rank one and the nine-dimensional span at three different states. Each of 54 sampled steps also checks reversibility, invariance of $h$ and an affine inverse-block identity. Further checks test the rejected Hessian and the boost derivative in sections 9–10. [The transcript](smooth.txt) records the results. These are diagnostics of the analytical argument. No machine proof of the full continuation theorem or physical measurement is claimed.

## 9 · Stronger result from balanced crossings alone

The preceding proof used an open range of aligned biases. That range can be removed. The algebra is longer, so here is the stronger statement with its own argument.

**Balanced calibration theorem.** In assumption 1 replace $A$ by a relatively open set of $`J=0,\ \mathrm{tr}\,C=0`$ in $\Omega$. Still require agreement of the value and all first derivatives there, including the derivative in the trace direction. Keep assumption 2 unchanged. The same conclusion holds. Thus no independent aligned measurements at nonzero trace are required if the two exact light-speed modes are supplied on the whole test domain. This exchanges one substantial premise for another.

### Second derivatives at a balanced point

Use the local coordinates of section 3, now with $C=\mathrm{diag}(E,-E)$ and $E>0$. Let $g=|\Gamma|^2$ and let $U$ denote the quarter turn in the signal plane. We have $g\ge E$ and $\Gamma^{\mathsf T}C^{-1}\Gamma=1$. The Hessian of the difference $F$ at calibration acts only on the five normal variations $`z=\mathrm{tr}\,\dot C/2`$ and $\dot J$. Write it as

```math
 \kappa z^2+2z\,\ell(\dot J)+H[\dot J,\dot J].
```

Use perpendicular unit row vectors $p,q$ and the substitutions of section 3. The equality $z=\Gamma\cdot v=\alpha g-\Gamma\cdot c$ lets us use $(c,\mu,z)$ as four independent coordinates. Set $u=\Gamma/g$ and $d=1/g+1/y$. In these coordinates the total null form becomes

```math
 B\mu^2+B(u\cdot c+d z)^2+\kappa z^2+2z\,\ell(\dot J)+H[\dot J,\dot J],
 \qquad \dot J=pc^{\mathsf T}+\mu q\Gamma^{\mathsf T}.
```

Define symmetric matrices $H_p,H_q$ and a matrix $D$ by

```math
 H[pc^{\mathsf T},pc^{\mathsf T}]=c^{\mathsf T}H_p c,\qquad
 H[pc^{\mathsf T},q b^{\mathsf T}]=c^{\mathsf T}D b ,
```

with the same diagonal convention for $q$. At $z=0$ the three by three block is

```math
 W=\begin{pmatrix}
 H_p+Buu^{\mathsf T}&D\Gamma\\
 \Gamma^{\mathsf T}D^{\mathsf T}&B+\Gamma^{\mathsf T}H_q\Gamma
 \end{pmatrix}.
```

It has a nonzero kernel vector of the form $`(t\,U\Gamma,\mu)`$. Indeed if its rank is at most one, the kernel has dimension at least two so it intersects this plane. If it has rank two the cross column with $z$ must belong to its image by the rank bound on the whole matrix. Simultaneously reversing $p,q$ with the same $\Gamma$ leaves $W$ unchanged and reverses the contribution of $\ell$ to that column. Averaging the two columns shows that $(Bd u,0)$ is in the image. Thus the kernel is orthogonal to $(u,0)$ as required. Put $\xi=U\Gamma$. The kernel equations are

```math
 t H_p\xi+\mu D\Gamma=0,\qquad
 t\,\xi^{\mathsf T}D\Gamma+\mu(B+\Gamma^{\mathsf T}H_q\Gamma)=0 .
```

We handle all possible ranks of $H_p$.

**If $H_p$ is invertible for some $p$.** Then both $H_p,H_q$ are invertible for an open dense set of directions. Their determinants are trigonometric polynomials in the angle and neither is identically zero. For such a pair the first kernel equation forces $\mu\ne0$ and $D\Gamma$ parallel to $H_p U\Gamma$ for every allowed $\Gamma$. A linear map with a continuum of distinct eigendirections in a plane is scalar. Thus $D=\gamma H_p U$ for some real $\gamma$. Substituting in the second equation yields

$$
 B C^{-1}+H_q=\gamma^2 U^{\mathsf T}H_p U .
$$

Here we used $\Gamma^{\mathsf T}C^{-1}\Gamma=1$ and the fact that a homogeneous quadratic vanishing on a continuum of directions vanishes identically. Interchanging $p,q$ also gives $D^{\mathsf T}=\gamma' H_q U$.

If $\gamma=0$ then $D=0$, and the displayed identity and its swapped version give $H_p=H_q=-B C^{-1}$. Otherwise $H_q$ is proportional to $U^{\mathsf T}H_p U$ by the two formulas for $D$. Hence $C^{-1}$ is also proportional to that matrix. As $U^{\mathsf T}C^{-1}U=-C^{-1}$, we obtain $H_p$ proportional to $C^{-1}$ in either case. By continuity this holds for every $p$.

Differentiate $H_p$ while turning the unit row vector $p$ towards $q$. The derivative $D+D^{\mathsf T}$ must be proportional to $C^{-1}$. But $D=\gamma H_p U$ is symmetric and off diagonal in the chosen signal eigenbasis. It follows that $D=0$ and $H_p=H_q=-B C^{-1}$ for the dense set of pairs, hence for all pairs.

This last candidate fails. For $g>E$ the $c$ block $B(uu^{\mathsf T}-C^{-1})$ is invertible, since $\zeta=u^{\mathsf T}Cu=E^2/g^2<1$. The $\mu$ row of $W$ is zero. Thus the cross entry with $z$ in that row must vanish, giving $\ell(q\Gamma^{\mathsf T})=0$ for all such $\Gamma$ and all $q$. Hence $\ell=0$. Eliminating the $c$ block in the full rank test now requires

$$
 \kappa=-\frac{B d^2}{1-\zeta} .
$$

Indeed $u^{\mathsf T}(uu^{\mathsf T}-C^{-1})^{-1}u=-\zeta/(1-\zeta)$. The right side is unbounded as $g$ decreases to $E$, contradicting the fixed finite Hessian. This case is impossible even without assuming positivity.

**If $H_p$ is always singular and sometimes nonzero.** Choose perpendicular $p,q$ with both matrices of rank one. These pairs again form an open dense set. Write $H_p=\sigma_p a_p a_p^{\mathsf T}$, and likewise for $q$. For generic allowed $\Gamma$ we have $H_p\xi\ne0$, so $\mu\ne0$ and $D\Gamma$ belongs to the span of $a_p$. Swapping $p,q$ gives the other restriction and $D=\beta a_p a_q^{\mathsf T}$. The two kernel equations imply

$$
 \sigma_p B=(\beta^2-\sigma_p\sigma_q)(a_q\cdot\Gamma)^2,
$$

again impossible by section 3.

**The remaining case is $H_p=0$ for every $p$.** Polarizing in the row direction gives $D+D^{\mathsf T}=0$. The kernel equations imply $\xi^{\mathsf T}D\Gamma=0$. Indeed if $D\Gamma\ne0$ then $\mu=0$ and $t\ne0$. As a skew matrix in two dimensions maps $\Gamma$ perpendicular to itself, $D=0$. This proves $H=0$. Now $W$ has rank two and its image in the first two entries is the span of $\Gamma$. The cross column forces the coefficient vector of $c\mapsto\ell(pc^{\mathsf T})$ to be parallel to every allowed $\Gamma$. Hence $\ell=0$. The reference squares already have rank two with $z$ free on their kernel, so $\kappa=0$. This gives full agreement of second derivatives on the balanced calibration set.

## 10 · From a balanced crossing to an open set

We must still reach an open part of the rank-one hypersurface in section 5. The backward step now has to satisfy an extra equation, $`\mathrm{tr}\,C_{\rm start}=0`$. The missing control is the longitudinal direction of the null probe.

Start at the chosen balanced point in a local orthonormal coframe,

```math
 X=(dx^1,dx^2),\qquad S=(\sqrt E\,dt,\sqrt E\,dz).
```

Use $k_0=dt+dx^1$ and $c=\epsilon e_2$ with $\epsilon>0$ small. Then $p=e_1$, $\Gamma=(\sqrt E,0)$ and $\lambda=0$. Moving one unit gives a target with $J=\epsilon e_1e_2^{\mathsf T}$ and $`S_2=\sqrt E\,dz-\epsilon k_0`$. All other gradients are unchanged.

At this target take the family

```math
 k_\theta=\cosh\theta\,dt+dx^1+\sinh\theta\,dz .
```

It keeps $p=e_1$ fixed. The second component of $\Gamma$ is $-\sqrt E\sinh\theta-\epsilon(\cosh\theta-1)$. In the backward construction of section 5 the trace at the starting point is

```math
 \mathrm{tr}\,C_{\rm start}=T-y+2\lambda yP,\qquad
 \left.\frac{\partial\lambda}{\partial\theta}\right|_0
 =-\frac{\epsilon\sqrt E}{E+T}\ne0 .
```

Here $y,P$ refer to the target and are independent of $\theta$. At $\theta=0$ the starting trace vanishes. For nearby rank-one targets choose $J=pc^{\mathsf T}$ smoothly with unit $p$ by normalizing its second column. Use a smooth local gradient frame and a smooth orthonormal pair in the material complement to vary the timelike part of $k$ by the same boost with norm $\sqrt P$. The implicit function theorem supplies a nearby $\theta$ making the starting trace zero. The starting $J$ is already zero by construction. Shrink the neighborhood to keep the starts in the relatively open calibration set and the segments in $\Omega$.

Section 4 now gives agreement on an open part of the rank-one hypersurface around the target. With $\epsilon$ small, the tangent and Hessian arguments of section 5 apply there by continuity from the initial calibrated point. This supplies full second-order agreement on that patch. To reach a ten-dimensional neighborhood of the target, reverse a small step subtracting just the second row of a nearby $J$. That row vanishes at the target. The remainder therefore lies on the rank-one patch for sufficiently close states. The forward step from it carries equal values throughout the neighborhood.

The original balanced point lies on the same reversible segment as this open neighborhood. Section 6 propagates equality back to an open neighborhood of the original point and throughout its connected $h$ level. Repeating for every calibrated point proves the stronger theorem. It is an analytical result. It assumes access to the calibrated crossing stresses and exact polarization count across an open range of preparations. Neither a finite measurement nor observation under bounded resources implies these premises.

## 11 · A way to supply the calibration with waves

There is a more physical sufficient set of inputs to section 9. Keep the vacuum material law on an open connected range of transverse strains,

```math
 L(M,0,0)=-\frac a2\mathrm{tr}\,M-T\sqrt{\det M}.
```

Suppose the first derivatives in $C,J$ extend continuously to that vacuum and the action extends differentiably there. At just **one** such strain calibrate $L_C=b I/2$ and $L_J=0$, where $b=\sqrt{\det M}$ and the derivatives use the entrywise pairing. The following transmission premise can supply all the other first derivatives on the balanced locus.

Use fixed test metrics

```math
 ds^2=du\,dv-\gamma_{ij}(u,v)\,dx^i dx^j,\quad X_i=dx^i,\quad M=\gamma^{-1}.
```

Here $X_i$ denotes the gradient of the corresponding material label as before. Require both material and signal equations to hold for arbitrary profiles

```math
 S=p(u)e_1\,du+r(v)e_2\,dv
```

on each calibrated orthonormal signal pair, allowing arbitrary local first derivatives of $\gamma$ through the tested strains. In this section $p,r$ are scalar amplitudes. Require a connected range of opposite-wave products down to zero and freedom to vary $p',r'$ independently at nonzero slopes. These are prescribed-background constitutive tests. They are stronger than the existence of a particular self-gravitating solution.

At these states $J=0$, $C=m(e_1e_2^{\mathsf T}+e_2e_1^{\mathsf T})$ and $m=2pr$. Put $K=L_C$ or $K=L_J$. In the signal equations the gradient current is $2L_C S+L_J^{\mathsf T}X$. In the material equations it is $-2L_M X+L_J S$, with spacetime indices raised for the divergence. Every current term along $X$ has only transverse components and zero transverse divergence. The metric volume factor is proportional to $1/b$. Up to constant factors both sets of equations reduce to

$$
 \partial_u[r(K/b)e_2]+\partial_v[p(K/b)e_1]=0 .
$$

At fixed $M$ the independent profile derivatives force the derivatives with respect to $m$ of both columns of $K/b$ to vanish. At fixed $p,r$ the independent derivatives of $M$ in $u,v$ force the same independence of strain. Thus $L_C=b I/2$ and $L_J=0$ along each tested ray by continuity to the common vacuum. Rotating the orthogonal signal pair covers all traceless signal matrices in range. Integrating $L_C$ along a traceless ray leaves the value equal to the vacuum material law. Varying $M$ then gives $L_M$ there too.

This supplies precisely the balanced first derivatives of section 9. In particular the factor $b$ multiplying the signal kinetic response now follows from transmission under changing area. The material energy, the metric test family, two calibrated channels and the exact light-mode count are still inputs. The metric tests hold the geometry externally fixed while varying the matter fields. They make no assertion that arbitrary transverse metrics solve the coupled Einstein equations.
