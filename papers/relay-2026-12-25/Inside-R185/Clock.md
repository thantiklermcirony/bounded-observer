# Does another clock remove the interaction?

**Daniel John Murray · Bounded Observer · R185 · Changing the clock inside one model**

[Guide](README.md) · [Scale evolution](Main.md) · [Replay](clock.py) · [Transcript](clock.txt)

Two qubits can be nearly maximally entangled when a universe doubles in size, yet separable at **every material time** when the geometry is ignored. Both statements can hold in the same state. The two questions discard different records. Comparing the same records in the two descriptions gives identical conditional answers.

There is also a price. For an independently prepared clock, sharpening the launch time limits the Bell fidelity that any phase depending on the sum of the energies can produce at fixed scale. Section 4 gives a sharp bound over that class of phases. Section 5 tests the square root of [Main](Main.md) with a positive-energy material clock added to its source.

## 1. A clock that contributes to the expansion

Use the flat homogeneous cell and the two energy scalings of R184, with positive constants $E,\alpha$. Take finite systems $A,B$ with $K=K_A+K_B\ge0$, where the two summands act on separate factors. Label a joint energy basis by its total $k$, retaining multiplicities. Add a canonical material pair $T,p$ with proper energy $p/a^3$ and $p>0$. The lapse constraint multiplied by $a$ becomes

$$
 C=-\frac{\alpha}{4}P_a^2+E+\frac{p+K}{a^2}=0 .
$$

One realization is a free homogeneous scalar $\phi$ in a cell of launch volume $V$. Its proper-time kinetic Lagrangian is $Va^3\dot\phi^2/2$. On $P_\phi>0$ set $p=P_\phi^2/(2V)$ and $T=V\phi/P_\phi$. Then $`\{T,p\}=1`$ and $\dot T=a^{-3}$ in proper time. In the momentum representation a change of measure from $dP_\phi$ to $dp$ multiplies a wave function by $\sqrt{V/P_\phi}$. This clock reads a calibrated function of the field and momentum. Preparing and measuring it is an additional physical assumption.

Put $q=p+k$ and choose the expanding branch $P_a<0$. Define

```math
 H_a(q)=\frac{2}{\sqrt\alpha}\sqrt{E+q/a^2},\qquad
 S_a(q)=\int_1^a H_u(q)\,du .
```

Classically $T(a)-T(1)=\partial_q S_a(q)$, since $`dT/da=1/(\sqrt\alpha\,a^2\sqrt{E+q/a^2})`$. Explicitly,

```math
 b_a(q)=\partial_q S_a(q)=
 \frac{\mathrm{asinh}\,\sqrt{q/E}-\mathrm{asinh}(\sqrt{q/E}/a)}
 {\sqrt{\alpha q}} .
```

Thus even this clock has a finite future increment. The time on a classical expanding history launched at $T_1$ runs from $T_1$ towards $T_1+b_\infty(q)$ for $a\ge1$. No single external number of material ticks corresponds to doubling the scale on every energy component. This section keeps $E$ and the two $K$ operators constant. The separation below need not hold for energy gaps that change their scaling during the evolution.

## 2. One Hilbert space, two representations

Use the **first-order expanding branch** as the quantum model. It defines the following solutions, launch coefficients and conserved physical norm,

```math
 \Psi_a(p,k)=e^{-iS_a(p+k)/\hbar}c_k(p),\qquad
 \|\Psi\|_{\rm phys}^2=\sum_k\int_0^\infty |c_k(p)|^2\,dp=1.
```

The inner product uses $`\overline c_k c'_k`$ in the same integral. This choice solves $i\hbar\partial_a\Psi_a=H_a\Psi_a$ exactly. It makes no claim of equality to every ordering of the quadratic constraint.

At fixed $a$ read the material clock by the Fourier amplitude

```math
 z_{a,\tau}(k)=\frac{1}{\sqrt{2\pi\hbar}}
 \int_0^\infty e^{ip\tau/\hbar}\Psi_a(p,k)\,dp .                     \tag{1}
```

