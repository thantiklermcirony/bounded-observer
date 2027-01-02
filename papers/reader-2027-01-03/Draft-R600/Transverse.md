# Tilted long waves leave a second copy in the twisted geometry

**R600 · Launch constraints, full writing time and transverse mode sums**

[Background](../Draft-R595/Material.md) · [Axial sector](../Draft-R597/Spatial.md) · [Long-wave limit](../Draft-R599/Infrared.md) · [Checks](transverse.py) · [Transcript](transverse.txt) · [Lean support](Transverse.lean)

## 1. What changes in three dimensions?

Allow disturbances traveling at any angle to the twist axis in the same six expanding backgrounds. A long wave of initial reader momentum still contributes a pole proportional to the inverse wave number to the final phase integrand accumulated through the density cutoff. Its copy at the input frequency can vanish at a special angle. Two displaced frequencies then carry the response. Three-dimensional mode counting changes the conclusion about large rooms. At fixed physical bandwidth the pole has a locally integrable square in three dimensions.

Here are the precise coefficients. Put $q=r n$ with $r>0$ and $|n|=1$, $u=n_x^2+n_y^2$ and $`n_x+i n_y=\sqrt u\,e^{i\phi}`$. Launch reader momentum per initial coordinate volume $`i r n\,e^{i q\cdot x}/\kappa`$, where $\kappa=1/3$, with all other free data zero in the chart below. The complex notation represents two real linear experiments. Write $\delta S$ for the perturbation of the accumulated material action at the final cutoff, in material coordinates. As $r\downarrow0$ the coefficients at $q$ and $q\pm4e_z$ tend respectively to

```math
 A_\beta(1-3u/2),\qquad
 \frac12 B_\beta u e^{\mp2i\phi},\qquad
 -20\cdot10^{-6}< A_\beta< -18\cdot10^{-6},\qquad
 .004315<B_\beta<.004318.
```

All other harmonics tend to zero in the square-sum norm. Convergence is uniform in direction and over the six preparations. The lower bound for the limiting norm is $.0000179$ by completing the square in $A_\beta^2(1-3u/2)^2+B_\beta^2u^2/2$. Thus a **unit** longitudinal momentum gives a norm bounded above and below by positive constants times $1/r$ for small enough $r$. This argument supplies no numerical radius of that neighborhood.

The inputs here are Einstein evolution, conserved collisionless streams, the specified material and the launch convention. All dynamics below are first variations about the central solutions. In particular we do not prove nonlinear evolution of the perturbations for an arbitrarily wide room.

## 2. A launch section for tilted modes

In the Cartesian coordinate frame of the initial flat torus, write $g=I$, $H=9/8$, $s=3/4$ and

```math
 K=H I+sQ(z),\qquad Q(z)=
 \begin{pmatrix}\cos4z&\sin4z&0\\\sin4z&-\cos4z&0\\0&0&0\end{pmatrix}.
```

Here $K=g^{-1}\dot g/2$ on the background in proper time, with all three spatial directions included. This is the actual rotating expansion of [R594](../Draft-R594/Signal.md). The periods must accommodate the coframe of angular frequency 2. Use material and coordinate labels coinciding at background launch. Cartesian tensor coefficients have harmonics displaced by multiples of 2. Work on each chain
$$
 k_m=(q_x,q_y,q_z+2m),\qquad -1\le q_z<1,\qquad m\in\mathbb Z.
$$
Define $L(k)=\hat k\hat k^T$, $P(k)=I-L(k)$ for $k\ne0$, and $\mathcal L b$ by multiplying each scalar harmonic by $L(k)$. Use the normalized volume inner product with real sine and cosine pairs of mean square one, or the equivalent complex norm.

First exclude the chain containing $k=0$. Choose the transverse traceless (TT) metric section $\partial_j h_{ji}=0$, $`\mathrm{tr}\, h=0`$ for $h=\delta g$. It reduces to the area and axial length section on the block-diagonal axial sector. Indeed a time change $\alpha$ adds $2K\alpha$ to the metric and a spatial change adds a symmetrized gradient. The latter is killed by $P:$ and can uniquely remove the remaining longitudinal components at each nonzero frequency. The scalar time equation has operator

