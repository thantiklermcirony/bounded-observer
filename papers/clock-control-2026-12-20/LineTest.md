# What a spherical quantum transition could tell us

[Spherical transfer](Charge.md) · [Exterior response](Outside.md) · [Radio comparison](LightTest.md) · [Live switches](LiveTest.md) · [Calculation](LineTest.py) · [Output](LineTest.txt)

An excited atom can supply its own energy and timing. If the initial and final states are both spherical, a single outgoing spin-two quantum is forbidden. A massless field coupled to the trace of the stress can carry the energy away in a single quantum. Can a lifetime measurement decide between them?

**A quantitative answer.** In the specified linear theory the same matrix element fixes the exterior wave, the receiving signal of a second system, the spontaneous partial width and the area under an excitation line. The static mass alone leaves that matrix element undetermined. We calculate a hydrogen example, check a published bare germanium lifetime and bound the combined strength of an entire band of spherical lines in a pressure model. These examples offer little sensitivity to a scalar of gravitational strength. The germanium result by itself allows a transition charge over twenty million times the mass of the emitter at unit scalar fraction.

## 1. What is conserved inside the emitter?

Use signature $(-,+,+,+)$ and $x^0=ct$. Consider stationary states of the unperturbed device with $E_e-E_g=\hbar\Omega>0$, $k=\Omega/c$. For now use localized, fixed centres and a recoil-free transition. Any support needed to realize that idealization belongs to the source. Section 4 treats free recoil separately. The complete transition stress is symmetric, spatially compact and conserved,

$$
 \langle g|T^{\mu\nu}(t,\mathbf x)|e\rangle
     =e^{-i\Omega t} S^{\mu\nu}(\mathbf x),\qquad
 \partial_i S^{i\nu}=ik S^{0\nu}.
$$

Assume spherical covariance about the centre, including for currents and stresses. Two rotation singlets suffice. A scalar density averaged over orientations of an anisotropic transition would be insufficient. Take spatial transforms with $e^{-i\mathbf q\cdot\mathbf x}$. In mass units set

```math
 \rho=S^{00}/c^2,\qquad p_{ij}=S^{ij}/c^2,\qquad
 J=\rho-p_{ii},\qquad I=\int r^2\rho\,d^3x,\qquad
 j=\widetilde J(k\mathbf e_z).
```

For a **diagonal** stationary element, integrating $\partial_l(x_i T^{lj})$ gives $\int T^{ij}=0$. Thus the total static trace charge is $E_n/c^2$ when the stress includes all rest and binding energy. For the **transition**, integrate the conservation equations and then apply them twice to the second moment. With spatial integration understood,

$$
 \int\rho=0,\qquad
 \int p_{ij}=-\tfrac12 k^2\int x_i x_j\rho,\qquad
 \widetilde J(0)=\tfrac12 k^2 I.
$$

On the radiation shell, the $z$ and $0$ rows agree. Rotations around $z$ make the transverse block a multiple of the identity. Consequently

```math
 \boxed{j=-2\widetilde p_{xx}(k\mathbf e_z)},\qquad
 \left|j-\frac{k^2 I}{3}\right|
 \le k^2\int z^2 |p_{xx}(\mathbf x)|\,d^3x .
 \tag{1}
```

The bound follows by replacing the exponential by a cosine under the integral and using $1-\cos x\le x^2/2$. The transverse traceless projection vanishes exactly. Using the zero-momentum charge as the radiating charge can give a factor $3/2$ error in amplitude even for a small nonrelativistic source.

**The remaining freedom is real at the level of conserved stresses.** Add $(\partial_i\partial_j-\delta_{ij}\nabla^2)\psi(r)$ to $p_{ij}$ for a smooth compact radial function. This leaves the currents, density, integrated stress and conservation equations unchanged and shifts $j$ by $-2k^2\widetilde\psi(k\mathbf e_z)$. The shift can cancel any given line. This construction tests what follows from conservation alone. A material law must specify which matrix elements a particular device can have.

## 2. Exterior response at the line frequency

Take the universal pole of [LightTest](LightTest.md). A fraction $\sigma$ of the measured Newton attraction comes from a massless scalar coupled only to $`-T^\mu{}_\mu/c^2`$. The positive spin-two sector supplies the remaining $1-\sigma$. Exclude extra propagating channels from this comparison and use the outgoing boundary condition.

