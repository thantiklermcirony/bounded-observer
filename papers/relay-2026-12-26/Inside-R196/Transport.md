# Can clocks made of different matter disagree about the fastest speed?

**Daniel John Murray · The Bounded Observer · R196 · Main result · 26 December 2026**

[Guide](README.md) · [Lean proof](Transport.lean) · [Calculation](triples.py) · [Results](triples.txt) · [Checks and limits](Checks.md)

A clock might move faster than the cheapest way of moving its momentum. Why would that matter? If it can hand some momentum to a slower species, it could keep the same total charges and energy while changing its state. The question is whether the old clock reading can remain sharp in the presence of those alternatives.

**Result.** Within the class below, if enough species have sharp readings to arbitrarily high momentum and can emit one another's neutral pairs through the specified channels, they have the same limiting speed in each tested direction. Testing both directions also identifies their shared drift. We give two alternative sufficient conditions. One uses adjustment of a single energy. The other uses the shape of the interaction at just one setting per momentum. Neither assumes that each record minimizes energy.

**Counterexample to the wider claim.** Persistence and successful communication alone do not supply either condition. A [moving clock that writes a message](Carrier.md), a [pair of classical walls](Protection.md) and a [signal surviving strong recoil](Signal.md) isolate different failures. The implication here concerns sharp spectral lines. An ordinary reliable record can have other physical realizations.

## 1 · The input from observation

Use the free positive branch along a ray $v$,

$$
 E_i(t v)=t d_i+\sqrt{m_i^2+c_i^2t^2},\qquad
 c_i>0,\quad s_i=d_i+c_i,\quad t>0 .
$$

Here $m_i$ is rest energy, $d_i$ is directional drift and $s_i$ is the limiting energy per unit of this momentum coordinate. The label $v$ need not be unit length. It must be compared in the same additive momentum units by all parties. For the reversed ray take $-d_i+c_i$. Positive high-momentum branches in both directions require $|d_i|\le c_i$.

R195 reconstructed this form for a finite positive coherent record with local continuity, bounded flux, a gapped rest matrix, complete spectra and a successful two-setting spectral comparison in each direction. It still required near-minimum carriers to align different kinds of matter. Here we retain the dispersion input. We also require a **physical identification** of the line at the tested momentum with that dispersion. A bare parameter of a coupled Hamiltonian is generally different from the measured line. We do not assume that turning on an arbitrary interaction preserves the free law.

For a directed comparison $i\to j$ take a clock line of energy $E$ at $3tv$ and an outgoing channel with the same conserved totals. Use a trial configuration with recoil $i$ at $tv$ of energy $L$ and a neutral pair $j,\bar j$, each at $tv$, of average energy $D$. Put $T=L+2D$. This is a trial cost, so the continuum can start lower. We require such a channel to be present with a coupling interpretable in at least one of the following ways.

1. **A sweep.** [Window](Window.md) tests the same prepared component of the clock while varying only its bare energy. A uniformly visible line can be swept up to $E$ through an interval from below. The complement has positive coupling weight in every open subinterval above $T$. The interval test then gives $E\le T$. The local argument only uses subintervals ending at $E$ if $E>T$. The formal definition uses the stronger full half-line condition. [Drift](Drift.md) allows calibrated departures from a pure adjustment.
2. **A single setting.** A visible line at $E$ stays sharp as resolution improves. Whenever $E>T$, a patch of outgoing alternatives at that energy has the independent source profiles proved sufficient in [Shell](Shell.md). This gives $E\le T$ even with the specified repeated scattering. [Range](Range.md) gives a finite-range lattice analogue where two different arrangements give strikingly different results. A periodic momentum variable alone cannot supply unbounded tests.

For either route the reading is $`A=-\eta\,\mathrm{Im}\langle b,(E+i\eta-H)^{-1}b\rangle`$ for a normalized prepared vector $b$ and positive resolution parameter $\eta$. It takes values between zero and one. In the fine-resolution limit it equals the spectral weight at precisely $E$. A high value at one finite resolution does not establish that limit. At fixed momentum the proven exclusion uses a continuum, or assumptions on taking a sequence of increasing system sizes before refining the resolution. An isolated finite matrix can have many sharp lines.

## 2 · The comparison and the geometry

For any $t>0$ require

$$
 E\ge3t s_i,\qquad t(L-t s_i)\le A_i,\qquad t(D-t s_j)\le B_j .
$$

The massive branches above give $A_i=m_i^2/(2c_i)$ by rationalization, and likewise for $B_j$ when the pair has equal masses and slopes. One can average the two corrections when the limiting slopes agree. More generally the bounds themselves suffice. Thus

$$
 3t s_i\le E\le L+2D\le t s_i+2t s_j+(A_i+2B_j)/t,
 \qquad 2t^2(s_i-s_j)\le A_i+2B_j .
$$

One valid comparison gives a finite bound. Arbitrarily large $t$ on this edge with fixed correction bounds gives $s_i\le s_j$. Strength and width of visibility may depend on the tested momentum. No uniform lifetime estimate on the whole sequence follows. Along a directed path the inequalities compose. If every species can reach every other by directed paths, all slopes are equal. Repeat in the reverse spatial direction, with possibly different edges, to identify $d_i$ and $c_i$ separately.