```math
 P:(2K\,\cdot)=2(2H I-s\mathcal L^* Q).
```

Here $Q$ on a scalar denotes multiplication by that tensor, and on a tensor its adjoint denotes contraction. The operator $Q:\mathcal L$ has norm at most one. For a fixed nonzero horizontal vector it acts by the multiplier $|q_\perp|^2/|k_m|^2$ followed by multiplication by $\cos(4z-2\phi)$. For axial harmonics it vanishes. The adjoint obeys the same bound. Both time and Hamiltonian solves therefore have geometric series with ratio at most $s/(2H)=1/3$.

Let $T$ be the symmetric perturbation of the orthonormal expansion, so the mixed perturbation is $T+[K,h]/2$. Vary $R+\theta^2-\mathrm{tr}(K^2)=2\kappa\rho$ and $\nabla_j K^j_i-\partial_i\theta+\kappa j_i=0$. Since the scalar curvature variation is zero in TT gauge and $\partial_j K^j_i=0$, the result is

```math
 (2H I-s Q):T=\kappa\delta\rho,\qquad
 \partial_j T_{ji}-\partial_i\mathrm{tr}\,T+F_i=0,\qquad
 F_i=\kappa\delta j_i+\tfrac12\partial_j[K,h]_{ji}-\tfrac12 K:\partial_i h .
```

The last term comes from the connection on the lower index. The connection on the upper index multiplies the derivative of $`\mathrm{tr}\,h`$. The density and covariant current are evaluated in the launch section. For example a stream at background coordinate momentum $p(z)$, constant energy $E$ at launch, weight $w$, displacement $\xi$ and material momentum variation $p_1$ contributes

```math
 \delta j_i=w[p_{1i}-\partial_a(p_i\xi^a)],\qquad
 \delta\rho=w[p\cdot p_1/E-p^T h p/(2E)-E\,\mathrm{div}\xi].
```

The vanished trace of $h$ was used. Transporting a background momentum profile with its moving material element accounts for the derivative of $p_i$. Reader displacement $R$ and momentum $P_r$ give $\delta D=-\mathrm{div}R$, $\delta j=P_r$ and $\delta\rho=(69/64)\delta D+(25/64)\delta a$ for the pressure coefficient variation $\delta a$.

At each nonzero $k$ write $n_k=\hat k$. Given the TT part $T_{\rm free}$, momentum fixes
$$
 \tau_k=\frac{n_k\cdot F_k}{i|k|},\quad
 v_k=-\frac{P(k)F_k}{i|k|},\quad
 T^0_k=T_{{\rm free},k}+\tfrac12\tau_k P(k)+n_k v_k^T+v_k n_k^T .
$$
Then $T=T^0+\mathcal L b$ where
$$
 (2H I-sQ:\mathcal L)b=\kappa\delta\rho-(2H I-sQ):T^0.
$$
For an independent pressure perturbation with all other free data zero, $T^0=0$. This column is uniformly bounded as $r\to0$, including its displaced frequencies. A packet of current and a packet of internal pressure excite different constraints.

For the **exceptional chain** $q=0$, require the entire constant coefficient $F_0$ to vanish. A constant derivative cannot balance a net current on this torus. Fix the homogeneous time by the initial volume, set $L(0)=I/3$ for the trace solve, and treat constant traceless fields separately. Then $Q:L(0)=0$. The time equation for the constant metric trace has coefficient $6H$. No $1/0$ is used. For pure uniform pressure this gives $`T=(25/1296)\delta a\, I`$, as in R596. Compatibility at first order does not ensure all higher-order integrated constraints. One may simply omit this exceptional chain from the estimates below.

