[All studies](../../ORDER.md) · [Original source](../../collection/Finite-Memory/Local.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# What a local reader must leave in the outgoing field

[Guide](README.md) · [Incident field](../Live-Relay/Quantum.md) · [Optical concentration](../Live-Relay/Area.md) · [Calculation](../../collection/Finite-Memory/local.py)

Compress a closed coherent pulse into width $\ell$ at fixed incident energy. Even a measurement of the entire incoming line has a vanishing sign advantage, of order $\sqrt\ell$. **A local reader with bounded outgoing field energy loses even that order.** To preserve any fixed positive fraction of the optimal advantage on a single pulse, its mean outgoing field energy on **each sign** must grow at least as $\hbar/\ell$ times a positive constant. A single qubit with a controlled current displacement attains this order of expense.

The resource here is measured after the forward interaction. There is no requirement to undo the reader. The bound permits arbitrary memory dimension, an external controller and a joint final measurement of the apparatus. It needs a locality condition on the interaction, specified below. The price concerns radiation in the original free channel. A finite-dimensional memory by itself puts no limit on that radiation.

## 1. Signal and available operations

Use the vacuum Fock representation of one chiral current $j$ on the affine line. For real test functions put $J(f)=\int f j$ and $\widetilde f(\omega)=\int f(u)e^{i\omega u}du$. Our conventions are

```math
 [J(f),J(g)]=\frac{i\hbar}{2}\int f g',\qquad
 \|J(f)\Omega\|^2=\frac{\hbar}{4\pi}\int_0^\infty \omega|\widetilde f(\omega)|^2d\omega .
```

The vacuum is $\Omega$. The positive translation generator is $P=d\Gamma(\hbar\omega)$ with vacuum energy zero. Write $\mathcal A(I)$ for the algebra generated in the weak operator topology by the Weyl unitaries of smears in $I$. Disjoint intervals commute. The vacuum is cyclic for every open interval, so $\mathcal A(I)\Omega$ is dense in Fock space for every such $I$.

These current-algebra inputs appear, up to normalization, in [Longo, §4](https://arxiv.org/pdf/1809.03358#page=23) and [Garbarz and Palau, §§2–3.1, especially equations (27)–(35)](https://arxiv.org/pdf/2209.00035#page=6). The latter gives the standard real interval subspaces and the link from one-particle cyclicity to Fock cyclicity. We use the normalization of [the incident-mode calculation](../Live-Relay/Quantum.md). The energy and readout argument below is given explicitly.

Take a fixed real profile $b$ on $`0<x<1`$ with $\int b=0$, $\int b^2=1$, initially smooth with compact support. Write $`C(x)=\int_{-\infty}^x b(y)\,dy`$. At equal prior probabilities the incident means are

```math
 \pm c(u)=\pm\sqrt{I/\ell}\ b((u-u_0)/\ell),\qquad
 q=\ell I/\hbar,\quad
 N=\gamma q,\qquad
 \gamma=\frac1\pi\int_0^\infty\frac{|\widetilde b(y)|^2}{y}\,dy .
```

Here $I$ is the energy above vacuum and $N$ the mean occupation. In [the optical example](../Live-Relay/Area.md) $\ell=2\varepsilon L$ after rescaling the shape to unit length. A closed pulse is important. Its primitive $C_\ell=\int_{-\infty}^u c$ vanishes outside the pulse, and
$$
 W_\pm=\exp(\mp 2iJ(C_\ell)/\hbar)
$$
produce exactly the two coherent displacements. Translation and dilation of the line scale the pulse interval to $(0,1)$ unitarily. The coherent vectors become $`|\pm\sqrt N\,\xi\rangle`$ for a fixed unit one-particle vector $\xi$, and the dimensionless field translation generator becomes $P_0=d\Gamma(y)$ with expectation $\ell\langle P\rangle/\hbar$. These statements also follow directly by the frequency substitution $y=\ell\omega$.

Use the signal convention $\mathcal D=2p_{\rm success}-1$. The full-line optimal value is the pure-state trace distance
$$
 \mathcal D_{\rm full}=\sqrt{1-e^{-4N}} .
$$
See [the binary discrimination theorem in Watrous, chapter 3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf#page=5). We ask how much of this advantage survives the following restrictions.

* A fixed initial apparatus state, independent of the field and sign, and a common interaction give an isometry $V$ from the incoming field into the outgoing field times an apparatus. Purification may enlarge the apparatus. In the interaction picture the free outgoing channel is identified with the incoming one.
* **Strict locality.** In scaled coordinates there is a fixed nonempty open interval $O$ outside $[0,1]$ on which $VB=(B\otimes1)V$ for all $B\in\mathcal A(O)$. For example a unitary built from incident observables in a bounded window containing the pulse and acting on the apparatus has this property for an untouched exterior interval. Sequential local interactions and records carried forward in memory are allowed. It suffices to have one untouched interval with location and length fixed in units of the pulse width. The reader may have long access on the other side.
* Only the apparatus is used for the final decision. A binary measurement has signed observable $F=2E-1$ for effect $0\le E\le1$, so $F$ is a self-adjoint contraction. The mean output energies $K_\pm$ are expectations of $P$ in the outgoing field for the actual signs, **before conditioning on the output**. The joint state can be entangled.

This is an assumption on the physical channel. Locality of the effective input probability alone does not assert that a particular low-energy implementation leaves exterior field observables untouched. For wider context on probe-induced measurements and causal factorization see [Fewster and Verch](https://arxiv.org/abs/1810.06512).

## 2. Translation of an untouched observable

Select either sign as the reference, say $+$. Incorporate its incident displacement into $V_0=V W_+$ in scaled variables. This is a mathematical choice of reference, with no reverse operation. The vector $\Psi=V_0\Omega$ has dimensionless field energy $k=\ell K_+/\hbar$. Since $W_+$ is localized in the pulse, $V_0$ obeys the same intertwining relation on $O$. Suppress identity factors and write
$$
 Y=V_0^\dagger F V_0,\quad
 T_t=e^{itP_0},\quad B_t=T_t B T_t^\dagger .
$$
Choose a smaller open interval $J_0$ and a fixed $t>0$ with $J_0,J_0+t\subset O$. Take any bounded $B\in\mathcal A(J_0)$, possibly non-Hermitian. On the outgoing space translate only the field. The spectral theorem and $1-\cos x\le |x|$ give

```math
 \|\Psi-T_t\Psi\|\le\sqrt{2kt}.
```

Now $\langle\Omega,YB\Omega\rangle=\langle\Psi,F B\Psi\rangle=\langle T_t\Psi,F B_t T_t\Psi\rangle$. Subtract $\langle\Psi,F B_t\Psi\rangle$ and use the preceding estimate once on each side of the matrix element. Intertwining and vacuum invariance give $`\|B_t T_t\Psi\|=\|B\Omega\|`$ and $`\|B_t^\dagger\Psi\|=\|B^\dagger\Omega\|`$. Consequently for every unit $\eta\perp\Omega$,

```math
 \boxed{|\langle\Omega,Y\eta\rangle|\le
 \|\eta-(B-B_t)\Omega\|+
 \sqrt{2kt}\big(\|B\Omega\|+\|B^\dagger\Omega\|\big).} \tag{1}
```

This is a finite bound for **any** proposed test $B$. The proof probes $B$ mathematically. The detector never needs to operate on the untouched region.

Let $\zeta_k(\eta)$ be the infimum of this right side, capped at one. At fixed $t$ the differences $(B-B_t)\Omega=(1-T_t)B\Omega$ are dense in $\Omega^\perp$. Indeed $B\Omega$ is dense by vacuum cyclicity, and the orthogonal complement of the range of $1-T_t$ consists of its fixed vectors. In each nonzero particle sector the multiplier is $e^{it\sum_i y_i}$, equal to one only on a countable union of measure-zero hyperplanes. The only fixed vectors are multiples of $\Omega$. Thus
$$
 \zeta_k(\eta)\longrightarrow0\quad(k\downarrow0).
$$
Choose the approximant for the desired accuracy first, then take $k$ small for this fixed approximant. There is no uniform bound on the size of all approximants. The estimate gives no universal power law in $k$ by this argument.

## 3. Consequences for a binary record

Under $V_0$, the input alternatives are now the vacuum and a coherent vector $`|-2\sqrt N\,\xi\rangle`$. Write the latter as $a_0\Omega+d\eta_N$ with $a_0=e^{-2N}$, $d=\mathcal D_{\rm full}$ and $\eta_N$ a unit vector orthogonal to the vacuum. The normalized excited part approaches $-\xi$ as $N\to0$. The signed expectation difference divided by two is bounded by

```math
 \mathcal D\le d^2+a_0d\,\zeta_k(\eta_N).
```

Indeed the two diagonal entries of $Y$ differ by at most two, while (1) bounds the cross term. The one-particle weight in $\eta_N$ is $4N/(e^{4N}-1)$. Its higher-sector norm is at most $2\sqrt N$ since $x/(e^x-1)\ge 1-x$ for $x\ge0$. We obtain the convenient finite estimate

```math
 \boxed{\frac{\mathcal D}{\mathcal D_{\rm full}}
 \ \le\ \min\{1,\ d+\zeta_k(\xi)+2\sqrt N\}.} \tag{2}
```

Either sign can be used as reference, hence $k=\ell\min(K_+,K_-)/\hbar$ suffices. In particular, at fixed nonzero incident energy, or more generally $q\to0$,
$$
 \ell\min(K_+,K_-)/\hbar\to0
 \quad\Longrightarrow\quad
 \mathcal D=o(\mathcal D_{\rm full}) .
$$
For any prescribed fraction $\delta>0$, achieving $\mathcal D\ge\delta\mathcal D_{\rm full}$ for all sufficiently small $q$ therefore requires **both** $K_\pm\ge c_\delta\hbar/\ell$ for some $c_\delta>0$ depending on shape and untouched interval. The bound is uniform over the apparatus and the final binary decision. No extra force on the incoming geometry or vacuum-only calibration run has been presumed.

**Larger signals.** Even when $q$ stays at a fixed positive value, $k\to0$ forces $\mathcal D\to0$. To see this, (1) shows that the matrix elements of $Y-\langle\Omega,Y\Omega\rangle1$ from the vacuum to every fixed vector vanish in the limit. For $B,C\in\mathcal A(J_0)$, intertwining gives
$$
 \langle B\Omega,Y C\Omega\rangle=\langle\Omega,Y B^\dagger C\Omega\rangle.
$$
Thus the same convergence holds between vectors in a dense set, then between all fixed vectors by the uniform norm bound. The two reference input vectors are fixed at fixed $q$. The conclusion extends to bounded $q$ by subsequences and norm continuity of the coherent vectors. At exactly $k=0$ this argument makes $Y$ a scalar operator.

## 4. A local qubit that retains the square-root order

Use a balanced $+x$ qubit and the controlled Weyl unitary

```math
 U_f=\exp[-i\sigma_z J(f)/\hbar],\qquad
 f(u)=\lambda\sqrt\hbar\,h((u-u_0)/\ell)
```

for real $h$ supported inside the readout interval. A fixed gap Hamiltonian proportional to $1+\sigma_z$ commutes with this coupling. Its known phase can be removed in the final spin basis. Set

```math
 V_h=\frac1{4\pi}\int_0^\infty y|\widetilde h(y)|^2dy,\qquad
 M=\int h(x)b(x)\,dx .
```

In a coherent state $J(f)$ is Gaussian with mean $`\pm\hbar\lambda\sqrt q\,M`$ and variance $\hbar^2\lambda^2 V_h$. The off-diagonal spin entry is half the characteristic function at $-2/\hbar$. Measuring the appropriate signed $y$ axis gives exactly

```math
 \boxed{\mathcal D_{\rm spin}=e^{-2\lambda^2V_h}
       |\sin(2\lambda\sqrt q\,M)|,\qquad
 K_\pm=I+\frac{\hbar}{4\ell}\lambda^2\|h'\|_2^2.} \tag{3}
```

The energy formula follows directly from the current commutator. Conditional on the two spin branches, the outgoing mean current is $\pm c+ f'/2$ or $\pm c-f'/2$. Averaging their squared norms cancels the cross term. The vacuum fluctuations are unchanged in each coherent branch. This radiation must be supplied by the interaction or its controls. A two-state pointer can store the binary outcome at fixed internal energy while the radiated energy diverges.

For fixed nonzero $\lambda M$, the limiting fraction of full advantage is $|\lambda M|e^{-2\lambda^2V_h}/\sqrt\gamma$. For this chosen $h$ the best weak-pulse amplitude is $|\lambda|=1/(2\sqrt{V_h})$. Conversely at fixed added radiation $K_{\rm add}=K_\pm-I$, integration by parts against $C_\ell$ gives

```math
 \mathcal D_{\rm spin}\le \frac{2|\int f c|}{\hbar}
 \le 4\sqrt{q\,\ell K_{\rm add}/\hbar}\,\|C\|_2 .
```

This particular family has order $\ell$ at fixed $I,K_{\rm add}>0$ and fixed $h$ with $M\ne0$. The general theorem proves the weaker little-oh estimate in §3 for arbitrary readers.

**What causality means for the construction.** The unitary belongs to the local current algebra times the spin and can be read after the interval. It also has an ordered, regularized implementation in a model allowing a short delay buffer. At time $t$ couple $\sigma_z$ to the current smeared over already arrived coordinates with a smooth real kernel $\chi_\tau(t-u)$ supported in $`0<t-u<\tau`$, of unit integral, with envelope $f(t)$. The interaction generator is $\sigma_z f(t)\int\chi_\tau(t-u)j(u)du$. Each finite ordered product of its time-step Weyl operators combines, by the central commutator and $\sigma_z^2=1$, into a single controlled displacement up to a common scalar phase. Riemann sums converge in the one-particle norm and derivative norm to the effective smear

```math
 f_\tau(u)=\int f(t)\chi_\tau(t-u)\,dt .
```

Use a compact guard interval and $\tau$ a fixed small fraction of $\ell$. Equation (3) is exact for the resulting effective shape. Smooth convolution approximates the desired shape in $H^1$ as the fraction tends to zero, so nonzero limiting advantage fractions persist at finite fraction. Partial smears have finite energy for fixed $\tau,\ell>0$. This model grants coherent access to the buffer. It does not assert that a pointlike spin coupled to an unsmeared distribution has a finite-energy continuous evolution, or that the switching work and controls can be ignored in a complete apparatus.

## 5. A finite example and a check on the general bound

Choose $`h=b=\sqrt{6930}\,x^2(1-x)^2(1-2x)`$ on $[0,1]$, zero outside. These compact $C^1$ profiles are permitted by $H^1$ approximation, including in the Weyl and radiation formulas. Smooth odd-about-midpoint approximants retain closure after normalization. Then $M=1$ and

```math
 \|b'\|_2^2=44,\quad \|C\|_2^2=5/78,\quad
 \gamma=\frac{77}{120\pi},\quad V_b=\frac{77}{16\pi}.
```

The [standard Python calculation](../../collection/Finite-Memory/local.py) integrates the polynomials by rational arithmetic. For real zero-mean $g$ the identity

```math
 G(g)=\int_0^\infty|\widetilde g(y)|^2\,\frac{dy}{y}
 =-\iint g(x)g(z)\log|x-z|\,dx\,dz
```

follows by exponential frequency regularization and cancellation of the constant term. Apply it to $b$ and $b'$ to obtain $\pi\gamma$ and $4\pi V_b$. On the triangle $`0<z<x<1`$, the integral of $-x^m z^n\log(x-z)$ is $[H_{n+1}+1/(m+n+2)]/[(n+1)(m+n+2)]$ with $H_j$ the harmonic number.

At the optimal weak-signal coupling the added radiation is about $`1.79520\,\hbar/\ell`$ and the fraction tends to **0.54217**. The following advantages use $I=\hbar=1$ in the chosen units.

| Width | Full line | Spin with fixed $K_{\rm add}=1$ | Spin with fixed $\ell K_{\rm add}/\hbar=1.79520$ |
|---:|---:|---:|---:|
| 0.1 | 0.28009 | 0.05861 | 0.15329 |
| 0.01 | 0.09020 | 0.00601 | 0.04895 |
| 0.001 | 0.02858 | 0.000603 | 0.01550 |
| 0.00001 | 0.002858 | 0.00000603 | 0.001550 |

**An explicit witness for (1).** Suppose the reader leaves $(1,3)$ untouched in scaled units. Take $t=1$ and $B$ proportional to the translated current $J(C(\cdot-1))$, normalized to $`\|B\Omega\|=\|B^\dagger\Omega\|=1`$. This use of an unbounded current in (1) is by bounded Weyl difference quotients converging on the vacuum together with their adjoints. Smears reaching endpoints are limits of interior smears. Up to a phase the vector $\xi$ is $`J(C)\Omega/\|J(C)\Omega\|`$. The normalized overlap with $(B-B_1)\Omega$ has magnitude at least
$$
 h_0=\frac{3(\int C)^2}{4G(b)}=\frac9{196}.
$$
Indeed for translation $d\ge1$ the cross log kernel after two integrations by parts is $`-\iint C(x)C(z)/(d+z-x)^2\,dx\,dz`$. The current inner product is real for disjoint real smears. In the difference between $d=1$ and $d=2$, averaging the kernel under interchange of $x,z$ leaves only even powers of $z-x$, with positive coefficients in the magnitude since $C$ has one sign. Retaining the constant term gives $1-1/4$. The integrable touching-endpoint case follows by a limit.

Choose the phase of $B$ for positive overlap and multiply it by $a\ge0$. The difference vector before multiplication has norm at most two. From $\sqrt{1+x}\le1+x/2$ the right side of (1) is at most $1-ah_0+2a^2+2a\sqrt{2k}$. Minimizing this quadratic yields

```math
 \zeta_k(\xi)\le1-\frac{(h_0-2\sqrt{2k})_+^2}{8}.
```

For $q=10^{-10}$ and $k=10^{-5}$, (2) bounds the retained fraction by $0.999848$. This single witness is weak but explicitly separates the local energy-constrained test from unrestricted discrimination at finite parameters. The vanishing fraction follows from allowing the full family of witnesses.

## 6. What can evade the conclusion

The proof applies to one pulse of fixed rescaled shape, with a specified free outgoing field. A reader interacting far before **and** far after the signal can lose the fixed untouched interval on rescaling. A global packet-mode swap, an input-correlated memory, access to other sign-dependent channels or a decision that still interrogates the outgoing field needs a different argument. Conditioning on rare outcomes changes the operational question. The theorem concerns unconditional success.

Fixed $I$ already makes a fixed absolute advantage impossible for these pulses even without the reader restriction. Increasing $I$ as $1/\ell$ can keep $q$ fixed. In that regime (3) can retain a nonzero absolute advantage, and §3 still rules it out if the outgoing energy is $o(\hbar/\ell)$ on either sign. Neither statement converts the affine energy directly to a local laboratory power without a clock calibration. No gravitational response of the reader, detector survival law, or bound on collective codes with a growing number of inputs has been assumed.
