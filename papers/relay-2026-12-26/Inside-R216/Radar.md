# Four moving sites can predict the clock comparison

**Daniel John Murray · The Bounded Observer · R216 · Analytical draft for review**

[Guide](README.md) · [Travelling states](Motion.md) · [Allowed phase ratios](Band.md)

Can a laboratory test how its clocks should change with motion without presuming a ruler, a preferred rest frame or a time dilation law? In the two-field model a tetrahedron of recording sites can do this. A comparison of transit times predicts how the *whole interval* of allowed squared phase ratios changes. The speed of either signal, the shape of the tetrahedron and the rate of its clocks may all be unknown.

The calculation assumes that the laboratory can place comoving samplers, prepare weak localized disturbances, compare phase records, distinguish the two fields and communicate its readings. Section 5 derives the timing signal in the nonlinear equations themselves. Section 6 explains which laboratory operations are still supplied.

## 1 · The readings

Use the constant wave operators of [Motion](Motion.md). For field $i$ the signal front from an event at the origin obeys

$$
 (x-\alpha_i t)^T M_i(x-\alpha_i t)=t^2,\qquad M_i=G_i^{-1},\qquad t>0 .
$$

Let all four sites move with velocity $b$ strictly inside both cones. Write

$$
 w_i=b-\alpha_i,\qquad \delta_i=1-w_i^TM_i w_i=\tau_i^2>0,\qquad
 C(b)=\delta_2/\delta_1 .
$$

For the independent phase model the [band result](Band.md) gives the open interval $(m C,C/m)$ with $m=1-2\gamma$ for the squared ratio of the second phase rate to the first. Its geometric centre is $C$. A single clock pair anywhere in that interval need not have the central ratio.

Label one site by $0$ and the others by the three coordinate labels $e_j$. Their trajectories are $x=x_0+bt+B\xi$ for these four labels $\xi$. The columns of the unknown invertible matrix $B$ are the actual displacements. The labels make no assumption about physical right angles or lengths.

Each site reads an affine time $at+\eta_j$ with $a>0$ common and offsets arbitrary. Independent rates can be brought into common units first by sending two separated pulses from the reference site to each other site. The ratio of the received interval to the emitted interval gives the ratio of clock rates because the transit time is constant. This requires stable rates over the trial.

On each directed edge send a marker of each field. Subtract the local emission reading from the remote reception reading. Let $d_i^+$ and $d_i^-$ denote the results for the displacement $r=B\xi$ and its reverse. The two launches need not be simultaneous. For the common unit system let $\eta$ be the offset of the receiving site relative to the sending site in the forward direction. Solving the arrival equation $(\pm r+w_i t)^TM_i(\pm r+w_i t)=t^2$ gives

```math
 d_i^\pm=a\,\frac{\sqrt{\delta_i r^TM_i r+(r^TM_iw_i)^2}\ \pm r^T M_iw_i}{\delta_i}\ \pm\eta .
```

Only the wave transit must be positive. An unsynchronized difference of readings can be negative. Define the fitted matrix $R_i$ and vector $D$ by

$$
 \left(\frac{d_i^++d_i^-}{2}\right)^2=\xi^T R_i\xi,\qquad
 \frac{(d_1^+-d_1^-)-(d_2^+-d_2^-)}2=D^T\xi .
$$

The six edges $e_j,e_j-e_k$ determine each symmetric matrix by polarization. Three independent edges give $D$. The other edges check additivity of the directed differences. In terms of the hidden parameters,

$$
 p_i=\frac{a B^TM_iw_i}{\delta_i},\quad D=p_1-p_2,\qquad
 R_i=a^2 B^T\left(\frac{M_i}{\delta_i}+
             \frac{M_iw_i w_i^TM_i}{\delta_i^2}\right) B .
$$

## 2 · A volume calculation which cancels the apparatus

The determinant of the rank-one correction contributes the factor $1+w_i^TM_iw_i/\delta_i=1/\delta_i$. Thus in three spatial dimensions

```math
 \det R_i=a^6(\det B)^2\,\det M_i\,\delta_i^{-4},\qquad
 J(b)=\frac{\det R_1}{\det R_2}=\frac{\det M_1}{\det M_2}\,C(b)^4 .
```

Repeat in a second laboratory moving with $b'$ in the same medium. Its clocks and arrangement of sites may differ entirely. The prediction for the change in both band edges and their geometric centre is

