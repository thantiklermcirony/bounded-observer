# An autonomous clock with a smaller energy budget

[Original clock](Drive.md) · [Pulse and score](Pair.md) · [Work and phase](Reserve.md) · [Exact arithmetic](ClockCost.py) · [Finite ring with motion](Recoil.md) · [Results](ClockCost.txt)

The clock has two jobs. It must turn the pulse on at the right time, and it must give up energy to the field. With an ordinary kinetic energy proportional to momentum squared, losing energy also changes the speed. A clock with a linear dispersion can lose energy while keeping its speed. The trap is that an exactly translating clock has energy unbounded below.

Here each internal pointer has energy **the absolute value of its momentum**. We prepare it moving in the positive direction and bound the error from the negative side of the spectrum throughout the run. Both clocks are autonomous and initially independent. A local potential inside each clock offsets the largest part of its own field reaction. No coupling between the two clocks is installed.

**Conditional result.** Use the two fixed laboratories, radial source shape and strength of [Drive, section 5](Drive.md). The pulse edges are smoothed slightly. The figures below refer to one run in the specified quantum model. Energy is in units of $\hbar/T$, where $T$ is the spline time scale in Pair.

| Quantity | Bound |
| --- | ---: |
| Initial mean clock energy per laboratory, including a conservative constant offset | below 2,840,000 |
| Expected score with the settings in Pair | above 2.78 |
| Error of each branch's mean withdrawal per lab versus the original prescribed pulse | below 0.0000052 |
| Error of the final field energy versus that pulse | below 0.000011 |
| Parity contrast of each lab's withdrawal | above 0.03 |
| Difference between that contrast and the corresponding signed phase slope estimated at delays $\pm T/100$ | below 0.0000093 |

The score, work and final energy comparisons are at synchronized launch. The last comparison also uses two shifted launches. The error bounds above include the finite clocks. Detector noise and sampling errors are separate.

This reduces the **sufficient** clock energy from the order of $10^{64}$ in the earlier construction. It gives no lower bound on the price of a clock. The change depends on choosing the dispersion, local compensation and initial packet. A material realization, the stress of the clocks, and the treatment of their gravity still need separate arguments.

## 1. What gravitational scale would this leave?

For orientation, suppose an energy budget $E$ contributes mass $E/c^2$ spread over a device of radius $d=cT/20$. The dimensionless compactness associated with the quoted mean budget alone is

$$
 \frac{2GE}{c^4d} < 1.14\times10^8 (t_{\rm P}/T)^2,\qquad
 t_{\rm P}=\sqrt{\hbar G/c^5}.
$$

For example at $T=10^9 t_{\rm P}$ this is below $1.14\times10^{-10}$. This is a scaling diagnostic. An additive energy constant in a flat Hamiltonian does not determine its gravitational coupling. The estimate is on a mean and presumes the indicated size. It does not bound concentrated energy, fluctuations, the rest energy of the hardware or the change in its multipole moments. At the Einstein normalization even the necessary mass estimate in [Pair, section 4](Pair.md) for positive configurations with this radius is $400/(3\sqrt8)$ Planck masses or more. A complete source would have to include that mass, the interaction and the supply consistently.

## 2. The time-independent generator

Set $T=\hbar=c=1$. The duration is $L=6$, separation $1/2$ and strength $\Lambda=1/2$. Use the free field $F=d\Gamma(\omega)$, $\omega=|\mathbf k|$, and the very same two spatially smeared axial tidal operators $\Phi(g_i)=a^\dagger(g_i)+a(g_i)$ as in Drive. Write $`h^2=\|g_i/\sqrt\omega\|^2`$. Take

$$
 H=F+\sum_{i=A,B}\left[|P_i|+V_i\right],\qquad
 V_i=Z_i s(Q_i)\Phi(g_i)+h^2 s(Q_i)^2 .
 \tag{1}
$$

Here $P_i=-i\partial_{Q_i}$ and $Q_i$ is the internal pointer of a stationary instrument. Its speed is a rate of progress along a dial. It is not a mass moving between laboratories. The last term is an explicit extra local potential independent of the label and of the other clock. It is zero whenever the switch is off. It does not cancel the static cross interaction.

