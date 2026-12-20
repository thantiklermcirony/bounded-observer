# Two local clocks that pay for the field

[Illustrated guide](When-the-Meter-Returns.pdf) · [What was missing](Reserve.md) · [Prescribed pulses](Pair.md) · [Duration test](Window.md) · [Closed carrier](EchoClock.md) · [Calculation](Drive.py) · [Results](Drive.txt) · [Cheaper clock](ClockCost.md) · [A moving device](Recoil.md)

The outgoing energy depends on the two signs together. How can two initially independent sources pay it? Here each lab has a moving internal pointer. The same pointer that turns its interaction on and off loses kinetic energy through the local force. The field carries influence between labs. Setting the pointer in motion before the run replaces a schedule imposed during the interaction.

**Result in the specified Hamiltonian model.** A bounded-below time-independent Hamiltonian with two continuous local clocks approximates the prescribed radial experiment of Pair during a fixed finite time. It produces the phase by exchange, preserves the score above 2.78 for an explicit choice of parameters and supplies the outgoing energy to a controlled error. The clocks have finite mean energy for every chosen accuracy. There is no fixed energy cap as the error tends to zero.

There is a stronger test than the sum in [Reserve](Reserve.md). Delay A while keeping B fixed. In the limit **each phase slope predicts a separate supply reading**. Write $\Delta W_i$ for half the sum of withdrawals at equal signs minus half the sum at opposite signs, using all four sign choices. With the phase conventions in Reserve,
$$
 \Delta W_A=\hbar\phi_A'(0),\qquad
 \Delta W_B=-\hbar\phi_B'(0) .
$$
The derivatives are those of the target prescribed experiment. A finite implementation must include timing, phase and supply errors. We prove finite-time bounds below and do not interchange a derivative with a limiting operation.

This uses an effective qubit coupled to a smeared tidal observable in a flat linear quantum field. Each laboratory is treated as one device. We do not obtain the complete stress, finite signal speed inside the device, gravitational field of its energy supply, thermal reset or the origin of the quantum rules. The values used for an existence proof are extreme. Extending them to a self-gravitating source would be unjustified.

## 1. One generator, including the supplies

Use $\hbar=1$ until restoring units. The free bosonic energy is $F=d\Gamma(\omega)$, with $\omega=|\mathbf k|$ as in Pair. Use $\Phi(g)=a^\dagger(g)+a(g)$ with $`\|g\|,\|g/\sqrt\omega\|,\|\sqrt\omega g\|`$ finite. The functions $g_i$ already contain the axial tidal coupling, strength, polarization, fixed centre and compact radial smearing of each source. For two independent internal positions $Q_i$ and momenta $P_i$ on real lines, use
$$
 H=F+\sum_{i=A,B}\left[\frac{P_i^2}{2M_i}+ Z_i s_i(Q_i)\Phi(g_i)\right].
 \tag{1}