The metric symplectic momentum is $\sqrt g(K-\theta I)g^{-1}/(2\kappa)$. Its first variation is
$$
 [T-\mathrm{tr}(T)I-(Kh+hK)/2+\theta h]/(2\kappa).
$$
The terms linear in $h$ are self-adjoint for tensor contraction. Only $T_{\rm free}/(2\kappa)$ pairs with TT variations in the antisymmetrized form. Use an orthonormal TT basis. Stream pairs in material coordinates are $`(\sqrt w\,\xi,\sqrt w\,p_1)`$, omitting zero weights. Reader pairs are $(R,P_r)$ at fixed initial internal connection. The longitudinal pair suffices for the main pole. Including all reader momenta allows also variations of vorticity. Fixing circulation instead restricts this family. In the per-volume symplectic normalization the effective Planck constant in R596 units is $1/(\Omega N_{\rm vol})$ when $N_{\rm vol}$ is the number of initial equal volume elements in the same physical units. Changing cross section at fixed longitudinal resolution changes this count.

## 3. What the expansion shows on a material clock

For the section 1 launch, suppress the plane factor and put $`\Theta=\mathrm{tr}\, T`$. Section 2 gives
$$
 T=D_0+\mathcal L\Theta,\qquad D_0=I/2-3nn^T/2,\qquad
 \Theta=\tfrac13 Q:(D_0+\mathcal L\Theta).
$$
The multiplier acts on the full frequencies, including the plane factor. The first iterate from zero is $-u\cos(4z-2\phi)/2$. Each subsequent iterate adds contributions by shifting a mode up or down by 4 and multiplying by a nonnegative number and the phase $e^{\mp2i\phi}$. At a given displacement the path phases agree. Thus the coefficients at $\pm4$ have modulus at least $u/4$ each. The sum beyond the first iteration is $O(r^2)$ in square-sum norm, uniformly in angle. Indeed the two first shifted modes have multipliers $|q_\perp|^2/|q\pm4e_z|^2$, and further steps contract by $1/3$. The same holds with a sufficiently small exponential weight in harmonic index since one step shifts by two indices. In particular after removing the slow plane factor

```math
 T \longrightarrow D_0-\frac{u}{2}\cos(4z-2\phi)\,e_z e_z^T .
```

The normal expansion on the slice $D=1$ has intrinsic scalar readings. The trace gives $\Theta$. The sum of largest and smallest eigenvalue variations gives $E=\Theta-T_{zz}$, since $H$ is a simple eigenvalue with eigenvector $e_z$. These launches have unperturbed initial density. At the input frequency $E-\mathcal R\Theta$ equals $1-3u/2$, where $\mathcal R$ multiplies by $|k_\perp|^2/|k|^2$. Together,

```math
 \|\Theta\|_2^2+\|E-\mathcal R\Theta\|_2^2
 \ \ge\ u^2/8+(1-3u/2)^2\ \ge\ 1/19 .
```

This uses the two shifted frequencies even where the last square vanishes. The scalar comparison avoids choosing axes by coordinating distant orthonormal frames.

**Slicing check.** Displacing the surface forward by $\alpha(x)$ adds $(\dot\theta+\Delta)\alpha$ to the normal expansion trace, and $\dot D\alpha$ to density. The Hessian term comes from tilting the normal. Here $\dot D=-27/8$ and $\dot\theta=-985/128$ by the launch pressures and Raychaudhuri equation. Thus
$$
 \delta\theta-(\dot\theta+\Delta)(\delta D/\dot D)
$$
gives the trace on the fixed-density section. The background scalar eigenvalues are spatially constant, so spatial relabeling contributes nothing. The constant-mean-curvature section exists at linear order since $\dot\theta+\Delta$ has no kernel. In that chart the trace variation is zero by construction. The shifted density retains the information needed to return to $D=1$. Resetting the reader's start event to the new section changes the experiment.

## 4. Propagation through the full active interval

