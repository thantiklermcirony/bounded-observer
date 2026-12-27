[Reading edition](../README.md) · [R308 overview](../R308.md) · [Original source](../../../papers/relay-2026-12-28/Inside-R308/Vacuum.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R308/index.html)

# Which modes are occupied, and what would a falling detector see?

Daniel John Murray · Bounded Observer · R308 · 27 December 2026 UTC · [Guide](README.md) · [Local rays](Inbound.md)

**An inward ray can supply an outgoing wave while its incoming oscillator starts in the vacuum.** The distinction matters for the branch identified in [Inbound](Inbound.md). The ray calculation establishes a possible crossing. Multiplying each local branch by a thermal factor at stationary frequency adds a state assumption.

## 1 · What the lattice papers actually compute

[Corley and Jacobson, *Lattice Black Holes*, §§3–4, equations 11–20](https://arxiv.org/pdf/hep-th/9709166#page=8) study a scalar field in one space dimension. Their first falling lattice has a discrete translation symmetry. In their coordinate wave number $k$ and units, the locally frozen dispersion and falling frequency are

$$
 |v|(\omega+k)=\pm 2\sin(k/2),\qquad \omega_{\rm ff}=\omega+k.
$$

The labels $(k,\omega)$ and $(k+2\pi,\omega-2\pi)$ describe the same lattice mode. A low-frequency outgoing packet traced backward splits into incoming components of opposite free-fall frequency near a turning region where ray tracing alone fails. The proper lattice spacing tends to zero at spatial infinity in this first model. Its $k$ cannot simply be identified with the physical wave number of an isotropic three-dimensional lattice.

[Section 5, equations 21–22](https://arxiv.org/pdf/hep-th/9709166#page=12) specifies the initial vacuum by **positive free-fall frequency**. The negative-frequency component in the backward evolution determines the emitted particle number. The Planck factor $1/(\exp(2\pi\omega/\kappa)-1)$ in [equation 38 and the qualifications following it](https://arxiv.org/pdf/hep-th/9709166#page=17) is for the **outgoing packet far away**, at leading order with $\kappa\ll\omega^{1/3}\ll1$ in lattice units and with a valid WKB connection to the far region. This is a conversion between mode bases. Counting the incident components and their descendant as independent thermal oscillators would require another argument.

[Sections 6–8](https://arxiv.org/pdf/hep-th/9709166#page=20) examine a different falling lattice, with fixed asymptotic spacing and time-dependent spacing at finite radius. Short waves need not conserve Killing frequency. [Jacobson and Mattingly, equations 2.19–2.20](https://arxiv.org/pdf/hep-th/9908099#page=4) impose the incoming ground state explicitly. Their [§III and §IV B](https://arxiv.org/pdf/hep-th/9908099#page=5) discuss the frequency change and the need to evolve distinct packets. [Table I](https://arxiv.org/pdf/hep-th/9908099#page=7) compares the resulting outgoing occupations with thermal predictions. Neither calculation fixes the state of all the angular modes counted here.

## 2 · A frequency test for the selected band

For the local flow in Inbound the radial velocity of the reference faller is $-v$. Differentiating the local wave phase along that trajectory gives frequency $\omega+vk\mu=\Omega(k)$. Thus for $1/2\le k\le1$ a stationary frequency of order $M^{-1}$ can coexist with a falling frequency at least $2\sin(1/4)>0.49$. A thermal count at positive $\omega$ would be appropriate for independent Gibbs oscillators with a positive generator having those frequencies. The dispersion and the outgoing spectrum do not supply this preparation.

For a ground-state two-level detector of gap $E>0$, a weak linear coupling with smooth real switch $\chi$ gives the leading excitation coefficient

```math
 {\cal F}(E)=\int d\tau\,d\tau'\,
 \chi(\tau)\chi(\tau')e^{-iE(\tau-\tau')}
 \langle\phi(\tau)\phi(\tau')\rangle .
```

The fields are evaluated on the trajectory. See [Louko and Satz, equations 2.1–2.4](https://arxiv.org/pdf/0710.5671#page=3) for the curved-spacetime formulation. For finitely many oscillators the formula follows directly by squaring the first-order excitation amplitude $`\int \chi(\tau)e^{iE\tau}\phi(\tau)\,d\tau`$ and averaging over the initial state. Coupling and detector matrix elements are omitted.

For a mode $f(\tau)c+\overline{f(\tau)}c^\dagger$ with $\langle c^\dagger c\rangle=m$ and $\langle c^2\rangle=0$, put $`A=\int\chi e^{iE\tau}f\,d\tau`$ and $`B=\int\chi e^{iE\tau}\bar f\,d\tau`$. Its isolated response is $m|A|^2+(m+1)|B|^2$. Even the vacuum term depends on switching.

As a check, freeze the flow, set $f=e^{-i\Omega\tau}$ and use $\chi(\tau/L)$ for a fixed smooth compactly supported switch. For $E\le0.24$ both frequency differences in magnitude are bounded away from zero throughout the selected band. Integrating by parts $r$ times gives $|A|+|B|=O_r(L^{1-r})$ for every positive integer $r$. For $E=\Omega$, $A=L\int\chi$. The same mode can therefore be strongly suppressed or resonant in the leading coefficient. This is a frozen-mode comparison, with bounded occupation for the suppression estimate. It gives no uniform control through a turning point or a long-time probability at fixed nonzero coupling.

## 3 · Even all occupation counts can agree

Take two uncoupled oscillator modes $a,b$ of the same positive frequency $\omega$ with equal profiles at the detector, so it couples to $c=(a+b)/\sqrt2$ after absorbing a constant into $f$. For example opposite transverse momenta have equal phase on a radial line in the local plane-wave model. Let $q=e^{-\omega/T}$, $n=q/(1-q)$ and $p=(1-q)^2q$. Starting with the product thermal state $\rho_0$ of the two modes, form

$$
 \rho_\pm=\rho_0\pm p\bigl(|10\rangle\langle01|+|01\rangle\langle10|\bigr).
$$

Both states are stationary for $\omega(a^\dagger a+b^\dagger b)$. The altered block has eigenvalues $2p,0$. Both have exactly the same joint number probabilities as $\rho_0$, the same thermal marginals and the same total entropy as each other. Their entropy is lower than the sum of marginal entropies by $2p\ln2$ in nats. Yet $\langle c^\dagger c\rangle_\pm=n\pm p$ and $\langle c^2\rangle_\pm=0$. Hence

```math
 {\cal F}_+(E)-{\cal F}_-(E)=2p\bigl(|A|^2+|B|^2\bigr).
```

The states contain different coherence within a degenerate energy space. A genuine product Gibbs assumption would exclude them. Stationarity and thermal number histograms alone allow both. They are counterexamples to an inference from counts, with no claim that a falling lattice produces either state.

A physical comparison now has a definite target. Specify the incoming state, propagate its two-point function, and evaluate it on the detector trajectory with stated gap, switching and spatial resolution. A phase-space entropy integral by itself cannot determine that response or a safe amount of infalling matter.
