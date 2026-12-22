[All studies](../../ORDER.md) · [Original source](../../collection/Clock-Test/Field.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# From a microscopic field to two clock histories

**Daniel John Murray’s Bounded Observer programme · 22 December 2026 · Research draft**

[Guide](README.md) · [How the record is written](Memory.md) · [General response theorem](Rotation.md) · [Reproduction](Checks.md)

One model of charged matter on a small ring gives **0.67883336** from its equilibrium charge weights. A calculation evolving the quantum state, a gravitating phase clock and a changing geometry recovers the same number from clock positions. **Two different prescriptions pass that comparison.** They share every energy level and still predict different readings after release.

The two routes share a Hamiltonian family and gravitational coupling. Agreement checks the implementation and the conditional argument. The small ring has two sites and uses charge centers 1, 2 and 3. Its number is distinct from the [large-ring statistic](../Measurement/Response.md) at charges 16, 60 and 128.

## 1. What does expanding the grid mean?

Let $B_q=-\tfrac12\log(Z_{q+1}/Z_{q-1})$, and $Y_q$ its change when both circumference and inverse temperature double. The previous comparison doubled the numbers of lattice sites and time steps at fixed coupling. We measured $\mathcal R=(Y_{128}-Y_{60})/(Y_{60}-Y_{16})$.

Alternatively, stretch every existing cell to twice its size. Keep both counts fixed and choose a new coupling to halve the number of sites per inverse mass. We used piecewise linear interpolation of the logarithm of the [earlier measured correlation lengths](../Measurement/Rings.md). Separate spin runs checked this calibration at each new coupling. Larger spin widths near eight inverse masses give the ruler below. The smaller widths near four show finite-size effects.

| Starting width | Coupling change | Target inverse mass in sites | Larger-box estimate | Added cells $\mathcal R$ | Stretched cells $\mathcal R$ |
|---|---:|---:|---:|---:|---:|
| 206 | 2.4 to 2.168156 | 12.7717 | 12.7759 ± 0.0186 | 1.482 ± 0.068 | 0.858 ± 0.044 |
| 377 | 2.6 to 2.373109 | 23.5579 | 23.5646 ± 0.0197 | 1.383 ± 0.060 | 1.044 ± 0.051 |

The paired differences are 0.624 ± 0.074 and 0.340 ± 0.057. For ratio gradients $g,h$ the contributions of the two endpoints and common start have weights $g,-h,h-g$. This accounts for the shared data. At width 377 the three changes are $(4.198,6.708,10.180)$ and $(3.995,6.105,8.309)$. The two larger-box ruler central values are within 0.04% of their targets, inside the sampling errors.

These checks used 48 new charge streams and 32 spin streams. The first and second halves give 1.075 and 1.013 for the finest stretched ratio. The earlier added-cell halves gave 1.536 and 1.253. Incomplete equilibration, calibration and cutoff effects remain possible. [Data and analysis](../../collection/Clock-Test/compare.txt)

**We withdraw the interpretation of 1.383 as a unique target for an expanding geometry.** The reference level prediction 1.225 is between the two finest estimates. That supplies neither a continuum extrapolation nor a reason to average them. Holding both the site count and bare coupling fixed under dilation would instead keep every $Z_q$ unchanged and give $Y_q=0$. The operation performed on the ruler matters.

## 2. Specify a world small enough to evolve

Use the two-site periodic version of the same $O(4)$ spin action, with an angular cutoff. Both links on the spatial ring join the same two sites. Each site is a quantum rotor on the unit three-sphere. Set $\hbar=1$, with reference spacing and area one. Let

$$
 x=\log(L/2),\quad a=e^x,\quad y=\log\mathcal A,\quad V=2a\mathcal A,
 \quad F_0=4K=2.6,\quad r=\frac{\log 2}{2.6-2.373108755497265}.
$$

Adopt $F=F_0e^y-x/r$ and $H_{\rm m}(x,y)=a^{-1}J(F)$. The $F_0\mathcal A$ term comes from the [transversely uniform matrix field](../Scattering/Bridge.md). The $x$ correction is a proposed calibration using the two endpoint couplings from the larger ring. Recovering it in this small system checks consistency. An independent origin of the coupling is still needed. Its use outside the calibration interval is an extrapolation. Put $b(y)=rF_0e^y$. Then

$$
 D=H_{\rm m}+\partial_x H_{\rm m}=-\frac{J_F}{ra},
 \qquad \partial_y H_{\rm m}=-bD .
$$

In particular $p_{\perp,{\rm m}}=b(\epsilon_{\rm m}-p_{\parallel,{\rm m}})$ even away from equilibrium.

### Matrices from the field

The cutoff $n$ retains harmonics of degree $0$ through $n$ at each site. Let $X$ be multiplication by $s_1\cdot s_2$ projected to those harmonics and $t_l=I_{l+1}(F)/I_1(F)$ the single-site temporal eigenvalue relative to the constant harmonic. Define

$$
 S=e^{F(X-I)}\mathrm{diag}(\sqrt{t_l t_k}),\qquad
 J_L=-\log(SS^\dagger),\qquad J_R=-\log(S^\dagger S).
$$

Projection precedes exponentiation. Subtracting the identity in the exponent and normalizing the temporal weights fix a common energy convention that matters to gravity. We keep it identical in both cases.

Identify $S^3$ with $SU(2)$. Normalized matrix elements $`\sqrt{l+1}\,D^{l/2}_{mn}`$ span the degree-$`l`$ harmonics. Couple the two sites' left and right indices separately, using [group orthogonality and tensor products](https://arxiv.org/pdf/quant-ph/0610080#page=11) and [Clebsch–Gordan conventions](https://dlmf.nist.gov/34.1). Total doubled spins $p,r'$ each range from $|l-k|$ to $l+k$ in steps of two. Multiplicity at charge $q$ counts pairs of doubled magnetic labels with sum $2q$. Swapped unequal left and right spins give two copies.

For total label $p$ put $d=(l+k-p)/2$. In the highest vector the term with $j$ lower indices at the first site and $d-j$ at the second has amplitude proportional to $(-1)^j {d\choose j}/\sqrt{{l\choose j}{k\choose d-j}}$. Expand $d$ antisymmetric pairs of spinors and normalize each local symmetric vector to see this. Normalize the resulting coefficient list. The dot product is half the fundamental character of $g_1^\dagger g_2$. Its two spin-half insertions change $l,k$ by $\pm1$. The local coefficients for doubled index $m$ and added index $u=\pm1$ are $\sqrt{(l+2+um)/(2l+2)}$ and $-u\sqrt{(l-um)/(2l+2)}$. Contract both site coefficients against the old and new highest vectors with weights $u$ at indices $(u,-u)$ to obtain $C_p$. The matrix element is

$$
 X_{l'k',lk}=\tfrac12\sqrt{\frac{(l+1)(k+1)}{(l'+1)(k'+1)}} C_p C_{r'}.
$$

[The implementation](../../collection/Clock-Test/rotor.py) checks symmetry, total dimensions and the singlet subspace, where adjacent entries are $1/2$. In a separate $2\times2$ control at $F=1.6$ and tilt 0.38, the first two charge moments and two probabilities agree with angular quadrature within $7\times10^{-10}$ at cutoff 10. At cutoff 4 the largest error is 0.02. [Convergence](../../collection/Clock-Test/rotor.txt)

### What differs?

The invertible $S$ gives two products with identical spectra within every charge sector. Their partition sums and equilibrium pressures agree at every size. The polar unitary relating them depends on geometry. A passive basis change must also transform the state, probes, stress and time derivative. With those transformations the predictions agree.

We instead stipulate a fixed material harmonic basis and ordinary Schrödinger transport separately for each product. These are different physical couplings. The indistinguishability concerns energies, charge weights and thermal pressures. A fixed material spin probe already distinguishes them at equilibrium. For charge 2 at cutoff 8, $F=2.6$ and $\beta/a=3$, the two means of the same untransformed $X$ are 0.800190 and 0.654450. To reproduce this, take $B$ equal to the appropriate product of $S$ and its adjoint in each block. Sum $\mathrm{Tr}(B^3 X)$ with charge multiplicities and divide by the identically weighted sum of $\mathrm{Tr}(B^3)$. A clock is therefore one informative channel among several. The [two-level control](Rotation.md) checks a true passive basis change.

For stable derivatives take $S=U\mathrm{diag}(\sigma_i)V_s^\dagger$, $j_i=-2\log\sigma_i$, $z_{ij}=(j_i-j_j)/2$, $X'=U^\dagger(X-I)U$ and $Y'=V_s^\dagger\mathrm{diag}(\partial_F\log\sqrt{t_l t_k})V_s$. In the energy basis the logarithm's divided difference gives

```math
 (J_{L,F})_{ij}=-2\frac{z_{ij}}{\sinh z_{ij}}(\cosh z_{ij}\,X'_{ij}+Y'_{ij}).
```

Interchange $X'$ and $Y'$ for the other product and use the continuous limit at zero. Finite differences of the full log matrices check the derivatives at cutoffs 3 and 5.

## 3. A common evolution

At release prepare the Gibbs state in a single charge sector with $\beta=3a$. Evolve the isolated state by $\dot\rho=-i[H_{\rm m},\rho]$. Take energy density $\langle H_{\rm m}\rangle/V$ and pressures $-\langle\partial_x H_{\rm m}\rangle/V$ and $-\langle\partial_y H_{\rm m}\rangle/V$. This prescription gives work conservation by cyclicity of the trace. Take homogeneous Einstein gravity with zero cosmological constant, classical geometry, and a free phase of density and pressures $2Kw^2$ with $w=\dot\chi$. The quantum clock budget is addressed [separately](Memory.md).

Let $H=\dot x,h=\dot y/2$. With total density and pressures, the constraint and evolution are

$$
 h^2+2Hh=\epsilon/(2K),\quad
 2\dot h+3h^2=-p_\parallel/(2K),\quad
 \dot H+\dot h+H^2+h^2+Hh=-p_\perp/(2K),\quad Vw=P_c.
$$

Choose $h=w>0$ initially. The constraint gives $H$. Use an increasing phase for time and primes for phase derivatives. The observable is $d=y-2\chi$. Elimination of the expansion rates gives $d''=V\langle D\rangle/(2KP_c^2)$. [The solver](../../collection/Clock-Test/coupled.py) integrates the spatial equations and the quantum state. It never inputs the measured $Y_q$ or this equation for $d''$. It checks the constraint, physical purity with multiplicities restored, and the transverse relation.

**Two routes to the initial reading.** At either endpoint we compute equilibrium log weights from the transfer singular values, recovering $B_q$ via three neighboring weights at a time and the reflection condition. In the other route prepare fresh systems with circumference $L_s=2s$, area one, $\beta_s=3s$, $w_0=0.27/s$ and $1\le s\le2$. At zero phase $d'=0$ so $\ddot d=w_0^2d''$. From [the finite dilation identity](../Measurement/Response.md),

```math
 Y_q=3K\int_1^2 2s\,w_0^2 [d''_{q+1}(0;s)-d''_{q-1}(0;s)]\,ds .
```

Extrapolate $2d(\chi)/\chi^2$ from six positions separated by 0.0012 phase units and use seven-point Gauss quadrature. The two endpoints and the momentary clock responses are computed separately. At cutoff 8 the [three answers](../../collection/Clock-Test/phase.txt) are

| Method | $Y_1$ | $Y_2$ | $Y_3$ | Ratio of successive changes |
|---|---:|---:|---:|---:|
| Charge weights | 0.13121308 | 0.17477836 | 0.20435193 | 0.67883336 |
| Clock positions, left | 0.13121308 | 0.17477836 | 0.20435193 | 0.67883336 |
| Clock positions, right | 0.13121308 | 0.17477836 | 0.20435193 | 0.67883336 |
| Left, only first tick | 0.13128462 | 0.17492103 | 0.20458576 | 0.67981608 |
| Right, only first tick | 0.13129113 | 0.17491495 | 0.20456831 | 0.67975152 |

At angular cutoffs 6, 10 and 12 the endpoint ratios are 0.64803, 0.679212 and 0.679213. Increasing this cutoff does not add spatial sites. The equality at cutoff 8 follows mathematically from the assumed variation law, the Gibbs preparation and Einstein coupling. Its numerical verification is an internal consistency check, not independent evidence for that law.

## 4. What can be learned from inside the expansion?

Use charge 2, initial $x=y=0$. Compare releases with different initial phase speeds. Denote the measured longitudinal slope by $`v=x'_0`$, and let $b=b(0)$. The constraint gives $v=E/(4KV_0w_0^2)$ and $`y'_0=2`$. There is an exact cancellation,

```math
 e^{-y}d''=-\frac{\langle J_F\rangle}{KrP_c^2},\qquad
 F'_0=-(v-2b)/r .
```

Since the initial Gibbs state commutes with $H_{\rm m}$, $`\rho'_0=0`$. Thus whenever $`d''_0\ne0`$,

```math
 \boxed{Z=\frac{d'''_0}{d''_0}-2
       =m(v-2b),\qquad m=-\frac{\langle J_{FF}\rangle}{r\langle J_F\rangle}.}
```

**An observer who can read longitudinal length and transverse area at known phases can recover two different facts.** The crossing $2b$ estimates how the field scale changes with area. The slope $m$ sees how quantum states are carried between geometries. Both use ratios of phase measurements. Neither requires the observer to read a coordinate time supplied from outside.

The same zero occurs more generally if a smooth strictly increasing calibration $R$ satisfies $R(F)=R(F_0e^y)-x$. Then $D=-J_F/[aR'(F)]$ and $e^{-y}d''$ depends on the state and $F$ alone. At release its derivative vanishes at $v=2F_0R'(F_0)$, as long as $R'>0$. Identifying a unique zero needs nonzero response and nonzero slope. Additional geometry dependence, an independent uniform energy density, or nonstationary initial matter can spoil the inference. Here the calibration was put in explicitly. Recovering it from the readings demonstrates accessibility.

### Why the slopes differ

Use the [two-release covariance identity](Rotation.md). Write $S_{\rm eq}$ for the equilibrium derivative of $\langle D\rangle$ under simultaneous scaling of $\beta,L$. At release,

```math
 m\langle D\rangle=\langle D\rangle+S_{\rm eq}
   +\beta\mathrm{Var}(E_i+\partial_xE_i)+W ,
 \qquad
 W=2\sum_{E_i<E_j}
  \frac{(p_i-p_j)|\langle i|\partial_x H_{\rm m}|j\rangle|^2}{E_j-E_i}\ge0 .
```

Here $p_i$ are Gibbs probabilities. Within degenerate eigenspaces first diagonalize the restricted strain derivative. The result follows by differentiating the normalized matrix exponential and separating equal-energy terms. All terms on the right except $W$ agree between the products. $W$ vanishes exactly when the Hamiltonian and its strain derivative commute in the populated sector. The clock can therefore distinguish a difference that every energy level misses.

**The exceptional release gives a further test.** At $v=2b$ the cubic contrast is zero. At that instant $F'=0$ and $`H'_{\rm m}`$ is proportional to $H_{\rm m}$, so $`\rho''_0=0`$ as well. The spatial equations imply $x''=2v-(1/2+b)d''$ at release. Since $b'=by'$, the derivative of $x'-b(y)y'$ at that zero is $-(1/2+2b)d''$. Differentiating $e^{-y}d''$ again gives

```math
 d''''_{L}-d''''_{R}=-(1/2+2b)(d'')^2(m_L-m_R)
```

at release. At cutoff 8 the predicted fourth derivative difference is −1.17969. The finite positions give −1.17967. At smaller step the estimate moves to −1.17945, illustrating cancellation error. The matched initial rate delays the appearance of the difference. It cannot keep these states in mutual equilibrium.

### A third release withheld from the fit

[The decoder](../../collection/Clock-Test/reader.py) sees eight log lengths and log areas at phases $0.005,0.010,\ldots,0.040$. It fits degree-five polynomials to $x/\chi$ and $d/\chi^2$. The intercepts and first derivative give $v,d'',d'''$. Fit the displayed line from the two preparations $w_0=0.16,0.35$. Predict $Z$ using the observed longitudinal slope for a third release at 0.24. The decoder receives no Hamiltonian, proper-time rates or temperature. We specified the trials and fitting method with knowledge of the mathematical model. This is a within-model check.

| Result at cutoff 8 | Left | Right |
|---|---:|---:|
| Recovered crossing, expected 15.88587 | 15.88579 | 15.88581 |
| Recovered slope | 0.59724 | 0.49408 |
| Third prediction | −2.74959 | −2.27467 |
| Third measured value | −2.74963 | −2.27469 |
| $W$ from the fit and calibrated static data | 0.032380 | 0.023214 |
| $W$ from the microscopic matrices | 0.032380 | 0.023214 |

The left minus right difference in $d$ at phase 0.06 changes from $+48.96$ millionths at speed 0.16 to $-10.79$ millionths at 0.35. At the matched release it is $-0.71$ millionths. At angular cutoff 3 even the ordering of $W$ is reversed. At cutoffs 10 to 12 the two values stabilize near 0.032384 and 0.023216. The sign at very low resolution is unreliable.

**The cost of derivatives.** Rounding both log positions to 32 fractional bits changes the third prediction errors to 0.067 and 0.058. At 26 fractional bits the right-hand estimate even predicts the wrong sign. The phase samples here are exact. [All runs and rounding bounds](../../collection/Clock-Test/release.txt) · [Position records](../../collection/Clock-Test/ticks.txt)

The decoder is an external calculation. The [quantum clock and memory test](Memory.md) removes the ability to read an exact phase. It asks a simpler binary question at one area and accounts for the costs of that clock. It does not implement the multi-release derivative estimator as a physical observer.