The **linear Einstein curvature** due to the spherical transition vanishes everywhere outside a containing ball. In vacuum its electric part is traceless, divergence free and spherical, hence has form $A(r)(3n_i n_j-\delta_{ij})$, with $n=\mathbf x/r$ and $A'+3A/r=0$. The resulting spatial tensor is proportional to the Hessian of $1/r$, which is harmonic there. Vacuum curvature satisfies the wave equation, so the nonzero frequency forces the coefficient to vanish. The magnetic part then vanishes by the vacuum Bianchi evolution equation at the same frequency. This also excludes a time-dependent exterior near field for this harmonic. It leaves the diagonal static fields, nonspherical changes, higher-order effects and multiquantum decays outside the null.

Normalize the scalar Lagrangian density in SI units as

```math
 \mathcal L=\tfrac12(\dot\phi^2/c^2-|\nabla\phi|^2)
       +\sqrt{4\pi G\sigma}\,J\phi .
```

For diagonal spherical sources the static interaction energy is $-G\sigma M_A M_B/R$. For a transition the outgoing Green function $e^{ikr}/(4\pi r)$ yields the exterior phasor

```math
 \phi_B(R)=\sqrt{G\sigma/(4\pi)}\,j_B\,e^{ikR}/R.
```

Indeed the angular average of $e^{ik|\mathbf R-\mathbf x|}/|\mathbf R-\mathbf x|$ is $(e^{ikR}/R)\mathrm{sinc}(kr)$ for $R>r$, by changing the angular integration variable to the separation. Here $`\mathrm{sinc}\, x=\sin x/x`$. Apply this identity twice for two disjoint containing balls at equal transition frequency. The coefficient in the **receiving action** per unit time, paired against the conjugate transition of A, is exactly

```math
 \mathcal K_{AB}=G\sigma\,\bar j_A j_B\,e^{ikR}/R .
 \tag{2}
```

No far-zone approximation enters. For a single smooth source use the double integral with kernel $G\sigma e^{ik|\mathbf x-\mathbf y|}/|\mathbf x-\mathbf y|$. The imaginary part follows by averaging plane waves on the momentum sphere,

```math
 \mathrm{Im}\,\mathcal K_{AA}=G\sigma k |j_A|^2 .
```

Reciprocal Hermitian contact terms can affect real self shifts. A dissipative environment would require its own analysis. A phasor here describes a matrix element or a prepared coherence. An energy eigenstate can decay while its unperturbed mean produces no oscillating wave.

## 3. A relation between four measurements

Quantize the free scalar in the vacuum with the normalization above. In a box of volume $V$, the matrix element squared for one mode is $4\pi G\sigma |j|^2\hbar c^2/(2\Omega V)$ at resonance. Multiply by $2\pi/\hbar^2$ and the angular-frequency density of states $4\pi V k^2/[(2\pi)^3 c]$. The leading weak-coupling, long-time spontaneous **partial** rate is

```math
 \boxed{\Gamma=\frac{2G\sigma k|j|^2}{\hbar}
     =2\sigma\Omega\left|\frac{j}{m_P}\right|^2
     =\frac{2}{\hbar}\mathrm{Im}\,\mathcal K_{AA}},\qquad
 m_P=\sqrt{\hbar c/G}.
 \tag{3}
```

Independently, the real classical source $J e^{-i\Omega t}+\text{complex conjugate}$ gives mean power $2G\sigma\Omega^2 |j|^2/c$ by integrating $`-\dot\phi\,\partial_R\phi`$ over a sphere. Dividing this normalization check by $\hbar\Omega$ gives (3).

Combining (2) and (3) eliminates both unknown transition magnitudes. With $j_i=|j_i|e^{i\theta_i}$,

```math
 \boxed{\frac{|\mathcal K_{AB}|}{\hbar}
       =\frac{\sqrt{\Gamma_A\Gamma_B}}{2kR}},\qquad
 \frac{\mathcal K_{AB}-\overline{\mathcal K_{BA}}}{i\hbar}
 =\sqrt{\Gamma_A\Gamma_B}\,e^{i(\theta_B-\theta_A)}
       \mathrm{sinc}(kR).
 \tag{4}
```

