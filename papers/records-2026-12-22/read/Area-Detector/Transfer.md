[All studies](../../ORDER.md) · [Original source](../../collection/Area-Detector/Transfer.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# The expansion needed to turn a signal into a record

[Guide](README.md) · [Finite quantum records](Records.md) · [Numerical checks](../../collection/Area-Detector/transfer.py) · [Results](../../collection/Area-Detector/transfer.txt) · [Interactive experiment](../../collection/Area-Detector/index.html)

A signal enters one field. A receiver listens to an initially orthogonal field. How much can the leading edge of the signal be turned toward that receiver by a changing material response if the matter obeys the dominant energy condition?

**Two sharp thresholds.** In the quadratic class below, complete alignment of the direct wavefront needs an orbit-area growth factor at least $e^\pi=23.14069\ldots$. A two-field system can attain it. If the two-field kinetic matrix has to return to its initial value, the minimum jumps to $e^{\pi\sqrt5}=1124.18626\ldots$. A loop in a hyperbolic plane attains the second bound. Treating that plane as flat at all scales would instead predict $e^{2\pi}=535.49166\ldots$.

These are thresholds for a **normalized transfer coefficient at the wavefront**. They are not minimum sizes for sending one bit. The finite experiment in [Room](Room.md) reads a small component using a strong signal well behind the front. It only grows the area by a factor of five. Nor do these numbers predict the cosmological scale factor of our universe. The curved space here consists of material response matrices.

## 1. The class and the observable

Use the reduced gravitational action and the area time $t=R$ of [Room §1](Room.md). Replace its two kinetic terms by
$$
 -\frac12 \nabla_a\phi^T M(R)\nabla^a\phi ,
$$
where $M$ is real, positive definite and symmetric, with a finite number $n\ge2$ of fields. Assume smooth dependence on $R$, or piecewise smooth with bounded one-sided derivatives and continuous values. Work from $t_0>0$ to $Tt_0$, $T>1$. Choose a constant frame with $M(t_0)=I$. This normalization uses the actual initial kinetic form. No independent spatial ruler, inner product on the raw channel labels or flat metric on the family of matrices is postulated. Positive kinetic energy and a common principal light cone are assumptions. No parity-odd derivative couplings, higher derivatives, separate clock drives or additional interactions are included. Additional matter cannot be used to cover a violation of the energy condition in this sector.

The class has zero base trace, so the same time gauge is available. The direct segment is taken before any other arrival on an interval long enough for the experiment, or on a corresponding patch of the cover. One can fix $t_0$ sufficiently small for any of the displayed ratios. A wave repeatedly passing the receiver on a short compact space has a different total response.

Let $u=\phi_t$, $v=\phi_x$. Up to a common positive factor the density, longitudinal flux and transverse pressures are
$$
 \rho=p_x=\frac{u^TMu+v^TMv}{2R},\quad
 j=\frac{u^TMv}{R},\qquad
 p_y=p_z=\frac{u^TM'u-v^TM'v}{2}.
$$
In particular $`\sqrt{\rho^2-j^2}=\|u+v\|_M\|u-v\|_M/(2R)`$. The numerator of twice the transverse pressure is $(u+v)^TM'(u-v)$. Since these two arguments are independently variable, the dominant energy condition for **every** gradient is equivalent to
$$
 \boxed{ -M\preceq R M' \preceq M . } \tag{1}
$$
This includes the null case by continuity. The order compares quadratic forms. The proof uses the norm of the symmetric matrix $R M^{-1/2}M'M^{-1/2}$. Testing a single chosen wave would give a weaker condition. A purely one-way wave even has zero transverse pressure at its front.

Launch a unit initial momentum impulse in a direction $a$. At a direct right-going arrival the discontinuity in $\phi$ is $U(t)a/2$, where
$$
 U'=-\tfrac12 M^{-1}M'U,\qquad U(t_0)=I,\qquad U^TMU=I . \tag{2}
$$
Indeed the equation is $\phi_{tt}-\phi_{xx}+M^{-1}M'\phi_t=0$. The delta coefficient at the advancing step fixes (2). Alternatively put $\phi=U X$. The $X$ equation is a standard wave with a bounded matrix potential on smooth subintervals. Its retarded integral correction vanishes at the edge. The identity for the kinetic norm follows by differentiating. At a kink the field and its first time derivative away from singularities are continuous. The direct jump is obtained by continuous concatenation. One may restrict to smooth laws throughout for the sharp examples.

Let $b$ be a unit output orthogonal to $a$ in the initial normalization. Define the observable
$$
 c=\frac{|b^T U a|}{\sqrt{b^T M^{-1} b}}
   =\frac{|a^T U^T b|}{|U^T b|} . \tag{3}
$$
The denominator can be calibrated by taking the sum of squared front responses to a complete initial orthonormal basis and taking its square root, after removal of the common propagation factor. It also equals the square root of the output's instantaneous inverse kinetic coefficient measured by its equal-time commutator with its time derivative. Complete alignment $c=1$ means no other initial direction contributes at the front to this output. It does not mean all the launch energy has gone into the output. In particular neither a measured probability nor a quantum fidelity is being set to one.

## 2. A speed limit without returning the calibration

Use $s=\log(t/t_0)$ and dots for its derivatives. Put $C=U^T$. By (1)–(2),

```math
 \dot C=A C,\qquad A=-\tfrac12 U^T\dot M U=A^T,\qquad \|A\|_{\rm op}\le1/2 .
```

For $y=Cb$ the speed of $y/|y|$ is at most $1/2$ on the sphere, since only the perpendicular component of $A y/|y|$ moves the direction. Its initial direction is perpendicular to $a$. Hence

```math
 c\le\sin\!\left(\min\{\tfrac12\log T,\pi/2\}\right). \tag{4}
```

The minimum $T$ for $c=1$ is at least $e^\pi$.

For equality take $b=e_1$, $a=e_2$ and write $Q(\theta)$ for a counterclockwise planar rotation. An explicit solution is

```math
 M(s)=\begin{pmatrix}1+s^2&-s\\-s&1\end{pmatrix},\qquad
 C(s)=Q(s/2)\begin{pmatrix}1&s\\0&1\end{pmatrix}.
```

Indeed $C^TC=M^{-1}$ and $`\dot C C^{-1}=Q(s/2)\left(\begin{smallmatrix}0&1/2\\1/2&0\end{smallmatrix}\right)Q(-s/2)`$. These two relations imply (2) and saturation of (1). Thus $Cb=Q(s/2)b$ and the bound is attained. For larger $T$ use a constant reduction in speed so the final angle is $\pi/2$. Additional channels can be idle.

**Why independent gains fall short.** When all $M$ commute, there is a fixed eigenbasis and $C=M^{-1/2}$ has eigenvalues between $m=T^{-1/2}$ and $d=T^{1/2}$. For unit $b$, let $x=b^TCb$ and $y=b^TC^2b$. Then $y\le(m+d)x-md$ by the interval polynomial on the eigenvalues. The square $[(m+d)x-2md]^2\ge0$ implies $x^2/y\ge4md/(m+d)^2$. Resolving along the best $a$ orthogonal to $b$ gives
$$
 c\le(d-m)/(d+m)=(T-1)/(T+1).
$$
Weights $d/(m+d)$ and $m/(m+d)$ on the $m,d$ eigenspaces of $C$ attain equality with gains $M=\mathrm{diag}(t/t_0,t_0/t)$. This route cannot reach one at any finite ratio.

For the exactly free rescalings of [Room](Room.md) there is a sharper number. In the parallel frame $L=U^{-1}$, $\dot L L^{-1}$ is symmetric and $M=L^TL$. In ordinary $t$ time the equation for $X=L\phi$ has potential $-L''L^{-1}$. Thus free propagation in this frame requires $L=I+(t/t_0-1)S$ with $S$ constant symmetric. In a diagonal frame (1) bounds the eigenvalues of $S$ between $-1/(3T-1)$ and $1/(T+1)$ for the full interval. This follows by solving $2r|\lambda|\le 1+(r-1)\lambda$ for $1\le r\le T$. The endpoint $C$ eigenvalues are then between $(T+1)/(2T)$ and $(3T-1)/(2T)$. The same argument gives the sharp ceiling $(T-1)/(2T)$. At $T=5$ it is $0.4$. The specific equal-mixture output of Room gives $2/\sqrt{85}\simeq0.217$, from $C=\mathrm{diag}(1,7/11)$ and $a,b=(1,\pm1)/\sqrt2$. It does not saturate this ceiling.

## 3. Returning the same two-field calibration

Now take two fields and require $M(Tt_0)=M(t_0)=I$. The endpoint $U$ is a rotation. Write $M=e^\lambda G$ with $\det G=1$. The scalar part rescales transport by $e^{-\lambda/2}$ and has no net effect. It consumes speed. The eigenvalues of $M^{-1}\dot M$ are $\dot\lambda\pm v$ with
$$
 v^2=\tfrac12\mathrm{tr}[(G^{-1}\dot G)^2].
$$
Thus $|\dot\lambda|+v\le1$. The length of the $G$ loop in this metric is at most $\log T$.

Parametrize
$$
 G=Q(\varphi/2)\mathrm{diag}(e^r,e^{-r})Q(-\varphi/2).
$$
Substituting gives $`d\ell^2=dr^2+\sinh^2 r\,d\varphi^2`$. Equivalently the matrix with entries $G_{11}=X_0+X_1$, $G_{22}=X_0-X_1$, $G_{12}=X_2$ lies on $X_0^2-X_1^2-X_2^2=1$, $X_0>0$. This is the hyperbolic plane of curvature $-1$ derived from the kinetic forms and (1).

The rotation angle can be calculated without a choice of eigenvector signs. Set $D=G^{1/2}$, the positive square root. In the orthonormal frame $D$ the generator of $D e^{\lambda/2}U$ is the skew part of $\dot D D^{-1}$ by (2). Substitution gives
$$
 d\theta=\tfrac12(1-\cosh r)d\varphi,\qquad
 \theta_{\rm end}=-\tfrac12\mathcal A\pmod{2\pi},
$$
where $\mathcal A$ is hyperbolic area counted with orientation and winding. The form is smooth at $r=0$ because $\cosh r-1$ vanishes quadratically. Its exterior derivative is minus half the hyperbolic area form. The **half** matters because the laboratory frame rotates through half the polar angle of a symmetric matrix. Returning every instantaneous gain need not return the direction of a transported wave.

For a loop of length $\ell$, hyperbolic isoperimetry gives
$$
 \ell^2\ \ge\ 4\pi|\mathcal A|+\mathcal A^2 .
$$
For simple loops see [Osserman's survey, the hyperbolic isoperimetric inequality](https://www.math.stonybrook.edu/~bishop/classes/math638.F20/Osserman-Isoperimetric.pdf#page=42). For a self-crossing polygon in general position cut at intersections into simple loops. Their lengths sum to the original length and their signed areas add. The increasing function $f(a)=\sqrt{4\pi a+a^2}$ is subadditive on nonnegative arguments since $f(a)f(b)\ge ab$. Thus the same inequality holds for the signed area. Piecewise smooth closed paths follow by polygonal approximation, perturbing vertices if necessary. The length and the integral of the smooth connection one-form converge on compact sets.

Full alignment requires a rotation by $\pi/2$ modulo $\pi$, hence $|\mathcal A|\ge\pi$. Combining bounds gives
$$
 \boxed{\log T\ge\pi\sqrt5 .} \tag{5}
$$
More generally the sharp two-field return bound is

```math
 c\le \sin\!\left(\min\{\pi/2,\,[\sqrt{4\pi^2+(\log T)^2}-2\pi]/2\}\right). \tag{6}
```

Indeed the angle to the nearest multiple of $\pi$ is bounded by half the absolute signed area.

## 4. Equality, and what a flat approximation gets wrong

Take a disk with $\cosh r=3/2$. Its area is $\pi$, its perimeter $2\pi\sinh r=\pi\sqrt5$. To start the circular path at $I$, set $D_0=\mathrm{diag}(e^r,e^{-r})$, $P=D_0^{-1/2}$ and
$$
 M=P Q(\varphi/2) D_0 Q(-\varphi/2)P,\qquad
 \varphi=2\pi s/(\pi\sqrt5),\quad 0\le s\le\pi\sqrt5 .
$$
Constant congruence preserves the metric and the order condition. The path saturates the speed budget with fixed determinant. A direct solution of (2) is
$$
 U=P^{-1}Q(\varphi/2)P Q(-\varphi\cosh r/2).
$$
It starts at $I$ and ends at $Q(-\pi/2)$. The speed limit is attained. Smaller disks at full speed realize the rising portion of (6). The same disk traversed more slowly realizes full alignment at any larger budget. We require identical endpoint **matrices**, not zero endpoint derivatives. With smooth rest before and after, insert short speed ramps. The threshold remains the infimum and any strictly larger budget allows exact alignment with such ramps.

The infinitesimal behavior near $I$ is Euclidean. At small lengths the maximal area is $\ell^2/(4\pi)+O(\ell^4)$ and rotation is $\ell^2/(8\pi)+O(\ell^4)$. Extending this local area rule to a right-angle exchange would set $\ell=2\pi$ in place of $\pi\sqrt5$. At the flat estimate the actual maximum angle is $\pi(\sqrt2-1)$, below $\pi/2$. Conversely, replacing the full transport by an exact derivative of the two gains would incorrectly give zero rotation on every closed loop. These are specific errors. Ordinary geometry on infinitesimal tangent planes remains valid.

## 5. Finite pulses and further channels

For a smooth path let $\mathcal V=L''L^{-1}$ in ordinary time and $`D_\mathcal V=\int_{t_0}^{Tt_0}\|\mathcal V(t)\|_{\rm op}dt`$. Send an initial velocity packet of total integral $a$ with a nonnegative scalar envelope supported within $w$ of its centre. Average the output with a nonnegative unit-integral envelope of the same maximum radius. Place the centres at separation $(T-1)t_0-2w$ and exclude other arrivals. At the final time each pair is between zero and $4w$ inside the leading cone.

For one impulse, in the $X$ equation the free interior value is $a/2$. A retarded potential insertion carries a factor $1/2$ and integrates over the intersection of the future source cone and past output cone. On every intermediate time slice that overlap has length at most the lag $4w$. The bound holds recursively. Time ordering supplies the factorial. Thus twice the measured mean, divided by the output calibration of (3), differs from the signed front coefficient by at most
$$
 \exp(2w D_\mathcal V)-1 .
$$
This applies to each pair and then to the averages. Coincidence exactly at an endpoint has measure zero. A finite packet costs energy growing as $1/w$ at fixed integrated strength. This estimate controls deterministic transmission and the corresponding coherent mean. It supplies no detector noise bound in the loop experiment.

For either sharp right-angle path let $H=\dot L L^{-1}$. It is symmetric, $`\|H\|=1/2`$, and $`\|\dot H\|\le 3/(2\sqrt5)`$ by differentiating the rotations in the explicit formulas. Since $\mathcal V=(\dot H-H+H^2)/t^2$, $D_\mathcal V<3/(2t_0)$. At $w=t_0/1000$ the error is below 0.00301. A comparison at a fixed finite resolution must control derivatives or directly bound the potential. Condition (1) alone does not bound rapid changes of direction.

**What if a third field is available?** The two-dimensional isoperimetric argument alone cannot exclude paths through additional channels. For arbitrary finite $n$ there is a lower bound on the return cost. Let $S=\log T$ and $C=U^T$ as before. For a closed calibration $C(S)$ is real orthogonal. If it sends a real unit vector to an orthogonal vector, some complex eigenvalue has angle $\alpha\in[\pi/2,\pi]$ since the symmetric part has nonpositive minimum eigenvalue. For its unit eigenvector $z$, let $y(s)=C(s)z$. Then $y(S)=e^{i\alpha}y(0)$, $`\mathrm{Im}\,y^\dagger\dot y=0`$ by the real symmetric generator, and $|\dot y|\le|y|/2$.

Expand in frequencies $\omega_j=(2\pi j+\alpha)/S$ using the endpoint condition. The squared Fourier norms have weighted frequency mean zero by the imaginary-part identity. Every frequency satisfies $(S\omega_j-\alpha)(S\omega_j+2\pi-\alpha)\ge0$. Averaging and using the derivative bound yields
$$
 S^2/4\ge\alpha(2\pi-\alpha)\ge 3\pi^2/4 .
$$
Thus the return threshold in any higher dimension is bounded between $e^{\pi\sqrt3}$ and $e^{\pi\sqrt5}$, with the upper bound furnished by the two-channel construction. Whether auxiliary fields reduce this cost remains open here.

## 6. A finite way to challenge the return law

Use the two-field return class. Require the input and output directions to be orthonormal at launch. Use the same channels after the loop, $M_{\rm end}=I$. Their endpoint response scale is then one. Check the material order condition, the direct-path geometry and the independent smoothness budget $D_{\mathcal V}\le 3/(2t_0)$. Use the packet shapes and $w=t_0/1000$ from §5. Define $m$ as the magnitude of twice the mean output for a unit integrated input, with the common propagation normalization of (2).

| Area factor | Wavefront statement | Finite mean implication |
|---|---|---|
| $e^{2\pi}$ | Every admissible return loop has $c\le\sin[\pi(\sqrt2-1)]<0.96391$. | Every such path satisfying the derivative budget has $m<0.967$. |
| $e^{\pi\sqrt5}$ | The circular path of §4 achieves $c=1$. | That specified path gives $m>0.99699$. |

The smaller disk attaining the optimum in the first row has $\cosh r=\sqrt2$, so its generator derivative is $\sqrt2/2$. Its potential norm can be bounded by $(1/2+1/4+\sqrt2/2)/t^2<3/(2t^2)$. The larger disk was bounded in §5. Thus the derivative requirement does not exclude either sharp path. Applying the flat area rule to the smaller budget would allow exact alignment, although no admissible return path achieves it.

For an illustrative absolute error allowance of 0.005 in the final normalized mean, a reading of at least 0.972 on the first run, or at most 0.99199 on the specified second run, would contradict the corresponding assumptions. Ratios, alignment, propagation time, residual reflections, gain, noise and shape uncertainty must be included in any actual error budget. A printed rounded area factor must not replace the exact ratio when computing the margin. The rows are conditional tests of jointly supplied equations and material properties. No hardware realization of the variable coupling loop has been established here.

**Rigidity at equality.** At the minimum return cost, no length remains to change the determinant, revisit an arc or reverse the winding. Equality forces $v=1$ and $\dot\lambda=0$ almost everywhere. Hyperbolic isoperimetric equality requires a circle, traversed once at this speed. For a regular loop with a proper self-intersection one can cut there into two shorter nontrivial loops. If both areas are nonzero the strict subadditivity step already loses equality. A zero-area excursion wastes length as well. Thus within regular piecewise smooth paths the saturating material cycle is fixed up to the choice of centre at distance $\mathrm{arcosh}(3/2)$ from the initial matrix and the orientation. In particular both eigenvalues of the normalized derivative have magnitude one and opposite signs. A strict interior bound $`\|R M^{-1/2} M'M^{-1/2}\|\le q<1`$ instead stretches the required logarithmic budget by $1/q$ for $q>0$. Traversing the same circle more slowly achieves that revised bound.
