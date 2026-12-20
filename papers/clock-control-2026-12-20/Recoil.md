# The recoil of a clock that pays for the field

[Illustrated guide](What-a-Meter-Keeps.pdf) · [Record bound](ParityRead.md) · [Material support](Mass.md) · [Force comparison](BalanceSheet.md) · [Checks](Recoil.py) · [Output](Recoil.txt) · [Lean](Motion.lean) · [Finite propagation](CausalMeter.md)

A measuring device is part of the experiment. Even if its hands return to the same place, its casing can have moved. Correcting a known phase in a calculation does nothing to erase a record in the casing. Here we let both devices recoil, give both clocks finite spectra and put their energy into gravitational and inertial masses. We can then compare a force, a supply reading and an interference measurement in the same model.

**Result.** At one explicit scale in the model below the two-clock score of [Pair](Pair.md) exceeds 2.78. Each clock supplies an energy contrast greater than $`0.03\,\hbar/T`$. Delaying A by $T/100$ with opposite signs makes B **gain** more than $`0.00682\,\hbar/T`$. At equal launch times the two-sign momentum contrast on A is about $`14.9273\,\hbar/(cT)`$. Yet the term in A's kick from changing just its own sign has coefficient greater than $`3394\,\hbar/(cT)`$. Even an ideal momentum measurement can fail to identify that sign. The physical distributions themselves can overlap.

**Necessary spread.** The [record inequality](ParityRead.md) requires a root mean square spread **above 16,000** in these momentum units within the two sign preparations at either fixed remote sign. The prepared centres below easily have that spread. The cost is hidden by an average-force calculation.

**Limits.** We choose a quantum field on flat spacetime plus an explicit Newtonian model of the mass terms. The latter is instantaneous, so this device has no claim to exact relativistic locality. We bound the errors in this Hamiltonian. We have no bound on all the terms a covariant material model could add. This is an existence proof at a deliberately extreme size, far beyond a practical experiment. The gravitational interaction, axes, quantum dynamics and measurement rules are inputs. The inference from a coherent response to a limit on a record is more general than this device.

## 1. A finite internal clock and a moving centre

Use length $cT$, time $T$, energy $\hbar/T$ and momentum $\hbar/(cT)$ as units. In these units $c=\hbar=1$ and $G=\epsilon^2$, with $\epsilon=t_{\rm P}/T$. Let $n$ be a positive integer, $h=1/n$, $\epsilon=h^2$. We use $n=10^{54}$ to make the conservative bounds transparent. This ratio of scales is a choice in a sequence of models. There is no statement about a fundamental tick.

Each internal clock is a ring of $16n^2$ sites, with $Q_j=j\epsilon$ modulo 16. Put $S|j\rangle=|j+1\rangle$ and
$$
 B_c=I+(S^\dagger-S)/(2i),\qquad K=B_c/\epsilon,\qquad
 M=m_0 I+B_c,\quad m_0=800,\quad \lambda=m_0+1,\quad A=m_0+2 .
$$
Here $0\le B_c\le2$. In Planck mass units the clock contributes its **whole** internal energy, including the constant offset. The maximum is two Planck masses per clock. The constant rest energy $m_0/\epsilon$ can be dropped from evolution. Let $X,P$ be a laboratory's three-dimensional centre and its conjugate momentum on ordinary space. The kinetic energy is $\epsilon P^2/(2M)$, where $P^2$ sums the three squares. We use that nonrelativistic law even for packet tails. The ring is internal. The physical centres have continuous spectra.

The clock switch $s_i=s_i(Q_i)$ is the periodic version of $s(t)=b_4(t-1)$ of [Drive](Drive.md) on $[0,16]$, supported in $[1,5]$. Use $s_A(t)=s(t-\delta)$ for delays $|\delta|\le1/100$ and $s_B=s$. Their first three suprema through two derivatives are bounded by 1, 2, 4. Let $L=6$. For each run the profiles are fixed in the device. Preparing a translated packet is equivalent at exact grid offsets. There is no external time dependence during evolution.

The real normalized initial ring packet is proportional to $`(n-|j|)_+`$ about site zero. Its mean energy is $1/\epsilon$ and its initial mass spread obeys

```math
 \|(M-\lambda)f\|\le\|(S-I)f\|
 =\sqrt{6/(2n^2+1)}\le 2h .
```

Both norms are invariant under free evolution. Prepare independent minimum Gaussian centres at $X_A^0=0$ and $X_B^0=R e_1$, $R=1/2$, with zero mean momenta and standard deviation $\sigma=\sqrt{\epsilon/\lambda}$ per position coordinate. Start the field in vacuum. Either sign can be in superposition. The free packets, field and signs start mutually independent except for arbitrary entanglement of the signs with a passive reference.

