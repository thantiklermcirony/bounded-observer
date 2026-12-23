# How much can the encounter change its own spacetime?

**R69 · Daniel John Murray · Bounded Observer programme**  
[Previous geometry](../../R68/Meeting/README.md) · [Previous wave calculation](../../R68/Flight/README.md) · [Calculation](check.py) · [Results](results.txt) · [Lean](Stress.lean) · [Compiler](Lean-log.txt)

An interaction that changes the two clocks' momenta can also change the expansion that brings the clocks together. Here a single quantum Hamiltonian supplies the wave evolution, the density and the longitudinal stress in a homogeneous classical spacetime. The interaction contributes to the source even during a partial encounter. We bound how much this feedback can change the pointer.

**Result for the specified launch.** At any fixed time through one light-crossing time of the initial box, replacing the self-consistent metric by the [earlier cold-stream metric](../../R68/Meeting/README.md) changes the probability of any fixed binary measurement by less than $2.23\times10^{-6}$. This holds for an infinite periodic momentum spectrum as well as finite Fourier projections. There is no assumed bound on the momenta leaving the interaction. The key estimate uses the change in squared energy spread about a moving reference.

## 1. A homogeneous quantum source

Use $8\pi G_{\mathrm N}=c=\hbar=1$, $s=t/L$, $\alpha=\log a$, $\beta=\log b$, $A=d\alpha/ds$, $B=d\beta/ds$ and $V=ab^2$. The comoving coordinates have period $L$. Take $L=2^{40}, N=2^{32}, P=2^{34}$ and $D=NP/L^2=2^{-14}$. There are $N$ pairs in the homogeneous density normalization. Their common state is represented by a normalized wave function of the periodic relative coordinate $\xi=(X_A-X_B)/L$, with two excitation channels $j=\pm1$ and a finite pointer. Each Fourier momentum $q=2\pi n$ describes opposite physical momenta $\pm q/(aL)$, so total momentum vanishes. Transverse momenta are zero. The centre of mass is uniformly distributed. The relative coordinate can have an arbitrarily nonuniform distribution.

In units of $1/L$ define
$$
 h(m,q)=\sqrt{m^2+q^2e^{-2\alpha}},\qquad
 H_f=h(P+5j,q)+h(2P-5j,q),\quad H=H_f+W,\quad K=-\partial_\alpha H .
$$
The dynamics obey $i\partial_s\psi=H(\alpha)\psi$. With $K_f=-\partial_\alpha H_f$, each free summand of $K_f$ is $k(m,q)=h-m^2/h$. The interaction is a periodic multiplication operator

```math
 W=u(a)b_w(\xi)G,\qquad
 b_w(\xi)=\frac{1+\cos(\pi\xi/w)}{2w}\ \text{for }|\xi|<w,\qquad
 w=1/64 ,
```

zero elsewhere in the central period. Here $G$ is constant Hermitian, $`\|G\|\le\pi/2`$, including zero, either sign of the scaled swap and constant unitary conjugates. For
$$
 v(a)=\frac1{a\sqrt{1+a^2}}+\frac1{a\sqrt{1+4a^2}},
$$
allow either $u(a)=v(a)$ or $u(a)=v(1)$. If the coupling follows $v(a)$ it carries direct longitudinal stress $-(\partial_\alpha v)b_wG$. If the coupling is fixed to $v(1)$ this term vanishes, but the interaction energy still gravitates. For $a\ge1$, $v<1.16$ and $|\partial_\alpha v|\le2v$, so

```math
 \|W\|<118,\qquad \|\partial_\alpha W\|<236 .
```

Use the reduced matter action with proper time kinetic term $i\langle\psi|d\psi\rangle$ and homogeneous lapse times $\langle H\rangle ds$ subtracted, multiplied by $N$. Variation in the lapse and in the longitudinal log scale yields density and pressure in units of $L^{-2}$,
$$
 \rho=\frac D{PV}\langle H\rangle,\qquad p=\frac D{PV}\langle K\rangle .
$$
The two transverse pressures vanish because $H$ has no dependence on $\beta$. Assume a metric with homogeneous flat spatial sections and the corresponding Einstein equations
$$
 2AB+B^2=\rho,\qquad
 A'=-A(A+2B)+(\rho+p)/2,\qquad
 B'=-B(A+2B)+(\rho-p)/2 .
$$
Initialize $\alpha=\beta=0$, $A=B=\sqrt{\rho(0)/3}$ using the **actual** launch state. Schrödinger evolution gives $d\langle H\rangle/ds=-A\langle K\rangle$ since the commutator of $H$ with itself vanishes. Thus $\rho'=-(A+2B)\rho-Ap$. The Hamiltonian constraint defect evolves at minus twice the total expansion times itself and stays zero.

