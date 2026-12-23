# How much of a clock must the reader supply?

**R69 · Bounded Observer programme · Daniel John Murray**  
[R68 shared age](../../R68/Ages/README.md) · [Continuous momenta](../../R68/Flight/README.md) · [Calculation](check.py) · [Results](results.txt) · [Lean](Spectrum.lean) · [Compiler](Lean-log.txt)

In the earlier one-pass calculation a broad packet recovered the interference between two possible locations of an excitation. Here we close the path into a circle and impose an additional requirement on the readout. It must commute with the **frozen free energy**, with no other system bringing coherence between different energies.

The result changes completely. **For the launch scales of R68, no increase of the longitudinal momentum bandwidth restores any contrast from moving modes under this rule.** A finite energy reference can restore contrast while preserving the joint energy. Its required spectral span can be calculated exactly for a sharp incoming mode.

A collision driven by motion through an interaction region need only conserve the full time-independent Hamiltonian when such a Hamiltonian exists. It need not commute with the free energy at one frozen time. The following theorem tests that stronger demand. The expanding geometry has no assumed global time-translation symmetry.

## 1. What has to overlap

Use $c=\hbar=1$, multiply energies by the coordinate period $L$, and write $a$ for the frozen longitudinal scale. On the zero total momentum sector let the signed momenta be $2\pi n$ and $-2\pi n$ in these units. With $k=2\pi |n|/a$, $P=2^{34}$ and $d=5$ the two possible energies are

$$
 E_\pm(k)=\sqrt{(P\pm d)^2+k^2}+\sqrt{(2P\mp d)^2+k^2}.
$$

The charges describe one shared excitation. In each branch allow any normalized state $u$ or $v$ in its longitudinal modes and launch $(u+e^{i\phi}v)/\sqrt2$. We call the maximum minus minimum probability of one binary outcome as $\phi$ is varied the **contrast**. For an effect $0\le M\le I$ it equals $2|\langle u,Mv\rangle|$. This convention includes all attempts and avoids conditioning on a rare successful event.

If a unitary and a stable pointer commute with the energy, then the pulled-back pointer effect commutes too. An independent ancillary state diagonal in its energy preserves this property on restriction to the input. Between any two eigenstates its matrix elements obey $(E_i-E_j)M_{ij}=0$. The two branches must therefore share some energy to see the relative phase. Allowing unused outgoing directions or a larger degenerate memory cannot change the incoming selection rule. Momentum conservation is compatible with all the examples below because the two-body total momentum is zero.

## 2. A bound for every moving mode

Set $S=3P$, $D_+=P-2d$ and $D_-=P+2d$. At a common $E>S$, eliminating the two individual energies gives the unique positive momenta

$$
 k_\pm^2=\frac{(E^2-S^2)(E^2-D_\pm^2)}{4E^2}.
$$

Write $t=\sqrt{E^2-S^2}$ and $b=\sqrt{S^2-D_-^2}$. The difference is strictly positive, and rationalizing it yields

```math
 0<k_+-k_-=
 \frac{4Pd\,t}{E(\sqrt{E^2-D_+^2}+\sqrt{E^2-D_-^2})}
 \le \frac{2Pd}{S+b}<1.716 .
```

Indeed the sum in the denominator is at least $2\sqrt{t^2+b^2}$. Squaring the remaining bound reduces to $(t^2-Sb)^2\ge0$. The same proof works for $`0<d<P`$. Any positive difference between allowed momentum magnitudes is at least $2\pi/a$. For $1\le a\le1.01$ this is above six. An equality at two different moving modes is impossible. The same magnitude in both channels also fails because the required difference is strictly positive.

Only the **zero mode** agrees, at $E=S$. A stationary pointer can see that part. If its weights in $u,v$ are $p_0,q_0$, all measurable contrast is bounded by $\sqrt{p_0 q_0}$, attained by a balanced projection there. This follows since the off-diagonal block of an effect between orthogonal subspaces has norm at most $1/2$, using $`\|2M-I\|\le1`$. This exception contributes nothing on the moving band of R68.

## 3. The first exact resonance and the large-box limit

The estimate in section 2 is nearly sharp. Write $n>m>0$ for the two absolute indices, with $n$ in the plus channel. Dividing the two mass-shell equations fixes the only candidate energy and then the scale,

```math
 E^2=D_-^2+\frac{8Pd\,m^2}{n^2-m^2},
 \qquad a^2=\frac{16\pi^2m^2 E^2}{(E^2-S^2)(E^2-D_-^2)} .
```

Accept exactly those pairs with $E^2>S^2$. Conversely each such pair provides a resonance at that scale. A balanced projective detector on the resonant pair gives unit contrast for their equal superposition. Its two vectors have the same energy and total momentum. This ideal operation need not be localized.

The least possible scale for a moving resonance is

```math
 a_{\min}=3.66210876741722244184\ldots,\qquad
 (n,m)=(14\,160\,748\,874,\ 14\,160\,748\,873).
```