The probability density of reading $\tau$ and passing a data effect $M$ is $z^\dagger Mz$. Extending by zero to negative $p$ and applying Plancherel gives $`\int \|z\|^2\,d\tau=1`$. This defines a covariant positive operator valued measure on a positive-energy clock. The time states are nonorthogonal. We never need a self-adjoint time operator canonically conjugate to a semibounded energy.

There is a second representation in which $q$ labels the geometry. Classically $q=a^2(\alpha P_a^2/4-E)$, and the generating function $-S_a(q)$ gives the local conjugate coordinate $-\partial_q S_a(q)$. Multiplying the original $C$ above by $a^2$ now gives $p+K-q=0$. The exact change of **solution coefficients** at material label $\tau$ is

$$
 \Phi_\tau(q,k)=e^{i(q-k)\tau/\hbar} c_k(q-k),\qquad q\ge k,               \tag{2}
$$

with zero extension outside the allowed support. Indeed the map from any scale slice first multiplies $\Psi_a$ by $e^{iS_a/\hbar}$ and then uses (2). It is onto the indicated subspace, with inverse $c_k(p)=e^{-ip\tau/\hbar}\Phi_\tau(p+k,k)$ and norm $`\sum_k\int_k^\infty|\Phi_\tau(q,k)|^2\,dq`$. Equivalently the linear constraint has spectral measure $`dp\,dq\,\delta(p+k-q)`$ on these labels, giving the same norm. The Schrödinger equation in this representation is

$$
 i\hbar\partial_\tau\Phi_\tau=(K_A+K_B-q)\Phi_\tau .
$$

The generator separates. To allow arbitrary data tests in a common tensor product we can restrict to $q\ge k_{\max}$ as in §5. More generally compress effects to the allowed subspace. Formula (2) is an isometry for every real label. Its unitary continuation does **not** certify that a particular classical history reaches every label, or that a finite expanding laboratory will actually register it. Requiring arrival, or any specified scale record, needs a corresponding test. No global self-adjoint operator for the scale in this representation has been assumed.

