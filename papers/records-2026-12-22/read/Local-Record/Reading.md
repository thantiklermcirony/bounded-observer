[All studies](../../ORDER.md) · [Original source](../../collection/Local-Record/Reading.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A time-independent decision for the two receivers

[Guide](README.md) · [Relay equations](Relay.md) · [Physical size limit](Aperture.md) · [Checks](../../collection/Local-Record/relay.py)

The two receiving fields of [Relay](Relay.md) are part of the local gravitational source. After the second coupling switches off, the same comparison works at any late phase. We give bounds for two readings. One compares four commuting, averaged field derivatives. The other integrates a local difference of quadratic stresses. They are alternatives. No final comparison hardware is included in the dynamics.

## 1. Finite fluctuations through writing

Take the representation and ordering of [Meter §5](../Return-Law/Meter.md), with both signs using the same undisplaced reference evolved through the switches. On a stage let $L=\exp(fS_{12})$ on its active pair, identity elsewhere, and use $Z_{\rm par}=L\Phi$ for the **whole** column, $H=L'L^{-1}=f'S_{12}$. This $Z_{\rm par}$ is unrelated to the name $Z$ for the copy. At every stage boundary $L=I$, $H=0$. We have
$$
 (\partial_t^2-\partial_x^2)Z_{\rm par}=V Z_{\rm par},\qquad V=H'+H^2.
$$
All the energy and flux expressions of Meter §5 follow with these matrices. $V$ now has finite jumps. On the two complete intervals including endpoint jumps

```math
 \|V\|_\infty\le0.21,\quad \int\|V\|\,dt<0.67,\quad
 {\rm Var}(V)<2.1.
```

Indeed the integral bound sums $4\epsilon+\pi\epsilon^2/2$ over the stages, the variation bound sums $8\epsilon+4\epsilon+4\epsilon^2$ from the interior derivative, jumps and squared term.

For a positive-frequency input oscillator mode write the evolved matrix as $(e^{-in(t-1)}\alpha+e^{in(t-1)}\beta)/\sqrt{2n}$ with both coefficient derivatives cancelling in the first time derivative. Then $2in\beta'=V(e^{-2in(t-1)}\alpha+\beta)$, $\alpha(1)=I$, $\beta(1)=0$. The norm sum is at most $e^{0.67/n}<2$, each derivative norm is at most $`\|V\|/n`$ and $`\|\beta\|\le0.67/n`$. Integrating the oscillatory part once by parts, including the jumps of $V$ in its variation, improves this to

```math
 \|\beta\|\le\frac{2(0.21+2.1)+0.21(0.67)}{4n^2}
               +\frac{0.67^2}{2n^2}<\frac{1.5}{n^2}.
```

After reset these variables coincide with the free ones. The final undisplaced nonzero excitation energy above the free vacuum is at most $12(1.5)^2\sum n^{-3}\le40.5$. Each zero momentum is unchanged.

The same uniform estimate controls the spatially smeared total momentum flux and integrated energy by the pair-coefficient argument in [Meter](../Return-Law/Meter.md). In particular the same-sign pair terms of the standard energy and flux have only spatial sum frequencies. Mixed terms carry at least one $\beta$ and are square summable against smooth spatial tests. The other terms are squares without derivatives or a total derivative of $Z_{\rm par}^T H Z_{\rm par}$, and $H$ is continuous. The coherent translation has spatial $H^2$ data and $H^1$ velocity uniformly on finite intervals by the modewise energy inequality. Thus the log metric changes have finite second moments in this reduction, with $J_t=E_x$ under the common subtraction. This is not a positivity claim for a pointwise quantum stress.

## 2. Four commuting numbers

Fix a unit interval in the available receiver region, for example $[\pi-1.2,\pi-0.2]$, and translate the weight $\rho$ of Relay §4 onto it. Alternatively use this time weight over one unit of area time on a single comoving worldline after the reset. The current is the same function of the phase argument for either test. At either receiver compare the lengths of the two real vectors of measured currents in the two labelled sets. This needs no estimate of the phase or time since launch.

For one set and one component each nonconstant output mode is an isotropic Gaussian oscillator in its marginal state before displacement. Indeed in the annihilator representation the endpoint maps of Relay are two-mode squeezes with distinct partners. In $Y$ the annihilation terms come from the original $Y$ and the creation terms from $X,Z$. In $Z$ the annihilation terms come from $Z,X$ and the creation term from $Y$. Complex conjugating all of the rotating quadratures to use annihilation instead of creation does not change the norms. Thus the anomalous self-covariance vanishes, and
$$
 N_{Yn}=|a_{2n}b_{1n}|^2+|b_{2n}|^2,\qquad
 N_{Zn}=|b_{2n}a_{1n}|^2
$$
are the occupations above the free vacuum. Each is bounded by $\sinh^2(0.32)$ from the ordered-integral bounds, and by $2.25/n^4$ from §1. Independent launch sectors give independence across different components, labels and mode numbers, but the receivers themselves can be correlated.

For any real weight $h$ on a single phase period put $\widehat h_n=\int h(u)e^{inu}du$. A single smeared current has variance

```math
 \frac{|\widehat h_0|^2}{2\pi}
 +\frac1\pi\sum_{n\ge1}n(1+2N_n)|\widehat h_n|^2
 \le\frac{|\widehat h_0|^2}{2\pi}
    +1.22\|h\|_2\|h'\|_2 .
```

Use Cauchy–Schwarz, real Parseval and $\cosh(0.64)<1.22$. For $h=\rho$ we have $`\|\rho\|_2^2=1.5`$ and $`\|\rho'\|_2^2=2\pi^2`$. Including independent Gaussian read noise of variance one per coordinate gives total variance below 8. The four numbers commute since they are smeared in distinct fields. Different receivers also commute after the reset, even at different late times, since their free fields have decoupled.

If both two-component noise lengths at a given receiver are smaller than half the lower signal magnitude $m$, the decision is correct. The radial Gaussian tail in two dimensions is $\exp[-r^2/(2v)]$ for independent equal variances $v$. The probability of **either receiver** giving a wrong answer is therefore at most
$$
 2\exp[-(0.110 A)^2/64]+2\exp[-(0.0108 A)^2/64].
$$
At $A=4096$ this is below $1.1\cdot10^{-13}$. The initial energy is $7\pi A^2/8$, over 46 million reduced units. These are conservative estimates at any chosen pair of late observations. The region need not be the same for both. They do not bound the failure probability over infinitely many measurements.

An ideal terminal Gaussian position pointer for each current, with momentum variance $1/4$, shifts the field velocity and gradient by profiles proportional to $\rho'$ and pointer momentum. The mean increase of the corresponding free energy is $\tfrac14\int|\rho'|^2=\pi^2/2$ per current for the spatial test. This follows by conjugation with the current times pointer momentum, with profiles vanishing at the ends of the support. The sum over eight currents is $4\pi^2$. This is a terminal operation on a region. It does not account for a local mechanism gathering the readings, storing the comparison, supplying the pointer energy or coupling probes to the metric.

## 3. A comparison built from a local density

Instead of squaring after averaging, take the difference of the sums of the two squared currents in each set **before** integrating against $\rho$. This is an additive local quantity. Use a common Wick subtraction. The identical undisplaced terms cancel between the two labels. At any one receiver the mean of this difference has the intended sign and magnitude at least $m_F^2$, with $m_Y=0.126A$, $m_Z=0.0123A$. Write $B_Y=0.14A$, $B_Z=0.014A$ as in Relay.

We give details because a pointwise square would have divergent variance. For one centered current the two-point function has Fourier weights
$$
 c_0=1/(2\pi),\quad c_n=n(1+N_n)/\pi,\quad c_{-n}=nN_n/\pi\quad(n>0)
$$
up to reversing the frequency convention. Write $`c_n=(n)_+/\pi+d_n`$. Then $\sum d_n<4$ and $\sum |n|d_n<4$ by $N_n\le 2.25/n^4$ and the integral bounds for $\sum n^{-3},\sum n^{-2}$. Thus

```math
 (c*c)_k\le k^4/54+3(1+k^2)+16 .
```

Indeed the pure positive part gives $(k^3-k)/(6\pi^2)$ for $k>0$, zero otherwise. The mixed part is at most $8(|k|+1)/\pi$, and the remaining part at most 16. Wick contraction gives variance $`2\sum_k(c*c)_k|\widehat\rho_k|^2<1400`$. The Parseval sums with multipliers $1,k^2,k^4$ are respectively $3\pi,4\pi^3,16\pi^5$, below $10,125,4900$. This bound also proves convergence of the centered quadratic on the Gaussian vector by the absolute convergence of the pair sum. The spectral observable can be defined first in the final free representation. The sum-frequency creation block is square summable. For the number-preserving block use the cutoff argument in [Metric §2](../Area-Detector/Metric.md) with $|\widehat\rho_k|\le C(1+|k|)^{-3}$ by piecewise integration by parts. In that commutator at least one frequency is at most a constant times the cutoff $R$, so $\sqrt{nm}/R\le C\sqrt{1+|n-m|}$ for $R\ge1$. The row weights are summable even after the extra factor $|n-m|$ from the cutoff difference. The zero block has the same estimates. The finite cutoff quadratic operators converge on the finite occupation core and their matrix elements against the Gaussian vectors converge by the variance bounds. Testing the adjoint on the core gives the indicated operator domain on the vectors used here.

For each active component the displacement adds a centered linear term with test $2\rho\mu$. Its variance is at most $56 B_F^2$, since $|\int\rho\mu|\le B_F$, $`\|\rho\mu\|_2\le\sqrt{1.5}B_F`$ and $`\|(\rho\mu)'\|_2\le(\sqrt2\pi+4)B_F`$ by Relay §4. Odd centered Gaussian moments vanish. Adding the independent components, Chebyshev's inequality gives
$$
 \Pr(\text{wrong sign at }F)\le (5600+112 B_F^2)/m_F^4 .
$$
At $A=10^6$ the sum for both receivers is below $10^{-6}$. This deliberately large-energy comparison uses a single smeared quadratic observable per receiver. It requires no interpolation between separate measurement outcomes at distinct times. An apparatus that realizes its spectral measurement is still an assumption. A derivative comparison, even of local energy densities, is subject to the [shrinking-region obstruction](Aperture.md).