To verify the minimum, a difference of two or more indices would require at least twice the scale lower bound from section 2, exceeding this candidate. For adjacent indices write $x=2m+1$, $\alpha=(8P^2-4d^2)/(2Pd)$, $\beta=S^2/(2Pd)$ and $D(x)=x^2-\alpha x+1$. The admissible interval is $x>1$, $D(x)>0$. The scale squared divided by $2\pi^2/(Pd)$ is

$$
 A(x)=x+\frac{\beta x^2}{D(x)},\quad
 A'(x)=1-\frac{\beta x(\alpha x-2)}{D(x)^2},\quad
 A''(x)=\frac{2\beta(\alpha x^3-3x^2+1)}{D(x)^3}>0 .
$$

At the displayed $m$ the derivative is negative and at $m+1$ it is positive. The first scale is smaller by exact rational comparison of the squared scales with $\pi^2$ removed. The script checks all these signs and the two equalities of squared energies.

Two size experiments should be distinguished.

* Holding $P,d,a$ fixed while increasing $L$ scales both the physical excitation gap and the momentum pitch as $1/L$. The dimensionless obstruction stays unchanged.
* Holding physical masses and excitation gap fixed while increasing physical circumference makes the spectrum denser. The preceding resonance formulas can be applied directly in physical units, replacing $P,d$ by the dimensional masses' scale and half-gap, and $a$ by the physical circumference. The exceptional lengths form a countable set. Away from them every nonzero longitudinal sector remains exactly blind for a stationary effect. Nevertheless an allowed momentum can approach any desired positive continuum momentum within $\pi/(aL)$, giving an energy error at most $2\pi/(aL)$ because each particle speed is below one. Finite energy tolerance and exact energy matching give different limits.

This proof concerns longitudinal inputs. Branches populated in transverse modes have additional candidate resonances. On the other hand an added interaction that only accesses transverse modes after the read starts cannot change the selection rule for the incident support.

## 4. A quantitative test of approximate stationarity

A finite resolution dial does not by itself recover a lost phase. Summing the probabilities of distinct energies remains diagonal. Instead quantify how strongly the **effective measurement** violates stationarity. On the input band $|q-P|\le2048$, $q=2\pi n>0$, let $H$ be the dimensionless frozen Hamiltonian, $X$ the plus-to-minus block of $M$ (rows plus, columns minus), and $`\epsilon=\|H_+X-XH_-\|`$. This uses the compressed block on that band.

At the central masses put
$$
 h(m)=\sqrt{m^2+P^2/a^2},\quad
 v=\frac{P}{a^2}\left(\frac1{h(P)}+\frac1{h(2P)}\right),\quad
 \gamma=5\left(\frac{2P}{h(2P)}-\frac{P}{h(P)}\right),\quad T=1/v .
$$
Taylor expansion gives $E_\pm=E_c+v(q-P)\mp\gamma+r_\pm$ with $|r_\pm|\le R=(2048^2+25)/P$. The Hessian bound in [Flight](../../R68/Flight/README.md) applies at any frozen $a\ge1$.

Consider $e^{iTH_+}X e^{-iTH_-}$. It differs from $X$ in norm by at most $T\epsilon$ by integration of its derivative. At time $T$ every linear momentum phase is identical modulo $2\pi$, so the same expression differs from $e^{-2iT\gamma}X$ by at most $`2TR\|X\|`$. The triangle inequality now gives the uniform bound

```math
 \mathcal V\le 2\|X\|\le
 \frac{2T}{2|\sin(T\gamma)|-2TR}\epsilon < 1.25\,\epsilon
```

for $\epsilon>0$, with zero contrast at $\epsilon=0$. The coefficient is bounded with Arb over the full stated scale interval. Thus contrast $0.9999$ requires a commutator norm above $0.80$ in these units. A same-mode balanced detector has $\epsilon=\max_n(E_-(k_n)-E_+(k_n))/2<0.95$ and gives unit contrast on matched input vectors. This is a sensitivity scale, without identifying a unique interaction or a dissipated energy.

A different experiment lets the timing origin of that balanced detector vary uniformly over a window of duration $wL$. Averaging the phase factor gives $\mathrm{sinc}(\Delta w/2)$ for a mode with dimensionless split $\Delta$, where $`\mathrm{sinc}\,x=\sin x/x`$. The signed factor exceeds $0.998$ for $w=0.1$ across the band. For the representative central split at $a=1.007510137235$ it vanishes near $w=3.378$. Such a timed measurement already uses a timing resource.

## 5. How much reference can restore the contrast?

Here is a sharp answer for one fixed moving mode. Supply an independent reference with energies in an interval of width $W$ (dimensionless), initially uncorrelated with the two alternatives but possibly coherent across its own energies. Treat all its levels as carrying the same total momentum. Require the combined measurement to commute with total energy. Allow the reference to be consumed. Include any auxiliary systems providing coherence in this budget. Then, maximizing over allowed references and effects,