$$
The labels are degenerate. The real switching functions are twice continuously differentiable with compact support. The only command choices during preparation are initial conditions. The two $Z_i$ commute with $H$. For other ways of using a clock in autonomous control see [Woods, Silva and Oppenheim](https://arxiv.org/abs/1607.04591).

Write $s_{mi}=\sup |s_i^{(m)}|$ for $m=0,1,2$, and $`G_i=\|g_i\|`$, $`h_i=\|g_i/\sqrt\omega\|`$, $`j_i=\|\sqrt\omega g_i\|`$. For a unit vector the annihilation estimate is $`h_i\|F^{1/2}\psi\|`$, by Cauchy–Schwarz in the annihilation integral. The creation norm squared is its annihilation counterpart squared plus $G_i^2$. The interaction is infinitesimally bounded relative to the free Hamiltonian, so the sum is self-adjoint on the free domain by Kato–Rellich. The expectation of the interaction has magnitude at most $2\sum_i s_{0i}h_i\sqrt{\langle F\rangle}$. Thus $H\ge-(\sum_i s_{0i}h_i)^2$ and its expectation is conserved.

The clock coordinate measures internal progress. Unit velocity means one unit of this coordinate per unit time. Each free clock has a nonnegative energy with continuous spectrum and an energy spread. This internal rate implies no physical motion at light speed.

**Interlab locality.** In the interaction picture the free internal operators in distinct labs commute. The field commutator of the two axial probes is a spatial derivative of the wave commutator, since $|\mathbf k|^4\Pi_{11,11}=(k_2^2+k_3^2)^2/2$. Thus cross terms commute for time differences below the distance between the two spatial supports in wave units. Equivalently, on such an interval the interactions of one lab commute with those of the other, so their ordered unitaries factor and one cannot change the other's local marginal. This uses the free-field Weyl relations and bounded clock functions, by spectral resolution and time slicing. No independent instantaneous potential has been added. One clock controlling an extended spatial smear is still an assumption about each lab.

## 2. Comparison over a fixed time

Start with field vacuum, independent clocks and arbitrary label state, possibly with a reference. Put $\langle Q_i\rangle=q_i$, $\langle P_i\rangle=M_i$, and set

```math
 \sigma_i=\|(Q_i-q_i)\psi_0\|,\qquad d_i=\|(P_i-M_i)\psi_0\| .
```

The clock packets are in the free domain, supported where the initial interaction is zero. Compare to the same clocks evolving freely and the prescribed field drive $s_i(q_i+t)$ over $[0,L]$, with both prescribed switches zero at the ends. Write $\psi$ for the actual vector and $\psi^0$ for the comparison.

On both evolutions

```math
 \sqrt{\langle F\rangle_t}\le L\sum_i s_{0i}j_i,\qquad
 \|\Phi(g_i)\psi(t)\|,\ \|\Phi(g_i)\psi^0(t)\|\le B_i=G_i+2h_i L\sum_k s_{0k}j_k .
```

For example the Heisenberg annihilator at momentum $k$ is its free evolution minus $i\sum_i g_i(k)\int_0^t e^{-i\omega(k)(t-u)}Z_i s_i(Q_i(u))du$. The free part kills the input. Take the norm with weight $\sqrt{\omega(k)}$ and use the triangle inequality. This identity follows by smearing the linear Heisenberg equation on a finite-particle core, first on bounded frequency bands away from zero. The integrated source is bounded for each smeared mode. Taking the weighted norm over increasing bands gives the displayed estimate. It requires no classical approximation to the clocks.

Free propagation gives a distance in root mean square from the programmed position at most $b_i=\sigma_i+Ld_i/M_i$. Duhamel's formula with the difference of the two interactions applied to the comparison vector gives

```math
 \|\psi(t)-\psi^0(t)\|\le e=L\sum_i s_{1i} b_i B_i.
 \tag{2}
```

Indeed the free clocks factor from the prescribed field and label state. On each packet the difference of the two switch functions has norm at most $s_{1i}b_i$. No approximation of the actual clock by a commuting operator is made. The bound persists under removing systems. It costs at most $4\sqrt2 e$ in the expectation of the specified Bell operator. At the endpoint the residual interaction energy has absolute mean at most
$$
 R_{\rm end}=\sum_i B_i(2s_{0i}e+s_{1i}b_i).
$$
Use the difference of the two vector expectations of the same interaction and then its action on $\psi^0(L)$. At finite mass a freely moving packet spreads. Exact temporal shutoff is not claimed.

## 3. Where the energy goes

Define $W_i$ as the decrease of the mean free kinetic energy of clock $i$ between the two endpoints. Measure it on repetitions with prescribed signs. The following estimate is separate from (2). Small vector distance alone need not control an unbounded energy.

With $p_i=P_i-M_i$ put $D_i=L s_{1i}B_i$. Momentum balance and a norm estimate give

```math
 -\Delta\langle p_i\rangle=\int_0^L\langle Z_i s_i'(Q_i)\Phi(g_i)\rangle_t\,dt,\qquad
 \left|\|p_i\psi(L)\|-d_i\right|\le D_i .
```

One justification is to translate the initial packet in the internal coordinate, commute the translation through the propagator by Duhamel's formula and divide by its displacement. The translated Hamiltonian differs only in the switch argument. Its difference quotient acting on the evolved vector is bounded by $s_{1i}B_i$ and converges to the switch derivative. Taking the limit gives the integrated momentum equation on the input vector, with the operator change acting on it bounded in norm by $D_i$. The free kinetic energy equals $M_i/2+p_i+p_i^2/(2M_i)$.

Consequently for the ideal prescribed work

```math
 W_i^0=\int_0^L s_i'(q_i+t)\langle Z_i\Phi(g_i)\rangle^0_t\,dt
```

we have
$$
 |W_i-W_i^0|\le
 \frac{D_i(d_i+D_i)}{M_i}
 +L B_i(2s_{1i}e+s_{2i}b_i)=:\epsilon_i .
 \tag{3}
$$
The first term bounds the change of the residual kinetic energy by factoring the difference of squared norms. For the second, compare the two force expectations as for the endpoint term in section 2. Exact conservation in (1) and the zero initial interaction imply
$$
 |\langle F\rangle_L-(W_A^0+W_B^0)|\le R_{\rm end}+\epsilon_A+\epsilon_B .
$$
The sum of prescribed works equals the final free-field energy of the prescribed system by integrating its explicit Hamiltonian time derivative. This proves energy convergence as well as convergence of the qubit readouts. The estimates permit $\sigma_i=O(M_i^{-1/2})$, $d_i=O(M_i^{1/2})$ as both inertias grow.

## 4. A separate reading for each clock

For signs $a,b$, the prescribed mean field at A due to B equals

```math
 -ib\int_{u<t}s_B(q_B+u)[\Phi_A(t),\Phi_B(u)]\,du ,
```

using the free field in the commutator. The linear response is exact since the commutator is scalar. Here $u$ in the integral is a time variable. Now use $u(\delta)$ for the B-to-A gain of Pair and $w(\delta)$ for its reverse. Delay the whole A pulse by $\delta$, so its time dependence is $s_A(q_A+t-\delta)$. Differentiating $u$ inserts **minus** the A switch derivative, giving the cross term in $W_A^0$. Delaying B instead differentiates the opposite relative delay by time translation. With both drives fully inside the interval, and writing $E_i$ for the solo mean radiated energy, restore $\hbar$ to obtain

```math
 W_A^0=E_A+ab\,\hbar u'(0),\qquad
 W_B^0=E_B-ab\,\hbar w'(0).
```

The self terms are the solo energy by the single-source work identity. Since $\phi_A=2u,\phi_B=2w$, parity averaging proves the two tests in the opening. Each actual parity contrast differs by at most $2\epsilon_i$ in the units of (3). The sum reproduces the independent radiation identity in [Reserve](Reserve.md). For identical reciprocal drives $w(\delta)=u(-\delta)$, so each pays half the contrast. Common motion of the two clocks, a physical signal leaving one lab for the other and locally different work are consistent with a globally conserved energy.

For prescribed finite differences one can compare $z_A(\pm h),z_B(\pm h)$ as in Reserve. For a single lab a complex quadrature from a fixed label has error at most $2e$ from (2), since any real projection on the quadrature plane is a norm-one qubit observable. Equal averaging preserves this bound. If the ideal modulus is at least $r>2e$, geometry bounds the phase error by $\arcsin(2e/r)$ on the continuous branch. A central slope then has error at most $\arcsin(2e/r)/h$ in addition to the prescribed finite-difference error. In the reciprocal case the two prescribed central differences are opposite, so the sum test of Reserve bounds each after division by two. Sampling and instrument uncertainties remain separate.

## 5. A finite example with deliberately loose cost bounds

In units $T=\hbar=1$ take $L=6$, $q_i=0$, $s_i(t)=b_4(t-1)$, the cubic pulse of Pair. It is supported on $[1,5]$ with $s_{0i}\le1,s_{1i}\le2,s_{2i}\le4$ by differencing the shorter convolutions. Take the radial normalization $\Lambda=1/2,R=1/2$. Form the spatial profile by adding six independently uniform spherical displacements of radius $1/120$. It is a nonnegative radial convolution supported within $1/20$ with transform $\mathrm{sinc}^6(k/120)$. This finite-regularity choice can equally be convolved with a narrow smooth radial bump after shrinking the radii slightly. The example uses the stated six averages. Its spectral decay suffices for all bounds here and the shell calculation by approximation.

For $p=-1/2,0,1/2$, section 3 of Pair gives the field norms by removing the temporal filter. Split the integral at $k=120$ and use $`|\mathrm{sinc}\,x|\le\min(1,1/|x|)`$ to get

```math
 \|\omega^p g_i\|^2\le\frac{120^{6+2p}}{960\pi}
 \left(\frac{1}{6+2p}+\frac{1}{6-2p}\right).
```

Use initial clock wavefunctions proportional to $e^{iM Q}\cos^2(\pi Q/(2\delta))$ on $|Q|\le\delta$ and zero outside. They and their first derivatives join continuously to zero. Then $\sigma_i\le\delta$, $d_i=\pi/(\sqrt3\delta)<2/\delta$. Take $M=\delta^{-2}$.

[Drive.py](Drive.py) uses rational upper bounds in (2) and (3). For $\delta=10^{-32}$ the score still exceeds 2.78. The error in each mean withdrawal is below $10^{-5}$ and the field energy error is below $10^{-3}$ in units of $\hbar/T$. The radial parity contrast of Reserve is at least $923/15360$ in these units, so each actual clock's contrast is above 0.03. See the [complete numbers](Drive.txt), including a less demanding choice with larger errors.

**This is an existence bound.** The mean initial kinetic energy per clock is of order $10^{64}\hbar/T$ at the second parameter choice. The bound is not optimized and cannot justify neglecting the gravity of an actual supply that large. There is no demonstrated way to build this interaction with a complete, conserved material stress in a weak background. Both the tidal field and clock dynamics were supplied. We have shown how one consistent pair of local work readings and a near-ideal joint state arise within those assumptions over one finite run. Restoring the spent clocks and accounting for their full physical stress remain open.
