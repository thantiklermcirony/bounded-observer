# What changes when the two banks are separated?

[R98](../README.md) · [R96 exchange](../../R96/Exchange/README.md) · [R97 bank labels](../../R97/Bank/README.md) · [R97 gains](../../R97/Gains/README.md) · [Replay](check.py) · [Results](results.txt)

**An instantaneous shared excitation limit has a local signature.** Switching on the right bank changes the probability of returning the left registers to their starting state. The first difference is fourth order in time from an empty launch. It can reach **287/289** with equal active couplings and positive detuning. If the switch and readout are spacelike separated, the model cannot be accurate for both settings.

**The tag inference survives separation.** Six conditional readings on just one bank distinguish the two register families, recover both retained gains and determine a common unknown fractional-linear detector response. They work with independent local mediators. They also work under the shared restriction, so these readings alone cannot establish that the restriction exists.

These are statements about finite models. A single apparatus in a common cavity need not offer independent, spacelike access to its components. The issue arises if the effective Hamiltonian is used at arbitrarily short times across a separation.

## 1. A remote choice, a local observable

Take a product of local strength eigenpreparations, initially empty. Let $a=g_L\sqrt{\xi_L}>0$, $b=g_R\sqrt{\xi_R}\ge0$, $\tau=t/\hbar$ and $h=\Delta/2$. The right either enables its coupling or leaves it off. This assumes an independently selectable right control. Equivalently, add a prepared switch bit multiplying the right transition by its on projector. For a fixed Hamiltonian, choosing different right strength eigenstates also changes $b$ if such local preparations are available.

Embed the single-excitation space in the two local output spaces. In order $00,10,01$ the R96 restriction gives

```math
H=\begin{pmatrix}
0&a&b\\a&\Delta&0\\b&0&\Delta
\end{pmatrix}.
```

Each 1 denotes the normalized image of that bank's input under its own transition. The forbidden direction is $11$. The asymmetry between one and two excitations matters even when no term was called an edge between banks.

Set $\omega_b^2=h^2+a^2+b^2$, $S_b=\sin(\omega_b\tau)/\omega_b$, $C_b=\cos(\omega_b\tau)$. The evolved amplitudes up to common phase are $(C_b+i h S_b,-iaS_b,-ibS_b)$. Tracing out the right gives

```math
\rho_L(b)=\begin{pmatrix}1-P_b&z_b^*\\z_b&P_b\end{pmatrix},\quad
P_b=a^2 S_b^2,\quad z_b=-ahS_b^2-iaS_b C_b .
```

Consequently

$$
z_b-z_0=\tfrac{2i}3 ab^2\tau^3+\tfrac13 ahb^2\tau^4+O(\tau^5),
\qquad P_b-P_0=-\tfrac13 a^2b^2\tau^4+O(\tau^6).
$$

* A local phase-sensitive probe between the two left sectors can see the cubic term. For example the Pauli $Y$ mean changes by $4ab^2\tau^3/3$ to leading order. The exact trace distance is $\sqrt{(P_b-P_0)^2+|z_b-z_0|^2}$. No left measurement sees a lower order for this launch.
* Without access to coherence between empty and occupied states, the first difference is quartic. Tracing out the mediator altogether leaves the left registers in $(1-P_b)\rho_{\rm initial}+P_b\rho_{\rm image}$, with the same image state for either switch. The tag itself need never be read.
* These orders depend on the launch. If the right can instead prepare $01$ in place of $00$, the left excitation from $01$ needs two hops. Its probability starts at order four, versus $a^2\tau^2$ from $00$. A phase probe can then distinguish at first order. This stronger preparation is unnecessary below.

### A register-only witness at the original real G setting

Use real four-mode registers with $N=12$, charge $+2$ on the left, $-2$ on the right, and zero spin on each. Each sign sector is a spin doublet. Identify the two equivalent spin representations in a common basis. On the left put the sign register in an equal superposition of allocations with seven positive sites, and the spins in six singlet pairs. Use five positive sites on the right. Each bank has strength $\xi=264+144-4+432=836$.

All sites within a bank have the same one-site marginal. Each unchanged transition $T_i^+-T_j^+$ therefore has zero expectation. Each changed transition has zero expectation because it changes the charge. Thus **every component of the excited image is orthogonal to its initial bank vector**. A binary test of return to that vector on the left registers alone has failure probability exactly $P_b$. A simpler charge-change test gives $(264/836)P_b$.

**Fixed Hamiltonian, choice of input only.** Keep the same uniform $g$ on both sides. At right charge $-2$ prepare either twice-spin $12$ (all spins aligned) or twice-spin zero. Their right strengths are $836-12(14)=668$ and $836$. With

$$
(\Delta/2g)^2=664/13,\qquad gt/\hbar=\frac{\pi}{2}\sqrt{13/56},
$$

the two bright phases are respectively $19\pi/2$ and $20\pi/2$. The left failure probabilities are **$143/266$ and zero**. This uses a right preparation outside the paired equal-spin sector. The exchange Hamiltonian already acts there. If control is restricted to the paired sector, this choice cannot be presumed.

