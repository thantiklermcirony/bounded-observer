[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R108/Field/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# One local drive, one passive end and three readings

[R108](../README.md) · [Check](../../../../papers/observation-2026-12-24/Inside-R108/Field/check.py) · [Numbers](../../../../papers/observation-2026-12-24/Inside-R108/Field/results.txt)

**Shake one end of a short guide. Read the field at that same end.** A constant applied force builds a displacement proportional to the length. The hard part is that the guide changes length, never damps out and still carries every earlier disturbance. In the model below every influence travels at the light speed of the induced metric. Summing *all* the echoes gives a uniform error bound without waiting for them to decay.

For the two bands of prescribed geometries below, three finite registers at one point distinguish the bands with conditional error below $10^{-8}$ in one run. First supply the clock schedule. Section 6 realizes the switches with a finite internal clock at a much larger scale. One extra massless field lives on an ideal one-dimensional guide. Its proper length follows expansion. This is an alternative to a spatial average or pre-existing cosmic electric flux. The assumptions about the guide and timing matter as much as the precision number.

## 1. The test

Use $6\pi G_{\rm N}=c=\hbar=1$, proper time $\tau$, $t=\tau/A$, and $-1/16\le t\le3$. Take $A=10^{60}$ for the energy example. The scale factor $R$ has $R(0)=1$. Consider

$$
 R_E^3=1+ut,\qquad
 R_B^3=\sqrt{\frac{1+(w+v(t-1))^2}{1+(w-v)^2}},
 \qquad 1\le u\le4,\quad 2\le v\le3,\quad |w|\le3 .
$$

E is the expanding flat Einstein solution with stiff matter. B is a specified smooth turning-volume model. Its minimum may precede every reading. The instrument has no input giving the epoch of a minimum. On this interval both satisfy

$$
 \tfrac12\le R\le3,\qquad |R_t|\le6,\qquad |R_{tt}|\le42.
$$

Indeed the first two derivatives of $\log R$ have magnitudes at most 2 and 10 by differentiation. The scale bound follows from $3/4\le 1+ut\le13$, $|w+v(t-1)|\le9$, $|w-v|\le6$.

Given three positive integers $X_i$ proportional within relative error 0.001 to $R(i)$ for $i=0,1,2$, form

$$
 Q=\left(\frac{X_0^3+X_2^3}{2X_1^3}\right)^2.
$$

Choose B above 1.03 and E otherwise, including zero inputs. The exact E value is 1. For exact B write $s=1+w^2$ and $p=Q-1>0$ by strict convexity. Squaring the sum of the outer volumes gives $sp(sp+s-v^2)=v^2$. If $p\le0.06$ the left side is at most $0.6\cdot6.6<4$, impossible. The reading errors change $Q$ by a factor between $1/F$ and $F=(1001/999)^6$. Hence E gives at most 1.013 and B exceeds 1.047 on the stated accuracy event. A common unknown multiplier cancels.

## 2. A strictly local interaction

Let $L=10^{-11} A$, with unknown fixed comoving guide length $\ell\in[L,2L]$. Its induced metric is $-d\tau^2+R^2 dz^2$ for $0\le z\le\ell$. In conformal time $d\eta=d\tau/R$, use the exact action

```math
 S_0=\frac12\int d\eta\,dz\,(\phi_\eta^2-\phi_z^2),\qquad \phi(\eta,\ell)=0 .
```

At $z=0$ the proper Hamiltonian adds

$$
 H_{\rm port}= -\left(J-\sum_i g_i P_i\right)\phi(0)
 +6 L\left(J^2+\sum_i g_i^2 P_i^2\right).
$$

All switches act **only at this endpoint**. Each $P_i$ is a conserved finite register momentum specified below. The positive terms keep the model bounded below. The $J^2$ term is an explicit choice of energy offset. It never affects the decision. The schedules are

* $J=J_0 h(t)$ with $10^{10}\le J_0 L\le 2\cdot10^{10}$. Increase $h$ from 0 to 1 on $[-1/16,-1/32]$ with $3r^2-2r^3$ in fractional ramp time $r$. Hold until $2+1/32$, then reverse the ramp over $1/32$ and leave off.
* $g_i(\tau)=L^{-1}\max(1-|\tau-iA|/L,0)$. Each has unit integral in proper time. The three pulses never overlap.

For fixed momentum labels $p_i$, put $q(\eta)=R(J-\sum_i g_i p_i)$. The inhomogeneous boundary condition is $-\phi_z(\eta,0)=q(\eta)$. For zero drive the Neumann–Dirichlet frequencies are $k_n=(n+1/2)\pi/\ell$, $n\ge0$. The conformal vacuum endpoint field has mode coefficients $1/\sqrt{\ell k_n}$ multiplying $a_n e^{-ik_n\eta}$ and conjugates. There is no zero mode. The instantaneous field is a distribution. With a finite mode cutoff, completing the oscillator squares in the proper Hamiltonian costs at most

$$
 R\left(J-\sum_i g_i p_i\right)^2\sum_{n\ge0}\frac{1}{\ell k_n^2}
 =\frac{R\ell}{2}\left(J-\sum_i g_i p_i\right)^2 .
$$

The same bound holds for the limiting energy form. Since $R\ell\le6L$ the displayed local positive terms suffice after vacuum subtraction. For the time evolution, integrating the sources against each mode gives a displacement of order $k_n^{-3/2}$ by one integration by parts, even partway through a switch. Both number and energy tails converge. Ordered phases converge too, since the inner time integral in each ordered pair gains the same inverse frequency and the summed coefficients are then $O(k_n^{-2})$. No instantaneous point-field variance is used.

## 3. Retarded length law

The driven part of the solution at the port is $`(G*q)(\eta)`$ in conformal time. Its retarded kernel vanishes at negative lag and for $s>0$ is

$$
 G(s)=\sum_{n\ge0}\frac{2\sin(k_n s)}{\ell k_n}
     =(-1)^{\lfloor s/(2\ell)\rfloor}.
$$

Values at isolated fronts are immaterial. This is the ordinary odd-harmonic square wave. Equivalently, write the driven field as $f(\eta-z)-f(\eta+z-2\ell)$, where $f'(\eta)=q(\eta)-f'(\eta-2\ell)$ with zero past. The remote boundary can affect the source response only after a round trip. The first term alone would integrate the drive indefinitely. Reflections give the length dependence.

Set $q_0=R J$. The primitive of $G$ starting at zero is a triangle ranging from 0 to $2\ell$ with mean $\ell$. Subtract this mean and integrate once more from zero to obtain a periodic function bounded by $\ell^2/2$ in magnitude. Two integrations by parts therefore give

```math
 |(G*q_0)(\eta)-\ell q_0(\eta)|
 \le \frac{\ell^2}{2}\int_{\rm past}|q_0''(\xi)|\,d\xi.
```

Primes here refer to conformal time. The initial ramp starts with zero value and slope. Using $|h_t|\le48$, $|h_{tt}|\le6144$ piecewise and the bounds in section 1 gives

```math
 \int |q_0''|\,d\eta
 = \frac{J_0}{A}\int |[R(Rh)_t]_t|\,dt
 \le 240000\,J_0/A .
```

For the classical signals $`\mu_i=\int g_i(\tau)(G*q_0)(\eta(\tau))\,d\tau`$, averaging over each pulse contributes at most another $12 L/A$ in *relative* error. Thus

$$
 \left|\frac{\mu_i}{J_0\ell R(i)}-1\right|
 \le 240000\ell/A+12 L/A<5\cdot10^{-6}.
$$

The estimate works for arbitrary histories with the same derivative and amplitude bounds. The switch shape matters. For a sudden unit step in a static guide the answer continues to oscillate between zero and twice the target. Small size alone does not eliminate that error.

## 4. Three finite memories in a fluctuating field

Use three independent $D=2^{38}$ dimensional registers, initially uncorrelated with the conformal vacuum. Set $\delta=2\pi/D$, $K=D/2-2$, $j=-D/2,\ldots,D/2-1$. For each register use

$$
 P|j\rangle=\delta j|j\rangle,\qquad
 c_j=\frac{\cos(\pi j/(2K+2))}{\sqrt{K+1}}\quad (|j|\le K)
$$

as the amplitudes of the initial state, and zero elsewhere. Read the integer $X=0,\ldots,D-1$ in the basis with coefficients $D^{-1/2}e^{-i\delta j X}$. There is no other register Hamiltonian. Readings can wait until every pulse has finished. No channel from a distant controller is required.

Write $g G b$ for the integral of $g(\tau)G(\eta(\tau)-\eta(\sigma)) b(\sigma)$ over both proper times. The signal $\mu_i=g_i G J$ uses this convention. The field fluctuation in the readout has vacuum variance

$$
 V_i=\sum_{n\ge0}\frac{1}{\ell k_n}
 \left|\int g_i(\tau)e^{-ik_n\eta(\tau)}d\tau\right|^2 <64.
$$

In fact the total variation of $R g_i$ is at most $6/L+6/A<7/L$, so integration by parts bounds the modulus by $14/(\ell k_n)$. Now $\sum_{n\ge0}(n+1/2)^{-3}\le 8+\int_0^\infty (x+1/2)^{-3}dx=10$. The estimate includes all modes.

For a marginal of register $i$, trace out the other momentum indices. They become common labels $p_j$ on its two histories. Put $\alpha_i=12L\int g_i^2 d\tau=8$. The exact multiplier of a density matrix element with momenta $p,r$ is

```math
 \exp\left[-(p-r)^2 V_i/2-i(p-r)(\mu_i+b)\right],
 \qquad
 b=(\alpha_i-g_i G g_i)\frac{p+r}{2}
 -\sum_{j<i} (g_i G g_j)p_j .
```

To verify this, let $\Phi(a)=\int a(\tau)\phi_{\rm free}(\tau,0)d\tau$. Its commutator with $\Phi(b)$ is $-i(a G b-b G a)$. The ordered exponential for a force $a$ is $e^{i a G a/2}e^{i\Phi(a)}$. Multiplying on the left by the adjoint for a force $a'$ gives the phase $(a-a')G(a+a')/2$. The vacuum expectation of the remaining displacement gives the real attenuation above. The register energy adds the $\alpha_i$ term. This proves the formula even during a continuing classical drive. Later pulses cancel by causality. Earlier radiation and the register's own response both remain. Since $|G|\le1$, the self term is at most $1/2$ in magnitude and each earlier coefficient at most 1. Hence $|b|<11\pi$.

A single circular moment suffices. The expectation of $e^{-i\delta X}$ sums adjacent matrix entries with index difference one. The wrap entry is zero. Their initial weights are nonnegative with sum $\cos(\pi/(2K+2))$, by the cosine addition identity and the zero amplitudes just outside the support. Since $\pi/(2K+2)\le\delta$, averaging the multipliers gives

$$
 1-\mathbb E\cos(\delta(X_i-\mu_i))
 \le\frac{\delta^2}{2}(1+64+121\pi^2).
$$

This follows from $1-\cos x\le x^2/2$ and $1-e^{-x}\le x$ for $x\ge0$. For the circular distance $d\le D/2$, $1-\cos(\delta d)\ge 8d^2/D^2$. A union bound, requiring no independence between readings, gives

$$
 \Pr\big[\text{any circular error above }10^6\big]
 \le \frac{3\pi^2(1+64+121\pi^2)}{4\cdot10^{12}}<10^{-8}.
$$

All three centres lie between $5\cdot10^9(1-5\cdot10^{-6})$ and $12\cdot10^{10}(1+5\cdot10^{-6})$. They are farther than $10^6$ from either end of the integer range. On the complementary event there is no wrapping and the total relative error is below $0.000206$. Section 1 applies.

## 5. Energy and what the guide costs

These are mean excitation bounds relative to the undriven conformal vacuum, conditional on any populated momentum labels and hence also after averaging them. The total variation of $q$ through the entire schedule obeys

```math
 \mathrm{TV}(q)
 \le (4\cdot6+2\cdot3)J_0+3\pi\cdot 7/L
 < B_*=7\cdot10^{11}/L .
```

The alternating delayed sum for $f'$ pairs differences over disjoint time intervals. Therefore $`|f'|\le B_*`$ even after arbitrarily many round trips within the experiment. The coherent field obeys $`|\phi(0)|\le2\ell B_*`$. Its excess line energy per proper length is at most $`2B_*^2/R^2`$, from the sum of the squares of the two travelling slopes. This gives at every time

```math
 E_{\rm waves}\le 2\ell B_*^2/R,\qquad
 |\langle H_{\rm port}\rangle|
 \le (J_0+\pi/L)2\ell B_* +6L(J_0^2+\pi^2/L^2).
```

Their sum is below $5\cdot10^{24}/L$. The absolute integrated mean power from changing the local controls alone is bounded by

```math
 (2J_0+6\pi/L)2\ell B_* + 12L J_0^2+36\pi^2/L < 2\cdot10^{23}/L .
```

Here the factors are total variations of $J$, the three triangular switches and their squares. Expansion also exchanges energy with the field. Its free Hamiltonian scales as $1/R$, so the integrated absolute mean power of this explicit change is bounded by $8\sup E_{\rm waves}$ from $`|(\log R)_t|\le2`$. With $A=10^{60}$ the instantaneous excitation plus port bound is $5\cdot10^{-25}$ in the chosen units. Holding the decision performance fixed while increasing $A$ costs a longer experiment and a longer guide. The calculation puts no bound on the rest mass of such a guide.

## 6. Removing the scheduled switches at a cost

There is also an autonomous finite clock version on the same **prescribed metric**. It changes the resource scale drastically. This section measures time in units $A$, energy in units $1/A$, and writes $a=\ell/A$, $\epsilon=L/A$, $K_f=\sum k_n a_n^\dagger a_n$ with frequencies now $k_n=(n+1/2)\pi/a$. In each momentum sector define the dimensionless schedules

$$
 F=A(J-\sum g_i p_i),\qquad W=6\epsilon A^2(J^2+\sum g_i^2p_i^2).
$$

Extend them by zero and repeat with period 8. Direct bounds for their suprema are $`F_*=3\cdot10^{21}`$ and $`W_*=3\cdot10^{32}`$, with respective Lipschitz constants $2\cdot10^{23}$ and $10^{35}$.

First use a comparison clock translating its position $c$ at unit speed on this circle. Start at $t_i=-1/16$ with real wave function $\sqrt{2/\sigma}\sin(\pi d/\sigma)$ on $0\le d=t_i-c\le\sigma=10^{-6}$ and zero outside. Each characteristic sees a schedule delayed by $d$. The preceding proof holds with $R(i+d)$, adding at most $12\sigma$ in relative error compared to $R(i)$. Tracing over clock position therefore keeps the same decision bound.

For the actual clock take $M=10^{210}$ and project the full Hamiltonian and initial state onto Fourier labels $-M,\ldots,M$ of this clock only. Normalize the projected state. With $\omega=\pi/4$, the Hamiltonian before compression is

$$
 -i\partial_c+\omega M+K_f/R(t)-F(c)\phi(0)+W(c).
$$

The only remaining time dependence is the external metric. The shift makes the compressed clock energy nonnegative. Compress $W$ itself. Squaring a compressed switch would change the proof. The coupling remains at one spatial point.

**Energy control.** Write $\psi$ for the comparison state and $v$ for the finite clock state in the same space. The comparison field obeys $`\|K_f^{1/2}\psi\|<10^{18}`$ by section 5. For $v$, completing squares with *half* the field energy leaves $`H\ge K_f/(2R)-W_*`$ as a form after compression. The initial expected energy is at most $`2M+W_*`$. Its derivative has magnitude at most $2\langle K_f/R\rangle$, so integration over less than four time units gives

```math
 \langle H\rangle+W_*\le (2M+2W_*)e^{16}<10^8 M,\qquad
 \|K_f^{1/2}v\|\le 3\cdot10^4\sqrt M.
```

Here the finite clock Hamiltonian is defined by its closed quadratic form on the free energy form domain. The linear field term is infinitesimally form bounded by the convergent square completion sum. The forms have common domain, uniformly equivalent shifted energy norms and smooth time dependence through $1/R$. For the weak evolution see [Kisyński’s theorem, restated as Theorem 3.10](https://arxiv.org/pdf/2112.11063#page=13). The energy identity follows first for operator-domain data by differencing the energy forms along the strong solution, then by form-domain continuity. One can also approximate the interaction by finitely many modes, with the discarded linear term tending to zero in form norm by the tail estimate below.

**Clock leakage.** For projection $P$ onto the clock band, $`\|(1-P)\psi\|\le10^{47}/M`$ uniformly. To see this, translate with the comparison clock and compare two conditional field evolutions with delay difference $h$. The ordered overlap of section 4 has phase difference bounded by

```math
 [16(2\cdot10^{23})F_*+4\cdot10^{35}]\,|h|<10^{46}|h|.
```

Its vacuum attenuation exponent is at most $100(2\cdot10^{23})^2 h^2$. Indeed the variance for the difference force is a mode sum with $1/(ak_n)<1$. Split conformal time into intervals of length $2a$, use Cauchy across intervals and Parseval for the half-shifted Fourier basis on each. This bounds the sum by $(8+2a)\int |R\Delta F|^2 d(\eta/A)$, with $`\int R\,dt\le12`$ and the extra factor $1/2$ for the exponent. Consequently the conditional vector changes by at most $2\cdot10^{46}|h|$ in norm. This also holds in the direct sum of momentum sectors. The initial clock envelope has derivative norm $\pi/\sigma$. The resulting first derivative bound divided by $\omega M$ proves the claim.

**The point coupling needs a separate check.** Put $w=(1-P)\psi$. In the derivative of $\langle v,\psi\rangle$ only the matrix element of $-F\phi+W$ between $v$ and $w$ remains. The annihilation part of the field on a vector $u$ has norm at most $`\sqrt{a/2}\|K_f^{1/2}u\|`$ by Cauchy. Above mode index $M$ the factor improves to $\sqrt{a/M}$. For the modes through $M$, moving annihilation to the bra costs at most an additional $\sqrt{2+\log(M+1)}$ on a unit vector by the canonical commutator. Thus, with $C=3\cdot10^4\sqrt M$,

```math
 |\partial_t\langle v,\psi\rangle|
 \le [W_*+F_*(2\sqrt{a/2}\,C+\sqrt{2+\log(M+1)})]\frac{10^{47}}M
       + F_*\sqrt{a/M}\,10^{18}<10^{-30}.
```

This split avoids using a divergent instantaneous vacuum variance. The initial overlap is at least $1-(10^{47}/M)^2$. The norm distance stays below $10^{-13}$, which bounds the change in any event probability. The total error still lies below $10^{-8}$ using the unrounded bound in the check. The bound holds for a single final read at any chosen time $2.1\le t\le3$, since each delayed comparison schedule has already finished. Compression need not turn a switch exactly off. Taking $A=10^{260}$ gives expected physical Hamiltonian below $10^{-42}$ throughout, with the finite clock included. This is an existence estimate for an enormous model. The energy estimate for the prescribed example at $A=10^{60}$ excludes this clock.

**Exact signalling test.** Keep the initial state and metric fixed. Add a compact classical source of the same field in $z\ge b>0$, beginning at conformal time $\eta_0$. Conjugating the endpoint interaction by the free evolution with this extra source adds only the free retarded solution at $z=0$ to the endpoint field. That solution vanishes for $\eta<\eta_0+b$ by the direct and reflected wave paths. The corresponding source displacement acts on the field alone. Thus all local register probabilities before that front are exactly unchanged, including for the compressed clock. This argument uses the full mode sum. A finite mode truncation generally leaks across the front. It tests a later intervention, distinct from comparing initially different cavity vacua.

## 7. What is still supplied

* Local causality is exact **on the ideal guide**. Preparing a comoving segment, its passive reflecting endpoint and its initial vacuum is a prior resource. The vacuum depends on comoving length. The same prescription applies to both families at every fixed length. A guide held at constant proper length would lose the intended length signal. Unknown changes in propagation speed, endpoint motion or drive gain could imitate it.
* The autonomous version supplies a clock Hamiltonian and initial packet as physical inputs. Its rate is calibrated to proper time. The clock and three registers are idealized systems at one spatial point. Their construction, material for the guide, transverse modes, recoil of the supports and cost of the final Fourier measurement remain open. In the prescribed version the port work covers switching with no model of the battery.
* The calculation bounds added field energy. It does not renormalize vacuum stress in a dynamical gravity theory, smooth a line source into a three-dimensional material or solve gravitational backreaction. Small integrated excitation alone cannot guarantee small local gravitational effects. The success number applies to the two stated external histories. Other dynamics can give the same readings.

For context, [Valuyan](https://arxiv.org/abs/1807.05325) treats mixed scalar boundaries in one spatial dimension. [Lin](https://arxiv.org/abs/1806.00816) studies dynamical oscillator mirrors with frequency-dependent reflection. Those models motivate explicitly separating the ideal boundary assumption from a material realization. The present error and energy bounds follow from the equations above.

The check uses rational inequalities for constants, plus independent numerical controls of the echo signs, vacuum mode sum, ordered displacement phases and a small Fourier register. It never enumerates the three full registers or treats a mode cutoff as proof.
