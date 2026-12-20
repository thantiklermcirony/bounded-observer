# A finite meter that has to wait for the signal

[Guide](One-Axis-Is-Not-Enough.pdf) · [Why light matters](LightTest.md) · [Turn one source](Polarize.md) · [Instantaneous comparison](Recoil.md) · [Arithmetic](CausalMeter.py) · [Results](CausalMeter.txt) · [Lean](LightCone.lean)

Flip the sign in A when the pulse starts. Read B early, before anything travelling at light speed can get there. In the model below **every B reading is unchanged**. The instantaneous terms of Recoil predict a signed momentum difference of magnitude greater than 2.29 at this time. Yet the final two impulses at the matching masses agree within the bounds of the two models.

This removes an instantaneous interlab force from an existence example and uncovers an ambiguity. **One scalar wave** suffices here. At a common axial orientation it reproduces the prescribed spin-two pulse response, the vacuum loss of contrast, the net Newtonian impulses and the two clock withdrawals. The finite-device errors in this paper refer to the new scalar Hamiltonian. Agreement of this experiment cannot establish that the carrier has spin two.

The construction has no direct coupling between labs, no static external field and no hidden reference mass that must know a sign. Its internal clocks and three displacement readings per lab have finite spectra. The field and surrounding space remain continuous. The device is treated as one unit inside each small ball. We establish signal locality **between the two balls**, without deriving relativistic motion or locality of components inside either one. This scalar example is not a viable universal theory of gravity. [LightTest](LightTest.md) explains why.

## 1. The laboratory

Use the units, finite ring clocks and pulses of [Recoil](Recoil.md). Distances are in $cT$, times in $T$, energy in $\hbar/T$ and momenta in $\hbar/(cT)$. Set $n=10^{58}$, $h=1/n$, $N=n^2$, $\epsilon=h^2$. In these units $G=\epsilon^2$. The clock has $16N$ sites with nearest-neighbour shift $S$. Its energy is $K=[I+(S^\dagger-S)/(2i)]/\epsilon$. Set $M=m_0+\epsilon K$, in Planck units, $\lambda=m_0+1$, $A=m_0+2$. Use $m_0=800$ or $10000$. The full clock energy enters the inertia and the monopole charge. The independent initial ring packets are proportional to $`(n-|j|)_+`$ around zero. The local signs are qubits $Z_i$.

The programmed switch at B is the cubic spline $s(t)=b_4(t-1)$ supported on $[1,5]$ and extended with period 16. At A use $s(t-\delta)$ with $|\delta|\le0.01$. In the Hamiltonian these are functions $s_i(Q_i)$ of the **internal** coordinates $Q_j=j/N$. Observe the interval $0\le t\le L=6$.

**Finite displacements.** For each component of each centre use $N$ spins, initially all in the $+1$ state of $\sigma_x$. These ancillary spins are distinct from the sign and clock. Define
$$
 Y=\frac{\ell}{N}\sum_j\sigma_z^j,\qquad
 P=-\frac{1}{2\ell}\sum_j\sigma_y^j,\qquad
 C=\frac1N\sum_j\sigma_x^j,\qquad \ell=1/200 .
$$
The symmetric subspace of dimension $N+1$ suffices. We have $[Y,P]=iC$, $[P,C]=iY/\ell^2$. The reading $P$ is a finite generator calibrated near the initial alignment $C=1$. It is not a canonical translation generator on all states. The kinetic law is $\epsilon\mathbf P_i^2/(2M_i)$. The coupling point is $\mathbf X_i=\mathbf X_i^0+\mathbf Y_i$ where $\mathbf X_A^0=0$ and $\mathbf X_B^0=R e_1$, $R=1/2$. This is a confined displacement relative to a support. Momentum of an isolated freely translating apparatus does not follow from this model. Its calibrated kick is an actual change in a bounded observable of the device.

## 2. One field and no direct potential

Use a massless scalar field with $F=d\Gamma(k)$, $k=|\mathbf k|$. Write $\Phi(g)=a^\dagger(g)+a(g)$ with one-particle measure $d^3k$. Coupling a real density $\rho$ to this field means using