For background on conditioning on internal records see [Page and Wootters](https://doi.org/10.1103/PhysRevD.27.2885). Covariant clock measurements and change of quantum reference frame are developed in [Höhn, Smith and Lock](https://arxiv.org/abs/1912.00033) and [Höhn and Vanrietvelde](https://arxiv.org/abs/1810.04153). The two maps and norm above specify the choices for this model.

**Which clock gives this separation?** Replace $p/a^2$ in $C$ by $f(a)p$ for $f>0$. Trying a conserved shift $q=p+\lambda k$ leaves $E+f(a)q+(a^{-2}-\lambda f(a))k$ under the square root. The scale kernel depends on $q$ alone over an open interval exactly when $\lambda f(a)=a^{-2}$ there. Even allowing a separate additive phase for each $k$ cannot help on a continuum of $q$. The derivative of $H_a$ with respect to $q$ differs for distinct $k$ unless that coefficient vanishes. This tests constant shifts of the conserved charge. Other clock constructions require separate analysis.

## 3. Compare the same record

For a product launch $c_k(p)=\chi_k\xi(p)$ with $\chi=\chi_A\otimes\chi_B$, let $r=|\xi|^2$ and $\widehat\xi$ be the Fourier transform with the convention of (1). Ignoring the clock at specified scale yields

```math
 \rho_a=\int r(p)\,U_p|\chi\rangle\langle\chi|U_p^\dagger\,dp,
 \qquad U_p=e^{-i S_a(p+K)/\hbar}.
```

The phase can entangle the data. Ignoring geometry at specified material time gives

```math
 \rho_\tau=\int |\widehat\xi(t)|^2 e^{-iK(\tau-t)/\hbar}
 |\chi\rangle\langle\chi| e^{iK(\tau-t)/\hbar}\,dt .                   \tag{3}
```

To see this, the Fourier transform in $q$ of $\xi(q-k)$ is $e^{ikt/\hbar}\widehat\xi(t)$. Taking the inner products of the shifted packets in (2) proves (3). Each term rotates the two factors locally with the same time shift, so $\rho_\tau$ is separable. In particular changing representation has transferred information to correlations with geometry. Assuming a fresh product of geometry and data in (2) would generally change the preparation.

To translate a joint observation, suppose the occupied $q$ lie in a common finite interval $I$ of length $D$, with $\inf I\ge k_{\max}$. At fixed $\tau$ test geometry against the normalized packet

```math
 g_a(q)=D^{-1/2}{\bf1}_I(q)e^{iS_a(q)/\hbar}.
```

Changing variables in (1) gives the **exact amplitude identity**

```math
 z_{a,\tau}=\sqrt{\frac{D}{2\pi\hbar}}\,\langle g_a|\Phi_\tau\rangle .       \tag{4}
```

Thus all conditional data probabilities coincide whenever the denominator is positive. A density per unit $\tau$ on the left and an ordinary filter probability on the right differ by the displayed calibration squared. Integrating (4) with that factor over the same clock window also agrees. The geometry filter is the translated phase-sensitive test of this scale record. It is not asserted to be an orthogonal scale eigenstate, and implementing it is a separate demand on an apparatus. Simply dropping geometry in (2) discards that test.

## 4. Clock resolution bounds entanglement at fixed scale

Let $A$ be a qubit with energies $0,d$ and launch $|+\rangle$. Let $B$ be a second qubit in a pure state. Keep the clock independent at launch. For **any** real phase law $S$ of the sum, any maximally entangled target $|\mathcal B\rangle$, and $F=\langle\mathcal B|\rho_a|\mathcal B\rangle$, define

```math
 D_d=\tfrac12\int_{\mathbb R}|r(q)-r(q-d)|\,dq,\qquad
 C_d=\int_{\mathbb R}e^{idt/\hbar}|\widehat\xi(t)|^2\,dt .
```

Here $r$ and $\xi$ vanish at negative momentum. $C_d$ is the circular moment of the material reading **at launch**. Then

```math
 \boxed{(2F-1)_+\ \le\ D_d\ \le\sqrt{1-|C_d|^2}
           \ \le\ \frac{d\,\Delta T}{\hbar}}.                     \tag{5}
```

The last inequality uses a finite standard deviation of the launch time. The first two hold without that assumption.

Write $|\mathcal B\rangle=(|0\rangle\beta_0+|1\rangle\beta_1)/\sqrt2$ with orthonormal $\beta_i$ and $\varphi_q=e^{-iS(q+K_B)/\hbar}\chi_B$. The output at momentum $p$ is $(|0\rangle\varphi_p+|1\rangle\varphi_{p+d})/\sqrt2$. Bounding the squared modulus of a sum by twice the sum of squares and shifting the second integral gives

```math
 F\le\frac12\int\big[r(q)|\langle\beta_0|\varphi_q\rangle|^2+
 r(q-d)|\langle\beta_1|\varphi_q\rangle|^2\big]dq
 \le\frac12\int\max(r(q),r(q-d))\,dq=\frac{1+D_d}{2}.
```

Cauchy–Schwarz with the sum and difference of the square roots of the densities gives $`D_d^2\le1-(\int\sqrt{r(q)r(q-d)}\,dq)^2`$. The overlap integral bounds $|C_d|$ by Plancherel and the triangle inequality. For independent launch readings $t,t'$ the average of $\cos(d(t-t')/\hbar)$ is $|C_d|^2$. Using $1-\cos x\le x^2/2$ completes (5).

**Sharpness of the first inequality over general phases.** Give both qubits gap $d$ and input $|+\rangle$. Place equal copies of a normalized packet on $N$ successive intervals of width $d$, each of probability $1/N$, with odd $N$. Then $D_d=1/N$. Assign the phase factor $e^{-iS/\hbar}$ on successive intervals the repeating signs $+,+,-,-$, continuing for two extra intervals. The output on each even interval, counted from zero, equals the Bell vector $(1,1,1,-1)/2$ up to sign. On each odd interval it is orthogonal. Thus $F=(N+1)/(2N)$. Mixing the momentum weights of two such trains separated by more than two gaps and resetting the sign pattern interpolates the saturating points. These freely assigned phases demonstrate the limit of a phase-independent bound. The square root has much less freedom.