For identical sources the two eigenvalues of this damping matrix are $\Gamma(1\pm\mathrm{sinc}(kR))$. Interpreting them as exponential decay rates needs weak coupling, negligible retardation on a lifetime scale and coherent dynamics preserving those modes.

For upward excitation by a single incident plane wave divide the golden-rule expression for one mode by its incident number flux $c/V$. Integrate the resonance delta function over incident angular frequency. For one nondegenerate matched pair,

```math
 \boxed{\mathcal A=\int \sigma_{\rm exc}(\omega)\,d\omega
                   =\frac{2\pi^2}{k^2}\Gamma .}
 \tag{5}
```

A normalized narrow Lorentzian of full width $\Gamma_{\rm tot}$ gives peak cross section $4\pi\Gamma/(k^2\Gamma_{\rm tot})$ for a stable lower state in the absence of extra dephasing. An irreversible detection channel adds a branching efficiency. The area tests oscillator strength even when the peak height depends on broadening. Equations (3)–(5) are single-pole, leading-order line predictions. A real lifetime measurement alone includes every open decay channel.

There is a one-sided test even with unresolved branches. For matched sources with scalar partial rates bounded by their measured total widths,

$$
 2kR|\mathcal K_{AB}|/\hbar
 \le\sqrt{\Gamma_{A,\rm tot}\Gamma_{B,\rm tot}} .
$$

An exchange attributed to this scalar in excess of that ceiling contradicts the simultaneous lifetime measurements, regardless of the unmeasured transition charges. The exchange must be isolated from any additional interaction before applying the test.

## 4. Free spin-zero sources and the recoil obstruction