```math
 g[\rho](\mathbf k)=\frac{\sqrt{4\pi}\,\widehat\rho(\mathbf k)}
 {(2\pi)^{3/2}\sqrt{2k}},\qquad
 \widehat\rho(\mathbf k)=\int e^{-i\mathbf k\cdot x}\rho(x)\,d^3x.
```

Here $\sqrt G$ has already been absorbed into the density in Planck units. Translate the following mode vectors to $\mathbf X_i$ by the multiplier $e^{-i\mathbf k\cdot\mathbf X_i}$,
$$
 g_m=g[W_m],\qquad
 g_q=g[q_0(\partial_{11}-\nabla^2)W/2],\qquad q_0=1/(4\sqrt8).
$$
The normalized $W$ averages six spherical shells of radius $1/120$ as in Drive. The new normalized $W_m$ is a uniform solid ball of radius $1/16$ convolved with six shells of radius $1/960$. It vanishes beyond $11/160$. Its plateau extends to $9/160$, enough to cover the reference in [Mass](Mass.md). With $m_0=10000$ its plateau density exceeds the bound $`32q_0\,20^5`$ on that reference. The comparison is about room for stationary matter. The derivative term in this scalar charge is not the energy density of those material streams.

The generator is
$$
 H=F+\sum_i\left[K_i+\frac{\epsilon\mathbf P_i^2}{2M_i}
       +M_i\Phi(g_{m,\mathbf X_i})+Z_i s_i(Q_i)\Phi(g_{q,\mathbf X_i})\right].
 \tag{1}
$$
All mass operators are local. No interaction contains both labels. Mass and switch need not commute with each other. We start the field on the ordinary vacuum at time zero and include the ensuing transient of **both** monopoles. The choice costs initial field preparation. It is not a stationary dressed ground state. The bounded device factors and finite norms of $g,g/\sqrt k$ give self-adjointness on the free domain and a lower bound by the annihilator estimate in [Drive](Drive.md). The generator conserves total energy during an unperturbed run.

**The early reading.** All points of either coupling stay inside a ball of radius $11/160+\sqrt3\ell<0.08$. The balls have gap greater than 0.34. Over any time slab shorter than 0.34, free interaction-picture couplings of different labs commute at every pair of times. Indeed the free wave commutator vanishes at spacelike separation, including after the spatial derivatives. The finitely many spatial spectral projectors act only on their own devices. Their free rotations cannot enlarge the union of their spatial supports. The statement holds for the bounded exponentials by the Weyl relations and spectral resolution of the local coefficients of each term. One may split the two local terms in a time slicing. Equivalently, on finite-particle vectors the chronological series converges absolutely by the creation and annihilation bounds of order $\sqrt{j+1}$ after $j$ insertions and the ordered-time factorial. The cross factors can be regrouped. This gives commuting lab evolutions on the slab even if the state at its start is correlated.

