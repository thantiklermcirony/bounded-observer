# How much resolution can the recorder afford?

**Daniel John Murray · The Bounded Observer · R232 · Conditional resource theorem**

[Guide](README.md) · [Code](budget.py) · [Numerical checks](budget.txt)

The [R231 inverse](Background/R231-Law.txt) uses thirteen phases and a counter. The [R229 detector](Background/R229-Quantum.txt) can lose contrast because the record changes the wave. We ask what one write can resolve when we can choose the shape of the wave packet, have a fixed energy density and must read only the recorder.

**Result.** In the two-occupation model below, at fixed positive density and fixed short duration, the optimal order of separation for resolving two specified nearby positive amplitudes in one write is $V^{-2/3}$, where $V$ is the volume. This holds for the corresponding ideal integrated phases as well. The lower bound covers every Gaussian covariance shared by the two alternatives. An explicitly squeezed input attains the order. A fixed-shape packet instead gives order $V^{-1/2}$ in the example. We give the exact optimal average success probability for reading independent binary choices on all thirteen channels at once, allowing joint tag preparation and measurement.

The result concerns a prescribed, homogeneous test cell. It does **not** establish the cost of reconstructing an evolving spacetime. In particular the interval is supplied, the cell has no spatial gradients and the inverse's rank condition fails here.

## 1 · Resources and task

In dimensionless units with $\hbar=1$, take one uniform oscillator and $N=nV$ material carriers at fixed volume. Set $z=(X,p)^T$, $[X,p]=i/V$. Retain the reciprocal coupling of the two earlier models, with $Q$ a conserved excitation count and the bare wave mass set to one.

$$
 H=V\rho_f+\tfrac V2(p^2+X^2)+QX^2,\qquad
 \rho_f=n+5n^{4/3}/4 .
$$

Take two populated eigenspaces $Q_\pm=(N\pm m)/2$, $1\le m\le N$ with the same parity as $N$. For example place half the $N-m$ bystanders in each state and use the all-down and all-up states of the other $m$ as the logical states. Degenerate levels and idle ancillas are allowed. The branch frequencies obey

```math
 \omega_\pm^2=\omega^2\pm\delta,\qquad
 \omega^2=1+n,\qquad\delta=m/V,\qquad
 0<T\le\pi/(2\sqrt{1+2n}).
```

Initially the tags and wave are independent. The wave is Gaussian with mean $ae_1=(a,0)^T$ and symmetrized covariance $\Sigma$ satisfying $\det\Sigma\ge 1/(4V^2)$ by the canonical uncertainty inequality. The alternatives are means $a$ and $a+d$ in $[0,A]$, with **the same** covariance and detector. Each branch conserves the mean energy per volume

```math
 \rho_\pm(a)=\rho_f+
 \tfrac12\{\Sigma_{pp}+\omega_\pm^2(a^2+\Sigma_{XX})\}.
```

A mean energy cap $E$ implies $V\le E/\rho_f$ and $A$ may be taken as $\sqrt{2(E/V-\rho_f)}$ when both preparations are allowed. The comparison at increasing $V$ keeps a finite density ceiling. Energy is an expectation, with no sharp cutoff on oscillator levels. We count the stored state and interaction, granting ideal preparation, gate timing and readout. We omit the energy cost of the controls and the gravitational response.

The ideal classical pointer increment at half occupation is

```math
 \theta(a)=\int_0^T a^2\cos^2(\omega t)\,dt=b a^2/2,\qquad
 b=T+\sin(2\omega T)/(2\omega).
```

Its local conversion factor $ba$ is nonzero at a fixed positive amplitude. No unwrapping of an unknown phase is presumed.

## 2 · Exact readout and joint optimum

Writing $U_\pm$ for the branch propagators, define $C(a)=\mathrm{tr}(\rho_a U_-^\dagger U_+)$ with $\rho_a$ the input wave state. Tracing out the wave multiplies the $+,-$ block of the tags by $C(a)$, the opposite block by its conjugate and leaves diagonal blocks unchanged. Denote these two possible channels by $\mathcal E_0,\mathcal E_1$. For equal prior probabilities the optimal success is