The winding background couples harmonics. We prove the following estimates for the linear equations with a fixed bound on $|q_\perp|$, using the active side of the equation of state through each background cutoff time. For launch data in any fixed physical bandwidth the map to the action in **all** output harmonics has operator norm at most $C(1+1/r)$. For a pure pressure input the bound is $C$. Conversely the rows for a fixed finite output bandwidth on **all** initial harmonics decay exponentially with the initial index, after the same factors are allowed. Constants can depend on bandwidth choices, material parameters and time interval. We make no uniform ultraviolet estimate.

### 4.1 Initial data and clock

For a unit input column at chain index $j$, the coordinate-frame sources before elliptic inversion occupy a fixed number of shifts from $j$ and grow at most polynomially with $1+|j|$. This follows from section 2, including the rotated momenta and the Cartesian TT basis of bounded norm. The only unbounded low-frequency multiplier in the constraint solution is $|k_m|^{-1}\le1/r$. Subsequent applications of $Q:\mathcal L/3$ move at most two indices and contract by $1/3$. Thus the initial coefficient at $m$ satisfies
$$
 |U_m(0)|\le C(1+1/r)(1+|j|)^d e^{-\eta|m-j|}
$$
for some fixed $d$ and $\eta>0$. Finite-order spatial derivatives only change $d$ and possibly reduce $\eta$. For a pressure input drop the $1/r$ term throughout. For the exceptional chain with compatibility imposed and constant coordinates fixed as above one may use $r=1$ in bounds since the first nonconstant frequency has length at least 2.

The action is integrated along the material path starting on the chosen initial slice. In general coordinates its first-order rate is $f'(D)\delta D+f(D)\delta\alpha_{\rm lapse}$. The second term varies proper time at unit background lapse and zero shift. Background velocity and spatial density gradient vanish. The endpoint displacement contributes zero because $f(3/8)=0$. Only the first response through the unperturbed endpoint is required.

### 4.2 A finite range of harmonic shifts

Choose linearized wave gauge relative to the background spacetime connection,

```math
 \bar\nabla^\mu(\delta g^{(4)}_{\mu\nu}-\bar g_{\mu\nu}\mathrm{tr}_{\bar g}\delta g^{(4)}/2)=0 .
```

Start with zero lapse and shift perturbations. This condition fixes their initial time derivatives by first spatial derivatives and background factors. The mixed second derivatives in linearized Ricci are derivatives of the gauge residual, leaving principal part $-\bar g^{\mu\nu}\partial_\mu\partial_\nu/2$ on each metric perturbation. The divergence identity and conserved linearized stress give a homogeneous wave equation for the gauge residual. Its initial value is zero and its normal derivative vanishes by the Hamiltonian and momentum constraints. Indeed at zero residual the normal components of the trace-reversed gauge correction are an invertible multiple of its normal derivatives. This supplies constrained evolution.

At fixed transverse Fourier vector, horizontal derivatives are bounded multipliers. Cartesian coefficients are finite trigonometric polynomials in $2z$. The metric and inverse are rotations of time-only matrices. Each stream has time-only energy and longitudinal velocity, with transverse momentum a rotation of a time-only vector. In **Eulerian** perturbation variables the derivative terms have the following form.

* Metric equations have principal part $\partial_t^2-a_3^{-2}\partial_z^2$. Use characteristic variables $\partial_t\delta g^{(4)}\pm a_3^{-1}\partial_z\delta g^{(4)}$ and retain the undifferentiated metric. All first metric derivatives are algebraic components or bounded transverse multipliers. Stress contains no derivatives of velocities, densities or momenta.
* With orthonormal axial velocity perturbation $v$, the reader has principal equations $\partial_t\delta D+(D/a_3)\partial_z v$ and $\partial_t v+[p_D/(D\mu a_3)]\partial_z\delta D$, with $\mu=d\rho_r/dD$. Their speeds are $\pm\sqrt{p_D/\mu}/a_3$, separated and nonzero through the active endpoint since $D\ge3/8$, $a=1/16$ and the one-sided pressure derivative is positive. The transverse velocities have zero axial speed. The transported coefficient variation is constant in time to first order. Its derivative in the pressure force can be included as fixed forcing costing one input frequency power. The characteristic transformations and their time derivatives are bounded.
* Each stream with coordinate momentum $p$, coordinate number density $w$ and velocity $v_s$ obeys Hamiltonian transport of $p$ and $\partial_t w+\mathrm{div}(w v_s)=0$. Linearized transport force contains first metric derivatives and no derivatives of momentum perturbations apart from the background transport operator. The two transport speeds along $z$ are the same time-only number. In the number equation the extra derivative is $`w\,\partial_z\delta v_s^z`$. Its metric part is controlled by the metric variables. Its momentum part costs one axial derivative. This also holds for a massless stream of positive energy.