Use $s$ equal to the cubic spline $s_{\rm old}(t)=b_4(t-1)$ of Pair convolved with $n=30$ centred uniform probability densities of width $1/W$ each, $W=16000$. This is a fixed shape machined into the coupling as a function of $Q$. It belongs to $C^{32}$, has $0\le s\le1$, and has support $[1-n/(2W),5+n/(2W)]$.

The annihilator estimate of Drive applies unchanged. The interaction is infinitesimally bounded relative to the nonnegative free sum, giving self-adjointness on its domain. For a normalized vector let $x=\sqrt{\langle F\rangle}$ and $`y_i=\|s(Q_i)\psi\|`$. Then the field and interaction together have expectation at least
$$
 x^2-2hx(y_A+y_B)+h^2(y_A^2+y_B^2)\ \ge -2h^2.
$$
We can add $h^2$ per laboratory as a constant to put the lower bound at zero. All withdrawals are unchanged. The cross-lab commutator argument of Drive is unaffected. The pointer dispersion is nonlocal in the **internal** coordinate. As in Drive, each extended lab is one device. No statement about propagation within a device follows.

Start with free field vacuum and arbitrary labels. At either lab take a normalized packet proportional to

```math
 e^{iM Q}\cos^K\!\left(\frac{\pi(Q-q)}{2\delta}\right)
 \mathbf1_{|Q-q|\le\delta},
 \qquad K=32,\quad M=2{,}000{,}000,\quad\delta=1/1000 .
```

Use $q=0$ for the central experiment. Delaying A by $\lambda$ changes its centre to $q=-\lambda$, with $|\lambda|\le1/100$. All initial packets have zero interaction. The envelope has weak derivatives through order $K$ because it vanishes to order $K$ at each endpoint. Its normalized derivative norms of order $r\le K$ are at most $d_0^r$, with $d_0=50286$. This follows by expanding the cosine power in orthogonal exponentials on the support, with maximum frequency $`K\pi/(2\delta)<d_0`$.

## 3. A comparison packet that translates exactly

For the **comparison only**, replace $|P_i|$ by $P_i$. The explicit solution $\Psi(t)$ translates both initial pointer coordinates $y_i$ to $y_i+t$. Conditionally on $y=(y_A,y_B)$ the field and labels undergo the prescribed unitary $U_y(t)$ with drives $s(y_i+t)$ and the additional scalar phases from (1). This follows by differentiating along the translation. It constructs the comparison vector directly, without a lower-energy assumption on an ideal translating Hamiltonian. The coherent fields are in the field energy domain since the radial integrand for $`\|\omega g\|^2`$ falls as $O(k^{-5})$ at high frequency. The 32 pointer derivatives act on the switch. They need no high frequency moments of comparable order. This and the derivative bounds below put the path in the domain of (1).

At the final time all comparison switches vanish. On tracing the clocks, the result is the average of the prescribed outputs over independent initial positions with the packet probabilities. This is exact for the comparison. In particular the scalar phases cancel on tracing out the clocks. The comparison withdrawal of $P_i$ equals the average prescribed work of that source. To see this, differentiate the mean momentum along the translation, as in [Drive, section 3](Drive.md). The force from $h^2s^2$ integrates to zero along each path because the two endpoints are off. Equivalently one can differentiate $U_y(t)$ with respect to $y_i$ inside the final momentum integral.

### Why the ideal packet almost never needs negative momentum

We need a bound at every intermediate time. Write $P_-=\max(-P,0)$. If $`\|(P_i-M)^K\Psi(t)\|\le A_K`$ then the spectral theorem gives

```math
 \|P_{i,-}\Psi(t)\|\le A_K/M^{K-1}=:\tau .
 \tag{2}
```

Indeed $|p|\le |p-M|^K/M^{K-1}$ for $p<0$. Since $|P|-P=2P_-$, Duhamel's formula bounds the distance of the solution $\psi$ of (1) from $\Psi$ by $e=4L\tau$ throughout the run. It suffices to control the comparison vector. The actual clock can recoil.

For the six spherical averages of radius $1/120$ used in Drive, the squared field norms are

```math
 \|\omega^{-3/2}g_i\|^2=4045/48,\qquad
 h^2=837000,\qquad \|\sqrt\omega g_i\|^2=13413600000 .
```

Indeed the integral at power $r=2,4,6$ is