**Independent switch, equal-spin inputs.** Keep both inputs at zero spin and enable or disable the right coupling.

Take $b=0$ or $b=a$ and positive integers $m,n$ satisfying $m^2-2n^2=-2$, $m$ even and $n$ odd. Choose

```math
h^2/a^2=\frac{2}{n^2-2},\qquad
\tau_*=\frac{\pi\sqrt{n^2-2}}{2a}.
```

Then $`\omega_0\tau_*=n\pi/2`$ and $`\omega_a\tau_*=m\pi/2`$. The off result is $P_0=1-2/n^2$ and the on result is $P_a=0$. The pairs $(4,3),(24,17),(140,99)$ give $7/9,287/289,9799/9801$. Multiplication of $m+n\sqrt2$ by $3+2\sqrt2$ preserves the equation and parities. Approaching perfect discrimination this way costs increasing time at fixed coupling.

## 2. How good could a causal implementation be?

Require the right choice to be independent of the common past and the left result to be recorded outside its future light cone. Include the whole duration and support of the left test. Any no-signalling alternative has the same left distribution for the two choices, even with previously shared randomness or entanglement. By the triangle inequality, if its maximum total variation error for the two settings is $\epsilon$,

$$
\boxed{\epsilon\ \ge\ \tfrac12 |P_b-P_0|.}
$$

At $n=17$ this is $287/578$. Replacing the two settings by the fixed-Hamiltonian input choices gives $143/532$. The bound applies there only if the separation permits the indicated time. At any positive separation the small-time expansion already excludes exact agreement throughout a spacelike interval, given the stated controls and ideal local measurement. A global postselection, an unavailable right switch or an apparatus whose effective description begins after a propagation delay changes the premise.

**A coincidence test with no independence premise.** Allow a switch at each end and record local register failures $L,R$ on every trial. Under no-signalling,

$$
\Pr(L,R\mid{\rm on,on})\ \ge\
\Pr(L\mid{\rm on,off})+\Pr(R\mid{\rm off,on})-1.
$$

This is the union bound on the two on-on marginals with no-signalling substitutions. At $n=17$ the ideal isolated probabilities would require at least $285/289$ joint failures even allowing arbitrary prior correlations. The hard restriction gives zero, since every populated component leaves at least one register bank unchanged. Thus at least one of these three measured probabilities must shift by $95/289$ or more in a causal realization under the space and time conditions above. The records can be compared later. Conditioning on a successful global event would invalidate the test.

For a finite bounded-range simulator put the remote switch in its initial state and use a fixed Hamiltonian $K$ of norm at most $k$ after subtracting a scalar. Suppose it takes at least $r$ successive local interaction supports to connect a left effect to the switch. For orders below $r$, nested commutators of the effect with $K$ have no switch support. Subtract $I/2$ from the binary effect, giving norm at most $1/2$. The integral Taylor remainder of Heisenberg evolution has norm at most $(2k|\tau|)^r/(2r!)$, since each commutator costs at most $2k$ and unitary conjugation preserves norm. The two local probabilities therefore differ by at most $(2k|\tau|)^r/r!$. For one-way allowance $A$ the two-setting lower bound becomes $`(|P_b-P_0|-A)_+/2`$. For the coincidence bound subtract both allowances, giving $`(P_L+P_R-1-2A)_+/3`$ when the directional bounds agree and $P_L,P_R$ denote the isolated on probabilities. In particular $r>4$ cannot reproduce the leading register signal exactly. This finite bound uses a global norm and can become loose for large systems.

### Two controls

**Finite penalty.** Allow $11$, coupled to $10,01$ by $b,a$, with energy $2\Delta+U$. From $00$ the leading right-induced change in the left occupation becomes

$$
P_b^{(U)}-P_0^{(U)}=-a^2b^2 U(9\Delta+4U)\tau^6/180+O(\tau^8).
$$

The left coherence changes by $-ab^2U\tau^4/4+O(\tau^5)$. One way to check these coefficients is to form $v_j=H^j|00\rangle/j!$ and take the coefficient of $(-i\tau)^n$ in each reduced matrix element by summing $(-1)^{n-j}v_jv_{n-j}^\top$ over $j$, tracing the right. The [replay](check.py) does so with fractions. Finite positive $U$ delays the signal in the series. A direct penalty between remote occupations is still a nonlocal interaction. The short-time expansion at fixed $U$ is not uniform in $U$.

**Independent mediators.** At $U=0$ the evolution factorizes exactly and the left state is $\rho_L(0)$ for every right choice. A residual perturbation of norm $\kappa$ changes any probability by at most $\kappa|\tau|$ by integrating the difference of propagators. The remote contrast is then at most $2\kappa|\tau|$. This also gives a stability test for the ideal witness. The independent model has additive local energies and generally four paired product levels. The original two-branch mass identification cannot simply be reused.

## 3. Recovering the law on one side