This is a specified classical homogeneous metric sourced by expectation values. Keeping a comoving interaction width and using a function of the scale factor are choices of material law relative to the launch configuration. A covariant local stress tensor for individual localized objects, field propagation across the interaction region and a quantum metric are outside this reduction.

## 2. A uniform bound through all charge and momentum changes

Use the scalar reference $E_c=h(P,P)+h(2P,P)$ and $K_c=-\partial_\alpha E_c=P v(a)$. Write $`H_*=H-E_c`$, $`K_*=K-K_c`$. At fixed $m$,
$$
 k(E)-k(F)=(E-F)(1+m^2/(EF)),\qquad E,F\ge m .
$$
Both particle energies change in the same direction as $|q|$ changes. At fixed masses, the difference in their **total** free stress between $q$ and $P$ is consequently bounded by twice the absolute total energy difference. At fixed momentum the opposite mass changes of magnitude five shift the total energy by at most five, since $\partial_m h=m/h\in[0,1]$. They shift total stress by at most two since $\partial_m k=-(m/h)(1-(m/h)^2)\in[-0.4,0]$. Thus in each Fourier and channel component
$$
 |K_f-K_c|\le2|H_f-E_c|+12 .
$$
Taking norms and accounting for the possibly noncommuting $W$ gives for every normalized state

```math
 \|K_*\psi\|\le 2R+C,\qquad R=\|H_*\psi\|,\quad C=12+2(118)+236=484 .
```

Require only $`\|(q-P)\psi(0)\|\le1024`$. Since $|\partial_q H_f|\le2$ at launch, $R(0)\le2(1024)+5+118=2171$.

Along Schrödinger evolution the generator part of the derivative of $R^2$ cancels exactly. The remaining work term obeys

```math
 \tfrac12(R^2)'=-A\,\mathrm{Re}\langle H_*\psi,K_*\psi\rangle
 \le |A|R(2R+C).
```

For $A\ge0$ this yields $2R+C\le(2R(0)+C)e^{2\alpha}$, including zero by regularizing the norm. The same differential bound holds if we change $\alpha$ while **holding the state fixed**, with $|d\alpha|$ as the independent increment. Thus for $0\le\alpha\le0.01$ and any intermediate log scale $0\le\gamma\le0.01$,

```math
 2\|H_*(\gamma)\psi(s)\|+C
 \le 4826\exp(2\alpha+2|\gamma-\alpha|)<5050,\qquad
 \|K_*(\gamma)\psi(s)\|<5050 .
```

The second use of the bound is important. It compares propagation on different metrics while allowing arbitrary momentum transfer. A common source budget in units of $P$ is $\varepsilon=5050/P<2.94\times10^{-7}$.

### Existence and regularity in this model

The estimates are immediate on any finite Fourier projection compressing $W$ and its stress in the same basis. In the periodic Hilbert space the diagonal free propagator for a prescribed continuous scale is multiplication by the phases from the integrated free energies. It preserves each Fourier Sobolev norm. The bounded periodic interaction has bounded first and weak second spatial derivatives. Its integral equation in the free interaction picture gives unique unitary propagation preserving $H^1$ and $H^2$ by iteration. For $H^2$ data the norm differentiation above is justified directly. Approximation in $H^1$ extends the inequalities to the stated finite rms data. The same free propagator construction with Fourier projections converges in $H^1$ for a given metric by dominated convergence in the integral equation and a uniform multiplier bound.

For the coupled equations, first prescribe a continuous log scale in a bounded interval. The propagated $H^1$ norm is bounded on a finite time interval by the multiplier estimate. Both $H$ and $K$ vary locally Lipschitz continuously as operators from $H^1$ to $L^2$ since their diagonal derivatives grow at most linearly in $|q|$. Duhamel's formula therefore controls the $L^2$ difference of two propagated states by a constant times the integral of the two scale histories' absolute difference. State contributions to the difference in each expectation use that $L^2$ difference times the sum of the two operator norms on the states, bounded by the $H^1$ estimate. Thus substituting the wave solution into the four integrated metric equations gives a contraction on a sufficiently short interval in the uniform norm of the four metric variables. Continuation applies while those variables stay bounded. This argument also gives continuity in $H^1$ initial data on every regular interval by the strong free propagator and the bounded interaction. The following bounds establish continuation through $s=1$.

## 3. An expanding solution and bounds for contact timing

While $0\le\alpha,\beta\le0.01$ and the rates are positive, $E_c/P$ lies between 3.6 and 3.651 and $K_c/P$ between 1.13 and 1.16. For the lower bounds on this preliminary interval one may use $a\le e^{0.01}$ directly. The source budget is below 0.01. In particular $\rho>p>0$, hence the integrating factor $V$ in the rate equations prevents either rate crossing zero. For $s\le1$,
$$
 A,B\le\sqrt{3.661D/3}+D(3.661+1.17)/2<0.009.