For linear drifts and squared speeds quadratic in momentum, testing signed basis directions and signed pair sums identifies one common drift and one common quadratic form by polarization. For example $2Q(u,v)=Q(u+v)-Q(u)-Q(v)$ in the usual bilinear notation. No round spatial metric has been prescribed. If the common form is positive definite, an invertible linear calibration expresses it as a sum of squares. This explains the availability of a Euclidean spatial readout in that model. It does not prove that a calibrated ruler is mistaken, or determine spacetime curvature.

[Transport.shared](Transport.lean) combines the two alternative threshold tests with the [two-radius result from R195](TwoRadii.lean). Given the factored spectral data at two distinct squared settings in each sector, the squared directional eigenvalues of the drift-subtracted currents must agree across sectors. Interpreting the factors as spectra, the physical channel models and polarization across directions are the mathematical arguments outside Lean. The input connecting a dressed reading to a free branch remains explicit.

## 3 · A finite calculation with a number to beat

Take $w_a(p)=\sqrt{1+a^2 p^2}$, zero drift and unit rest energies. For $a>b$ the equal-share trial crosses the proposed line where $w_a(3t)=w_a(t)+2w_b(t)$. Squaring and checking the positive root gives

$$
 t^2=\frac{5a^2-b^2}{(a^2-b^2)(4a^2-b^2)} .
$$

At $a=2,b=1$ the total momentum there is $1.94935887$. This is sufficient for the trial. [Optimizing the sharing](Opening.md) gives the first opening at **1.723064542**, including a test of visibility at the threshold. At $P=3$ the line would lie at $E=\sqrt{37}$. Use a continuum with measure $`dq\,du`$ and

$$
 K(q,u)=w_2(q)+w_b((P-q)/2+u)+w_b((P-q)/2-u),
$$

```math
 v(q,u)=0.30\exp[-(|q-1|-0.25)_+^2-(|u|-3)_+^2] .
```

The three momenta always sum to $P$. The coupling is nonzero throughout and square integrable. The continuous energy ranges from its minimum to infinity, giving positive mass to each open interval above the trial cost. This is an explicit model with a source and outgoing states at fixed total momentum. It is not a local relativistic field theory.

For $b=1$ and $0.75\le q\le1.25$, the energy at $u=0$ is at most $`\sqrt5+2\sqrt2+0.75<E-0.2`$ by a derivative bound of 3. At $u=3$ it exceeds 7. It is even and strictly increasing for positive $u$, with derivative at most 2. Across $I=[E-0.2,E]$ there are two preimages, each with squared coupling $0.09$ and inverse derivative at least $1/2$. Integrating over the $q$ width $0.5$ gives a density of at least $0.045$ and total mass at least $0.009$ on $I$.

For any $x\in I$ the integral of that density against $1/((x-y)^2+\eta^2)$ is smallest at an endpoint. The [response ceiling](Window.md) at $\eta=0.02$ is therefore

$$
 A(x)\le\left(1+\frac{0.045}{\eta}\arctan(0.2/\eta)\right)^{-1}
 <0.232017 .
$$

At the midpoint replace the arctangent by $2\arctan(0.1/\eta)$ to get $A<0.139270$. These bounds hold for **all** bare energies with that complement and coupling. A measured lower score above the bound after errors would reject this combination of assumptions. A low score alone would not identify the two speeds.

| Model and method | Lower endpoint | Middle | Upper endpoint |
|---|---:|---:|---:|
| Speeds 2 and 1, analytic upper bound rounded up | 0.232017 | 0.139270 | 0.232017 |
| Speeds 2 and 1, estimated optimum | 0.024 | 0.024 | 0.025 |
| Both speeds 2, estimated optimum | 0.751 | 0.714 | 0.668 |

In the last row the free threshold is $3w_2(1)>E$ by convexity. Choosing a bare energy near $6.634548$ gives a true line at the upper endpoint. The three finite optima in each row allow separate retuning. [Numerical integration](triples.py) uses two quadrature orders and finite tails. The estimates have no certified integration error. The upper bound in the first row has an independent analytic derivation. [Calibration](Drift.md) gives a necessary allowance for changing the interaction enough to evade that bound.

## 4 · Scientific position

Using observed particle stability to constrain different limiting speeds has a history. For a specific accelerator comparison see [Hohensee and colleagues](https://arxiv.org/abs/0904.2031). For rigorous results on destabilizing embedded particle branches in field models see [De Roeck, Fröhlich and Pizzo](https://arxiv.org/abs/1001.0688) and [Duerinckx and Shirley](https://arxiv.org/abs/2204.00557). The point of this study is to state exactly what additional access a record must have for that type of inference, give failures, and connect explicit tests to the earlier reconstruction.

[The experimental comparison](Bench.md) checks how a frequency follows a physical adjustment. It does not measure a violation of a common speed or test the parameter choices in section 3. [Access](Access.md) gives an alternative route from accessible work to the earlier energy minimum.

The remaining physical question is which sources and which sharp branches a material observer can actually realize. The counterexamples exclude a deduction from locality, persistence or communication alone. This calculation does not select the particle catalogue, interactions, values of the constants, gravitational dynamics, initial state or experience of the observer.
