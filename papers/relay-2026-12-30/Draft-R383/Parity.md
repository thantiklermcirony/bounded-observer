# One recorded bit distinguishes fast and slow fields

**Daniel John Murray · Bounded Observer · R383 · 29 December 2026 · Mathematical draft**

[Fast field](Waves.md) · [Calculation](parity.py) · [Results](parity.txt) · [Selected formal steps](Phase.lean) · [Reports](Phase-log.txt)

Can two fields agree on the static response of a spatial mode yet be distinguished at fixed reliability as the graph grows? Here the answer is yes with a distributed coherent probe. We bound its finite-strength errors without assuming a derivative at zero field works at finite amplitude.

This example and [the autonomous reader](Reader.md) solve different problems. That reader writes a local signal on its own for two particular chains. The present device requires a distributed preparation, a timing interval and a parity readout. Combining their advantages remains open.

## 1. What the observer supplies

Use the even periodic cubic graph of [Waves](Waves.md). Choose the lowest axial cosine $f$ normalized to unit sum of squares. Put

```math
 p=4\sin^2(\pi/L),\qquad q=12-p,\quad a=512\cdot513,\quad
 \omega_*=\sqrt{apq},\quad u=\omega_* t .
```

Take a system with Hamiltonian $H$, ground energy $E_0$ and mode $A=\sum f_i C_i$. Use the normalized ground projector in the chosen sector. Work in dimensionless variables

```math
 K=(H-E_0)/\omega_*,\qquad C=\sqrt{p/\omega_*}\,A .
```

Supply one control spin per site in the common superposition $(|0\cdots0\rangle+|1\cdots1\rangle)/\sqrt2$. During the free interval each control couples only to its local $C_i$ via $`-s\sqrt{p\omega_*}\, f_i Z_i^{\rm ctl} C_i`$ in physical units, with $s=0.1$. The two control branches experience $K\mp s C$. With $\Omega$ a purification of the ground mixture define $\psi_\pm(u)=e^{-iu(K\mp s C)}\Omega$, with the purifying system untouched. Measuring every control along $X$ and multiplying the signs gives a binary outcome with

```math
 P_-=\Pr(\text{negative parity})=\left\|\frac{\psi_+-\psi_-}{2}\right\|^2 .
```

This follows by projecting the two control words onto their antisymmetric combination. The field itself is unmeasured. At long wavelengths each individual coupling is $O(L^{-3})$. Resolving these couplings, preparing coherence across $L^3$ sites and collecting $L^3$ signs are real requirements. With independent sign errors of probability $e$ the mean parity is attenuated by $(1-2e)^N$. No size-independent tolerance to such noise is claimed.

## 2. A finite-strength bound independent of volume

Use the pinned antiferromagnet, $C_i=\eta_i X_i$, and the notation of Waves section 4. The reflection proof compares partition functions at **every shift**. Take its zero-temperature limit with $\mathcal L b=z f$ in physical units. This gives $H-zA\ge E_0-z^2/(2p)$ as an operator inequality. In rescaled units, for all real $z$,

```math
 K-z C\ge -z^2/2,\qquad
 |\langle v,Cv\rangle|\le\sqrt2\,\|v\|\|K^{1/2}v\| . \tag{1}
```

The second follows by optimization. In particular $C$ has zero ground block. A useful consequence is

```math
 |\langle y,Cv\rangle|\le
 \frac{\|K^{1/2}y\|\|v\|+\|y\|\|K^{1/2}v\|}{\sqrt2}. \tag{2}
```

Indeed for $d>0$, (1) puts $\pm C$ below $(K+dI)/\sqrt{2d}$. Sandwich by $(K+dI)^{-1/2}$ and use the norm. The squared bound is
$`(\|K^{1/2}y\|^2+d\|y\|^2)(\|K^{1/2}v\|^2+d\|v\|^2)/(2d)`$.
Choose $`d=\|K^{1/2}y\|\|K^{1/2}v\|/(\|y\|\|v\|)`$, taking limits in degenerate cases.

Put $`\mu=\|C\Omega\|`$, $`\nu=\|K^{1/2}C\Omega\|`$. For the positive transitions of Waves let $w$ be the dimensionless frequency and $x,y$ the two weighted transition vectors there. Then

$$
 2\mu^2=\sum w|x|^2,\qquad 2\nu^2=\sum w^2|x|^2.
$$

Both $\mu,\nu$ are below $0.708$ by Cauchy-Schwarz and the second moment bound $1+1/1024$. Conservation of the driven energies and (1) give $`\|K^{1/2}\psi_\pm(r)\|\le\sqrt2\,s`$. Duhamel comparison to $\Omega$ gives $`\|\psi_\pm(r)-\Omega\|\le s r\mu`$.

Let $v_o=(\psi_+-\psi_-)/2$ and $v_e=(\psi_++\psi_-)/2-\Omega$. Then

```math
 v_o(u)=is\int_0^u e^{-iK(u-r)} C (\Omega+v_e(r))\,dr .
```

