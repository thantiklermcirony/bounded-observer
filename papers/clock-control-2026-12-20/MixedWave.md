# Which way should light cross a tide?

[Calibrating matter](Reversal.md) · [Tidal measurement](FourWays.md) · [Exact checks](MixedWave.py) · [Output](MixedWave.txt)

Light sent straight towards a spherical source and straight back can agree with matter clocks even when light passing across the source splits into two different speeds. A comparison using only the radial path misses the effect exactly.

**[P] For the four-dimensional action below, if both photon polarizations have the matter characteristic speed on every admitted neutral Einstein vacuum, one event with nonzero Weyl curvature rules out the constant double-dual curvature coupling.** Three distinct oriented wave normals at that event suffice. With positive electric kinetic energy it even suffices to forbid any faster characteristic in those three directions. At finite precision the error bound improves from square root to linear in the speed tolerance when we go from three specified normals to five. Four fixed normals cannot guarantee that order of accuracy in the pointwise algebraic class.

These are tests on a specified operator. The assumed collision kinematics do not require electromagnetic signals to obey the matter speed limit. Section 5 derives that restriction under a separate hypothesis about mixed elastic meetings in the same tide. It does not select a metric equation, eliminate all possible mixed operators or establish what measurements nature permits.

## 1. A neutral vacuum separates the two fields

Use signature $(+---)$ and the cone established conditionally in [the recoil argument](Reversal.md). Set the matter speed limit to one, independently of the light being tested. Use the metric connection and

```math
 R^a{}_{bcd}=\partial_c\Gamma^a_{db}-\partial_d\Gamma^a_{cb}
 +\Gamma^a_{ce}\Gamma^e_{db}-\Gamma^a_{de}\Gamma^e_{cb},
 \qquad D^{abcd}=-\tfrac14\epsilon^{abef}\epsilon^{cdgh}R_{efgh}.
```

Here $\epsilon$ is the metric volume tensor. Take a local classical action with one Abelian potential, $F=dA$, and electromagnetic Lagrangian through quadratic order in the field

```math
 {\cal L}_{A}=-\tfrac Z4 F_{ab}F^{ab}
 +\tfrac{\beta}{8}D^{abcd}F_{ab}F_{cd}.
 \tag{1}
```