```math
 p_*=\tfrac12+\tfrac14|C(a+d)-C(a)|.
```

A balanced logical superposition gives a two-dimensional output with transverse Bloch vector of length $|C|$. Measuring along the vector difference gives the displayed average. Measuring perpendicular to the angular bisector gives worst-case success at least

```math
 p_{\min}=\tfrac12\{1+\min(|C(a)|,|C(a+d)|)\,|\sin(\Delta\arg C/2)|\}.
```

Here is a joint upper bound proving optimality. Let $\mathcal D$ delete both off-diagonal blocks and set $\Delta=|C(a+d)-C(a)|$. The map $\mathcal Y=(\mathcal E_0+\mathcal E_1+\Delta\mathcal D)/4$ multiplies trace by $`p_*`$. Each $\mathcal Y-\mathcal E_i/2$ is completely positive. Its block multipliers form a positive two-by-two matrix with diagonal $\Delta/4$ and off-diagonal of modulus $\Delta/4$. Factoring this matrix gives diagonal Kraus operators.

For $J$ independent oscillators with independent uniform binary choices and a separate tag register per channel, the tensor product of these upper maps dominates every tensor product of the weighted channels in completely positive order, by telescoping. Apply to any joint tag and ancilla input. Multiply by each corresponding positive measurement effect, trace and sum. The effects sum to the identity, giving

```math
 P_{\rm all}^{\rm opt}=\prod_{j=1}^J p_{*,j}.
```

Separate balanced preparations and separate optimal measurements attain the bound. This proof grants entangled tags but assumes a single parallel write and independent input waves. Carriers may hold all registers. The rest term is then counted once and oscillator terms are added in the density formula.

## 3 · The exact coherence

Use $`J_0=\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)`$ and

```math
 S_\pm(t)=
 \begin{pmatrix}
 \cos(\omega_\pm t)&\sin(\omega_\pm t)/\omega_\pm\\
 -\omega_\pm\sin(\omega_\pm t)&\cos(\omega_\pm t)
 \end{pmatrix},\quad S=S_-(T)^{-1}S_+(T).
```

Define
$$
 B=-2J_0(S-I)(S+I)^{-1},\qquad K=2/\sqrt{\det(I+S)}.
$$