## 2. One Hamiltonian

Use the axial field coupling and vacuum normalization of [Drive, section 5](Drive.md). Its radial probability density $W$ is the average over six independent spherical displacements of radius $1/120$. The raw quadrupole amplitude is $q=q_0/\epsilon$ with $q_0=1/(4\sqrt8)$, giving $\Lambda=1/2$ at $R=1/2$ in the Einstein normalization. Translate its mode vector by $g_X(k)=e^{-ik\cdot X}g(k)$. Choose a normalized, nonnegative radial mass density $W_m$ of radius at most $33/640$ and supremum at most $10^8$. For example use the spherical reference in [Mass, equation 2](Mass.md), fill up to 800 Planck masses with uniform ballast and divide by 800. Its bounds $21q_0/d^2$ on mass and $32q_0/d^5$ on density at $d=1/20$ allow this. Distribute the clock monopole with that same normalized profile. This matches a reference density only. It does not make the clock operate the mechanism in Mass.

Define the double radial averages

```math
 N_{ij}(r)=\int\frac{W_i(x) W_j(y)}{|r+x-y|}\,d^3x\,d^3y,\qquad
 N=N_{mm},\qquad D=\tfrac12\partial_{11} N_{mW}.
```

Here the subscript $W$ means the signed source's shape $W$, before differentiation. For disjoint supports on axis $N(R e_1)=1/R$ and $D(R e_1)=1/R^3$ by the shell theorem. Put $r=X_B-X_A$, $\Phi=a^\dagger+a$ with the smearing shown, and $F=d\Gamma(|k|)$. The proposed effective generator is
$$
 H=F+\sum_i\left[K_i+\epsilon P_i^2/(2M_i)+Z_i s_i\Phi(g_{X_i})\right]+V ,
$$

```math
 \begin{aligned}
 V={}&-\tfrac12N(0)\sum_i M_i^2-N(r)M_A M_B\\
 &-q_0\sum_{i\ne j} Z_i
 \left[s_iM_j D(r)+\tfrac12\{s_i,M_i\}D(0)\right].
 \end{aligned}
 \tag{1}
```