$$
Consequently both log scales stay below $0.009$ and no first exit is possible. Their exponentials are below $1.01$. Initially $E_c/P>3.65$, so both rates are at least $\sqrt{3.64 D/3}\exp(-0.027)>0.0083$ thereafter. Useful bounds throughout the interval are

```math
 0.00021<\rho<0.00023,\qquad 0.000066<p<0.000072,\qquad
 0.00010<(\rho+p)/2<0.00023 .
```

Since each rate derivative is the difference of two positive terms bounded above by $3(0.009)^2$ and $0.00023$ respectively, $|A'|,|B'|<0.00026$. The central displacement $`X(s)=\int_0^s v(a(r))\,dr`$ satisfies $`1.13<X'<1.16`$. It crosses one period before $s=1$. This is the central reference for transport, not a statement that a quantum packet has a single meeting instant.

## 4. A comparison theorem for perturbed sources

Compare to the cold trajectory using $\rho_c=D E_c/(PV)$ and $p_c=D K_c/(PV)$ evaluated on its **own** metric. More generally, the next estimate applies to any solution within the same scale and rate box with energy and stress errors bounded by $\varepsilon P$ at its own scale. Let $Y$ be the supremum through one time unit of both absolute rate differences. Both log-scale differences are then at most $Y$.

At launch the difference of the rates is at most $D\varepsilon/0.048$ by subtracting the two constraints and using that both rates exceed 0.008. Thus the initial rate differs from $h_0=\sqrt{D(\sqrt2+\sqrt5)/3}$ by less than $10^{-6}$. In either rate equation the quadratic part has variation bounded by $0.06Y$ since the sum of the absolute partial derivatives is at most six times 0.01. For the central source terms, $|\partial_\alpha(E_c/P)|=v$, $|\partial_\alpha v|\le2v$, and $|1/V-1/\widetilde V|\le3Y$. Thus the variation in either half-sum or half-difference of the sources is at most $D(\varepsilon+10Y)$. Integrating through $s=1$ gives
$$
 Y\le D\varepsilon/0.048+0.06Y+D(\varepsilon+10Y),\qquad
 Y\le g=0.0015\varepsilon<4.41\times10^{-10}.
$$
The metric contribution to each central age rate $m/h(m,P)$ changes by at most $g$ since its log-scale derivative is bounded by one. At a common time the central displacement changes by at most $3g$ and each dimensionless proper age by at most $g$. Since $X'>1$, the central crossing times differ by at most $3g<1.33\times10^{-9}$. At the two respective crossings, $10(\tau_A-\tau_B)/L$ differs by at most $50g<2.21\times10^{-8}$, using that the two age rates differ by at most one. These estimates concern the trajectory of the central reference masses. Additional dispersion and contact effects belong to the quantum dynamics.

## 5. Turn the geometric bound into a pointer bound

Remove the scalar $E_c$ separately on each metric. This is a common phase for the two channels, so it changes no probabilities. With identical initial wave and apparatus, Duhamel comparison between the remaining propagators bounds their vector difference through $s=1$ by

```math
 \int_0^s |\Delta\alpha(r)|\sup_{\gamma\ {\rm between\ scales}}
 \|K_*(\gamma)\psi(r)\|\,dr \le5050g <2.23\times10^{-6}.
```

The previously proved intermediate-scale bound avoids multiplying a metric error by the entire rest energy. For normalized states the difference in a fixed effect's probabilities is at most the vector difference, by subtracting half the identity from the effect and using its norm bound of $1/2$. If comparing at the two respective central crossings instead, the extra propagation has duration at most $3g$ and residual generator norm on the state below $5050/2$. The resulting probability bound is $5(5050)g/2<5.57\times10^{-6}$. A calculation that already encloses every metric in the rate box needs no additional fixed-metric correction.

## 6. Checks and limits

[The calculation](check.py) encloses the constants with Arb at 192 bits and separately integrates the coupled equations on 17 and 49 periodic modes. It uses exact Fourier coefficient formulas for the contact profile, checks the free, signed and frozen cases, follows the pressure work and constraint and compares a propagated wave with its fixed-background control. These small floating-point integrations are diagnostics. They do not resolve the complete position profile. The analytical estimates above are independent of the projection size.

[Ten formal statements](Stress.lean) cover the pressure comparison, stress residual, continuity algebra, work estimate, integrating factor, initial rates, comparison inequality and crossing phase. The propagation, homogeneous source assumption and analytic bounds remain written arguments. The result does not establish a generally covariant microscopic interaction, prove gravity from boundedness or demonstrate an experimental measurement.
