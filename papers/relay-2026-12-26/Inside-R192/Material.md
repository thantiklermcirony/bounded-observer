# A finite matter clock that writes the contrast into one memory

**Daniel John Murray · R192 · Conditional homogeneous model · 26 December 2026**

[Guide](README.md) · [Earlier contrast](Gravity.md) · [Reproducible calculation](material.py)

In the [R186 matter model](https://github.com/thantiklermcirony/bounded-observer/blob/98faa37e79fc2d4ddd2ff3c7ed511071f7431e7e/papers/relay-2026-12-25/Inside-R186/Main.md), the strongest difference could require inspecting many scattered records. Can the difference reach a single receiving bit if the clock, the preparation, the probe and both stages of readout all gravitate?

Here is a finite example. It changes the finite doubling test in [Gravity](Gravity.md). Send the weaker pulse to three internal pairs and record **whether the first two pairs disagree**. On a second setting double the pulse and record the first pair alone. In either case a second transfer writes the result into a receiving bit on the same constituent. Let $q_1,q_2$ be the respective probabilities of reading one there. The comparison is between preparations with a fixed classical label in each run.

| Law on the same supplied matter | Weaker setting $q_1$ | Stronger setting $q_2$ | $S=q_2-2q_1$ |
|---|---:|---:|---:|
| Common rate, nominal calibration | $1/2$ | $1$ | $0$ |
| Common rate, arbitrary shared angle fluctuations with matched transfers | | | $0$ |
| Positive square root, designed smooth pulse | $<0.000016$ | $>0.99952$ | $>0.99948$ |

The trick is a long coherent evolution. The square root generates correlations between slots. At a selected duration the first two toggles almost always agree even though each looks nearly random. The doubled drive almost certainly flips one toggle. The signal concerns the **joint** test. An individual one on the stronger setting is ordinary under either nominal law.

This is a calculation within two assumed dynamics. It requires a physical particle count, a uniform quantum mode and tightly matched controls. It supplies neither the laboratory material nor a generally covariant quantum completion. The five-setting variance theorem has its own preparation and readout. The numbers above belong only to this finite variant.

## 1. What pays for each switch?

Use a timelike particle current with $u^\mu u_\mu=-1$, $`J^\mu=\sqrt{-g}\,n u^\mu`$, positive rest density $n$ and a normalized internal vector $z$. Define $`x=(n_*/n)^{1/3}`$ for a fixed reference density $`n_*`$. The action in the matter sector is

```math
 I_m=\int d^4y\,\left[J^\mu(\partial_\mu\varphi+i\hbar z^\dagger\partial_\mu z)
 -\sqrt{-g}\,\rho(n,z)\right],\qquad
 \rho(n,z)=\frac{nE}{x}\left(1+z^\dagger R(x)z\right).
```

Varying $\varphi$ gives $\partial_\mu J^\mu=0$, hence $dx/d\tau=x\nabla_\mu u^\mu/3$. The conserved quantity is particle number. The trigger $x$ changes with expansion. The normalized internal equation is $i\hbar u^\mu\partial_\mu z=(E/x)(I+R)z$ up to a scalar. Metric variation at fixed flux gives a perfect fluid. Put $\rho_0=nE/x$ and $r=z^\dagger Rz$. Derivatives in the following expressions hold $z$ fixed.

$$
 p=n\rho_n-\rho=\frac{\rho_0}{3}(1+r-xr'),\qquad
 c_s^2=\frac{p_n}{\rho_n}
 =\frac{4(1+r)-4xr'+x^2r''}{3[4(1+r)-xr']}.
$$

The internal evolution contributes zero to the energy derivative at fixed density by commutation with its own Hamiltonian. The explicit switch cost appears in the pressure work through $xr'$. The same $R$ enters the energy, pressure, internal Hamiltonian and expansion. Blank bits, reference states and a known label are supplied low entropy resources. Their common baseline is included in $E$. There is no continuing external switch, reset or feedback.

For the quantum comparison adopt the flat expanding homogeneous constraint of R186, $\kappa=8\pi G/3$, physical volume $`N x^3/n_*`$, $p_x<0$,

```math
 -\frac{\kappa n_*}{4Nx}p_x^2+\frac{NE}{x}{\cal D}(x)=0,\qquad
 {\cal D}=I+\frac1N\sum_{i=1}^N R_i,\qquad
 \lambda=\frac2\hbar\sqrt{\frac{E}{\kappa n_*}}=768768 .
```

Quantize a single uniform internal mode in the symmetric $N$-particle representation. Tensor labels are a way of calculating on that subspace. The generators per unit $x$, up to scalars, are

$$
 G_{\rm mean}=\frac{N\lambda{\cal D}}{2\sqrt{\langle{\cal D}\rangle}},\qquad
 G_{\rm root}=N\lambda\sqrt{{\cal D}} .
$$

The first uses the expectation on the entire prepared state. The second quantizes the positive solution for $-p_x$. Both rules require additional physical assumptions. In general flows density alone does not fix the conversion between proper time and $x$.

## 2. One material and two input labels

Each constituent has three active bits $A_j$, three reference bits $F_j$, one pointer $P$, one receiving memory $C_{\rm mem}$ and one binary selector with values $a=1,2$. This makes 512 joint levels. Launch all bits blank except for the same prescribed selector on every constituent. Write $X,Y,Z$ for Pauli matrices, $Q_j=(I-Z_{A_j}Z_{F_j})/2$ for odd pair parity and $D_1=Q_1+Q_2-2Q_1Q_2$, $D_2=Q_1$. Use the following **single** matrix $R$, block diagonal in the selector. In window $j$ multiply the displayed operator by $b(x/w-j)$. Set $R=0$ elsewhere.

| Window | Interval in $x$ | Operator |
|---|---|---|
| 1 · prepare | $[w,2w]$ | $(3d/2)\sum_{l=1}^3Y_{A_l}X_{F_l}/3$ |
| 2 · probe | $[2w,3w]$ | $a\eta\sum_{l=1}^3 X_{A_l}/3$ |
| 3 · interrogate | $[3w,4w]$ | $dD_aY_P$ |
| 4 · store | $[4w,5w]$ | $d\lvert1\rangle\langle1\rvert_P Y_{C_{\rm mem}}$ |

The selector fixes both the probe strength and which recorded predicate is tested. There is no term that writes the label directly to the pointer. This specific control structure needs calibration. The two copies are physical interactions that enter the same square root as the probe. Past $5w$ every internal level has the same energy and the record persists in this ideal isolated dynamics.

Preparation preserves each parity exactly under either law. In the common model the nominal preparation creates three Bell pairs per constituent. The root may correlate the preparations. In coordinates $(A_j\oplus F_j,F_j)$ the first bit is initially zero, remains zero through preparation, and $X_{A_j}$ toggles it without changing the second. Thus even a correlated reference state factors out of the subsequent calculation. Reference entanglement is dispensable for this parity version. The third active pair gives an odd total number of slots with two distinct ones available on each constituent.

## 3. A smooth stress bound including the detector

Let $f(t)=[4t(1-t)]^3$ on $[0,1]$ and zero elsewhere. Write

$$
 F_j=\int f^j=\frac{4^{3j}((3j)!)^2}{(6j+1)!},\qquad
 F_1=16/35,\quad F_2=1024/3003 .
$$

Choose $\epsilon=1/16384$, $L_0=1+2\epsilon$. Let $\psi$ be the normalized even function proportional to $\exp[-1/(1-v^2)]$ on $|v|<1$, zero outside. Define

```math
 b(t)=\int f(L_0t-\epsilon-\epsilon v)\psi(v)\,dv,\qquad
 B_j=\int b(t)^j\,dt .
```

The pulse has support $[0,1]$ and every derivative vanishes at both ends. From the first two derivatives of $f$, $0\le b\le1$, $|b'|\le4L_0$, $|b''|\le24L_0^2$. Also

$$
 L_0 B_1=F_1,\qquad F_2-24\epsilon^2 F_1\le L_0 B_2\le F_2 .
$$

Indeed, smoothing before rescaling has pointwise error at most $12\epsilon^2$ by evenness and Taylor's inequality. Multiply the error by the sum of the smoothed and unsmoothed profiles and integrate to obtain the lower bound. Jensen's inequality gives the upper bound.

Choose $N=63$, $M=3N=189$ probe slots and set

$$
 H=\frac{1025}{2},\quad \eta=\frac{F_1}{H F_2},\quad
 w=\frac{9\pi N L_0}{\lambda\eta^2F_2},\quad
 d=\frac{\pi}{\lambda w B_1}=\frac{\eta^2F_2}{9N F_1}.
$$

Here $w\simeq993.1598$, $\eta\simeq0.00261585$ and $d\simeq9.002\times10^{-9}$. The density thresholds are fixed in advance for this **physical** $N$. Arbitrarily resizing a coordinate cell would change the prediction. In particular the long duration proportional to $N$ compensates for the suppression of the quadratic phase by finite matter normalization.

On every window, for every state, $|r|\le r_0=2\eta$, $|xr'|\le v=20L_0 r_0$ and $|x^2r''|\le y=600L_0^2 r_0$. The energy is positive. We have $1-r_0-v>0.89$, $p/\rho<0.372$, and the numerator of $c_s^2$ is at least $4(1-r_0-v)-y$. The denominator minus the numerator is at least $8(1-r_0)-v-y$. Together these give $`0.033<c_s^2<0.620`$. In a local rest frame the internal equation has advected principal part. For nonzero longitudinal characteristic speed its principal perturbation has $\delta z=0$, so the acoustic speeds of the fluid equations are $\pm c_s$. The advected variables have zero rest-frame speed. These bounds address the classical constitutive law. Coupled gravity perturbations, coherence of the uniform mode and spatial quantum propagation require separate checks.

## 4. Why the common rate cancels

The preparation generator has zero initial expectation in the blank state. The probe generator has zero expectation on the even-parity state. Each transfer uses a blank target with zero $Y$ expectation. Within each window the operator axis is fixed, so the expectation stays zero and $\langle{\cal D}\rangle=1$. Nominal preparation angle per pair is $\pi/4$. A single parity sees probe angle $aC$ where

$$
 C=\lambda w\eta B_1/6=\pi M H/2=48431.25\pi .
$$

Each nominal controlled transfer angle is $\pi/2$. With arbitrary common probe angle $C'$ and conditional probability $u$ of successful passage through both transfers, independence of the two parity toggles at fixed controls gives

$$
 q_1=2u\sin^2 C'\cos^2 C',\qquad q_2=u\sin^2(2C').
$$

The equality $q_2=2q_1$ holds before averaging and hence after any shared distribution of $(C',u)$ across settings. This is the reason to write the disagreement to a bit. Substituting an average single-toggle probability into a nonlinear doubling formula generally fails under fluctuations.

If the actual angles obey $|\theta_2-2\theta_1|\le\delta$ and the two transfer efficiencies differ by at most $r_{\rm copy}$, then $|S|\le\delta+r_{\rm copy}$ by the unit Lipschitz constant of $\sin^2$. This assumes matched independent slots at fixed controls. Correlated material noise or selective readout can violate that assumption.

## 5. Why the square root survives

Immediately before the probe the $M$ logical parity bits are all blank and therefore uniform in the joint $X$ basis. For the sum $m$ of their signs, the accumulated phase up to a scalar is

$$
 \phi_a(m)=N\lambda w\int_0^1\left[\sqrt{1+a\eta b(t)m/M}-1\right]dt
 =aCm-a^2Am^2+T_a(m),
$$

$$
 A=\frac{N\lambda w\eta^2 B_2}{8M^2}
 =\frac{\pi}{8}\frac{L_0 B_2}{F_2},\qquad
 |A-\pi/8|\le\Delta=\frac{\pi}{8}\frac{24\epsilon^2 F_1}{F_2}.
$$

Write $\widehat q_a$ for the predicate probability before finite transfer errors and $m_k$ for a sum of $k$ fair independent signs. The expectation in each expression uses the specified $m$.

$$
 \widehat q_2=\frac{1-\mathbb E\cos[\phi_2(m+1)-\phi_2(m-1)]}{2},
 \quad m=m_{M-1},
$$

$$
 \widehat q_1=\frac{1-\mathbb E\cos[\phi_1(m+2)-\phi_1(m-2)]}{4},
 \quad m=m_{M-2}.
$$

For the first expression, logical $Z$ flips one $X$ sign in the overlap. For the second, the product of two logical $Z$ operators flips two signs. Half the time these were opposite, leaving the phase unchanged. That accounts for the factor of four.

Set $T_a=0$ and $A=\pi/8$ temporarily. In the stronger setting the phase difference is $4C-2\pi m$, an odd multiple of $\pi$. In the weaker setting it is $4C-\pi m$, an even multiple because $M-2$ is odd. Thus $\widehat q_2=1$ and $\widehat q_1=0$. At this quadratic order the general phase dependence is $S=-\cos(4C)$ for this odd $M$ at fixed $A=\pi/8$.

**Error control.** Differentiate the phase and Taylor expand $(1+u)^{-1/2}$ through the linear term. For $|u|\le a\eta$ the remainder is at most $3u^2/[8(1-a\eta)^{5/2}]$. Using $B_3\le B_2$ and $A\le\pi/8$ gives the conservative bound

```math
 |T_a'(m)|\le K_a\,m^2/M,\qquad
 K_a=\frac{3a^3\pi\eta}{16(1-a\eta)^3}.
```

For the difference across $m\pm\ell$ the error is at most

$$
 \frac{2\ell K_a}{M}(m^2+\ell^2/3)+4\ell a^2\Delta |m|.
$$

Here $\ell=1$ for $a=2$, $\ell=2$ for $a=1$. For $k=M-\ell$, $\mathbb E m_k^2=k$ and $\mathbb E m_k^4=3k^2-2k$, so $\mathbb E(m_k^2+\ell^2/3)^2<3M^2$. The triangle inequality in mean square and $1-\cos u\le u^2/2$ yield

$$
 1-\widehat q_2\le(\sqrt3 K_2+8\Delta\sqrt M)^2,\qquad
 \widehat q_1\le2(\sqrt3 K_1+2\Delta\sqrt M)^2 .
$$

For **each** transfer, the normalized collective controlled $Y$ operator has norm at most one, including components where no detector fires. Taylor's inequality for the square root bounds the unitary error relative to the ideal linear rotation, after a global phase, by

$$
 \zeta\le\frac{N\lambda w d^2 B_2}{8(1-d)^{3/2}}
 \le\frac{\pi}{72 H^2(1-d)^2}<1.67\times10^{-7}.
$$

The two vector errors add and any event probability changes by at most the resulting pure-state trace distance bound $2\zeta$. This includes the effect of detector energy on the expansion generator. Inserting the rational bounds in [material.py](material.py) gives the inequalities in the opening table.

## 6. What can be read, and what could imitate it?

A pointer transfers to its own receiving memory under the last term of the action. The probabilities above are one-constituent marginals of that memory on the symmetric state. Repeatedly sampling many memories in one run need not give independent trials. Estimating both probabilities requires repeatable labeled preparations or a justified alternative. The model supplies no free ensemble of universes.

For a separate check on spatial access, adopt the [R187 spatial continuation](https://github.com/thantiklermcirony/bounded-observer/blob/98faa37e79fc2d4ddd2ff3c7ed511071f7431e7e/papers/relay-2026-12-25/Inside-R187/Horizon.md). A uniform orbital split into a reachable fraction $f$ and its orthogonal complement gives empty probability $(1-f)^N$. Conditional on a nonempty sample, selecting a constituent without reference to its internal state gives the same memory marginal by symmetry. This does not assume independent memory values. At $f=1/5$ the miss probability is below $8\times10^{-7}$. Scoring misses as zero multiplies $S$ by $1-(1-f)^N$ if the access is setting independent.

In the pure radiation continuation, $`H_*=\sqrt{\kappa n_* E}`$ and $`\dot x=H_*/x`$ outside the switches. A carrier of assumed local speed $\beta\le1$ can traverse comoving distance $`\beta(X-5w)/H_*`$ between $5w$ and $X$. The flat cubic torus needs at most $`\sqrt3(N/n_*)^{1/3}/2`$ to reach a fixed point. In units $`\hbar=n_*=H_*=1`$, choose $E=\lambda/2$ and $\kappa=2/\lambda$. Then even $\beta=0.1$ and $X-5w=40$ suffice geometrically. The extra carrier, localization, capture and collection apparatus are **not** implemented by this action. The internal transfer itself needs no spatial collection. A spatially resolved account of the collective root remains open.

The strongest vulnerability is calibration. The nominal value of $4C$ exceeds 608,000 radians. Holding this phase to 0.1 radian requires a relative control near $1.6\times10^{-7}$ with other parameters fixed. An explicit common-rate counterfeit sets $\theta_1=k\pi$, $\theta_2=2k\pi+\pi/2$ with $k=48431$ and ideal transfers. Then $S=1$ for a relative doubling mismatch $1/(4k)\simeq5.16\times10^{-6}$. A large effect does not by itself overcome the calibration problem. Any proposed implementation must also distinguish an additional collective interaction, a state-dependent offset and a hidden joint control. See the earlier [carrier alternative](https://github.com/thantiklermcirony/bounded-observer/blob/98faa37e79fc2d4ddd2ff3c7ed511071f7431e7e/papers/relay-2026-12-25/Inside-R188/Carrier.md), [offset accounting](https://github.com/thantiklermcirony/bounded-observer/blob/98faa37e79fc2d4ddd2ff3c7ed511071f7431e7e/papers/relay-2026-12-25/Inside-R190/Source.md) and [joint calibration](https://github.com/thantiklermcirony/bounded-observer/blob/98faa37e79fc2d4ddd2ff3c7ed511071f7431e7e/papers/relay-2026-12-25/Inside-R191/Calibration.md).

The [R189 copying example](https://github.com/thantiklermcirony/bounded-observer/blob/98faa37e79fc2d4ddd2ff3c7ed511071f7431e7e/papers/relay-2026-12-25/Inside-R189/README.md) is relevant even when the detector is included in the state. Different allocations of the energy felt by an extra clock can change the inference. The matched common-rate null above concerns a specified internal operator and a single rate. For absolute readout errors $e_1,e_2$, a measured score must exceed $\delta+r_{\rm copy}+2e_1+e_2$ to exclude that calibrated null by this bound. Independent constraints on those errors are indispensable.

## 7. Reproduction

Run **python material.py** with standard Python 3.10 or later. The first calculation checks the displayed inequalities with rational arithmetic, including $\pi<22/7$, $\sqrt3<1.733$ and $\sqrt{189}<14$. It bounds the smooth profile analytically. It does not sample a few density points to decide stability.

The second calculation independently propagates the finite occupation distributions in the **unmollified limit** $\epsilon=0$. It evaluates the pulse phase from the first 12 integrated binomial terms, bounding the omitted tail below $10^{-15}$ radians before floating-point conversion. For $K$ active bits and $v$ negative signs, the phase contribution to the amplitude of a specified set of $k$ flips has coefficient $`2^{-K}[s^v]\,(1-s)^k(1+s)^{K-k}`$. Square the summed amplitude and multiply by $\binom Kk$. Conditional on the total $k$ of flipped probes all such sets have equal weight. Counting the enabled controls then allows the same propagation for the pointer and memory, keeping the denominator $N$ even if only a few transfers are enabled. Orthogonal unchanged controls justify summing probabilities here. The result is $q_1\simeq0.000009669$, $q_2\simeq0.999688734$ and $S\simeq0.999669396$. The smooth-case bounds stand independently of this floating-point check.

The achievement is a conditional finite-matter example with a directly written internal bit. Neither a preference of nature for the square root nor a derivation of either law from bounded observation follows.