$Z>0$ is constant and $\beta/Z$ has units of squared length. The sign and normalization of $\beta$ refer to (1). A constant multiple of $F\wedge F$ is immaterial here. Higher smooth powers in $F$ without derivatives do not affect this test around zero. We exclude other terms contributing to the quadratic vector action and any further fields mixing linearly with this wave. The coupling is the one studied in [Horndeski's vector-tensor theory](https://doi.org/10.1103/PhysRevD.17.391). No general classification theorem about all actions is being assumed.

Take a patch with $F=0$ throughout, no currents and $R_{ab}=3K g_{ab}$. Such a patch must actually be allowed by the metric dynamics. On it

$$
 D_{abcd}=R_{abcd}=K(g_{ac}g_{bd}-g_{ad}g_{bc})+C_{abcd},
 \qquad Z_0=Z-\beta K ,
$$

where $C$ is Weyl curvature. This follows by contracting the two volume tensors, which gives the Riemann tensor minus the antisymmetrized Ricci terms plus $R(g_{ac}g_{bd}-g_{ad}g_{bc})/2$. The Ricci and scalar additions cancel on an Einstein patch.

**Why the coupled equations allow this test.** Write the metric and potential perturbations as $h,a$. Every term in (1) starts at order $a^2$. Varying the curvature, measure or metric factors costs another power of $h$. Thus the entire mixed Hessian at this background vanishes, including the derivative terms. The two principal blocks decouple before solving either system. A vector characteristic cannot be repaired by adding a metric amplitude. Conversely a pure gravitational mode is not counted as a second electromagnetic polarization. A zero of $F$ only at one point is insufficient for this argument. For charged backgrounds both fields generally have to be varied together, as in [Chen, De Felice and Tsujikawa](https://arxiv.org/abs/2404.09377).

The vector equation is $\nabla_a(Z F^{ab}-\beta D^{abcd}F_{cd}/2)=0$. The differential Bianchi identity gives $\nabla_aD^{abcd}=0$. Freeze coefficients at the event. For a wave covector with raised vector $k=(s,n)$ in an orthonormal matter frame, normalize the spatial wave number to one. Here $n$ is a spatial unit vector and $s$ is the phase speed in this homogeneous principal equation. The matrix on a raised potential amplitude is

$$
 M_{ab}=Z_0(k^2g_{ab}-k_a k_b)-\beta C_{acbd} k^c k^d .
$$

It kills $k$ by gauge symmetry. For $s>0$ choose temporal gauge. The spatial matrix $A=-M_{\rm spatial}$ determines all physical kernels because the omitted time equation follows by contraction with $k$. In three spatial components,

$$
 A_{ij}(s,n)= Z_0[(s^2-1)\delta_{ij}+n_i n_j]+\beta C_{icjd}k^c k^d . \tag{2}
$$

At $s=1$, two independent physical polarizations imply $`\mathrm{rank}\,A\le1`$. Equivalently the covariant $M$ has rank at most one, since in a basis containing $k$ the extra row and column vanish. This condition survives a change of frame and rescaling of the covector.

## 2. Three exact directions

Use the symmetric trace-free matrices $E,B$ of vacuum curvature, unrelated to the electromagnetic probe. With spatial alternating symbol $\varepsilon_{123}=1$, their definitions and reconstruction are

$$
 C_{0i0j}=E_{ij},\quad C_{ij0k}=\varepsilon_{ijm}B_{mk},\quad
 C_{ijkl}=-\varepsilon_{ijm}\varepsilon_{klo} E_{mo}.
$$

The curvature symmetries, cyclic identity and zero traces give these formulas. For example the last block is a symmetric matrix on spatial pairs, determined by its three-dimensional Ricci contraction. The first two matrices account for all ten independent components.

Take $\beta\ne0$. At $s=1$ the transverse two-by-two block of $A$ has trace zero. Its rank must be zero if the full rank is at most one. With this block zero, each off-diagonal entry between the transverse plane and $n$ also vanishes, since the corresponding principal minor is minus its square.

There is a weaker sufficient test. Let $W=Z_0 I+\beta E$ be positive definite in the measurement frame. This is the coefficient of $s^2$ in (2). If no characteristic has $s>1$ for this $n$, then $A(1,n)$ is positive semidefinite. Otherwise a negative eigenvalue must cross zero on the way to the positive definite large-$`s`$ matrix. The same transverse trace and minor arguments give rank at most one. This step uses the full second-order principal equation.

Any two distinct future null rays can be brought to opposite spatial directions $+e_1,-e_1$ by taking the time axis along their timelike sum and rescaling. Apply the rank conditions in that frame. For normal $h e_1$ with $h=\pm1$ the transverse diagonal and off-diagonal entries divided by $\beta$ are

$$
 E_{22}-E_{33}+2hB_{23},\qquad 2E_{23}+h(B_{33}-B_{22}).
$$

The two cross entries against the longitudinal vector $n$ are $h E_{21}+B_{31}$ and $h E_{31}-B_{21}$. Vanishing for both signs implies $E=\mathrm{diag}(2e,-e,-e)$ and $B=\mathrm{diag}(2b,-b,-b)$. For a third distinct normal rotate about axis 1 to write $n=(c,d,0)$ with $d\ne0$. In the transverse basis $(-d,c,0),e_3$ the first diagonal and crossed entries divided by $\beta$ are $3ed^2$ and $-3bd^2$. Hence $C=0$, a contradiction.

This is a direct frame version of the exceptional directions in [Balakin and Zayats, equations 56–57](https://arxiv.org/pdf/1710.08013#page=12). Their algebraically special directions explain why counting directions matters. In constant curvature $C=0$ the interaction changes only $Z_0$. The speeds then provide no bound on $\beta$ as long as the kinetic coefficient is regular.

## 3. One direction when the tide is known

In a static patch of the spherical vacuum take

```math
 ds^2=f\,dt^2-f^{-1}dr^2-r^2 d\Omega^2,\qquad
 f=1-2m/r+Kr^2,\qquad f>0 .
```

The sign on $K$ follows our curvature convention. A static orthonormal frame with radial axis 1 gives $B=0$ and $`E=\mathrm{diag}(2t_*,-t_*,-t_*)`$ with $`t_*=m/r^3`$. For example the full radial and transverse time curvatures are $-f''/2$ and $-f'/(2r)$. Define

```math
 x=\beta t_*/Z_0,\qquad a=1+2x,\qquad b=1-x.
```

Positive $W$ implies $Z_0>0$ by its trace and $`-1/2<x<1`$. Along a radial normal the diagonal entries of $A/Z_0$ are $as^2,b(s^2-1),b(s^2-1)$. Across the radial axis, for $n=e_2$, they are $as^2-b,bs^2,bs^2-a$. Thus

$$
 s_{\rm radial}^2=1\ \text{for both},\qquad
 s_1^2=b/a,\qquad s_3^2=a/b\ \text{for the crossing beam}.
$$

For $n=(c,d,0)$ the determinant of $A/Z_0$ is $ab^2s^2(s^2-c^2-d^2b/a)(s^2-c^2-d^2a/b)$, as direct substitution shows. The zero at $s=0$ lies outside this gauge reduction. For the Schwarzschild calculation compare [Beltrán Jiménez et al., equations 83–86](https://arxiv.org/pdf/1308.1867#page=15). The propagation split is known.

The radial directions prove sharpness of three for the exact unknown-background test. If a nonzero spherical tide is independently known, just one tangential direction suffices. The two positive speeds are reciprocal. Their geometric mean is precisely one for every allowed $x$. Measuring only that mean misses even a large effect. If a calibrated upper bound on both speeds is $`s_*\ge1`$, put $`\Delta=s_*^2-1`$. Then

```math
 -\frac{\Delta}{1+2s_*^2}\le x\le\frac{\Delta}{2+s_*^2}.
```

For example $x=1/10$ gives squared speeds $3/4,4/3$ across the radial axis with both radial readings still one.

## 4. Five directions with finite errors

**[P]** In one fixed measurement frame take the five oriented normals $+e_1,-e_1,+e_2,-e_2,+e_3$. Assume $W>0$ and no physical characteristic with speed exceeding $`s=s_*\ge1`$ in any of them. Thus $A(s,n)$ is positive semidefinite by the argument of section 2. Define $P=\beta E/Z_0$, $Q=\beta B/Z_0$, $`R_*=(s^2+1)/2`$. Then

```math
 \boxed{\max_{ij} \{ |P_{ij}|, |Q_{ij}|\}\le\frac{3(s^2-1)}{2s}.} \tag{3}
```

For cyclic $i,j,k$ take $n=h e_i$. The transverse block of $A/Z_0$ has half-trace $\alpha_i=\Delta(2-P_{ii})/2$. These numbers are nonnegative, sum to $3\Delta$ and are at most $3\Delta/2$ because $1+P_{ii}>0$. Its half-diagonal difference and crossed entry are

```math
 R_*(P_{jj}-P_{kk})+2hs Q_{jk},\qquad
 2R_* P_{jk}-hs(Q_{jj}-Q_{kk}).
```

Each has absolute value at most $\alpha_i$ by positivity. Both signs for $i=1,2$ separate the two terms in each expression with the same bounds. Thus the diagonal differences of $`R_*P`$ and $sQ$ on pairs 23 and 31 are bounded by $\alpha_1$ and $\alpha_2$, respectively. By the triangle inequality the remaining difference is bounded by $\alpha_1+\alpha_2$. Zero trace bounds every diagonal entry by $3\Delta/2$ in these scaled matrices. Off-diagonals 23 and 31 already have bounds $\alpha_i/2$. The last normal gives an upper bound $(\alpha_3+\alpha_1+\alpha_2)/2$ on both remaining off-diagonals. Now $`R_*\ge s`$ proves (3).

**What three can still bound.** If only $+e_1,-e_1,+e_2$ are available, the right side of (3) can be replaced by

$$
 \frac{3\Delta}{2s}+2\sqrt{\Delta}. \tag{4}
$$

For $\pm e_1$, positivity bounds each longitudinal cross entry in units of $Z_0$ by $s\sqrt{(1+P_{11})(2-P_{11})\Delta}\le 3s\sqrt{\Delta}/2$. Indeed the longitudinal diagonal is $s^2(1+P_{11})$ and the transverse diagonal is no larger than the transverse trace. The cross entries against the fixed axis $e_1$ are $s^2 P_{21}+hs Q_{31}$ and $s^2 P_{31}-hs Q_{21}$. Separate signs to bound $s|P_{21}|,s|P_{31}|,|Q_{31}|,|Q_{21}|$ by $3\sqrt{\Delta}/2$. The first two normals already control the 23 entries and diagonal differences as above. The third bounds the 31 diagonal differences of the scaled matrices by $\alpha_2+3s\sqrt{\Delta}$ since $`R_*\le s^2`$. Trace zero now bounds the scaled diagonals by $(\alpha_1+2\alpha_2+6s\sqrt{\Delta})/3$. Division by at least $s$ gives (4) for all components.

**Why four fixed normals lose linear sensitivity.** In the class of pointwise algebraic Weyl tensors, the two independent transverse entries at $s=1$ impose at most eight homogeneous linear conditions on ten components. For any four normals choose a nonzero solution and scale $(P,Q)=\eta(P_0,Q_0)$, with $\eta$ arbitrarily small. This is a pointwise argument allowing arbitrary local Weyl tensors. It does not require one exact spacetime to attain every tensor in a prescribed global solution class.

For each chosen normal the transverse block is $(s^2-1)I+\eta U(s)$ with a matrix polynomial of degree at most two satisfying $U(1)=0$. The longitudinal diagonal is $s^2(1+\eta p)$ for a fixed scalar $p$, and the cross column is $\eta s v(s)$ for an affine column $v$. Eliminate the positive longitudinal diagonal by subtracting $\eta^2 v v^t/(1+\eta p)$ from the transverse block. For $s\ge1$, $U(s)$ is bounded in norm by a constant times $s^2-1$, and $|v(s)|$ by a constant times $s$. Thus for small $|\eta|$ the reduced block is positive definite whenever $s^2-1>C\eta^2$ for a fixed sufficiently large $C$. Both physical positive roots persist. The reduced matrix polynomial is negative definite at zero and positive at large positive and negative $s$. Its determinant has degree four, with two crossings counted with multiplicity on each side. So every fixed four-normal test admits an order-$`|\eta|`$ tensor with at most order-$`\eta^2`$ positive speed excess on those normals.

For a concrete example take $P=0$, $Q_{12}=Q_{21}=\eta>0$ and all other entries zero. Along the first four normals the squared speeds are $1,1+\eta^2$. The fifth gives speeds $\sqrt{1+\eta^2}\pm\eta$. Opposite normals are distinct measurements. A two-way average need not supply either one-way bound.

## 5. Replacing the speed postulate with a collision test

**[P]** There is a second route to the exclusion. It asks whether the *same* reversal of material recoils extends to scattering events involving a weak light wave. It requires more access to collisions but does not require stipulating the speed of light. The following argument is local to a single event.

Use the centered energy and spatial momentum coordinates of [Reversal, section 4](Reversal.md), sheared and scaled to the matter frame above. Assume the wave label in a collision is its wave four-vector in common units. For each chosen reversal with material rest velocity $v$, suppose the assignment to a given wave label is independent of its partner, takes waves to nonzero-frequency characteristic waves in the **same fixed background**, and preserves the indicated mixed elastic balances. This is a physical symmetry of accessible labels with the tide held fixed. A passive coordinate change that also transforms the background would say nothing.

For an elastic meeting $P+k=P'+k'$ of one material species with a wave, the centered matter reversal acts by

$$
 L_v Y=2(1,v)\frac{Y^0-v\cdot\mathbf Y}{1-|v|^2}-Y .
$$

The species offset cancels. Therefore the new wave assignment $T_v$ satisfies $T_v(k)-T_v(k')=L_v(k-k')$. On a connected graph of such meetings this gives $T_v(k)=L_v k+b_v$. Neither a wave reversal formula nor invariance of polarization is assumed. Suppose five distinct positive multiples of a given wave $k$ are connected for each tested material reversal. The graph may depend on the setting.

Why is connectivity plausible kinematically? Any spacelike difference of wave labels can be paid for by changing a massive momentum. In a frame with purely spatial transfer, use equal energies and opposite spatial momenta of half that transfer. Locally on a smooth wave graph, spacelike tangent increments span the tangent space because the strict inequality $|d\omega|<|d\mathbf p|$ holds on an open set of directions. Small broken paths of such steps reach a neighbourhood. Choose a basis of strict directions, take sufficiently small signed steps in the corresponding spatial coordinates, and use continuity of the derivatives. This does not guarantee any scattering amplitude. Restricted angular or spectral access can disconnect the graph.

For a general unnormalized $k=(\omega,\mathbf p)$ replace 1 in $s^2-1$ in (2) by $|\mathbf p|^2$ and take $s=\omega,n=\mathbf p$. Then

$$
 \mathcal P(k)=\det A(k)/\omega^2
$$

is a homogeneous quartic polynomial, nonzero since $\mathcal P(1,0)=\det W>0$. Indeed in a basis aligned with nonzero $\mathbf p$ the longitudinal diagonal contains a factor $\omega^2$ and the two cross entries contain $\omega$. This divisibility extends to all $\mathbf p$ by polynomial identity. The five transformed waves require $\mathcal P(rL_v k+b_v)=0$ at five values of $r$. The coefficient of $r^4$ must therefore vanish. We have $\mathcal P(L_v k)=0$ without assuming that a wave of zero momentum exists.

**One reversal in a spherical tide.** If $x\ne0$ there is a faster tangential mode of speed $s>1$. Choose $v=-wn$ with $`0<w<1`$ opposite this normal. The reversed vector $L_v k$ is tangential in the opposite direction with speed

$$
 s'=\frac{s+u}{1+us},\qquad u=\frac{2w}{1+w^2}.
$$

It lies strictly between one and $s$. Neither allowed speed $s,1/s$ equals it. Thus this one reversal and the connected five scales of the faster wave are already incompatible with the coupling. For $x=3/19$ the faster speed is $5/4$. At $w=1/5$ the reversed value would be $85/77$. Reversing at the static frame alone gives no contradiction.

**An error test for one reversal.** Choose multipliers $1,\dots,5$. The fourth difference with coefficients $(1,-4,6,-4,1)$ removes the common shift from the leading coefficient and gives exactly $24\mathcal P(L_v k)$. Hence at least one of the five predicted outputs must have absolute polynomial residual at least $3|\mathcal P(L_v k)|/2$. For the example above each wave can be joined to a common wave at triple scale in the opposite direction, since $`|5(r-3)/4|<r+3`$ for all five. These are kinematically available spacelike transfers. With the characteristic polynomial divided by its coefficient of $\omega^4$ and unit initial spatial wave number, the residual is directly computable. If all five residuals are bounded by $\eta$ under a proposed model, reject the joint assignment when a lower bound on $|\mathcal P(L_v k)|$ exceeds $2\eta/3$. Include accumulated errors along the connecting paths, uncertainty in the polynomial and any loading or momentum calibration error. A derivative bound on the polynomial over each uncertainty box converts label errors to residual errors. Inaccessible meetings cannot be counted as passing this test.

**A finite set without knowing the tide.** It suffices to take the 165 velocities $v=h(i,j,l)$ with nonnegative integers $i+j+l\le8$ and $`0<h<1/8`$, with the five connected scales for each wave being tested. Multiply $\mathcal P(L_v k)$ by $(1-|v|^2)^4$. This gives a polynomial of total degree at most eight in three variables. Its zeros on this simplex grid force it to vanish identically. Expand in products of falling factorials of the three coordinates divided by $h$. Evaluation in increasing total degree gives a triangular matrix with nonzero diagonal.

For a non-null $k$ with nonzero frequency this is impossible. At $v=0$ the derivative of $L_v k$ in direction $d$ is $2(-d\cdot\mathbf p,\omega d)$, of rank three and tangent to a surface of constant matter norm. Scaling $L_v k$ supplies a fourth independent derivative since the norm is nonzero. The inverse function theorem and homogeneity would then make $\mathcal P$ zero on an open set. Thus every tested wave has matter-null momentum. For a regular two-polarization system this recovers the speed input in section 2 if the tests cover all propagating modes in the three normals. The 165 settings are a sufficient construction. No minimality or noise robustness for this interpolation is asserted.

## 6. A physical loss condition

**[H]** Determine the matter cone and a nonzero tidal component independently of the photon being tested. In a neutral spherical patch compare both linear polarizations tangentially, with the two radial modes as controls. In the model a simultaneous interval excluding one for either tangential speed rejects exact agreement with matter. Intervals inconsistent with reciprocity or the two radial unit speeds reject this restricted model and calibration. With unknown orientation use (3). A lower bound on the largest absolute entry among $E,B$ in that same frame converts (3) into an upper bound on $|\beta|/Z_0$. At a trial tolerance of one part per million above the matter speed, (3) gives less than $0.000003001$ for the normalized components, compared with less than $0.002832$ from (4). Those values illustrate sensitivity. No instrument precision is assumed. An upper bound on curvature alone cannot do so.

This requires resolving the wave normals, polarization modes and local characteristic speeds, with errors for matter calibration, finite wavelength, variation across the patch and background fields or media. Include direction uncertainty before using the bound at the stated normals. A pulse travel time along a general ray need not equal the inverse normal phase speed. The equations are meant as the complete classical principal law. A finite-frequency effective interaction does not determine the infinite-frequency signal front when other derivatives or new modes can enter.

[MixedWave.py](MixedWave.py) reconstructs two spherical metric jets, checks the double dual and characteristic matrices and tests the counts and bounds by exact arithmetic. [Results](MixedWave.txt) are model checks only. No speed or curvature has been measured here.