Consequently a local unitary in A at $t=1$ cannot change any B-device distribution by $t=1.30$. The same holds for a nonselective local operation by adding an ancilla. Postselection would be a different comparison. Spatially extended detector models can fail stricter covariance or internal locality tests. See [Martín-Martínez](https://arxiv.org/abs/1509.07864) and [Martín-Martínez, Perche and Torres](https://arxiv.org/abs/2006.12514).

For this early comparison use the published $m_0=800$ in [Recoil](Recoil.md). Start that model with definite positive A sign and compare a flip at $t=1$ with no flip. The fixed-time intervention preserves its comparison bound by unitarity. In the reference the transmitted tidal pulse has not arrived. The instantaneous potential contributes a difference in B's integrated force of magnitude

```math
 2g_1\int_1^{1.30}s(t)\,dt=2g_1(0.30)^4/24,\qquad
 g_1=3q_0\lambda/R^4>3394.
```

With the two errors of less than $10^{-5}$ each the predicted difference remains above 2.29. That example was an effective static approximation. It fails this timing test as an exact interlab law. Detecting such a mean shift in broad packets would require a separate sampling analysis.

## 3. What the wave delivers

First hold the coupling points at their nominal positions, use $\lambda$ for each monopole and prescribe $s_i(t)$. Keep the clocks and the displacement registers evolving freely with the kinetic masses replaced by $\lambda$. This is the comparison path. Forces and clock withdrawals below are integrals of the corresponding **rates** of (1), evaluated at the reference settings after taking the derivatives. The comparison packets themselves are free.

In this path the field is Gaussian and driven linearly. Its retarded response in the receiving action is the kernel $\delta(t-r)/r$, times the two density factors, by the wave equation or the sine commutator. The force is its derivative in the receiving position. The following time identities hold for every distance between the supports, since that distance is below 0.66 and both signed pulses fit between 0.99 and 5.01.

* **Two masses.** A constant source starting at zero produces $\mathbf1_{t>r}/r$ at its receiver. Its integral to $L$ is $(L-r)/r=L/r-1$. The derivative of the last term is zero. Taking the derivative after integration includes the front of the wave. The axial impulse on A is $L\lambda^2/R^2$ after radial averaging. Omitting the front would give a different result.
* **One signed pulse and one mass.** By the time a signed receiver starts, all mass fronts have passed it. Conversely a mass receiver sees the whole signed pulse by $L$. Both time integrals therefore give $\int s_i/r=1/r$ before the spatial derivatives. Off contact $(\partial_{11}-\nabla^2)(1/R)/2=1/R^3$ on axis. The integrated force in A includes $3q_0\lambda(a+b)/R^4$ for signs $a,b$. At a signed port, the constant field of either mass gives zero work because $\int s_i'=0$. An even radial self profile has zero mean force from itself by reflection. Its local phase generally differs from the self phase of Recoil.
* **Two signed pulses.** In wave-vector space the numerator of the retarded kernel is $\pi q_0^2(k_2^2+k_3^2)^2$ times the two profiles. This is exactly the axial tensor multiplier in [BalanceSheet](BalanceSheet.md) away from contact. The integrated mode norm is the same too. The angular mean of $(1-\hat k_1^2)^2$ is $8/15$. With $q_0^2=1/128$ the radial vacuum weight is $k^5|\widehat W|^2/(960\pi)$ as in [Pair](Pair.md). Indeed the scalar and axial tensor vacuum two-point functions agree for every relative translation of these signed profiles. For Gaussian fields this fixes all ordered products of the probed linear fields. It does not equate other components or the tensor and scalar mass dynamics.

To see the local phase correction, displace the field by the comparison solution of the two mass sources alone. Their drive disappears and induces a classical potential at the signed ports. Throughout the prescribed pulses this potential is static. Write $N_{mW}$ for the Newton kernel averaged over the two indicated profiles. For each sign the additional phase coefficient is

```math
 q_0\lambda\left[R^{-3}+\tfrac12(\partial_{11}-\nabla^2)N_{mW}(0)\right]\int s_i(t)\,dt .
```

It can be removed by a local rotation. The scalar self coefficient uses $+4\pi\int W_m W/3$ for the derivative term by radial symmetry and Poisson's equation. The remaining fluctuation field starts on the vacuum. At the end the displacement common to all signs disappears under the field trace. This is a finite-time displacement. An infinite static cloud of massless quanta need not be a vacuum Fock vector.

**What to subtract from the energy meter.** Repeat the preparation with the two signed switches disabled, keeping both monopoles. In the comparison paths subtract the final free field energies. The result is precisely the free energy from the signed drives alone. To verify, expand the square of the coherent mode amplitude. Each mixed term between mass and signed contributions contains

```math
 \int_0^L dt'\int_0^L dt\,s_i(t)
 \int d^3k\,\overline{\widehat\rho_m(\mathbf k)}
             \widehat\rho_q(\mathbf k)\cos(k(t-t')) ,
```

up to a real prefactor. Spatial translation is included in the Fourier transforms. The spatially odd part integrates to zero. Integrating $t'$ gives $[\sin(kt)+\sin(k(L-t))]/k$. In three spatial dimensions each inverse transform is supported on the corresponding sphere. Both radii exceed every separation of the smears whenever $s_i(t)\ne0$. Thus the mixed term is zero, also for self profiles. This uses the sharp support of the three-dimensional wave kernel. The energy of the initial mass adjustment itself is not assigned to the switches.

## 4. Finite registers and unbounded field observables

Here are bounds comparing the genuine evolutions. They apply to the run with signs, the run without signs, either delay considered, each definite branch and a coherent sign input. Write $\psi^0$ for the comparison and $\psi$ for the actual vector. Put
$$
 J_p=A J_p^m+J_p^q,\qquad
 B=\max_{p=0,1,2}\big(J_p+4LJ_{1/2}J_{p-1/2}\big).
$$
Use integer ceilings for the following bounds on the norms of $k^p g_m,k^p g_q$ respectively, for $-1/2\le p\le2$ in half steps,
$$
 (J_{p,\rm raw}^m)^2=\frac{960^{2+2p}}{3}
 \left(\frac1{2+2p}+\frac1{10-2p}\right),\qquad
 (J_{p,\rm raw}^q)^2=\frac{120^{6+2p}}{2880}
 \left(\frac1{6+2p}+\frac1{6-2p}\right).
$$
The mass integral is bounded by $\pi^{-1}\int k^{1+2p}|\mathrm{sinc}(k/960)|^{12}dk$ on positive frequencies. Bound the solid ball transform by one. For the signed profile use the vacuum weight of section 3. Split both integrals at the indicated scale and use $\pi>3$.

On either path the integrated annihilator acting on the initial vacuum has norm with weight $\sqrt k$ at most $2LJ_{1/2}$ by the same argument as [Recoil, section 3](Recoil.md). The mass and switch at different times need not commute. At a fixed mode their norms are bounded by $A$ and one. Consequently the sum of the norms, with these weights, of the mass and signed field actions on a vector on either path is at most $B$ per site, also for one or two spatial derivatives. This applies to a field evaluated at any position that is a function of the commuting displacement components, by resolving those components first. The same estimates with a factor of $i$ in the modes apply to the energy commutator.

On each free clock use the bounds of Recoil,

```math
 \|(M-\lambda)f\|\le2h,\quad
 \|(s_i(Q_i)-s_i(t))f\|\le60h,\quad
 \|(i[K_i,s_i]-s_i'(t))f\|\le130h .
```

The clock rate operator has norm at most two. For one free displacement register, $`\|P f\|=1/(2\ell h)`$ and $`\|P^2 f\|=\sqrt{3N^2-2N}/(4\ell^2)`$ by the second and fourth moments of independent symmetric signs. These stay fixed. Initially $`\|Yf\|=\ell h`$ and $(C-I)f=0$. The two commutators in section 1 imply

```math
 \|Y f(t)\|\le\ell h+d,\qquad \|(C-I)f(t)\|\le d/\ell,
 \qquad d=\frac{L(1+h)h}{2\ell\lambda}.
```

For example $`\| (PC+CP)f\|\le2\|P f\|+1/\ell`$ by commuting $P$ through $C$. For the second bound use $`\|[P,C]\|\le1/\ell`$ and $`\|[P,[P,C]]\|\le1/\ell^2`$. Thus each component has root mean square displacement below $h$ and alignment error at most $160h$. The kinetic energy substitution costs less than $h$ per site since $`\|\mathbf P^2 f\|\le60000/h^2`$ and the inverse-mass error is at most $2h/(m_0\lambda)$ in norm on the free clock.

**Which force does a finite device measure?** Let $V(Y)$ be one term of the interaction, keeping the other components implicit. If $Y_{-j}=Y-\ell\sigma_z^j/N$, then exactly
$$
 i[V,P]=-\frac1N\sum_j\sigma_x^j
 \frac{V(Y_{-j}+\ell/N)-V(Y_{-j}-\ell/N)}{2\ell/N}.
$$
This follows by taking the two diagonal entries in spin $j$. The difference quotient is an average first derivative. Its norm on the actual path is controlled by the field bound before multiplying by the spin flip. On the comparison path all displacement registers factor. Replacing the derivative by that at the nominal centre costs at most $3hB$ since the sample position has root mean square distance at most $\sqrt3 h+2\ell/N$ and second derivatives are bounded in the stated sense. The remaining average spin flip is $C$, which can be replaced by one at cost $160hB$. This proves control of a real momentum reading without an exact canonical commutation relation in finite dimension.

**A joint error estimate.** Put $`H_*=10^4(1+B)`$, $`e=LH_*h`$, $`w=LH_*(2e+h)`$. The difference of the generators acting on the comparison vector has norm at most $`H_*h`$. The kinetic estimate above and two field terms at each lab suffice, using replacement costs $2h,60h$ for their coefficients and $2hB$ per spatial substitution. For each rate $i[K_i,H]$ or $i[H,P_i]$ the norm on either path is below $`H_*`$, and the substitution on the comparison vector costs at most $`H_*h`$. For the first use the derivative switch error and the bound of two on the rate of the switch. For the second use the finite difference above. The mass term commutes with $K_i$. Thus Duhamel's formula and comparison of the expectations of the **same** rate on the two states give

```math
 \|\psi-\psi^0\|\le e,\qquad
 |\mathrm{actual\ change}-\mathrm{integrated\ reference\ rate}|\le w
```

for withdrawal from each clock and impulse of each displacement register with the corresponding sign convention. Applying the field rotation argument of Recoil gives $`\|F\psi\|,\|F\psi^0\|\le2LB`$. The error in the difference of final field energies across the two runs is therefore at most $8LBe$. This stronger estimate is needed because the field energy is unbounded.

## 5. What survived

In the [certificate](CausalMeter.txt) the larger of the two state bounds is below $1.6\cdot10^{-33}$. Each mean withdrawal and kick differs from the corresponding reference rate integral by less than $5.1\cdot10^{-8}$. The field energy after subtraction has error below $2.1\cdot10^{-11}$.

Using the same sign settings and phase correction as [Pair](Pair.md) gives the following conditional predictions, with $\Delta$ denoting the mean for equal signs minus the mean for opposite signs.

| Reading | Value in the model |
| --- | ---: |
| Synchronous expected joint score | above 2.78 |
| $\Delta$ of each free clock withdrawal | above 0.03 |
| Gain by B with opposite signs when A starts 0.01 later | above 0.00682 |
| Synchronous $\Delta$ of the A impulse | approximately 14.92733 |
| Effect on any B-device reading of an A flip 0.30 earlier | exactly zero |

Indeed each corrected single-flip contrast exceeds $0.986\cdot0.998-2e$. The clock inequalities use $923/30720-2w$ and $0.00683-w$ from [Reserve](Reserve.md) and [BalanceSheet](BalanceSheet.md). The synchronous reference impulse is $`L\lambda^2/R^2+3q_0\lambda(a+b)/R^4-ab\,\partial_R\alpha`$, with the pulse gain $\alpha$ of Pair. Only the last term survives the two-sign contrast. The large single-sign component and the [record constraint](ParityRead.md) survive as well. The registers, while finite, are enormously broad in momentum. These bounds are analytical. We do not claim to simulate $10^{116}$ spins.

One can omit the finite rails and use the unconstrained free centres of Recoil instead. Translation symmetry would then give total momentum conservation, but the free nonrelativistic packets lack compact spatial support. The strict early-time theorem was proved for the confined devices above. Even for them, the scalar charge changing with clock energy is an assumed coupling. Constructing a conserved stress for a distributed quantum apparatus, including the supports, is a separate requirement. A scalar explanation of one measurement survives all the end readings while failing [other orientations](Polarize.md), [a spherical transfer](Charge.md) and the [universal light test](LightTest.md).