```math
 \frac1{960\pi}\int_0^\infty k^r\mathrm{sinc}^{12}(k/120)\,dk
 =\frac{(-1)^{r/2}60^{r+1}}{960}\, b_{12}^{(r)}(6)
```

by Fourier inversion of the centred twelve-box convolution. Its derivative is the alternating sum $\sum_{j=0}^6(-1)^j {12\choose j}(6-j)^{11-r}/(11-r)!$. Cauchy–Schwarz gives $`\|g_i\|\le G_0=10300`$. Also $h\le H_0=915$ and $`\|\sqrt\omega g_i\|\le J_0=116000`$.

Fix the signs and initial coordinates in their supports. Move to the interaction picture relative to the prescribed evolution at $y$. Conjugating the free field operator at time $u$ by the earlier prescribed interactions adds the classical field response, since the commutator is scalar. For the source's own sign $z_i$, its own addition is

```math
 -2z_i\int |g_i(k)|^2 \int_0^u
  \sin(\omega(k)(u-v))s(y_i+v)\,dv\,dk .
```

The integral includes the polarizations and the measure of the one-particle space. Integrating three times by parts gives the leading term $-2z_i h^2s(y_i+u)$ and remainder bounded by

```math
 2\|\omega^{-3/2}g_i\|^2(\|s''\|_\infty+\|s'''\|_1)
 \le 24(4045/48).
```