The last sum has two ordered terms. Braces denote the anticommutator. This specifies the ordering of noncommuting mass and clock. The static interaction is the Newton kernel with at least one monopole, including self terms. Its cross coefficient follows by integrating $q_0 Z_i s_i\partial_{11}W/2$ against the normalized mass potential. The two signed drives already exchange a wave with the slow quadrupole limit of [Pair](Pair.md). No duplicate static interaction between them is added. The choice of self terms, omission of further contact terms and treatment of the extended mass as one unit are model inputs. See [Castro-Ruiz, Giacomini and Brukner](https://arxiv.org/abs/1507.01955) for the importance of clocks' energy in gravitational coupling.

Spatial derivatives through order two of $N,D$ in unit directions, including order zero, are bounded by $C=10^{12}$. For $N$ the relative density is radial, normalized and bounded by $10^8$. Inside radius one, the mass enclosed at radius $r$ is at most $4\pi 10^8 r^3/3$. Use the radial force law and its derivative, with enclosed mass at most one outside. The potential is largest at zero, bounded by $2\pi 10^8+1$. For $N_{mW}$ the Fourier representation of the Newton kernel, $|\widehat W_m|\le1$ and $|\widehat W|\le\min(1,(120/|k|)^6)$ give for $0\le j\le4$

```math
 \|\partial^j N_{mW}\|_\infty
 \le(2/\pi)120^{j+1}\big[(j+1)^{-1}+(5-j)^{-1}\big]<C .
```

Thus there is no singular-collision exception for the packet tails.

For fixed $n$ the mass potential is bounded and the field coupling has infinitesimal relative bound as in Drive, by applying the estimates at each position. This gives a self-adjoint generator bounded below on the free domain. Energy and total momentum $P_A+P_B+d\Gamma(k)$ are conserved, the latter by simultaneous translation invariance. Both $Z_i$ commute with $H$. Clocks, recoil and radiation can all carry records after the run. Free outgoing boundary conditions at finite time are not imposed. The centre continuum and residual coupling also distinguish this setup from the pure point exclusion of [Reserve](Reserve.md).

## 3. A finite comparison with the prescribed experiment

The reference evolution keeps the free clocks $K_i$ and uses $\lambda$ in the kinetic energies. In interactions only, replace $s_i,X_i,M_i$ by $s_i(t),X_i^0,\lambda$. Thus the clock and centre packets factor from the sign and field state. Besides a scalar, the added potential contributes a local rotation with phase coefficient $`q_0\lambda[D(R e_1)+D(0)]\int s_i(t)\,dt`$ for each sign. The remote part alone is $\lambda/\sqrt2$ radians. Remove the full calibrated local phases in the readout at each separation. They can be large even in the limit. Radial symmetry and the Poisson equation give $`D(0)=-(2\pi/3)\int W_m W\,d^3x`$, so the self phase can dominate. For the synchronous joint score, with unbiased input signs, a residual local phase coefficient $\theta$ multiplies each corresponding reference correlation by $\cos(2\theta)$. Even $|\theta|\le0.02$ radians per lab retains a score above 2.78 after the vector error by $\cos(0.04)\ge1-0.04^2/2$. We use exact compensation for the individual sign comparisons.

**Clock error.** Let $U=e^{ia Q}$ with $a=2\pi/16$. Write $f(t)=e^{-itK}f$. Since $S^\dagger U=e^{ia\epsilon}U S^\dagger$, expanding the two scalar phases to first order gives

```math
 \|(i[K,U]-iaU)f(t)\|\le a(2h+a\epsilon/2).
```

Indeed the leading term contains $(S^\dagger+S)/2-I$, whose packet norm is at most $2h$. Initially the chord error is at most $ah$. Integrate the Heisenberg equation after multiplying by $e^{-iat}$. The geodesic distance on the ring is at most $\pi/(2a)$ times the chord distance. The root mean square pointer error is therefore at most
$$
 b=\tfrac\pi2[h+L(2h+a\epsilon/2)]<30h .
$$
There is no assumption about vanishing probability of crossing a coordinate cut. The switch error on the free packet is at most $2b$. Write $D_i^c=i[K_i,s_i]$. In components this is one half the sum of the forward and backward first differences of $s_i$ times the correspondingly shifted packets. Hence its operator norm is at most two. Replacing the two differences by derivatives costs at most $4\epsilon$, replacing the shifted packets by the unshifted one costs at most $4h$, and the derivative at the packet differs from $s_i'(t)$ by at most $4b$. In total the rate error is below $130h$.

**Centre error.** On reference packets the root mean square displacement is bounded by $\sqrt3(1+L/2)\sigma<8h$. Also $`\|P_i^2 f_{\rm centre}\|=\sqrt{15}/(4\sigma^2)`$. The difference of the kinetic operators acting on the reference therefore has norm at most $\sqrt{15}(2h)/(8m_0)$ per lab, by $|M_i^{-1}-1/\lambda|\le |M_i-\lambda|/(m_0\lambda)$.

**Field error.** Let $J_p$ be upper bounds on $`\||k|^p g\|`$ for $p=-1/2,0,1/2,1,3/2,2$. We use the integer ceilings in [Recoil.py](Recoil.py) from

```math
 \||k|^p g\|^2\le\frac{120^{6+2p}}{960\pi}
 \left(\frac1{6+2p}+\frac1{6-2p}\right).
```

Exactly as in Drive, the integrated annihilator has a bounded source at each mode. The added translation $e^{-ik\cdot X_i}$ has norm one. Thus $`\|\sqrt F\psi\|\le 2L J_{1/2}`$ on both actual and reference vectors. For up to two spatial derivatives of $\Phi$ in unit directions, the resulting norm on either state is at most
$$
 B=\max_{p=0,1,2}(J_p+4LJ_{1/2}J_{p-1/2}).
$$
This also covers multiplication of the modes by an imaginary phase. On the factorized reference, replacing the centre argument in the field or its first derivative costs at most $8hB$ per lab by integration along each displacement. This last estimate uses factorization only on the reference.

**A common bound.** Put $`U_* = A^2 C`$, $`H_* = 10^4(1+U_*+B)`$. Use these two rates
$$
 R_i^W=i[K_i,H],\qquad R_i^I=-\partial_{X_i^1}H .
$$
They give the loss of clock energy and gain of axial momentum. Define reference rates by making the substitutions **after** taking each commutator or derivative, with $D_i^c$ replaced by $s_i'(t)$. For either rate $R$, both vectors have $`\|R\psi\|\le H_*`$. On the reference vector $\psi^0$, both $`\|(H-H^0)\psi^0\|`$ and $`\|(R-R^0)\psi^0\|`$ are at most $`H_* h`$.

Here is a count for those bounds. Normalize mass by $A$, a clock derivative by 2 and any potential kernel or first derivative by $C$. These normalized factors and the switches have norm at most one. Their individual replacement errors on the reference are at most $2h,65h,16h,60h$ respectively. Each word in the potential, its gradient or its clock rate has at most three factors besides signs. Replace from the right, so the factors already replaced are scalars. This works in either ordering of the self term. The sum of absolute coefficients for any one expression is bounded by $`6U_*`$, including the factor two for a clock derivative since $q_0<1/10$. Thus $`6U_*\cdot3\cdot65h`$ suffices for the potential differences. The two field couplings together cost at most $2(60+8)Bh$, and a single rate at most $(130+2\cdot8)Bh$. The kinetic error is below $2h$. These bounds fit inside $`H_*h`$.

Duhamel's formula and a comparison of the two expectations of the same rate now give

```math
 \|\psi(t)-\psi^0(t)\|\le e=L H_*h,\qquad
 \left|\int_0^L(\langle R\rangle-\langle R^0\rangle_0)\,dt\right|
 \le w=L H_*(2e+h). \tag{2}
```

Clock energy is a bounded observable at each fixed $n$. For momentum the integrated equation follows by translating a centre through the propagator, dividing by the displacement and using the derivative bounds as in Drive. This argument also gives finite second moments of the final momenta. For field energy, commute $e^{i\tau F}$ through each propagator. The quotient of the coupling change by $\tau$ replaces $g$ by $(e^{i\tau |k|}-1)g/\tau$, dominated in modulus by $`|k|\,|g|`$. It has norm on the evolving vector at most $B$ per lab. Starting on vacuum, integration and the limit at zero give $`\|F\psi\|\le 2LB`$ for each path. The two final energy means therefore differ by at most $4LBe$. Mere convergence of vectors would not suffice.

**Kinetic energy of the casing.** Write $`D_*=LH_*`$, $p=\sqrt{3\lambda/4}/h$ and $`d_*=\sqrt3 D_*`$. In Heisenberg form the change of the three-component momentum on the input vector has norm at most $`d_*`$ since all three directional bounds apply. Expand $P_i(t)\psi_{\rm in}$ as $P_i\psi_{\rm in}$ plus this change. In the remaining initial-momentum quadratic form use
$$
 M_i(t)^{-1}-M_i^{-1}=-M_i(t)^{-1}[M_i(t)-M_i]M_i^{-1}.
$$
The clock rate bound holds also on the normalized inputs proportional to $M_i^{-1}P_{i,j}\psi_{\rm in}$. They still start on the field vacuum. Since $M_i=m_0+\epsilon K_i$, the mass difference on those unit vectors is bounded by $`\epsilon D_*`$. The absolute mean kinetic energy change of one centre is thus bounded by

```math
 \frac{\epsilon(2p d_*+d_*^2)}{2m_0}
 +\frac{\epsilon^2 p^2 D_*}{2m_0^2}<2.1\cdot10^{-33}.
```

An appreciable momentum transfer need not cost much kinetic energy for a slowly moving body.

## 4. The force and the record

Let $a,b=\pm1$ here denote the signs. Use $W_i$ for the mean decrease of $K_i$ and $I_i$ for mean momentum change. Reference work gets no net contribution from the static potential since $\int s_i'=0$. The remaining terms are the prescribed work in [Drive, section 4](Drive.md). The retarded mean of the field at A due to B is linear in $b$. Multiplication by $-a s_A$ and a derivative in the receiving position gives $`ab\,\partial_{X_A^1}u`$ upon integration, with $u$ the B-to-A gain of Pair. The self force vanishes by reflection. This is the same receiving derivative as in [BalanceSheet](BalanceSheet.md). At synchronous launch and $R=1/2$,
$$
 I_A^0(a,b)= L\lambda^2/R^2 + g_1(a+b)+g_2 ab,\qquad
 g_1=3q_0\lambda/R^4,\qquad g_2=-\partial_R\alpha .
$$
Here the reference impulses and withdrawals are integrals of the substituted rates. Under the comparison generator alone, the centre momentum and free clock energy are constant. The first two terms come from differentiating (1) at fixed source profiles. The reference impulse of B is opposite. At this point $\alpha=u=w_{\rm gain}$ in the two directions. With the notation of Pair and $x=R$ in our units,

```math
 -\partial_R\alpha=\frac{\Lambda}{R}\mathbb E
 [15a_0-15x a_0'+6x^2 a_0''-x^3 a_0''']\,(R+\zeta),
```

where $a_0$ is the pulse autocorrelation and $\zeta$ sums twelve independent axial shifts uniform on $[-1/120,1/120]$. Keep $q_0$ fixed in taking the derivative. The [rational moments](BalanceSheet.py) give $2g_2=14.92733347\ldots$ and $`7.4085<g_2<7.4734`$. Parity averaging removes $g_1$ and the common acceleration. The two-sign difference costs at most $2w$ in (2).

For the parameter choice above $e<4\cdot10^{-32}$, $w<3\cdot10^{-9}$ and the field energy error is below $1.4\cdot10^{-16}$. The [work contrast](Reserve.md) per clock is at least $923/30720-2w$. The [opposite-sign gain at delay 0.01](BalanceSheet.md) is above $0.00683-w$ for B. These are finite-time expectations, with no claim that a spent clock returns to its initial state. The lab monopole compactness out to radius $1/20$ is bounded by $40 A\epsilon$ using total mass. This diagnostic alone gives no bound on all metric corrections.

Each corrected synchronous single-flip contrast at a fixed other sign is at least $`(1-0.014)\,0.998-2e>0.98`$ by [Pair](Pair.md). Both signs are preserved, so the mean score on the definite inputs is zero. This gives the same floor for $D$ in [ParityRead](ParityRead.md) and for the joint correlations, hence the score above 2.78. The final momentum commutes with the sign measurements. Apply its record inequality in two ways.

* For parity the mean difference exceeds 14.8, so the pooled root mean square width about the two parity means exceeds 36. This width can include large fluctuations from the unknown individual signs.
* Fix the remote sign $b$. Use the usual one-qubit disk with $X_A$ and $Z_A$ in the preparation. The difference between the mean momenta at the two **individual** A signs is at least $2(g_1-g_2-w)$ with $g_1>3394$. Equation (2) of ParityRead requires the root mean square of the two within-sign standard deviations to exceed 16,000. This deduction no longer counts the unknown remote sign as noise. The initial spread $1/(2\sigma)$ in this construction is much larger.

**A stronger limit for the actual packet.** Fix a branch. Its two clocks and two centres together are within trace distance $e$ of exactly the same free packet for all signs, by (2) and partial trace. For two equally likely alternatives the triangle inequality bounds guessing success on these systems by $1/2+e$. This excludes the sign qubits, emitted field and preparation records. It holds even for a perfect measurement.

Suppose the same unknown choice is repeated in $m$ independent fresh runs. For each branch the full actual and comparison vectors have real inner product at least $1-e^2/2$. Products therefore have vector distance at most $`\sqrt m\, e`$, using $(1-e^2/2)^m\ge1-me^2/2$. The free packet on the retained systems is still common. Taking mixtures over branches, even if conditioned on one fixed parity, preserves the bound. The best joint reading of all those clocks and centres has success at most $`1/2+\sqrt m\,e`$. Reaching 75% therefore requires **more than $3.9\cdot10^{61}$ runs** at the extreme parameter choice. This lower bound concerns discriminating two fixed alternatives with these packets. It is neither a cost for the sign measurements nor a universal limit on experiments.

A precise single-run copy and a large response cannot coexist under these assumptions. A large **mean** recoil and a large response can. The implication concerns information preserved in a physical record. It needs no conscious person watching the dial.

## 5. What would break the argument?

The force and work estimates refer to this exact effective generator and a prepared family of packets. A sufficiently narrow measured recoil together with the stipulated response would already fail the preparation and record test. A disagreement only with the force slope could instead expose missing stresses or an incorrect interaction. Recalibrate the local rotations at every separation. The figures assume that accuracy. The internal ring dimension grows as $16n^2$ and position and momentum have not been made finite. A cost in mass has been traded for a very long time, many clock levels and an assumed spatial profile.

Instantaneous mass terms in (1) can transmit effects outside a light cone. Small compactness does not repair that property. The static terms reproduce integrated reference forces, with no equivalence asserted for their detailed time courses. A causal completion must propagate the clock and matter changes, include the stress that holds the orientations, and show that preparing and refreshing the distributed switches leaves no additional distinguishable record. Compare [Danielson, Satishchandran and Wald](https://arxiv.org/abs/2112.10798) on radiation and records. A finite physical implementation, a gravitational experiment and a deduction of the field equations from bounded observation remain open.

[Run the calculation](Recoil.py) with Python 3.9 or later. The bounds use rational arithmetic. The additional free-clock checks are floating-point Fourier evolutions at three small sizes, including the reversed clock as a negative control. The many-body evolution was bounded analytically. It was not simulated at the quoted scale.