## 5. Same clock energy, different resolution

Take $E=d=\hbar=1$, $a=2$, both qubits in $|+\rangle$, mean clock momentum $p_0=12$. Write $`s(q)=2\int_1^2\sqrt{1+q/u^2}\,du`$. Fix one common expansion parameter by

$$
 \sqrt\alpha=\frac{2s(13)-s(12)-s(14)}{\pi}>0 .
$$

Strict concavity gives the sign. The mixed difference of $S_2=s/\sqrt\alpha$ is $-\pi$ at $p_0$, hence the state $U_{p_0}|++\rangle$ is maximally entangled. Use it as the target in both tests. The clock amplitude is $\xi(p)=\sqrt{2/W}\sin(\pi(p-p_{\min})/W)$ on $[p_{\min},p_{\min}+W]$, zero elsewhere, with $p_{\min}=12-W/2$. Symmetry fixes its mean energy and Plancherel applied to its derivative gives $\Delta T=\pi/W$.

For $W=20$, the two shifted densities cross at $p_0+1/2$ inside their common support. Integrating their positive difference gives $D_1=1/W+\sin(\pi/W)/\pi$. Therefore **every** Bell fidelity at fixed scale is below $0.55$.

For $W=1/64$ one can prove $F>0.999$ for this target without relying on quadrature. Differentiation gives
$$
 -s''(q)=\frac12\int_1^2\frac{du}{u(u^2+q)^{3/2}} .
$$
The numerator defining $\sqrt\alpha$ is the double integral of $-s''(12+x+y)$ over $[0,1]^2$. Bounding the integrands above and below gives $|S_2''(q)|\le M=\pi(18/(13-W/2))^{3/2}$ for $q\ge p_{\min}$. Remove the common phase of the two middle amplitudes. The two remaining phase errors from $p_0$ to $p$ are each at most $\delta=MW/2$ by integration across a unit gap. The target overlap has real part at least $(1+\cos\delta)/2$, giving $F\ge\cos^4(\delta/2)>0.999$.

**Perfect fidelity is excluded for a normalizable independent clock in this example.** If $F=1$, the pure data outputs would have to share a single ray for almost every occupied $p$. In particular the phase of the ratio of the $01$ and $00$ amplitudes would be fixed. But $S_2(p+1)-S_2(p)$ is strictly decreasing by strict concavity. A specified phase modulo $2\pi$ therefore has at most countably many preimages, which carry zero probability for an $L^2$ packet. The sharp central energy is a limiting calibration.

The [numerical replay](clock.txt) uses $\tau=b_2(13)$ and the interval $I=[p_{\min},p_{\min}+W+2]$. It integrates in $p$ and $q$ separately.

| Width $W$ | Launch $\Delta T$ | Fixed scale $F$ | Material time $F$ | Matched conditional $F$ | Geometry filter probability |
|---|---|---|---|---|---|
| $1/64$ | 201.062 | 0.999960 | 0.375000 | $1-8.4\times10^{-10}$ | 0.006283 |
| 20 | 0.157 | 0.374737 | 0.493639 | 0.499282 | 0.008992 |

For the narrow packet the time spread exceeds the central elapsed reading of about 94.71. Its shifted supports for distinct total qubit energies are disjoint. Tracing geometry therefore removes coherence between those energies, giving exactly $F=3/8$ at material time. Restoring the matched record recovers high fidelity with a small success probability. A fidelity below one half alone never certifies separability. Equation (3) provides that proof for the unfiltered material-time state.

The interpretation is conditional on this branch quantization, the clock redshift law, the independent preparation and the stated readouts. The comparison establishes neither a laboratory signal nor a general gravitational mechanism for producing entanglement. It shows where a phase went when two observers seem to disagree, and what it costs to resolve the clock while keeping that phase visible.