Initial endpoint terms vanish. The other laboratory adds at most $7/2$. In fact [Pair, section 3](Pair.md) gives the delayed radial average of $\Lambda(3s+3R s'+R^2 s'')$ up to sign, with $R=1/2$ and all delays positive. Use $`\|s\|_\infty\le1,\|s'\|_\infty\le2,\|s''\|_\infty\le4`$. This bound concerns the response to a classical prescribed source in the comparison evolution.

Change only $y_i$, writing $\Delta s$ for the resulting switch difference. In this interaction picture the changed generator minus the original one is

```math
 \Delta s\, [z_i\Phi_i^{\rm free}(u)+b_i(u)] + h^2(\Delta s)^2,
 \qquad |b_i(u)|\le 2027 .
```

Here the local potential in (1) has cancelled precisely the leading self term through $`2h^2s\,\Delta s`$. This is the reason for including it.

### Counting derivatives without exponentiating a large force

At derivative order $j\le K$ put
$$
 D_j=2^{\min(j,4)}(2W)^{\max(j-4,0)} .
$$
Then $`\|s^{(j)}\|_1\le D_j`$ by differentiating distinct box densities, taking the four unit widths first. Each derivative costs the total variation of two endpoint masses. The supremum bound is $D_j$ for $j\le3$ and $WD_j$ otherwise, using a remaining box. For $j\ge1$ define

```math
 \beta_j=(12G_0+2027)D_j+
 h^2\sum_{a=1}^{j-1}{j\choose a}D_aD_{j-a}
 \begin{cases}
 W,&\min(a,j-a)\ge4,\\
 1,&\text{otherwise}.
 \end{cases}
```

For each product take the integral norm of one derivative and the smaller available supremum factor for the other. On vectors with at most $K-1$ particles the free field operator has norm at most $2\sqrt K G_0\le12G_0$. Thus $\beta_j$ bounds the integral over time of the norm of the order-$`j`$ insertion on those vectors.

Define $`U_0^*=1`$ and use the scalar recursion

```math
 U_r^*=\sum_{j=1}^r{r-1\choose j-1}\beta_j U_{r-j}^*.
```

It bounds the norm of the order-$`r`$ derivative of $U_y(t)$ on the vacuum with respect to one initial coordinate. To justify the count, expand the changed evolution relative to the original as a time-ordered series. Its generator vanishes at zero change. Therefore at most $r$ insertions survive $r$ derivatives there. Label the derivatives and partition them by the insertion they hit. For each partition, summing all orders of its blocks fills the time cube for the product of scalar bounds. The block containing derivative one gives the displayed recursion. Products starting on vacuum encounter at most $r-1$ earlier creations. For justification of the series itself, on a finite time interval each additional field factor on a vector from vacuum costs at most a constant times the square root of its index. The ordered integration supplies a factorial denominator. Termwise differentiation to any fixed order through $K$ adds at most a polynomial in the insertion count with finite bounds on the switch derivatives. This yields uniform convergence in a small coordinate neighbourhood. Orthogonal label sectors give the same bound for their superpositions.

The packet product rule now gives

```math
 A_K=\sum_{r=0}^K{K\choose r}U_r^*d_0^{K-r}<302000^K.
```

[ClockCost.py](ClockCost.py) uses the unrounded sum in (2), obtaining $`\tau<1.1\,10^{-20}`$ and $`e<2.6\,10^{-19}`$. The initial mean of $P$ is $M$, so even including the conservative constant the per-lab mean energy is at most $M+2\tau+h^2<2{,}840{,}000$. This is a mean for a continuous unbounded spectrum. The comparison packet has negative momentum probability at most $(\tau/M)^2$, using the same moment estimate on $p<0$ without the momentum prefactor. For the actual packet the probability at a fixed time is at most $(e+\tau/M)^2<6.8\cdot10^{-38}$.

## 4. Work and endpoint energy of the actual clocks

Let $W_i$ denote withdrawal of $|P_i|$ in the actual experiment and $W_i^{\rm tr}$ withdrawal of $P_i$ in the translating comparison. To control an unbounded energy we need more than vector distance. The integrated annihilator estimate in Drive still gives, on either evolution,

```math
 \|\Phi(g_i)\psi(t)\|,\ \|\Phi(g_i)\Psi(t)\|
 \le B=G_0+4H_0LJ_0 .
```

The clock-only potential commutes with field annihilators, and the source coefficients remain bounded by one. Since both kinetic terms commute with translations of the internal coordinate, the momentum change has norm at most $2L(B+2h^2)$ on the input. This is the integrated force bound from the translation difference quotient in Drive, now including the derivative of the local potential. Thus both centred momentum norms are at most $`p_*=d_0+2L(B+2h^2)`$.

Subtract the same $M$ from the energy observable at each endpoint. Since $\big||P|-M\big|\le|P-M|$, the final expectations of $|P|-M$ differ by at most $`2p_* e`$. Replacing $|P|$ by $P$ on the comparison costs at most $2\tau$ per endpoint. Hence on every branch

```math
 |W_i-W_i^{\rm tr}|\le\epsilon=2p_* e+4\tau<1.6\,10^{-8}.
```

Because $V_i\Psi(L)=0$, the residual mean interaction including both local potentials is bounded by $`2(B+h^2)e<1.4\,10^{-9}`$. Total energy is conserved exactly by (1). The larger errors against the original experiment come from the small change to the pulse and its timing.

## 5. From a translating packet back to the original measurement

There are two different averages. The smoothing of the pulse is a coherent convolution of amplitudes. The pointer positions in the translating comparison give a probability mixture after the clocks are traced out. We use the averages in that order.

Let $\eta$ be the difference of two independent sums of the $n$ centred uniform delays. Let $\gamma$ be the difference of the two independent initial pointer offsets from their means. Both differences are symmetric and independent of one another. Their variances satisfy

```math
 v_\eta=\frac{n}{6W^2},\qquad
 v_\gamma\le\frac{4\delta^2}{9K},\qquad
 V_t=v_\eta+\frac{4\delta^2}{9K}<3.35\,10^{-8}.
```

For the last bound on packet width, one offset $x$ has density proportional to $\cos^{2K}(\pi x/(2\delta))$. Integrating the derivative of $x$ times the density gives $\mathbb E[x\tan(\pi x/(2\delta))]=\delta/(K\pi)$. Use $x\tan(\pi x/(2\delta))\ge\pi x^2/(2\delta)$.

### Energy in each branch

At synchronized launch the two translating supplies pay equal mean work on any fixed sign pair. The self work is independent of sign and timing. The cross work depends only on the product of signs, and exchanging the two labs preserves the packet law and the reciprocal field response. Each therefore pays half the averaged field energy. Exactly the same equality holds for the original synchronized prescribed pulse.

By [Reserve, section 2](Reserve.md) the one-source point energy here is $`E_*=1/48`$. The normalized energy kernel in the range used is $1-7|s|/4$ for a delay argument $s$. For a single lab the pointer offset cancels in the energy, while amplitude smoothing adds $\eta$. The solo energy change is at most $(7/192)\sqrt{v_\eta}$ by the Lipschitz bound. For the cross energy the added delay is $\eta+\gamma$ up to an immaterial sign. After angular averaging, the second derivative of the mean absolute delay is bounded by $2p(0)/R$ with $p(0)=15/16$ and $R=1/2$. Its linear change averages to zero. Thus a bound on the cross energy change is
$$
 b_\times=\frac{105}{32\cdot48}V_t .
$$
All delays fit within the range of that polynomial since the previous absolute argument was at most $0.6$ and the new addition is at most $2\delta+n/W$. If $W_i^0$ is the original prescribed withdrawal, then
$$
 |W_i-W_i^0|\le\epsilon+(7/192)\sqrt{v_\eta}+b_\times<0.0000052 .
$$
Twice this error plus the endpoint residual bounds the field energy error. In the parity contrast $\Delta W_i=(W_{i,++}+W_{i,--}-W_{i,+-}-W_{i,-+})/2$ the solo term cancels. Hence
$$
 \Delta W_i\ge 923/30720-2(\epsilon+b_\times)>0.03 .
$$

### Score and timing

Let $u(\lambda)$ be the original B-to-A gain from Pair when A is delayed by $\lambda$. The reverse gain is $u(-\lambda)$. With the spatial delay $\zeta$ from the two radial averages, $|\zeta|\le0.1$, the original gain is the average of $D_{1/2}(1/2+\zeta-\lambda)/2$. On delays used here
$$
 |\zeta|+1/100+2\delta+n/W<0.12.
$$
The absolute first and second derivatives of the gain are bounded by $0.17$ and $1.3$, respectively. The checker expands the degree-seven polynomial about $1/2$ and sums absolute terms at $0.12$.

The translating control quadrature of [Reserve](Reserve.md) is

```math
 z_A^{\rm tr}(\lambda)=r_s\,
 \mathbb E_\gamma \exp\!\left(2i\,\mathbb E_\eta
             u(\lambda+\gamma+\eta)\right),
 \qquad r_s=e^{-2v_s}\ge0.986 .
```

Here $v_s$ is the vacuum variance of the smoothed pulse. The added temporal filter has Fourier modulus at most one, so the original variance bound still holds. The B formula reverses the delay. At fixed $\gamma$ the inner average changes the exponential by at most $1.3v_\eta$, by Taylor's theorem and the zero mean. Averaging the remaining exponential over $\gamma$ changes it by at most $(1.3+2\cdot0.17^2)v_\gamma$. Thus the normalized complex error relative to $e^{2iu(\lambda)}$ is bounded by $a=1.36 V_t$. The actual clock adds at most $2e/r_s$ to that error since each projected quadrature is a qubit expectation of norm at most one.

At zero delay the sine contrasts in the joint experiment equal the imaginary parts of the corresponding control quadratures. This follows from exact label preservation, including for the actual clocks. Pair gives $\sin(2u(0))\ge0.998$. The score is therefore at least

```math
 2\sqrt2\,[0.986(0.998-a)-2e]>2.78 .
```

Finally use a central difference with step $l=1/100$ of each actual control phase. Put $\widehat S_A$ equal to this difference quotient for A and $\widehat S_B$ equal to **minus** that for B, always delaying A. Use the continuous phase around zero. The normalized complex error bounds the phase error by $\arcsin(a+2e/0.986)$. Each original signed slope equals the corresponding original parity contrast. Its central difference error is half the sum-test error in [Reserve, section 3](Reserve.md) by reciprocity. Combining the three errors gives
$$
 |\Delta W_i-\widehat S_i|\le
 2(\epsilon+b_\times)
 +\frac{\arcsin(a+2e/0.986)}{l}
 +\frac{105}{32\cdot24}\frac{l^2}{3}
 <0.0000093 .
$$
These are finite differences of expectation values. This does not require exchanging a derivative with an infinite-clock limit.

## 6. What remains physical input

A real instrument must implement the chosen kinetic energy, the compensating local potential, the coupling and the packet preparation. Its full stress should include the work of the controls. A clock whose energy changes or whose state stores a branch record may itself source an additional field. Nothing here bounds that extra interaction from compactness alone. The clock is continuous and the comparison is for one finite interval. The result provides a smaller explicit energy budget against which to test such a model.

Run [ClockCost.py](ClockCost.py) with Python 3.9 or later. It checks the constants by rational arithmetic and integer square roots. The evolution, operator bounds and assumed clock dispersion are separate from the arithmetic certificate.
