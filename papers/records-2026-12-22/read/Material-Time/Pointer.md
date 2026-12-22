[All studies](../../ORDER.md) · [Original source](../../collection/Material-Time/Pointer.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A Ramsey bit in material time

[Guide](README.md) · [Reduction](Reduction.md) · [Flow derivatives](Response.md) · [Classical tail](../Clock-Tail/Turning.md) · [Ramsey comparison](../Local-Gravity/Ramsey.md)

**What the coupling reads.** On a classical trajectory with initial plateau $xq_0$, a late pulse of the actual clock difference generates the relative phase $2(q_0^2-1/2)+o(1)$, uniformly for $|q_0|\le M$. This statement concerns the term of order $\eta$ in the Hamiltonian, evaluated along the leading trajectory. For a quantum field input one must also control the overlap of the two evolutions. We give the exact observable for that task below.

## 1. Calibrate the pulse before the run

Write $s=S/\sqrt2$, $Y=T-s$, and use the material chart $s=\tau$, $\mathbf R=y$. Choose smooth nonnegative $k,h$ of unit integral in $ds,d^3y$ respectively, with $k$ symmetric about seven and supported in $(6.9,7.1)$, and $h$ supported inside $|y|<0.1$ with $h(0)>0$. For one fixed switch design put

```math
 d_m(s)=I-(s+3/2)E_0,\quad d_*=\frac{H^3}{8\pi}d_m(7),\quad D=x^2d_*,\quad
 w(s,\mathbf R)=\frac{k(s)h(\mathbf R)}{A(s)^6}.
```

Use the **signed** $D\ne0$, with $E_0,I$ for the flat unit plateau, supplied $H>0,x>0$ and the homogeneous scale factor $A(0)=1$ of [Curvature §2](../Clock-Tail/Curvature.md) with $\lambda=1/2$. The detector has no input specifying $q_0$. A wrong gain or clock offset matters.

Choose a fixed $r>0$ in clock units. For example let $`b(Y)=\int_0^Y\chi(t/r)\,dt`$ with $\chi$ smooth, even, between zero and one, equal to one on $[-1,1]$ and zero outside $[-2,2]$. With $Z=\mathrm{diag}(1,-1)$ in basis $|0\rangle,|1\rangle$, use
$$
 F(Y)=b(Y)/D-\tfrac12,\qquad W=w F,\qquad
 \delta\mathcal C_\perp=\eta v W Z,\qquad v=\sqrt{\det q_{ij}} . \tag{1}
$$
Here $q_{ij}$ is the spatial metric. The scalar potential on branch $\sigma=+1,-1$ is $\sigma\eta W$. The pulse vanishes near the initial surface. The blank $-1/2$ compensates the chosen vacuum second moment at the detector. It requires no measurement at preparation and leaves the gravitational source prescription intact. The homogeneous clock difference itself vanishes. The gain is $1/D$ inside the linear range. Clipping acts on **unscaled** $Y$, so the range in normalized units grows as $H^3x^2$ shrinks. There is no uniform bound on the required gain.

## 2. Solve the constraint before reading off the phase

Use the positive clock momentum root of [Reduction](Reduction.md), $P_S=\sqrt\Delta$, and $N=\sqrt2 v/P_S$. The spatial constraint is unchanged by (1). On the common regular chart the two reduced Hamiltonians are

```math
 \mathcal H_\sigma=-\sqrt2\int\sqrt{\Delta-2\sigma\eta v^2 W}\,d^3y
 =\mathcal H_0+\sigma\eta\int NvW\,d^3y+O(\eta^2/D^2).
```

Only the compact pulse contributes to differences. The sign follows from differentiating the negative square root. Equivalently $`Nv\,d\tau\,d^3y=dV_g`$ is proper spacetime volume. Using only the lapse would miss the volume of a rod cell. On the homogeneous solution $N=v=A^3$, explaining the compensator in $w$. No unperturbed lapse is substituted into the constraint.

For $v$ bounded and $\Delta$ bounded away from zero, take $\eta/|D|$ small enough that both roots stay regular. Evaluated at **one common phase point**, the even Taylor terms cancel, giving

```math
 \frac{\mathcal H_+-\mathcal H_-}{\eta}
 =2\int NvW\,d^3y+O(\eta^2/|D|^3).
```

This estimate is on values. Derivatives, changes of trajectory and quantization require separate control. A scalar nonnegative potential in both branches could be obtained by adding $\eta v w(2r/|D|+1/2)I_2$ to (1). It changes the stress and forces and is omitted here.

## 3. Uniform classical calibration

Take the balanced two-clock data of [Turning §§1–2](../Clock-Tail/Turning.md) on a plateau covering the past of the tube. The constant launch on the period-48 torus of [Response](Response.md) supplies precisely these local data. Use the winding rods and a periodized central weight. First evolve without (1). In harmonic coordinates $S/\sqrt2$ equals harmonic time, $\mathbf R-y_{\rm harm}=O_M(x^2)$ in $C^1$ and $g-g_{\rm hom}=O_M(H^2x^2)$ there by the rescaled wave estimates of [Curvature](../Clock-Tail/Curvature.md). Spatial relabelling therefore gives
$$
 Nv/A^6=1+O_M(x^2),\qquad N,v\longrightarrow1 .
$$
Turning states the tail at fixed active reading $t=T$ and fixed rod label. Its uniform pointwise expansion, with plateau $xq_0$, gives

```math
 Y=\frac{H^3x^2}{8\pi}\,q_0^2
 \left[d_m(t)+O_M(H+x^2/H)\right].
```

At $q_0=0$ the difference vanishes exactly. At fixed $s$ one has $t=s+Y$, and $d_m(t)=d_m(s)-E_0Y$. Moving that last linear term to the left changes the coefficient by a factor $1+O_M(H^3x^2)$. The near-identity clock maps stay within the larger interval of validity. In particular $`|Y|<r`$ uniformly for sufficiently small parameters. Since $`\int k(s)d_m(s)\,ds=d_m(7)`$,

```math
 \boxed{\displaystyle
 \Phi(q_0)=2\int d\tau\,d^3y\,NvW
 =2(q_0^2-\tfrac12)+O_M(H+x^2/H) .} \tag{2}
```

The continuum limit here is $H\downarrow0$, $x^2/H\to0$. An absolute perturbation $\delta Y$ of the reading adds at most $`2\sup(Nv/A^6)\|\delta Y\|_\infty/|D|`$ to the change in phase at fixed volume. A fixed absolute tolerance cannot guarantee accuracy in this limit.

For the flow derivatives in [Response](Response.md) put $B_v=Nv/A^6$. At zero signal $B_v=1$ and $Y=0$. Thus $\delta[B_v b(Y)]=\delta Y$ for every first variation. Along the initial signal displacement $a$ alone, $`\partial_a Y|_0=0`$ by signal and probe reversal. Consequently

```math
 \partial_a^2[B_v b(Y)]|_0=\partial_a^2Y|_0,\qquad
 \int k h\,B_v|_0\,d\tau\,d^3y=1 .
```

The lapse and volume add no linear noise or quadratic signal term in the amplified part. The blank has no amplification. These identities hold on a symmetric regularized chart agreeing near the orbit. At fixed spatial cutoff and fixed $H$, the quadratic signal gain is $`d_{N,H}/d_*`$, where $d_{N,H}$ is half the second derivative of $Y$ integrated against $k h$ in the label measure. The subscript $N$ denotes the Fourier cutoff.

There is a useful classical check with the pulse turned on. Each scalar branch follows from adding $`-\sigma\eta\int W\,dV_g`$ to the action. Its direct stress $-\sigma\eta Wg_{\mu\nu}$ and the forces $`-\sigma\eta\,\partial_\phi W`$ in $D_g\phi$ exchange divergence exactly. In particular $S$ can cease to be harmonic. Use an independent harmonic chart for evolution and transform to material labels afterwards. In that chart the potential is a smooth linear combination of $wb(Y)$ and $w$ with coefficients of size $O(\eta/|D|)$ for $|D|\le1$. The bounded-slab wave difference estimate with spare derivatives gives $C^1$ changes $O_M(\eta/|D|)$ in fields and metric. Indeed the data agree, all source derivatives of the added potential have this bound on a common neighborhood, and the difference energy obeys $e'\le C_M(e+\eta/|D|)$ through the fixed slab. The regular material inverse preserves the estimate. Thus inserting either perturbed classical trajectory into the integral in (2) changes it by at most $O_M(\eta/D^2)$. This suffices if $\eta=o(D^2)$. At $\sqrt\eta$ comparable to $|D|$ this argument alone cannot discard the response of the clocks to the detector.

## 4. A fixed basis and an exact bit formula

Prepare $(|0\rangle+|1\rangle)/\sqrt2$ and test at the end against $(|0\rangle+e^{i\varphi}|1\rangle)/\sqrt2$, with $\varphi=\tfrac52\arctan(2)-1$. The normalized Schrödinger equation is $`i\eta\,\partial_\tau U_\sigma=\widehat{\mathcal H}_\sigma U_\sigma`$. Whenever a regularized dynamics supplies the two unitary propagators, the total propagator is exactly block diagonal in this basis. For an initial field and geometry state $\rho$ the click probability is

```math
 \boxed{\displaystyle p=\tfrac12\left[1+\mathrm{Re}
 \left(e^{-i\varphi}\mathrm{Tr}(\rho\,U_+^\dagger U_-)\right)\right].}
```

On a prescribed classical path the order-$`\eta`$ spin Hamiltonian gives phases $e^{-i\Phi/2}$ and $e^{i\Phi/2}$, hence $e^{i\Phi}$ in the overlap. Equation (2) fixes the area and orientation for [Ramsey §2](../Local-Gravity/Ramsey.md). The two spin projectors commute exactly. The field generators in different branches or at different times need not commute. Replacing the overlap by the exponential of an integrated operator without a propagation argument would lose this distinction.

## 5. Separate classical realizations and their limits

A single spin coupled to the spatial integral in §2 is a **shared register**. Label support confines its coupling region. It does not supply a finite-speed quantum channel collecting information from that entire region into a point.

A classical covariant realization of the two branch potentials uses the material current $J$ defined by
$$
 \iota_J dV_g=dR^1\wedge dR^2\wedge dR^3 .
$$
Choose future orientation. Near this background $J$ is timelike, $J^\mu\partial_\mu R^i=0$, and $\nabla_\mu(h(\mathbf R)J^\mu)=0$ by exterior differentiation. In the material chart $J^\tau=1/(Nv)$ and $J^i=0$, so the total weight on each slice is one. For a unit internal spinor $z$ carried at each label consider
$$
 \eta\int h(\mathbf R)\left[
 \tfrac i2 J^\mu(z^\dagger\partial_\mu z-\partial_\mu z^\dagger z)
 -k(s)A(s)^{-6}F(Y)z^\dagger Zz\right]dV_g .
$$
Vary the complex components and impose unit norm initially. On $h>0$ this gives $`i\partial_\tau z=Nv\,k A^{-6}F Zz`$, preserving norm and $z^\dagger Zz$. In either eigenbranch the kinetic term is a total derivative since the current is conserved. The remaining action is precisely that branch of (1). The transport matrices along each classical worldline commute. With the same balanced initial spinor $z_0$ everywhere, $z=e^{-i\alpha Z}z_0$ has zero charge and $z^\dagger dz=0$, so this classical expectation model exerts zero detector force. The relative phase at the central rod alone obeys (2) because the estimates are pointwise and the leading coefficient is spatially constant. This gives a local internal-state comparison. It supplies a family of transported states and no coherent merging of distinct quantum registers. A vanishing mean force cannot establish vanishing quantum force fluctuations.

There is also a **label-volume variant**. Replace $dV_g/A^6$ in the potential by $ds\wedge dR^1\wedge dR^2\wedge dR^3$. This density is covariant and metric independent. As derived in [Reduction](Reduction.md), each branch then adds exactly $`\sigma\eta\int k h F\,d^3y`$ to the reduced Hamiltonian, with reciprocal label forces. In (2) the factor $Nv/A^6$ becomes one. This modification changes the dynamical model while retaining the leading calibration.