Use the oriented preparations $G,A,B,AB$ with $(k,\ell)=(2,0),(4,0),(2,2),(4,2)$. On the right replace $k$ by $-k$. Retain R97's common positive squared gains $T,X$ on central and spin paths relative to the changed paths. On **one bank** write $\xi=O+TC+XS$. Here $O$ is changed weight, $C$ and $S$ are the two unchanged weights before gains.

| Family | $O$ | $C$ | $S$ |
|---|---:|---:|---:|
| Real | $264$ | $144-k^2$ | $432-\ell(\ell+2)$ |
| Complex | $528-33k$ | $144-18k-9k^2/2$ | $432+54k-3\ell(\ell+2)/2$ |

These follow from the [bank sums](../../R97/Bank/README.md). For each retained generator the sum of pair differences squared is twelve times the self-square sum minus the collective square. On the complex side $8+k$ sites are active, giving central and spin self-square sums $12-3k/2$ and $36+9k/2$. The two different linear terms matter here.

Condition on **local** occupation. Each ideal changed fraction is $q_s=O_s/\xi_s$. This holds with independent dynamics and with the hard restriction. It also holds for the finite penalty, since both $10$ and $11$ have the same left bright direction. A tag-blind interaction can change the yield dramatically while leaving these conditional fractions intact. Never pool unweighted counts across banks unless their sampling weights are justified.

### Six frequencies with an unknown detector

Use the [partner masks](../../R97/Gains/README.md) on this bank alone. For $G$ route all, five of eleven, then one of eleven partners per changed endpoint to the positive channel. All other occupied records are negatives. Read all changes for $A,B,AB$. For one common nonconstant fractional-linear response $F$ on true fractions, the three mask readings determine $H(t)=F(q_Gt)$ at $1,5/11,1/11$ and therefore everywhere by interpolation. Invert the remaining three readings to get $t_s=q_s/q_G$. Assume positive yields, no blank leakage, faithful masks and a physical response without poles on the probability interval. The [detector ambiguity](../Blind/README.md) explains why confusion before the selector needs separate controls.

The two spin steps have the same nonzero strength drop $b=\xi_G-\xi_B=\xi_A-\xi_{AB}$, equal to $8X$ or $12X$. But $O_G=O_B$ and $O_A=O_{AB}$. Taking differences of the reciprocals gives

```math
\boxed{c=\frac{1-1/t_B}{1/t_A-1/t_{AB}}=\frac{O_A}{O_G}
=\begin{cases}
1 &\text{real},\\
6/7 &\text{complex, positive charge},\\
10/9 &\text{complex, negative charge}.
\end{cases}}
```

This distinguishes the family without learning the remote result. For the real case it does not distinguish charge orientation. The minimum separation of these three numbers is $1/9$. If the error in each inferred reciprocal is at most $e$ and $D=|1/t_A-1/t_{AB}|>2e$, the quotient error is at most $(1+2c)e/(D-2e)$. Small spin steps and poorly conditioned mask interpolation can make this demanding.

Set $x=\xi_G$ and $w=X/x=(1-1/t_B)/8$ for real or $(1-1/t_B)/12$ for complex. Solve

```math
\begin{pmatrix}O_G&C_G\\O_A&C_A\end{pmatrix}
\binom{1/x}{T/x}=
\binom{1-wS_G}{c/t_A-wS_A}.
```

The determinants are $-3168,-35640,-21384$ in the order above. This fixes $T,X$ and $q_G=O_G/x$, hence $F(p)=H(p/q_G)$. Check positive gains, physical endpoints and no poles. Absolute detector retention and clock scale remain free. Unlike the R97 two-bank design this uses $AB$ during the fit. Reverse the charge or test another spin as a control.

**Why the last reading matters here.** The real bank with $T=X=1$ and $F(p)=p$ and the positive complex bank with $T=1001/400$, $X=77/80$ and $F(p)=33p/40$ give identical first five readings. The sixth gives **$11/34$ versus $198/611$**. This concerns that five-reading design and excludes no alternative experiment.

### Comparing spectra after separation

The local strength ratio is $r_j=(1-c_j/t_{j,A})/(1-1/t_{j,B})$. With independent mediators, $\Omega_{j,s}^2=\Delta_j^2+4g_j^2\xi_{j,s}$. Thus each side can test

$$
r_j=\frac{\Omega_{j,G}^2-\Omega_{j,A}^2}{\Omega_{j,G}^2-\Omega_{j,B}^2}.
$$

If relative gains agree between banks, their spin drops coincide. Averaging $r_L,r_R$ cancels the signed terms and gives $(3/2)T/X$ or $(9/2)T/X$ respectively, even with different local clock units, couplings, detunings and detectors. This is a replacement for the shared-spectrum test. It needs neither a common oscillator nor a spacelike comparison. The two local reports can be brought together later.

Run the [Python and NumPy checks](check.py) for the reduced dynamics, exact expansions, finite-time witnesses, 144 one-bank inversions and the five-reading ambiguity. These calculations make no assertion about an observed violation of causality.