Use $\hbar=c=1$ in this derivation. For free spin-zero states of masses $M_e>M_g$ use relativistic normalization $2E(2\pi)^3\delta^3(\mathbf p-\mathbf p')$. Write $P=p_e+p_g$, $q=p_e-p_g$, $t=q^2$, $d=P\cdot q=M_g^2-M_e^2\ne0$. Assume a regular invariant stress matrix element at the null point. Its most general symmetric conserved form there and nearby is

$$
 \mathcal T^{\mu\nu}
 = A(t)\big[tP^\mu P^\nu-d(P^\mu q^\nu+q^\mu P^\nu)+d^2\eta^{\mu\nu}\big]
 + B(t)\big[q^\mu q^\nu-t\eta^{\mu\nu}\big].
$$

To verify completeness, start with coefficients $a,b,c_1,h$ of $PP,Pq+qP,qq,\eta$. Conservation gives $ad+bt=0$ and $bd+c_1t+h=0$, so take $A=-b/d$ and $B=c_1$. On the light cone the trace is $2d^2 A(0)$ and the transverse traceless projection is zero in the emitter rest frame. Put

```math
 k_*=\frac{M_e^2-M_g^2}{2M_e},\qquad
 j_*=-\frac{\mathcal T^\mu{}_\mu}{2M_e}=-4 M_e k_*^2 A(0).
```

With invariant amplitude $`-\sqrt{4\pi G\sigma}\,\mathcal T^\mu{}_\mu`$, [two-body phase space](https://pdg.lbl.gov/2024/reviews/rpp2024-rev-kinematics.pdf#page=3) gives

```math
 \Gamma=\frac{k_*}{8\pi M_e^2}\,4\pi G\sigma |\mathcal T^\mu{}_\mu|^2
        =2G\sigma k_* |j_*|^2 .
```

This reproduces the normalization of (3) with the emitted frequency and **invariant transition form factor**. No static radius or spatial localization was assumed. The elastic case $d=0$ is outside this parameterization.

Restoring units and writing $\Delta E=(M_e-M_g)c^2$, free emission and absorption with the initial particles individually at rest occur at different energies,

$$
 E_{\rm out}=\Delta E\left(1-\frac{\Delta E}{2M_e c^2}\right),\qquad
 E_{\rm in}=\Delta E\left(1+\frac{\Delta E}{2M_g c^2}\right).
$$

For a narrow nuclear line this can defeat the matched-pair experiment even when both transition matrix elements are large. Compensation by motion or recoil transfer to a support requires a separate line calculation.

## 5. A measured spherical transition

[Freire-Fernández and colleagues, Table I](https://doi.org/10.1103/PhysRevLett.133.022502) followed the population of the first excited $0^+$ state of fully stripped $^{72}\mathrm{Ge}^{32+}$ in a storage ring. It decays to the $0^+$ ground state. Removing the electrons prevents internal conversion and the adopted $691.43(4)$ keV gap is below the pair threshold. The authors interpret the disappearance as isolated two-photon decay. This population measurement did not tag a new invisible channel.

The calculation checks the four laboratory mean lifetimes against the reported rest-frame half-lives by multiplying by $\ln 2/\gamma$ for the two ring settings. It uses the published 410 MHz result $T_{1/2}=23.9(6)$ ms, without counting the second detector on the same runs as independent evidence. At central values $\Gamma_{\rm tot}=29.00\ {\rm s}^{-1}$. Approximating the ground-state mass by $`72\,{\rm u}`$ gives $E_{\rm in}-E_{\rm out}=7.13$ eV, about $3.73\times10^{14}$ natural widths $\hbar\Gamma_{\rm tot}$.

If the inferred rest-frame loss rate covers every transition to the ground state, with no compensating feeding, and orthogonal final channels add positively, then $\Gamma\le\Gamma_{\rm tot}$. Applying the free two-body formula for a putative scalar branch gives the **central scale**

```math
 \sqrt{\sigma}|j_*|\le m_P\sqrt{\frac{\hbar\Gamma_{\rm tot}}{2E_{\rm out}}}
              \simeq 1.54\times10^9\,{\rm u}.
```

This is a deliberately generous ceiling with no statistical coverage claim. Even setting the charge magnitude equal to the whole nuclear mass would give a branching fraction of just $2.19\times10^{-15}\sigma$. The measured electromagnetic monopole strength would not by itself supply the form factor of the total stress, which includes neutrons and binding.

**An explicit optional size assumption.** In the fixed-centre model suppose the two-by-two matrices of $T^{00}\pm T^{xx}$ on the selected states are pointwise positive semidefinite, both diagonal densities are radial, and the transition is supported within radius $R$. Positivity bounds both $|\rho|$ and $|p_{xx}|$ by $(\rho_{ee}+\rho_{gg})/2$, using the off-diagonal bound by half the trace on each positive matrix. With $\bar M=(M_e+M_g)/2$, (1) gives

$$
 |I|\le \bar M R^2,\qquad
 \int z^2 |p_{xx}|\le \bar M R^2/3,\qquad
 |j|\le \tfrac23(kR)^2\bar M.
$$

Using $R=6$ fm and $`\bar M\simeq72\,{\rm u}`$ as illustrative scales gives $kR=0.0210$ and $|j|c^2\le19.8$ MeV. A free charge of that magnitude would give a branch of $1.90\times10^{-22}\sigma$. This comparison assumes neither a theorem of local quantum stress positivity nor an identification of the stationary bound with the bare-ion $`j_*`$. A charged ion also has long-range fields.

## 6. A line with a calculable leading matrix element

Take hydrogen $2S\to1S$ with both hyperfine states chosen as total angular momentum zero. Use a nonrelativistic Coulomb atom, neglecting radiative, hyperfine and higher relativistic corrections. Write $\mu$ for its reduced mass, $\alpha$ for the fine structure constant and $a=\hbar/(\mu c\alpha)$. Then $\hbar\Omega=3\mu c^2\alpha^2/8$ and $ka=3\alpha/8$. The centre-of-mass second moment is $I=\mu\langle 1S|r^2|2S\rangle$ at leading order. Direct radial integration with $x=r/a$ gives

```math
 \langle x^s\rangle_{12}=\frac{1}{\sqrt2}\int_0^\infty x^{s+2}(2-x)e^{-3x/2}\,dx,\qquad
 \langle x^2\rangle_{12}=-\frac{1024}{243\sqrt2},\qquad
 \langle x^{-1}\rangle_{12}=\frac{8}{27\sqrt2}.
```

An independent check uses the traceless classical electromagnetic stress and the point-particle trace charge $m/\gamma$. At zero spatial momentum the leading transition charge is $-\langle K\rangle_{12}/c^2$, with $K$ the kinetic energy. Orthogonality gives $\langle K\rangle_{12}=-\langle V\rangle_{12}$ for Coulomb potential $V$. Adding the first spatial form-factor term of the rest masses gives, at this order,

$$
 j=-\frac{8\mu\alpha^2}{27\sqrt2}-\frac{k^2 I}{6}
   =-\frac{16\mu\alpha^2}{81\sqrt2}=\frac{k^2 I}{3}.
$$

Thus $|j|c^2\simeq3.80$ eV and $\Gamma\simeq3.00\times10^{-39}\sigma\ {\rm s}^{-1}$. The [Max Planck Institute of Quantum Optics](https://www.mpq.mpg.de/6512419/1s2stransition) gives a $2S$ lifetime of about $0.12$ s. The implied branch is about $3.60\times10^{-40}\sigma$ and the recoil-free line area about $2.22\times10^{-53}\sigma\ {\rm m}^2/{\rm s}$. The lifetime serves as a scale. These numbers do not fit a residual in precision data.

Under the further assumption that the same unscreened coupling holds from the solar system down to the transition, [LightTest](LightTest.md) gives $\sigma=(1-\gamma)/2\le1/80000$ using its stated radio window. Then the hydrogen branch is at most about $4.5\times10^{-45}$ within the approximations above. The transition alone adds no competitive constraint on that window.

## 7. Could a large number of mechanical modes do better?

There is a bound for a whole frequency band, with a specific material premise. For a collection of particles take a ground state $|0\rangle$ and a nonrelativistic Hamiltonian with ordinary kinetic energies and a position-dependent potential. Write $r_a$ for distances from the fixed centre, $M=\sum_a m_a$, and $MR^2=\langle0|\sum_a m_a r_a^2|0\rangle$. Internal centre-of-mass coordinates also work since projecting out translation only decreases the gradient norm below. Use the leading rest-mass density operator

```math
 D(q)=\sum_a m_a\,\mathrm{sinc}(qr_a).
```

For each spherical line $n\to0$ let $k_n=\Omega_n/c$. Suppose the stress at this order is purely pressure, $`p_{ij}=p\,\delta_{ij}`$, and the on-shell energy density in mass units is $D_{0n}(k_n)$. Conservation then gives $j_n=-2D_{0n}(k_n)$. The weaker requirement that the two transverse and longitudinal stresses agree on shell suffices. This is an assumption on the modes, even for a rotationally invariant device.

For **any set of these lines** with $`0<k_n\le K`$, the individual areas (5) obey

```math
 \boxed{\sum_n \mathcal A_n\le
       \frac{8\pi^2 G\sigma M}{9c}\,(KR)^2},\qquad
 \boxed{\sum_n\Gamma_{n\to0}\le
       \frac{4G\sigma M}{9c} K^4R^2}.
 \tag{6}
```

Widths are partial rates into this one lower state. These sums describe transition strengths, with no assumption that a single excited system occupies every level. The upper wavenumber is a cutoff on frequencies in the sum.

**Proof.** The ordinary [energy-weighted sum rule](https://www2.yukawa.kyoto-u.ac.jp/~kouichi.hagino/lectures/nuclth19/nuclth19-8.pdf#page=35) for a real multiplication operator $B$ is obtained by inserting energy eigenstates and commuting twice with the kinetic energy,

$$
 \sum_b \Omega_b |B_{0b}|^2
 =\frac{\langle[B,[H,B]]\rangle_0}{2\hbar}
 =\frac{\hbar}{2}\left\langle\sum_a
                \frac{|\nabla_a B|^2}{m_a}\right\rangle_0 .
$$

A continuum can be included in this identity. Assume the required form domains and second moments. The challenge is that **each line has its own wavenumber**. A sum rule evaluated at one fixed momentum cannot simply be evaluated at all of them at once.

Define $F(q)=[D(q)-M]/q$ with zero limit at $q=0$, and $B(q)=\partial_qF(q)$. The radial derivative of each term in $F$ is $-m_a j_1(q r_a)$ where $`j_1(x)=\int_0^1 u\sin(ux)\,du`$ is the spherical Bessel function. Hence $|\nabla_a B(q)|\le m_a r_a/3$ since $|j_1'(x)|\le1/3$. This gives the uniform bound $\sum_b\Omega_b|B_{0b}(q)|^2\le\hbar MR^2/18$. Now

```math
 \frac{D_{0n}(k_n)}{k_n}=\int_0^K
             \mathbf 1_{q\le k_n} B_{0n}(q)\,dq .
```

Cauchy–Schwarz in $q$ followed by the sum rule yields

```math
 \sum_n\Omega_n\left|\frac{D_{0n}(k_n)}{k_n}\right|^2
 \le K\int_0^K \sum_n\Omega_n|B_{0n}(q)|^2\,dq
 \le \frac{\hbar M R^2 K^2}{18}.
```

Substitute $j_n=-2D_{0n}$ into (3) and (5), and use $k_n^2\le K^2$ for the rate bound. This proves (6) without a wavelength expansion. The script checks the density inequality separately on a three-dimensional harmonic oscillator with $\hbar=m=\omega_0=1$, $R^2=3/2$ and $\Omega_n=2n$. Its radial matrix elements squared are $`e^{-2z}z^{2n}/[n!(3/2)_n]`$, $z=k_n^2/4$, by the radial Laguerre integral. With only the first radial line up to the cutoff, the fraction of the density bound is $e^{-K^2/2}$, approaching one at small $K$. This checks the sharp density constant without attributing a pressure stress to the oscillator.

**Where the bound stops.** Define the residual $\epsilon_n=j_n+2D_{0n}(k_n)$. Equation (1) gives $\epsilon_n/2=\widetilde p_{zz}-\widetilde p_{xx}+D_{0n}-\widetilde\rho$ at the line momentum. If an independent estimate gives $B_\epsilon^2=\sum_n\Omega_n|\epsilon_n/k_n|^2$, the area bound becomes

$$
 \sum_n\mathcal A_n \le
 \frac{4\pi^2 G\sigma}{\hbar c}
 \left(2K\sqrt{\hbar MR^2/18}+B_\epsilon\right)^2.
$$

Arbitrary shear, substantial relativistic energy density, momentum-dependent interactions or an initially excited lower state can require additional information. The pressure result is conditional even at low frequencies if another stress contributes at the same order.

For a radial resonance at the top of the band, with measured or stipulated energy damping rate $\Omega/Q$, (6) implies

```math
 \frac{\Gamma}{\Omega/Q}\le
  \frac49\,\sigma Q\,\frac{GM}{Rc^2}
  \left(\frac{\Omega R}{c}\right)^3 .
```

| Illustrative pressure model | Frequency and quality | Upper fraction of the damping at $\sigma=1$ |
| --- | --- | ---: |
| $10^3$ kg, $R=1$ m | $\Omega=10^5\ {\rm s}^{-1}$, $Q=10^{12}$ | $1.23\times10^{-23}$ |
| $5.97\times10^{24}$ kg, $R=6.37\times10^6$ m | $f=0.8146566$ mHz, $Q=5506$ | $2.20\times10^{-18}$ |

The first row is a design scale. The second uses the frequency and quality factor of Earth's radial mode measured by [Rosat, Watada and Sato](https://link.springer.com/article/10.1186/BF03353109) after the Sumatra–Andaman earthquake. It uses the planetary radius as a generous size for an ideal pressure model. Earth's shear, nonsphericity and self-gravity would require an actual mode calculation before drawing an observational bound. In a linear harmonic mode a larger occupation multiplies both emitted power and stored energy by the same factor, leaving the damping fraction unchanged.

## 8. What could falsify the relation?

A resolved scalar decay branch and a calibrated separated linear exchange at the same pair of lines must obey (4). A calibrated scalar beam gives an independent check by (5). A detected single-quantum spherical branch would require identifying the outgoing field and excluding angular momentum transfer to supports or other particles. Failure to see a branch constrains $\sqrt{\sigma}|j|$. Constraining $\sigma$ itself requires an independent nonzero lower bound on the transition stress. Neither a Newton measurement nor an electromagnetic charge radius supplies it.

The [calculation](LineTest.py) uses rounded [CODATA constants](https://physics.nist.gov/cuu/Constants/Table/allascii.txt), published summary numbers and the formulas above. It checks normalization, recoil and the density inequality on examples. It performs no fit to raw experimental events.
