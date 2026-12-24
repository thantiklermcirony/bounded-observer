[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R112/Receiver/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# A finite quantum clock that records a passing field

[R112](../README.md) · [Checks](../../../../papers/observation-2026-12-24/Inside-R112/Receiver/check.py) · [Output](../../../../papers/observation-2026-12-24/Inside-R112/Receiver/results.txt)

**The detector starts in the same state for both signals. Its internal clock opens the contact, and an observer may inspect the stored answer later.** Each clock feels the measured field. A second quantum system with the opposite, conjugated Hamiltonian cancels the first one's **mean force** exactly. The pair has positive total energy, which enters the Einstein equations as dust.

The linear readout below gives conditional wrong-label probability below $8.4\cdot10^{-10}$ for 145 parallel readout spins at one comoving element. The clocks and their conjugate partners are additional finite systems. Section 5 gives a one-spin version with a nonlinear response. The result uses a classical field and metric, stress in expectation, ideal preparation and a specified terminal measurement. This is a detector model for two signals with known margins.

## 1. A local input and a time budget

In the Bianchi I metric $-dt^2+a^2 dx^2+b^2 dy^2+c^2 dz^2$, proper time of the resting material is $t$. Use $\hbar=1$ and the units of the field calculation. The measured $X$ is the local scalar $`\sum_{j=0}^6 \sqrt{d_j}\,X_j^{\cos}`$. On the helical preparation $`X_j^{\cos}=\sqrt{d_j}\,x_j(t)\cos(10jy)`$, so the readout uses $\sum_{j=0}^6 d_j x_j(t)\cos(10jy)$ with $d_j=(2-\delta_{j0})\binom{12}{6+j}/4096$. The coupling needs the local components only. It performs no Fourier analysis across space and treats $X$ as a real field.

We use the following relaxed enclosures from the field calculation at $|y-\pi/10|\le0.003$ throughout $0.555\le t\le0.565$. Allow an extra input offset $\delta$ of magnitude at most 0.0004.

| Model | $X$ | $X+\delta$ |
|---|---|---|
| $\eta=0$ | $[0.0112,0.0126]$ | $[0.0108,0.0130]$ |
| $\eta=12$ | $[0.0080,0.0094]$ | $[0.0076,0.0098]$ |

A fixed offset is a calibration parameter. The margin also holds for bounded variations during the gate conditional on the same field solution. Define the dimensionless response

$$
 F=C\left(\frac{X+\delta-0.0103}{0.0016}\right).
$$

Take $C$ equal to the identity through magnitude $27/16$, with $|C|\le2$ and $0\le C'\le1$. One choice integrates a smooth even cutoff from zero, with cutoff 1 for magnitude through $27/16$ and 0 from 2 onwards. During the observation $F$ has positive sign for $\eta=0$, negative sign for $\eta=12$, and magnitude in $[5/16,27/16]$. The saturation bounds the interaction even outside the time window.

The clock coordinate $q$ has period 1. Put $w=0.002$ and use a gate centred at $0.56$. Begin with a compact profile on $|s|\le w$,

```math
 g_0(s)=\frac{64}{35w}\cos^8\!\left(\frac{\pi s}{2w}\right),
```

zero elsewhere. Convolve with an even nonnegative smooth function of integral one supported on $[-0.0005,0.0005]$, shift to the centre and periodize to obtain $g(q)$. Thus $0\le g\le64/(35w)$, with unit integral over one period. A clock moving at unit speed from $q=y_0$ with $|y_0|\le w+0.0005$ sees this entire gate within the observation window. We inspect at **any one time** $0.565\le t\le0.60$.

## 2. Make the mean gravitational load exact

For the moment let $h(X)$ be any finite Hermitian generator for one clock and its spin. Define the proper Hamiltonian of a pair on two copies of this space,

$$
 H(X)=m I+h(X)\otimes I-I\otimes\overline{h(X)}.
$$

The bar means entrywise complex conjugation in a fixed basis. Prepare $\psi_0\otimes\overline{\psi_0}$ at $t=0$. The partners are prepared separately from known data. No operation has to complex-conjugate an unknown input. If $i\dot\psi=h(X(t))\psi$, the joint state is exactly $e^{-imt}\psi(t)\otimes\overline{\psi(t)}$, even for noncommuting generators at different times. Therefore

$$
 \langle H\rangle=m,\qquad \langle\partial_X H\rangle=0
$$

for every field trajectory. The first copy remains observable. The two contributions cancel in expectation without deleting any of its dynamics. Taking $`m>2\sup\|h\|`$ bounds the **full** spectrum strictly above zero. Half the offset may be assigned to each copy.

Use a continuum of material elements, each carrying $N$ independent pairs with total proper Hamiltonian $H_{\rm tot}=\sum H_i$. For each trajectory the internal action is the usual normalized-state phase term $\int i\zeta^\dagger d\zeta$ minus $\int\langle H_{\rm tot}\rangle d\tau$. The first term is metric independent. The mass term depends on local field values but no strain or field derivatives. Varying the worldline gives particle momentum $\langle H_{\rm tot}\rangle u_\nu$ and covariant rate of change $-\langle\partial_X H_{\rm tot}\rangle\partial_\nu X$ for a constant offset. Variation of $X$ gives the reciprocal source. The cancellation makes both forces zero. Initially resting particles follow comoving geodesics, and variation of proper time gives the dust stress

$$
 T_{\rm det}^{\mu\nu}=\frac{n_0 N m}{abc}u^\mu u^\nu,\qquad
 n_0=\frac{\mu}{N m},\qquad\mu=10^{-3}.
$$

Here $u=\partial_t$ and $n_0$ counts elements per coordinate volume. The current $n_0 u/(abc)$ is conserved. This is the very dust in the field calculation. Outside the receiver strip one can equip the medium identically or use inert dust of the same mass density. The readout may vary with position while the mean stress stays homogeneous.

## 3. A finite internally driven gate

Let $P=-i\partial_q$ on the unit circle. Its Fourier eigenvalues are $2\pi k$. Denote compression to $|k|\le K=100000$ by $\Pi$, with the spin factor implicit. Use Pauli matrices $X_s,Y_s,Z_s$. For the first copy take the time-independent material law

$$
 h(X)=\Pi\left[P+\frac\pi4 F g(q) Z_s\right]\Pi .
$$

Thus this copy has $200001$ clock levels and one two-level spin. Its interaction norm is at most $V=(\pi/2)64/(35w)<1437$. With $m=1300000$ the pair has lower spectral bound $m-2(2\pi K+V)>39000$. The apparently negative term in the paired generator is a reversed ordering of positive levels after the mass offset.

Use the normalized band projection of the clock wave function

$$
 \chi(q-y_c)=\frac{\cos^8(\pi(q-y_c)/(2w))}
 {\sqrt{2w\binom{16}{8}/2^{16}}},\qquad |q-y_c|\le w ,
$$

zero outside and periodized. The initial centre error may obey $|y_c|\le0.0005$. Prepare the spin in $+X_s$. The second copy takes the conjugate initial vector in the same basis.

### Compare with translation

Temporarily drop the Fourier projection. The kinetic term translates $q$ at unit rate. In translating coordinates $y=q-t$ the two spin components are proportional to $\chi(y-y_c)e^{\mp i\Phi_t(y)}$ with

```math
 \Phi_t(y)=\frac\pi4\int_0^t F(X(s))\,g(y+s)\,ds .
```

After the gate, the relative phase is $2\Phi_t$, a weighted average of $\pi(X+\delta-0.0103)/0.0032$ along each occupied characteristic. For $\eta=0$ this lies between $5\pi/32$ and $27\pi/32$. The other sign has the reflected interval. Consequently measuring $Y_s$ with positive outcome assigned to $\eta=0$ has error at most $(1-\sin(5\pi/32))/2$ even after tracing out the clock. The result requires no conditioning on time offsets. The projection argument next controls the error caused by the actual finite clock and its interaction with the spin.

### Uniform error bound without differentiating the signal

Let $B=4\pi/w$. Through derivative order 8 the packet satisfies $`\|\chi^{(j)}\|_2\le B^j`$ and the gate satisfies $`\|g^{(j)}\|_1\le(128/35)B^j`$. To see this, the finite cosine expansion on the support has maximum frequency $B$. Its exponentials are orthogonal there and its normalized binomial coefficients sum to one. Derivatives of orders below eight match zero at the packet edges, so the weak derivative of order eight has no boundary mass. Smoothing can only reduce the gate bounds. As $t<1$ and $|F|\le2$, these estimates give $|\partial_y^j\Phi_t|\le6B^j$.

Set $C_0=1$, $C_{j+1}=6\sum_{k=0}^j\binom jk C_k$. Differentiating the phase exponential via its first derivative and using the product rule bounds its order-$`j`$ derivative by $C_j B^j$. Hence the eighth derivative norm of the full translating state $\Psi(t)$ is at most $D B^8$ with $D=\sum_{k=0}^8\binom8k C_k=64684927$. Parseval gives

```math
 \|(1-\Pi)\Psi(t)\|\le e=D\left(\frac{2}{w(K+1)}\right)^8<6.47\cdot10^{-9}.
```

Compare the finite solution $\Psi_K$ to $\Pi\Psi$. The free clock derivative commutes with projection. Only the bounded interaction applied to the discarded tail remains as an inhomogeneous term of norm at most $Ve$. Initial normalization costs at most $e$. Integrating against the finite unitary and restoring the discarded part yields

```math
 \|\Psi_K(t)-\Psi(t)\|\le (2+0.6V)e<5.6\cdot10^{-6}=\varepsilon .
```

The actual state of the first copy is exactly $\Psi_K$ by section 2. A measurement probability changes by at most this norm distance, by the pure-state trace distance bound. When the ideal wrong-outcome projection has zero norm, applying that projection to the vector difference bounds the error by $\varepsilon^2$ instead. All bounds apply throughout the inspection interval, including the residual tails after the nominal gate. No exact finite-clock shutoff is asserted.

## 4. A one-run decision

Using $\sin x\ge x-x^3/6$ at $x=5(3.14)/32$ gives per-spin error below $0.265$ including the clock error. Use $N=145$ such pairs at one element and take the majority of the first-copy spins. The label error is at most

$$
 \sum_{j=73}^{145}\binom{145}{j}(0.265)^j(0.735)^{145-j}<8.4\cdot10^{-10}.
$$

The product preparation remains a product conditional on the common classical trajectory. Each factor satisfies the same worst-case bound, so monotonicity in the individual probabilities suffices. Even a common unknown offset in the allowed range need not be averaged away. Quantum correlations between different pairs or uncontrolled correlated readout faults would require another analysis.

## 5. Two alternatives and their costs

**One pair with a comparator.** For a different physical response set $F=2S((X+\delta-0.0098)/0.001)-1$ with $S$ a smooth step from 0 to 1 on $[0,1]$, constant outside. For example use $S(r)=h(r)/(h(r)+h(1-r))$ with $h(r)=e^{-1/r}$ for $r>0$ and 0 otherwise. Now $F$ is exactly $+1$ or $-1$ during the ideal gate. The final relative phases $\pm\pi/2$ give orthogonal $Y_s$ outcomes. With one finite pair the wrong projection therefore has probability below $3.2\cdot10^{-11}$. This version supplies a nonlinear comparator calibrated to the separated input ranges. Its error guarantee ends if either signal leaves the corresponding flat part.

**A compact classical clock.** Instead of the Fourier clock and conjugate partner, take a classical unit sphere with azimuth $\varphi=2\pi q$, height $p$, and local canonical form $`p\,d\varphi`$ near the equator. Use $N$ quantum spins and the proper energy

```math
 1500N I+2\pi p\,f(q)h_0(p)I+\frac{\pi}{4}g(q)F\,h_0(p)\sum_{i=1}^N Z_{s,i}.
```

Here $h_0$ is smooth, 1 near the equator and zero near the poles. It removes the angular dependence near the poles. Both cutoffs take values in $[0,1]$. Take $f$ periodic and smooth, 1 from $-0.01$ through $0.61$ and 0 from $0.75$ through $0.9$. The energy is positive for all states since $1500N>2\pi+1437N$. Evolve the classical pair by Hamilton's equations of the expectation and the spins by their quantum equation.

Start at $p=0$, $|q|\le0.0005$ and all $+X_s$. Every $\langle Z_{s,i}\rangle$ stays zero. Hence $p$ stays zero, $\dot q=f(q)$ and the mean energy is $1500N$ with vanishing field force. The gate is traversed at unit speed and cannot be revisited, since the clock cannot cross the zero of a smooth autonomous speed law in finite time. Thus the subsequent phase is exactly constant on this solution. Both response choices work with the unprojected error bounds. This alternative assumes an exactly prepared classical clock. Motion near a stopping point need not be stable to a conjugate momentum error. The ideal retention claim is conditional on continued isolation and existence of the materials.

## 6. Resource and stability limits

Only the first spin in each pair enters the reported decision. The linear quantum design assigns $188500000$ units of proper energy to one element. Keeping the assigned density requires $1.885\cdot10^{11}$ units of **coordinate volume per mean element**. For a torus with $y$ period $2\pi$ and $x,z$ periods $10^8$ the width-0.006 strip contains over 318 mean elements. The comparator and classical-clock versions use less mass and have different number densities. The interactions are evaluated at each worldline. No spatial averaging of the field across this large strip is performed.

This is a smooth-source continuum calculation with a finite internal Hilbert space per element. The volume budget does not justify treating a collection of massive, localized particles as smooth. No bound on microscopic gravity, stress fluctuations or possible collapse follows. A distribution with actual point masses, a quantized signal field, construction of the conjugate system, preparation of the clock packets and the final measurement apparatus are separate physical problems.

The mean cancellation requires matched Hamiltonians and preparations. For example, if one pair's initial trace distance from its nominal state is at most $d$ and the material law is unchanged, then conditional on any fixed classical history its state stays within $d$ of a nominal pair following **that same history**. Its scalar force is at most $`2d\|\partial_X H\|`$, with $`\|\partial_X H\|\le(\pi/2)\max g\,/0.0016`$ in the linear design. Nonzero forces can alter the field and drive the geometry away from homogeneity. The trace bound alone gives no nonlinear stability theorem. Exact balance need not suppress quantum fluctuations. The product state has force variance $`2\mathrm{Var}_{\psi}(\partial_X h)`$ per pair. Replacing expected stress by a stochastic or quantum source is outside the proof.

Run the standard Python check with assertions enabled. The inequalities use rational arithmetic with explicit trigonometric bounds. A separate small noncommuting matrix example tests the sign and conjugation of the second Hamiltonian. It does not simulate the large registers or independently derive the incoming field enclosures.