$$
 \boxed{\frac{C(b')}{C(b)}=\left(\frac{J(b')}{J(b)}\right)^{1/4}.}
$$

This ratio removes the two unknown physical determinants. A single reading of $J$ cannot in general separate them from $C$. If squared phase ratios $z,z'$ are measured inside the respective bands on unrelated preparations, then

```math
 m^2 < \frac{z'}{z}\left(\frac{J(b)}{J(b')}\right)^{1/4}<m^{-2}.
```

A violation with errors excluded rejects the conjunction of the band law, the signal model and the calibration assumptions. Equality to one in this last normalized test needs additional control of where the clocks lie in their bands. Sampling a finite list of feasible states cannot certify that the band edges were reached.

For an elementary error check suppose the half-sums have absolute error at most $h$ and magnitude at most $L$ before rounding. The squared edge errors are at most $u=2Lh+h^2$. Diagonal entries then have error at most $u$ and off-diagonals at most $3u/2$. The spectral norm of the matrix error is at most $4u$ by the maximum absolute row sum. Bound each true eigenvalue by the fitted eigenvalue plus or minus $4u$, multiply the positive endpoint bounds and propagate the ratios above. If an interval reaches zero this calculation gives no finite relative certificate. Nearly coplanar sites can be very expensive to use.

## 3 · Predicting a change before the second trial

Correct the offsets of the first network by the convention that field 1 takes the same time in both directions. This is possible because its half-difference on each edge is the difference of the site labels $p_1^T\xi+\eta_j$, with the appropriate site offsets. In the resulting convention, up to an additive constant, the time coordinate is $\theta=at-p_1^T\xi$.

For any displacement with $`dx=b\,dt+B\,d\xi`$, complete the square in each wave cone. The two resulting quadratic forms are

```math
\begin{aligned}
 K_1&=d\theta^2-d\xi^TR_1d\xi,\\
 K_2&=(d\theta+D^Td\xi)^2-d\xi^TR_2d\xi,\\
 K_i&=\frac{a^2}{\delta_i}
 \left[dt^2-(dx-\alpha_i dt)^TM_i(dx-\alpha_i dt)\right].
\end{aligned}
```

Both expressions use only the first network's time convention and fitted data. For an observer moving uniformly inside both cones let $V=d\xi/d\theta$. Future timing requires $d\theta>0$ and $1+D^TV>0$. Taking the ratio of the forms gives