$$
 \boxed{\quad \mathcal V_{\max}=
   \cos\frac{\pi}{N+1},\qquad
 N=1+\left\lfloor W/\Delta\right\rfloor,\qquad
 \Delta=E_-(k)-E_+(k)>0 .\quad}
$$

The width is a support constraint on the initial reference, including its endpoints. It does not specify a mean cost, a preparation method or how many times the reference can be reused.

**Upper bound.** It suffices to consider a pure reference by convexity. Shift the bottom of its populated energy band to zero. Split it into $N$ half-open bins $[j\Delta,(j+1)\Delta)$ and let $y_j$ be the norm in each bin. The two code states differ by exactly one bin in total energy. Stationarity permits cross terms only between adjacent reference bins. The effect bound of section 2 thus gives
$$
 \mathcal V\le\sum_{j=0}^{N-2}y_j y_{j+1},\qquad \sum_{j=0}^{N-1}y_j^2=1 .
$$
Take $r_i=\sin(i\pi/(N+1))$ for $0\le i\le N+1$, and $y_{i-1}=r_i x_i$ for $1\le i\le N$. Sum $2r_i r_{i+1}x_i x_{i+1}\le r_i r_{i+1}(x_i^2+x_{i+1}^2)$ along the chain. The endpoint values vanish and $r_{i-1}+r_{i+1}=2\cos(\pi/(N+1))r_i$. This proves the bound including for continuous spectra and degenerate bins.

**Attainment.** Use the $N$ energy levels $j\Delta$ with amplitudes $`\sqrt{2/(N+1)}\,r_{j+1}`$. At each matched total energy project onto the equal superposition of the two available vectors. Toss a fair coin on the unmatched edge levels. This defines a stationary binary effect realizable by a unitary and a stable degenerate pointer, by applying a measurement dilation separately in each energy block. The chain inequality becomes equality. A width equal to an integer multiple of the gap can attain the endpoint with a discrete reference.

| Populated ladder levels | Best contrast |
|---:|---:|
| 1 | 0 |
| 2 | 0.5 |
| 3 | 0.707107 |
| 8 | 0.939693 |
| 32 | 0.995472 |
| 222 | 0.999901 |
| 496 | 0.999980 |

The smallest ladder reaching 0.9999 has 222 levels, requiring width $221\Delta$. For 0.99998 it has 496 levels and width $495\Delta$. Any reference achieving those contrasts must populate at least as many bins. An empty bin disconnects the chain, and the sum over the separate chains is bounded by the optimum on the longest populated one. These statements concern a single sharp incoming mode.

**Several modes.** In the R68 band the same-mode split lies strictly between 1.83 and 1.90. Both branch slopes exceed 1.13 on this interval. A change of at least one longitudinal mode thus separates the two input channels by at least $2\pi(1.13)-1.90>5.19$ in energy. For $W\le5.19$, even after adding the reference no contrast can come from cross-mode terms. Each contributing term is bounded by the single-mode result times the product of the two input amplitude magnitudes. The sum of the products is at most one by Cauchy–Schwarz. Thus every initially independent reference of width $W\le1.83$ is blind for this entire moving band. For $W\le5.19$ each contributing mode admits at most three reference bins and the total contrast is at most $1/\sqrt2$. At larger widths cross-mode coherence can contribute, so the single-mode optimum need not be a broadband upper bound.

A common **continuous** reference provides a constructive result in the other direction. Give it the normalized real wave $\sqrt{2/W}\sin(\pi b/W)$ on $`0<b<W`$. Within each mode compare the alternatives at equal **combined** energy by pairing the reference components separated by $\Delta(k)$, with a fair coin at unmatched energies. This commutes with total energy and momentum. The reference overlap is at least $1-(\pi\Delta/W)^2/2$ by the translation bound on the sine wave. At $W=960$ it exceeds 0.99998 uniformly in the band. This is per-mode contrast. The contrast after summing over modes can be smaller if the incoming phases vary. The matching rule needs spectral access to the actual gaps.

## 6. What remains physical

The reference and the timing-window example are explicit alternatives to a perfectly stationary apparatus without a coherent input. In the compensated model a suitable reference can carry the information needed to read a relative phase. If it evolves freely with the same time parameter as the rest, an effect commuting with that entire free generator cannot detect their common elapsed time. To measure a journey one must specify where the reference was prepared, its evolution relative to the carriers and how the read occurs. The spectral construction alone does not produce a spatially localized gate.

[The calculation](check.py) checks the exact lattice minimizer with rational arithmetic, enclosures with Arb, and finite reference effects independently with matrices. The continuum proofs and operator inequalities are written above. [Lean](Spectrum.lean) verifies 15 statements on mass-shell elimination, resonance conditions, the offset bound, scalar contrast estimates and the finite-chain reference inequality under its recurrence. None of these tests is a measurement of nature.