The real part of its inner product with $C\Omega$ from the first term is $s p D_A(t)/2$ by expanding in transitions. In the error integral apply (2) to $e^{iK(u-r)}C\Omega$ and $v_e(r)$. The first has norms $\mu,\nu$ and the second has norms at most $s r\mu,\sqrt2 s$. Hence

$$
 \mu\sqrt{P_-}\ge\frac{s}{2}pD_A(t)-
 s^2\mu\left(u+\frac{\nu u^2}{2\sqrt2}\right). \tag{3}
$$

This correction stays bounded independently of volume. A direct norm estimate using $`\|A\|`$ in the full Hilbert space would grow with size.

## 3. The reading interval

Allow each run to have a different elapsed phase in $2\pi/3\le u\le5\pi/6$. Write $m_j=\sum w^j|x|^2$. We have $`0.981<m_0\le1`$ and $\sum(w-1)^2|x|^2<0.0382$. The commutator in Waves also gives
$`m_1\sum w|y|^2\ge b_*>0.98198`$
by weighted Cauchy-Schwarz. The second factor is at most $\sqrt{1+1/1024}$, so $m_1-m_0\ge-0.02$. Taylor's theorem yields

```math
 pD_A(t)\ge (1-\cos u)m_0+u\sin u\,(m_1-m_0)
 -\tfrac12 u^2\sum(w-1)^2|x|^2 >1.287 .
```

We used $1-\cos u\ge1.5$, $0\le u\sin u\le u<2.62$. The coefficient of $s^2$ in (3) is below 3.072. With $s=0.1$, $\mu<0.708$,

$$
 \boxed{P_-^{\rm fast}>0.00225.}
$$

The selecting field may be removed during the run while retaining the pinned preparation at a further probability cost bounded by $`t\,2S^2 L^{-5/2}=O(L^{-3/2})`$ by Duhamel comparison of the complete controlled states. The displayed numerical guarantee is for the pinned case.

## 4. Slow alternative with the same static calibration

Use one spin per site with exchange $\sum_{\langle i,j\rangle}(1-P_{ij})$ and the equal superposition of zero-total-sign configurations, as in R382. With $c_N=N/(N-1)$ use $C_i=\gamma Z_i/\sqrt{2c_N}$, $0<\gamma\le1$. In this sector the mean response of the mode is $\gamma^2/p$. One may set $\gamma=1$ for agreement within 1.9 percent of the nominal gain $1/p$, or fix $\gamma^2=p\chi_A^{\rm fast}$ to match this mode **exactly**. Exact matching uses a supplied static calibration for that mode. The bound is uniform in this choice.

Swapping two sites exchanges their coefficients in $Z_f\Omega$, so that vector has energy $p$ and squared norm $c_N$. The finite probe therefore satisfies $`\|C\Omega\|^2=\gamma^2 p/(2\omega_*)`$. The same Duhamel bound as before and the triangle inequality give

```math
 P_-^{\rm slow}\le s^2 u^2 \frac{p}{2\omega_*}
 \le\frac{0.01(2.62)^2}{1024}\sqrt{2/10}
 <0.000031 .
```

The apparatus uses the same reference scale in both alternatives. The physical meaning of the field at each port is part of each specified model. The two media can also be distinguished by other measurements. This experiment restricts access to a calibrated mode.

## 5. A finite decision

Run 3,000 independent preparations, record one parity per preparation, and decide fast for at least two negative signs. Write $b=0.00225$ and $c=0.000031$. Even allowing any phases in the stated interval, the error on fast is at most $(1-b)^{3000}+3000b(1-b)^{2999}<0.009024$ by binomial domination. The error on slow is at most $\binom{3000}{2}c^2<0.004324$ by a union bound on pairs. Neither number is an observed error rate. One may stop counting at two, but generating and validating independent preparations remains an open cost.

**How to check time from inside the apparatus.** One option, if each attempted read falls in the first half turn $0\le u\le\pi$, is to use 8,192 additional independent reference spins per attempt with gap $`\omega_*`$, each prepared along $+X$ with free precession about $Z$. Read along $X$ together with the controls. The probability of the opposite sign is $\sin^2(u/2)$. Accept only if its observed fraction is in $[0.80,0.88]$. Outside the desired phase range the true fraction is at most 0.75 or at least $(2+\sqrt3)/4>0.93$. By Hoeffding a false acceptance costs at most $2e^{-2(8192)(0.05)^2}$ per attempt. For at most a million attempts the union bound is below $4\times10^{-12}$. Use the first 3,000 accepted, or report insufficient data. This bounds the joint risk of a wrong completed decision, with independent references and timings chosen independently of the parity outcomes. It does not control the risk conditional on an arbitrarily rare completion. A first-half-turn promise, a synchronized start and a gap standard still enter. Constant rescaling of system and references leaves the comparison unchanged.

[Phase.lean](Phase.lean) checks selected algebraic implications of the spectral bounds, the bilinear optimization and the numerical separations. [parity.py](parity.py) checks 104 small-system times, explicitly evolves all control sectors on four sites and verifies the decision arithmetic. The large-spin result is analytic. For related measurement ideas see [Knap et al. on many-body Ramsey interferometry](https://arxiv.org/abs/1307.0006). No priority claim is made.