$$
 \boxed{\frac{C(b')}{C(b)}
     =\frac{(1+D^TV)^2-V^TR_2 V}{1-V^TR_1 V}.}
$$

The first network can therefore predict a second, independently measured determinant ratio. It can also predict how an attainable band changes. Changing the synchronization convention changes the coordinates used in this calculation. The ratio of the two quadratic forms on a given displacement is unchanged.

**Locating the second observer.** At two distinct events inside the tetrahedron the second observer emits a field-1 pulse. No source timestamp is required. For each event the four arrival times in the corrected convention obey

```math
 t_j=\theta+\|\xi-x_j\|_{R_1},\qquad x_j\in\{0,e_1,e_2,e_3\}.
```

Here the norm comes from the first field's fitted matrix. There is at most one solution inside the tetrahedron. Suppose another solution $(\theta',\xi')$ has $\theta'\ge\theta$. Then every vertex is at least as far from $\xi$ as from $\xi'$. Average the differences of squared distances with the barycentric weights of $\xi$. The result is $`-\|\xi-\xi'\|_{R_1}^2`$, proving equality of positions and times. If two candidate solutions each have time residuals at most $h$ and the diameter is $L_0$, the same argument gives

```math
 \|\xi-\xi'\|_{R_1}^2\le4L_0 h,\qquad
 |\theta-\theta'|\le 2h+\|\xi-\xi'\|_{R_1}.
```

Indeed each distance at $\xi$ is at worst $2h$ shorter than the corresponding distance at $\xi'$. Two reconstructed events give $V$ by differencing. Their time separation must be resolved. Outside the tetrahedron the uniqueness argument no longer applies.

**A finite test of universality.** In this class, constancy of the band centre under motion already forces the cones to agree. Test the displayed ratio at $\pm h e_j$ and $h(e_j+e_k)$ for $`j<k`$, using a sufficiently small $h>0$ to remain inside both cones. Equality to one at the six axis settings first forces $D=0$ by subtraction, then equal diagonals of the two matrices. The other three settings force the three off-diagonals to agree. Thus $K_1=K_2$. In original coordinates the cone forms are proportional. Each has maximum over $dx$ at $dt=1$ equal to one, so the original normalized forms are identical, including tilt. Conversely identical operators at principal order give equality at every setting. These are nine changes of motion relative to the first laboratory. Exact constancy is an extra physical hypothesis. Persistent records alone do not imply it.

## 4 · An isotropic check and a blind spot

For untilted fronts with $G_i=c_i^2 I$ and $`c_1<c_2`$, put $d_i=c_i^2-|b|^2$. The eigenvalues of $R_1$ relative to $R_2$ do not depend on the common basis or rate. Two transverse eigenvalues are $\rho=d_2/d_1$ and the longitudinal one is $\lambda=\rho^2(c_1/c_2)^2\ge\rho$. They give

$$
 \frac{c_2}{c_1}=\frac{\rho}{\sqrt\lambda},\qquad
 \frac{|b|^2}{c_1^2}=\frac{\rho-\rho^2/\lambda}{\rho-1}.
$$

If the speeds are one and two and $|b|=1/2$, the eigenvalues are $5,5,25/4$. The determinant ratio is $625/4$ and the rest value is $64$. Their fourth-root comparison gives $5/4$, exactly $(1-1/16)/(1-1/4)$. Low-dimensional baselines perpendicular to the motion would only see the repeated transverse value. A single planar array could mistake it for the rest reading of another pair of speeds. If the speeds agree, the inversion of the drift is singular, as expected.

## 5 · Separating the two arrivals in the nonlinear system

A difficulty in interacting fields is that the faster component can give the slower one an early response. A test that records the very first nonzero change can therefore miss the slow front. Here is a family of finite-energy pulses with a controllable separation of amplitudes.

Assume on a fixed time interval $[0,T]$ the equations have the form

$$
 [(\partial_t+\alpha_i\cdot\nabla)^2-G_i:D^2]\phi_i=F_i(\Phi)
$$

with globally Lipschitz force, as in the attractive model. Send a pulse from $X$ at time zero by adding a velocity in one real component of field $i$. In the coordinates $r_i=|G_i^{-1/2}(x-X-\alpha_i t)|$, use initial velocity $A/\epsilon$ on the ball of radius $\epsilon$ and zero outside. The added velocity by itself has kinetic energy $`2\pi\sqrt{\det G_i}\,A^2\epsilon/3`$. Cross terms with the original solution need to be counted separately. All these pulses have finite energy. One may smooth the pulse between two fixed multiples of the stated radius.

The free response $f_i$ is the time times the average of the initial velocity on the sphere of that time radius, in the transformed coordinates. This formula follows by averaging the wave equation over spheres, multiplying by the radius to obtain the one-dimensional wave equation and taking the radius to zero. The spherical cap area gives for $r_i+t\ge\epsilon$, $r_i>0$,

```math
 f_i(t,x)=\frac{A}{4 r_i\epsilon}\big(\epsilon^2-(r_i-t)^2\big)_+ .
```

For $r_i+t<\epsilon$ it is $At/\epsilon$. In both cases

```math
 |f_i|\le \frac{|A|\epsilon}{4r_i}\,{\bf 1}_{|r_i-t|\le\epsilon}.
```

The indicator is one when its subscript condition holds. For compact smooth nonnegative profiles equal to a constant on an inner ball, comparison with the inner and outer ball pulses gives the same orders of magnitude. Any fixed smooth preparation shape that encloses and is enclosed by such balls after spatial transformation suffices. Bounds on those sizes are needed to choose numerical tolerances.

**Quantitative leakage estimate.** The forced wave propagator into component $k$ integrates over $0\le s\le t$ and unit directions $n$ with weight $`(t-s)\,ds\,d\sigma(n)`$, where $\sigma$ is normalized area on the unit sphere. The source location in the integral is

$$
 y=x-\alpha_k(t-s)+(t-s)G_k^{1/2}n .
$$

Write $r=r_i(s,y)$. At fixed direction $p(s)=r^2-s^2$ is a polynomial of degree at most two. On the shell $|r-s|\le\epsilon$ one has $|p|\le h=(2T+\epsilon)\epsilon$. If this shell occupies time length $l$ along the ray, interpolate $p$ at three points of that set with gaps at least $l/4$. Such points can be chosen by cutting the occupied length into quarters. Evaluating the three Lagrange polynomials at zero yields

```math
 |p(0)|\le 48h\,t^2/l^2.
```

Let $\kappa$ be the smallest singular value of $G_i^{-1/2}G_k^{1/2}$. For $t>0$, $p(0)\ge\kappa^2 t^2 |n-z|^2$ for some vector $z$ independent of $n$, by factoring out that matrix. Since $\int |n-z|^{-1}d\sigma(n)\le1$, the measure of the shell in $`ds\,d\sigma`$ is at most $4\sqrt{3h}/\kappa$. A direction with $p(0)=0$ has measure zero. The same matrix factorization at each $`s<t`$ gives $(t-s)/r\le\kappa^{-1}|n-z_s|^{-1}$. The latter has a uniform $`L^{3/2}(ds\,d\sigma)`$ bound for fixed $T$. Both spherical bounds follow by integrating $(1+|z|^2-2|z|u)^{-p/2}$ over $-1\le u\le1$ with weight $1/2$ for $p=1,3/2$. Even at $|z|=1$ these integrals converge.

Hölder's inequality now bounds the forced propagator applied to $|f_i|$ uniformly by $O_T(|A|\epsilon^{7/6})$. Let $E(t)$ be the spatial supremum of the difference between the true perturbation and the free pulse. The Lipschitz estimate on the difference of the forces gives, with a fixed constant $L$ absorbing the number of components,

```math
 E(t)\le K_T |A|\epsilon^{7/6}+L\int_0^t(t-s)E(s)\,ds .
```

Iteration bounds $E(t)$ by the first term times $`\cosh(\sqrt L\,t)`$. For smooth preparations this proof uses only the integral equation on bounded perturbations. A finite number of launches admits the sum of the corresponding free pulses and a sum of their error bounds. Widely separated events or repeated trials simplify identification.

**Timing.** At a distinct comoving site the function $r_i(t)-t$ crosses zero just once, at the arrival time from §1. It decreases at rate at least $1-\sqrt{w_i^TM_i w_i}>0$, by the triangle inequality. The direct pulse there has height of order $|A|\epsilon$ and width of order $\epsilon$ for fixed nonzero separation and fixed strict cone margin. Its value remains comparable on an inner interval of that width. All other response in this field outside its own arrival window is $O_T(|A|\epsilon^{7/6})$ when the other launches have comparable scales and no other direct arrival there. A threshold strictly between the two orders can isolate the correct arrival to $O(\epsilon)$. Fixed observation windows must include the arrival, and the detector needs sampling intervals smaller than the resolved inner width. No bound uniform in arbitrarily long trials or nearly characteristic motion follows.

## 6 · Where the readings come from

On a travelling solution with $\phi_i(t,X+bt)=e^{i\omega_i t}z_i(X)$ a site with $z_i(X)\ne0$ has constant modulus and constant phase rate. The phase difference of two local records can be read from the argument of $\overline{\phi_i(t_1)}\phi_i(t_2)$ on that trajectory. An unknown constant phase cancels. Samples must resolve the winding number or successive unwrapped phases become ambiguous. A small tetrahedron can fit inside a continuous nonzero patch of one field. Its four phase rates agree. Comparing both phase rates on one clock requires access to both fields where they are nonzero, or sites sharing the same time convention.

The arrival can use only the change of modulus from its unperturbed constant. With identical preparation of the background, two trials with pulse orientations differing by a quarter turn guarantee that one projects onto a nonzero receiver field with absolute cosine at least $1/\sqrt2$ at arrival. At a zero of the field the pulse modulus itself gives the signal. If the clock field is bounded away from zero at all stations, choosing $|A|=\epsilon^2$ keeps phase errors $O_T(\epsilon^2)$ even close to launch, since the free pulse is bounded by a constant times $|A|$. Now the direct received amplitude is of order $\epsilon^3$. A threshold of order $\epsilon^{3+1/12}$ separates it from the leakage for sufficiently small $\epsilon$ in fixed model units. Instrument errors must also lie below the threshold. A finite sample grid and finite accuracy suffice for each fixed strict separation with suitable bounds. The required sensitivity increases as the pulses narrow.

This last construction assumes reproducible phase control and local phase memory. Without a comparison record the global phase rotation of a solitary wave is invisible to every instantaneous observable invariant under its phase symmetry at a fixed comoving label. In the independent phase model even a direct comparison of the two absolute orientations would depend on two arbitrary choices of origin. Two-time phase increments avoid the choices but still require a way to retain and compare samples. The fields supply the propagation and the rotating state. The construction does not build the sampler, site guidance, pulse controller or memory transfer autonomously from those fields.

