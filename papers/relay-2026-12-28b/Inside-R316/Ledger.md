# Light speed and vacuum response from the same clocks

**Daniel John Murray · The Bounded Observer · R316 · Mathematical model for review**

[Guide](README.md) · [Travelling waves](Waves.md) · [Two endpoints](Examples.md) · [Biased samples](Tilt.md) · [Clock cost](Clock.md) · [Formal algebra](Ledger.lean)

**Question.** In a static background with flat spatial rulers, could the same clock rule give both the usual propagation of light and the absence of a two-derivative vacuum cost for changing just the clock rate?

**Answer in a fixed-link model.** We find a sum of three measured squared speeds that contains precisely the unknown second-order term in the vacuum calculation. Eliminating that term gives a lower bound on the combined discrepancy. It holds for arbitrary second-order changes of the six multipliers, even if they depend on neighbouring directions. It applies to one bare field contribution with no independent geometric energy. It is a constraint on a particular microscopic proposal.

## 1. Two scales and a reference convention

Use a cubic lattice with unit step and $L^3$ vertices, periodic, $L>2$. Let $k=2\pi/L$. Put the lapse, or local clock rate, at vertices with first coordinate $j$ equal to

$$
 N_j=1+P f_j,\qquad f_j=\sqrt 2\cos(kj).
$$

The spatial rulers have length one. A bar means the period average. Thus $\bar f=0$ and $\overline{f^2}=1$. Coordinate speeds refer to these same rulers and the time coordinate with mean lapse one. The coefficient of $P^2$ is a polynomial coefficient, without a factor of two.

The field is a free noncompact Maxwell lattice with a potential and canonical electric momentum on links and magnetic field given by the oriented face curl. In the vacuum take the physical row space of the curl, removing gradients and harmonic modes. The Hamiltonian is one half the sum of the six types of squares at every site, with their individual positive diagonal multipliers $w_c$. The types $E_i$ are links along axis $i$, and $B_i$ are faces normal to $i$. No variation of the curl, oscillator count, commutators, or field-independent energy is included.

A spatially uniform rate $N$ gives $w_c=N$ throughout. Write, for each translated cell of a given type,

```math
 w_c(j)=1+P\,\sqrt2\,\mathrm{Re}\big[G_c(k)e^{ik(j+s_c)}\big]+P^2 h_c(j)+o(P^2).
```

Here $s_c$ is the displacement of its centre from the starting vertex in direction 1. In order $E_1,E_2,E_3,B_1,B_2,B_3$ the displacements are $(1/2,0,0,0,1/2,1/2)$. All coefficients respect translation along the layers. We require the same response rule in every copy of the period. The functions $h_c$ can differ across cells. Write $H=\sum_c\bar h_c$.

The first derivative samples vertex rates at offsets $d$ from the **actual centre** and has response

$$
 G_c(k)=\sum_d p_c(d)e^{ikd},\qquad \sum_d p_c(d)=1.
$$

A local averaging rule has $p_c(d)\ge0$. The main finite bound assumes reflection symmetry, $p_c(d)=p_c(-d)$, and finite radius. [Tilt](Tilt.md) removes reflection symmetry. [Clock](Clock.md) gives one operational reason that the derivatives would be nonnegative and an explicit alternative if that reason fails.

Take derivatives at $P=0$ for the finite vacuum. To read the classical coefficients, first take the photon wave number towards zero in a periodically repeated version of the same medium at fixed $L$. Only then take $k$ towards zero by increasing $L$. [Waves](Waves.md) proves this connection, including the error for a finite Bloch phase. A single finite box cannot freely take either limit.

## 2. A combination of speeds that measures the unknown term

For a field with imposed mean flux, minimization over divergence-free fluctuations gives the effective coefficient $`w_c^*`$ equal to the arithmetic mean for $E_1,B_1$ and the harmonic mean for the four other types. The latter set is denoted by $\mathcal T$. The flux is an auxiliary classical comparison across sectors. A nonzero Bloch momentum supplies a wave interpretation without adding a quantum oscillator at zero frequency.

The quadratic coefficients of $`w_c^*`$ are $\bar h_c$ for normal fluxes and $\bar h_c-|G_c|^2$ for tangential fluxes. This follows by expanding the reciprocal twice. The mean square of the first variation is $|G_c|^2$ since the two Fourier modes are distinct. In the continuum Maxwell comparison all six multipliers are the same lapse. The corresponding second coefficients are 0 for the two normal fluxes and $-1$ for the other four. Define $\delta$ to be the sum of the six lattice coefficients minus this continuum sum. Thus

$$
 \delta=H+D,\qquad D=\sum_{c\in\mathcal T}(1-|G_c|^2).
$$

For $i\ne j$ let $v_{ij}$ be the limiting speed with electric field along $i$ and magnetic field along $j$, travelling along the remaining coordinate axis. Its square is $`E_i^* B_j^*`$. Define $d_{ij}$ to be the excess in its $P^2$ coefficient over the continuum value, which is $-2$ for travel along axis 1 and $-1$ for travel along either other axis. The first-order averages vanish. Consequently

$$
 \boxed{\delta=d_{23}+d_{31}+d_{12}=d_{32}+d_{13}+d_{21}.}
$$

Each triplet uses every multiplier once. Taking half the sum of all six gives the same result without choosing labels inside degenerate polarizations.

## 3. The vacuum side

Write $e_L=L^{-3}\sum_p |d(p)|$ with $d_i(p)=2\sin(p_i/2)$ on the periodic reciprocal grid. This is the zero-point energy per vertex at flat lapse, two polarizations per nonzero momentum and $\hbar=1$. Let $E$ be the coefficient of $P^2$ in the vacuum energy per vertex. The comparison with a uniform change subtracts zero because of exact uniform calibration. Keep that subtraction fixed throughout.