In these coordinates the [metaplectic Weyl symbol formula of Ozorio de Almeida and Ingold](https://arxiv.org/abs/1309.5068) gives the symbol of the relative unitary as $K\exp(-iV z^T B z/2)$. The sign is continuous from $T=0$ since $`\det(I+S)=2+\mathrm{tr}\,S\ge2`$ throughout the interval. The trace is twice the product of the cosines plus $(\omega_+/\omega_-+\omega_-/\omega_+)$ times the product of the sines.

**Key estimate.** Constants $`0<c_T\le C_T<\infty`$ depending on $n,T$ exist with $c_T\delta I\le B\le C_T\delta I$. Indeed let $v_\pm(t)=S_\pm(t)^Te_1$ and $W=\int_0^T v_-v_+^T dt$. Differentiating $S_-^T J_0 S_+$ gives $J_0(S-I)=-2\delta W$. Expanding the two-by-two determinant and pairing integration points gives

```math
 \det W=\int_{0<s<t<T}
 \frac{\sin(\omega_-(t-s))}{\omega_-}
 \frac{\sin(\omega_+(t-s))}{\omega_+}\,ds\,dt>0 .
```

Thus $B/\delta=4W(S+I)^{-1}$ is continuous and nonsingular on the closed interval $0\le\delta\le n$. It is symmetric by symplecticity. At zero it equals the positive matrix $B_0=2\int_0^T vv^Tdt$ with frequency $\omega$ and $`(B_0)_{11}=b`$. Continuity proves the estimate.

Diagonalize $VB^{1/2}\Sigma B^{1/2}$ with eigenvalues $`0<d_1\le d_2`$ and write $u_j$ for the components of $B^{1/2}e_1$ in that basis. Integrating the symbol against the Gaussian Wigner density by completing two squares gives

$$
 C(a)=K\prod_{j=1}^2(1+i d_j)^{-1/2}\exp(-iVa^2Z/2),
 \qquad Z=\sum_j\frac{u_j^2}{1+i d_j}.
$$

The roots are continuous from zero. The code independently propagates pure wave functions in position space and integrates their overlap.

## 4 · Converse for any allowed Gaussian

Write $\eta=-\Im Z>0$, $P=\prod_j(1+d_j^2)^{-1/4}$ and $\lambda_\pm$ for the larger and smaller eigenvalues of $B$, respectively. Differentiating and maximizing $a\exp(-Va^2\eta/2)$ yields

$$
 |C'(a)|\le K\min\left(V A\lambda_+,\sqrt{V/e}\ P|Z|/\sqrt{\eta}\right).
$$

Cauchy–Schwarz gives $|Z|^2\le\eta\sum_j u_j^2/d_j\le\eta\lambda_+/d_1$. Also $P^2\le1/d_2$ and $d_1d_2=V^2\det B\det\Sigma\ge\det B/4$. Thus

$$
 |C'|\le K\min\left(V A\lambda_+,2\sqrt{V/(e\lambda_-)}\right)
 \le \sqrt2\left(\frac{4 A C_T}{e c_T}\right)^{1/3}V^{2/3}=L_V .
$$

The last inequality uses $\min(x,y)\le(xy^2)^{1/3}$. At target probability $1-\alpha>1/2$, even on average,

$$
 |d|\ge 2(1-2\alpha)/L_V .
$$

For a given finite device the first inequality is directly computable. A small group writes little phase. A large group lets the wave distinguish its branches. The second bound quantifies that loss even if one quadrature is squeezed arbitrarily.

## 5 · Attaining the exponent

Use $m\sim kV^{2/3}$ with the required parity and $k>0$. Set $d_s=\ell V^{-2/3}$ with $\ell>0$, $d_l=\det B/(4d_s)$ and choose

$$
 \Sigma=\frac{1}{V}\left(d_l B^{-1}+
       \frac{d_s-d_l}{B_{11}} e_1e_1^T\right).
$$

Indeed $VB^{1/2}\Sigma B^{1/2}$ has eigenvalue $d_s$ along $B^{1/2}e_1$ and $d_l$ perpendicular to it. The state is pure since $\det\Sigma=1/(4V^2)$. It depends on the calibrated load and duration, independently of which mean is supplied. Here $Z=B_{11}/(1+i d_s)$, $V^{1/3}B\to k B_0$, $d_l\to k^2\det B_0/(4\ell)$ and $`\mathrm{tr}\,\Sigma=O(V^{-2/3})`$. Hence the extra mean oscillator energy from widths is $O(V^{1/3})$ and the fractional load difference $m/N$ tends to zero as $V^{-1/3}$.

At fixed $a>0$ take $d=sV^{-2/3}$. The two contrasts have common limit

$$
 P_\infty=
 \left(1+\left(\frac{k^2\det B_0}{4\ell}\right)^2\right)^{-1/4}
 \exp(-a^2 k b\ell/2)
$$

and their signed phase difference tends to $-a k b s$ modulo $2\pi$. Choose $s=\pi/(a k b)$. Worst-case success tends to $(1+P_\infty)/2$. Taking $\ell=k$ and then a sufficiently small fixed $k$ makes this exceed any fixed target below one at the cost of increasing $s$. The density ceiling must allow positive slack above $\rho_f+\omega^2a^2/2$. In this limit $E$ grows linearly with $V$. Consequently the exponent is also $2/3$ against total mean energy at fixed density and time within this family.

**Contrast with fixed widths.** For $\Sigma=I/(2V)$ the input waves have squared overlap $e^{-Vd^2/2}$ by Gaussian integration. Even measuring the input directly gives average success at most $(1+\sqrt{1-e^{-Vd^2/2}})/2$. This follows by taking the positive part of the difference of the two equally weighted density matrices in their two-dimensional span. Any common processing and measurement defines an input measurement. For independent alternatives the bound multiplies, since $(\rho_0+\rho_1+|\rho_0-\rho_1|)/4$ dominates both $\rho_i/2$ and its tensor products give the same trace argument as in section 2. The order $V^{-1/2}$ is attainable by the tags. Set $m\sim k\sqrt V$ and $d=\pi/(akb\sqrt V)$. In the exact formula $P\to1$, $`Z=B_{11}-i(B^2)_{11}/2+O(\delta^3)`$, the phase difference tends to $-\pi$ and contrast tends to $`\exp[-a^2k^2(B_0^2)_{11}/4]`$. Sufficiently small fixed $k$ again gives any fixed target below one.

### Calibration at the same order

The exact contrast also gives a check on the ideal phase. Take the phase of $C(a)/C(0)$ on its continuous branch from $a=0$ and divide by $-m$. Here $C(0)$ is calculated for the known covariance. The result is

$$
 \theta_{\rm eff}(a)=\theta(a)\frac{\Re Z}{\delta b}
 =\theta(a)\frac{B_{11}}{\delta b(1+d_s^2)}
$$

for the chosen squeezed packet. Exchanging the two branches inverts $S$ and negates its Cayley matrix. Thus $B$ is analytic and odd near $\delta=0$, giving $B=\delta B_0+O(\delta^3)$. The fractional calibration correction is $O(V^{-2/3})$ at the chosen scaling. Ignoring it on the sole ground that the fractional disturbance vanishes would be unjustified at the target accuracy. This is a formula for the response of the density matrix. One readout supplies a random bit, with probabilities determined by that response.

## 6 · One finite example

The [replay](budget.txt) takes $n=1$, $T=1/2$ and $a=1$. The first table uses one channel. The second uses thirteen registers on the same $`N=32\,768`$ carriers with $m=256$ per register, $k=1/4$, $\ell=0.005$. Each wave independently starts at $1$ or $1+d$, where $d=\pi/(256b)\approx0.01445059$. The ideal pointer separation is $b(d+d^2/2)\approx0.01236$ radians. The maximum conditional mean energy density over all branches and alternatives is about $15.75643$, including the material, below a ceiling of $16$. This corresponds to a total mean energy budget of $`524\,288`$ in these units.

| One simultaneous write | Calculated probability of getting every bit right |
|---|---:|
| Squeezed, lower bound over all 8,192 strings | 0.99007 |
| Squeezed, optimal uniform average | 0.99012 |
| Fixed widths $I/(2V)$, upper bound on uniform average | 0.89807 |

These are rounded floating-point evaluations of model formulas. The contrast gain comes from changing the input state. A recorder cannot assume that an unknown natural wave arrives squeezed in the needed direction. No copies of a supplied state are used.

## 7 · Where the inverse still needs work

The known alternatives can be very close yet the detector is a binary device. With one logical two-level system and balanced input, a single final measurement on that system can distinguish $M$ equiprobable messages with average success at most $2/M$. Indeed each output density matrix is bounded by the identity and the traces of the measurement effects sum to two. The bound persists for a pure tag and ancilla input supported on two occupations, since the outputs lie in the span of its two components. Mixing cannot improve the optimum. Fine local discrimination and learning an unknown continuous phase over many windings are different tasks.

The [R231 window estimate](Background/R231-Windows.txt) needs simultaneous phase accuracy on a grid with a calibrated counter and known regularity. Substituting $V^{-2/3}$ for its deterministic error would skip phase localization, readout at multiple times, field gradients, coupling to the metric and counter errors. Even the mean branch-symmetric change in the propagated wave centre is generally of order $\delta^2$ by Taylor expansion, the **same order** as the target resolution in the construction. It must be modeled. A faithful next experiment must supply its own timing, price the many spatial samples and propagate the joint detector through the gravitational evolution. Neither a many-occupation optimum nor an empirical test of a gravity law follows here.