Divide each stream density perturbation in harmonic $m$ by $\sqrt{1+|m|}$. This divides the derivative cost between its evolution and its contribution to stress. Bounded shifts change these weights by a bounded ratio. All variables, including the action, now satisfy

```math
 \dot U_m=i(q_z+2m)D_*(t)U_m+
 \sum_{|l-m|\le b} C_{ml}(t)U_l + f_m(t),
 \qquad \|C_{ml}\|\le C\sqrt{1+|m|}.
```

Here $`D_*`$ is real diagonal, $b$ fixed, and $f$ pressure forcing if present. The diagonalizations introduce time-only factors. Background particle energies, scale factors, enthalpy and sound speed in denominators depend only on time. This reduction does not assume a diagonalizable principal symbol for pressureless matter in the unweighted density norm.

### 4.3 Forward and adjoint bounds

Diagonal transport has norm one. Starting in harmonic $l$, an iterated time-ordered integral with $p$ additional factors can reach only $|m-l|\le bp$. Summed over paths its bound is
$$
 \frac{(C_1 t)^p}{p!}(1+|l|+bp)^{p/2}
$$
with finite branching absorbed in $C_1$. Including the weight $e^{\lambda|m-l|}$ replaces $C_1$ by $C_1 e^{b\lambda}$. Bound the last power by $2^p[(1+|l|)^{p/2}+(bp)^{p/2}]$. The first series is exponential in $\sqrt{1+|l|}$, the second converges by the factorial. The kernel from input $l$ to output $m$ is therefore bounded by
$$
 C_\lambda \exp[C_\lambda\sqrt{1+|l|}-\lambda |m-l|].
$$
The same estimate holds for integrated forcing and backward transport with square root based at the starting harmonic. Polynomial factors preserve convergence with a small loss in exponential weight. These absolute series give a termwise differentiable solution unique among solutions with a uniform positive exponential tail. For uniqueness iterate the homogeneous integral equation with zero initial data. At fixed final $m$ bound the remainder after $p$ steps by the same path estimate based at $m$ times the uniform coefficient bound. This tends to zero. Constraint propagation uses the simpler wave version of the estimate.