By cubic symmetry and equal electric and magnetic energies each type of square, with its factor of one half, contributes $e_L/6$ per vertex. A quadratic coefficient in the multiplier therefore contributes $e_L\bar h_c/6$. The second contribution comes from the linear variation $H_1$ of the full Hamiltonian. For normalized vacuum $|0\rangle$ and excited states $|r\rangle$ of the flat system it is the negative of

$$
 R_L=L^{-3}\sum_{r\ne0}\frac{|\langle r|H_1|0\rangle|^2}{E_r-E_0}\ge0 .
$$

Here $E_r$ are total energies. At fixed size the physical frequencies are positive and the quadratic perturbation creates at most two photons from the vacuum. These terms follow by differentiating the ground eigenvector equation on the orthogonal complement. The same upper bound on $E$ follows just by using the unperturbed vacuum as a trial state. In particular,

$$
 E=\frac{e_L}{6}H-R_L,\qquad
 \boxed{\delta-\frac{6E}{e_L}=D+\frac{6R_L}{e_L}.}
$$

No unknown second derivative of a clock multiplier survives. This cancellation also works for an asymmetric first response. It matters that both calculations use the same actual field coefficients.

## 4. A finite bound and its sharp limits

Suppose the linear weights are nonnegative and symmetric and $k$ times the largest sampling radius is at most $\pi/2$. Every $G_c$ is a weighted mean of cosines between zero and one. For $B_2,B_3$ the offsets are all half-integers with magnitude at least $1/2$. Thus $G_c\le\cos(k/2)$ for those two types. The remaining two terms in $D$ are nonnegative. With $g=\sin^2(k/2)$ we have

$$
 \boxed{\delta-6E/e_L\ \ge\ 2g .}
$$

Call $M$ the largest absolute speed-coefficient error in either chosen cyclic triplet and $U=|E|/e_L$. Then $3M+6U\ge 2g$. If each coefficient samples just its own vertices, exact uniform calibration makes $E_2,E_3,B_1$ the unsmoothed local lapse in this profile. One member of either triplet therefore has zero error. In that case

$$
 M+3U\ge g,\qquad \max(M,U)\ge g/4.
$$

The examples give sharp limiting cases. Use arithmetic averages on links and a mixture of arithmetic and harmonic means of the two distinct vertex values on each spanning face. With harmonic fraction $\lambda\in[0,1]$ the two affected errors in each triplet are $(1-\lambda)g$ and $E/e_L=-\lambda g/3-R_L/e_L$. The transition term is $o(k^2)$ by [the mode calculation](Tilt.md). Hence $\lambda=3/4$ attains the last equal-error bound at leading order. Equal weighting of two errors in these particular units is a choice of loss function. The identity preceding it is independent of that choice.

Even with wide centred averaging the following alternatives hold, with $e=\lim e_L$.

* If $E=o(k^2)$, then $\liminf\delta/k^2\ge1/2$.
* If $\delta=o(k^2)$, then $\limsup E/k^2\le-e/12$. This is about $-0.19897$ in the chosen units.

The [two endpoint calculations](Examples.md) attain these limits. In the original arithmetic example, the excess is also detectable as a split between two polarizations travelling parallel to the layers. The other endpoint removes the split. A general lower bound on the sum of speed shifts alone does **not** force birefringence.

## 5. What counts as a failure?

For the continuum static metric with flat spatial slices, the lapse-only curvature integral on a periodic domain is a divergence. For example the scalar curvature of $N^2dt^2+d\mathbf x^2$ is $-2\Delta N/N$ in the stated convention, and the volume factor is $N$. There is no pure-lapse two-derivative term. Demanding $E=o(k^2)$ tests whether this one specified vacuum contribution could have that property on its own.

There are two different accuracy requirements. The usual continuum propagation limit only asks for speed errors tending to zero. An error proportional to $k^2$ **passes** that test. Reproducing metric optics through the first correction in cell spacing is stronger. For physical layer wave number $K$ and spacing $\ell$, the correction in squared speed scales as $P^2(\ell K)^2$. It disappears under refinement at fixed $K$. The bare vacuum energy density, by contrast, carries an additional factor of $\ell^{-4}$ in natural units. There is no prediction of a measurable speed difference without a physical scale and a rule for calibrating clocks and rulers.

A geometry-dependent energy independent of the field can change the result. For instance adding $c\sum_j(N_{j+1}-N_j)^2 I$ with the sum extended over all sites changes $E$ by $4cg$ and leaves every speed unchanged. A separate sector, a different subtraction, non-diagonal field terms, a changed curl or a changing mode count requires a new calculation. No observer premise here forbids these possibilities. In particular the bare vacuum curvature response is not a photon measurement. The wave data constrain a contribution specified by a Hamiltonian and an energy convention.

## Context and checks

Averaging inverse material coefficients on a staggered grid has a substantial history. See [Farjadpour and colleagues, equation 1](https://math.mit.edu/~stevenj/papers/FarjadpourRo06-SPIE.pdf#page=3) for the direction-dependent rule and [Griniasty and Leonhardt](https://arxiv.org/abs/1703.02211) on the subtraction problem for vacuum stress in planar materials. The finite oscillator identity and the joint error bounds above concern the particular lattice and subtraction given here. No priority claim is made.

The [Lean file](Ledger.lean) checks the finite algebra from the response equations, the error bounds, and the offset and time inequalities in the companion notes. The wave reduction, field quantization, limiting arguments and physical interpretation are paper arguments. [Reproduction guide](Checks.md)