Compose with the launch bound using $0<\lambda<\eta$. For bounded input index the tail in the output decays exponentially. For bounded output index the sum over $l$ is bounded by $C(1+1/r)e^{-\lambda'|j|}$ for a smaller $\lambda'>0$, absorbing $e^{C_\lambda\sqrt{1+|l|}}$ and polynomial weights. This proves the row and column estimates. The adjoint rows are square summable on the untruncated axial chain. Finite-source solutions and derivatives have rapidly decaying tails, so canonical pairings between these solutions are absolutely convergent Fourier sums. The estimates concern smeared observables. They give no finite local stress for a vacuum with independent fluctuations at unlimited frequency.

For the normalized launch of section 1 the singular division by $r$ has already canceled. The initial data converge as in section 3. Each propagation coefficient at fixed $m,l$ depends continuously on $q$ at zero. The series estimates thus give uniform convergence of the action coefficients and their square sum as $r\to0$, retaining the direction dependence of the limiting tensor. This limit continues nonconstant data. It does not substitute the separately chosen homogeneous pressure solution.

### 4.4 Why the singular response need not give a singular commutator

Here is the pairing argument for the canonical version of these equations. Work on nonexceptional chains paired with their conjugates, using real volume-normalized coordinates. Assume a material Hamiltonian with the comoving pressure parameter $a$ held fixed along each label as in [R595](../Draft-R595/Material.md), canonical particle labels, gravitational symplectic form as above, and a fixed initial embedding of the phase connection. Let $\ell$ map free initial variations to final action and $K_a$ map coefficient variations to that action. Include **all** initial axial harmonics in the canonical pairing, keeping smooth finite-band coefficient probes. Then, with $J$ the real canonical matrix for the form $\omega(X,Y)=X^T JY$ in Darboux coordinates,

```math
 \ell J\ell^* = K_a-K_a^* .
```

In particular, the skew part on fixed-band probes is bounded uniformly in $r$ by the pressure column estimate. Restricting the two factors of $\ell$ independently to a hard cutoff on the free data need not preserve this cancellation.

To see the identity, append the advected coefficient as a coordinate in material labels with conjugate momentum $\eta$. The Hamiltonian has no $\eta$ dependence. At fixed canonical variables its coefficient derivative is the local proper-time rate times $f(D)$ since the velocity terms in differentiating the Legendre transform cancel. Thus the change of $\eta$ is minus the accumulated action. Start the added momenta at zero. The initial metric adjustments for a source have no TT component, so the pullback of the original form has only the free-free term. At the fixed background cutoff the explicit coefficient drops out of the constrained stress to first order because $f=f'=0$. The final physical tangent space of the metric and original material therefore has the same linear constraints with or without the coefficient variation. The added momentum is insensitive to a small final time shift since the rate vanishes there.

Write $MX+Ua$ for the perturbation of the original variables at the end, with $a$ now denoting the coefficient variation. Conservation of the extended form, including $d a\wedge d\eta$, gives
$$
 \omega_f(MX,MY)=\omega(X,Y),\qquad
 \omega_f(MX,Ua)=-\langle a,\ell X\rangle,\qquad
 \omega_f(Ua,Ub)=\langle a,K_a b\rangle-\langle b,K_a a\rangle .
$$
These are classical linearized identities. They can equivalently be obtained by antisymmetrizing the two linearized canonical equations and integrating the spatial derivatives on the periodic volume. On the stated analytic data there are no convergence boundary terms. Gauge directions pair to zero on the common constrained terminal space.

For finite-band $a$, the source tangent $Ua$ has a source-free preimage $Z_a$ modulo gauge. In fact evolve its final constrained data backward with the source set to zero, using the same wave gauge construction. At launch, fix the section by the elliptic time solve and spatial relabeling of section 2. At fixed $r>0$ these operations preserve an exponential tail, with a possible loss in width. The final slice may shift in this representative, which has no effect on the terminal physical pairing. This gives $MZ_a=Ua$ there. Consequently $\omega(X,Z_a)=-\langle a,\ell X\rangle$ for all free analytic $X$, so $`Z_a=J\ell^* a`$. Substituting into the last pairing proves the identity. The estimates in section 4.3 justify the sums without assuming a bounded inverse evolution in the unweighted infinite-dimensional norm. Any separately fixed circulation or extra constraint must be treated by its own reduced canonical form.


## 5. Evaluating the limiting action

At zero radius the continued perturbation depends only on $z$. In the rotating coframe the background evolution is independent of $z$. Rotation of the transverse block of the limiting tensor from section 3 gives, with $\psi=4z-2\phi$, $d=1-3u/2$,

```math
 T_\perp=\frac d2 I_2+\frac{3u}{4}
 \begin{pmatrix}-\cos\psi&\sin\psi\\ \sin\psi&\cos\psi\end{pmatrix},
 \qquad T_{zz}=-d-(u/2)\cos\psi .
```

The two mixed axial-transverse entries are odd under simultaneous reversal of the transverse axes. The gas and radiation sets, background metric and reader are invariant under this reversal. The scalar action is even. The odd sector therefore contributes zero at first order. This argument applies at the limiting axial problem, where transverse derivatives of the envelope vanish.

The even sector obeys exactly [the R597 equations](../Draft-R597/Spatial.md) with initially unperturbed metric and matter. In synchronous gauge the transverse coordinate momenta are conserved in this sector. One can return from wave gauge by the first-order change to normal geodesic coordinates from the same initial slice. This is a linear transport in time with smooth sources. The action including the lapse contribution is unchanged. The homogeneous part of the continued initial expansion is $(1/2,1/2,-1)d$. It is constraint-compatible since it is traceless and orthogonal to the background shear. The harmonic at 4, per unit $u$ using real parts of $e^{i\psi}$, has
$$
 (T_{11},T_{22},T_{12},T_{21},T_{zz})=
 (-3/4,3/4,-3i/4,-3i/4,-1/2).
$$
It is essential to include the last component and both imaginary entries. For example the two transverse momenta in R597 units are $-9/4,-9i/4$. The Hamiltonian constraint gives $T_{zz}=-1/2$ and the momentum constraint gives zero transverse trace.

Write $a_j(l)$ for entry $j$ of the integrated action row in [the R597 adjoint coordinates](../Draft-R597/adjoint.py), zero-based with the imaginary off-diagonal amplitudes stored as real coefficients. Then
$$
 A_\beta=\tfrac12(a_5(0)+a_6(0))-a_9(0),\qquad
 B_\beta=-\tfrac34(a_5(4)-a_6(4)+a_7(4)+a_8(4))-\tfrac12 a_9(4).
$$
The response to the second column is a real multiple of $\cos\psi$ by reflection in the axial equations. Resolving the cosine into its two Fourier coefficients gives section 1. No numerical fit at a small nonzero angle was used.

[The calculation](transverse.py) propagates the unrestricted row backwards at exactly 0 and 4 using the [R597 interval method](../Draft-R597/Reverse.md). It skips the singular substitution of the nonzero-wave constraint at zero. It recomputes the [R595 orbits](../Draft-R595/fluid.py) at order 14, uses the adjoint polynomial graph on reverse slabs of length at most $1/64$, checks strict containment of the integral reach, and encloses the order-10 Taylor remainder on each whole slab. Fixed-point bounds have grid $10^{-32}$. The resulting [intervals](transverse.txt) are independent of the floating-point special-line enclosure in [R599](../Draft-R599/Transfer.md). The script also checks overlap with that calculation, the complex forward equations, 216 numerical launch cases, and the rotation signs. The 3D convergence argument is analytical.

### The angular null depends on which momenta are allowed

If one keeps only the principal frequency, longitudinal drive has a leading null at $u=2/3$. Allow instead the three reader momentum directions and use the source $ir p/\kappa$ times the same plane for any real vector $p$. Define $a=n\cdot p$ and $w=p-an$. Replace $D_0$ in section 3 by
$$
 D_p=a(I-3nn^T)/2-nw^T-wn^T .
$$
The trace equation again puts the leading extra term in the axial entry at frequencies $\pm4$. Thus the principal response is $`-A_\beta (D_p)_{zz}`$ by transverse averaging in the coframe. As a row on $p$ its coefficient divided by $A_\beta$ is
$$
 (1-3u/2)n+2n_z(e_z-n_z n).
$$
Its squared norm is $(1-3u/2)^2+4(1-u)u=1+u-7u^2/4\ge1/4$. The low-frequency reader row alone therefore has a pole in every direction if the two vortical momentum directions also fluctuate. A contribution from one family of columns gives a lower covariance bound for a product isotropic launch. Correlations or squeezed covariances may change the conclusion.

## 6. Which volumes have a divergent pole?

Use a nonzero fixed small physical input band around the origin. For the lower bound allow independent longitudinal reader momentum quadratures throughout that band, and count action harmonics around 0 and $\pm4$. One may instead use only the low harmonics with all reader momentum directions present. For the upper bound allow a fixed finite cutoff on all launch columns and count all action harmonics, or count any fixed finite set of harmonics per chain with the square-summable rows of section 4. Use independent equal variance $1/(2\Omega N_{\rm vol})$ in the chosen canonical chart. This is an extra packet assumption. A finite cutoff on launch data specifies independent free inputs, leaving their constrained sidebands and the full linear dynamics intact.

The spatially averaged action variance is the sum of squared column norms times the common variance. This follows by Parseval and independence, including the two real quadratures for each conjugate pair of nonconstant frequencies. The lower estimate uses section 1 and the upper one section 4. With volume proportional to $N_{\rm vol}$, the infrared term is comparable up to constants to
$$
 \frac1{V}\sum_{0<|q|\le r_0}\frac1{|q|^2}
$$
for a fixed small $r_0>0$, with at most a bounded additional contribution from the other chains. Here $q$ is the reduced vector with $-1\le q_z<1$, so the finitely shifted resonances are counted by the same sum. At fixed horizontal bandwidth the exceptional chain contributes $O(1/V)$ with the separate compatible prescription. Constants depend on the chosen units and bandwidth. Omitting all inputs which carry the pole would remove the lower estimate.

For equal growing lengths in $d$ directions with all other periods fixed, the shell $\max_i|m_i|=j$ in the growing dimensions has $(2j+1)^d-(2j-1)^d$ lattice points. Compare a small ball with inscribed and circumscribed cubes. The mean-square contribution grows linearly with the length for one growing direction, logarithmically for two, and remains of order one for three. Fixed nonzero frequencies in the other directions add only bounded terms.

More generally write the three periods in decreasing order as $2\pi X,2\pi Y,2\pi Z$, with all three growing. The same sum has order
$$
 \boxed{1+\frac{X}{YZ}+\frac{\log Y}{Z}} .
$$
Here is a direct count, using boxes of fixed small wave-number radius $c$ inside or outside the ball. Indices $(i,0,0)$ contribute order $X/(YZ)$ by the convergent inverse-square series. With third index zero and $1\le j\le cY$, the sum over $i$ of $[(i/X)^2+(j/Y)^2]^{-1}$ is of order $XY/j$. For the lower estimate use $|i|\le Xj/Y$, and for the upper compare the decreasing summand with its integral and its central term. This gives order $(\log Y)/Z$. For $1\le k\le cZ$, summing first over $i$ gives at most $C X/\sqrt{(j/Y)^2+(k/Z)^2}$. The $j$ sum is at most $C' XY[1+\log(1+cZ/k)]$ by the same integral comparison and $Z\le Y$. Summing over $k$ and dividing by $XYZ$ gives a uniform bound. A small fixed box separated from the origin supplies the positive constant lower bound.

In a long room with two equal transverse radii $Y=Z=W\le X$, the threshold for bounded mean-square contribution is therefore $W^2$ at least of order $X$. For a thin sheet an additional logarithmic test remains. These counts concern the full set of allowed transverse fluctuations. A source or detector that averages uniformly over the transverse torus selects a different set of modes.

## 7. Scope

The local phase response and the scalar launch observables both retain directional information. Enlarging the cross section can remove the growth of their spatial average while leaving the pole of an individual normalized plane wave intact. The action-row result alone does not give a quantum decoding rate, guarantee small nonlinear corrections, calibrate a physical meter, or imply that complete initial data with unrestricted high-frequency energy are realizable. The input distribution, launch section, pressure law and fixed time interval all matter.

[Eleven Lean statements](Transverse.lean) verify scalar identities and inequalities used in the projection, angle, slicing and mode-count arguments. The [axiom trace](Transverse-log.txt) is included. The constraint inversion, propagation theorem, endpoint projection and volume estimates are mathematical arguments on paper. Run **python -B transverse.py** with NumPy, SciPy, and sibling R595, R597 and R599 folders. The six background calculations use at most three worker processes.
