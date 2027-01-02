# A missing wavelength changes the best possible record

**R599 · A recovery theorem, its converse and the breakdown of the large-room extrapolation**

[Model](../Draft-R597/Band.md) · [Reference criterion](../Draft-R598/Rate.md) · [Coefficients](Transfer.md) · [Arithmetic](infrared.txt) · [Lean support](Prefix.lean)

A record in this model can be written in many ways. The observer can keep all those arrangements in superposition and later undo much of their disturbance. There is also a quantity every arrangement must share, the sum of the local levels. The longest waves turn that sum into a readable pattern even when the spatially uniform wave is excluded.

## 1. Two different limits

Use $N=10^6r$ equal slices of width $2\pi/1000$ in the R597 periodic model. The six classical preparations are indexed by $j$. Each local level is $`h_*`$ times an integer from the R595 alphabet, $`h_*=17.56406/3200000`$. A logical level $n$ is encoded into arbitrary superpositions of words with total integer $n$. This is precisely the requirement of exact calibration against every nearby uniform phase with its zero fixed. As in [Rate](../Draft-R598/Rate.md), allow unaffected ancillary registers, arbitrary joint quantum recovery independent of $j$, and no operations on outgoing fields or during the write.

Take the 31 signed offsets of [the nominal register](../Draft-R595/spectrum.py) with probabilities $p_n$ given by splitting the nonzero weights equally between signs. The test is the squared overlap with the ideally phased state including an inaccessible purifying reference. Write $L_N$ for the infimum over exact encoders and common recoveries of the worst loss $1-F_{e,j}$. This is a test of retained quantum coherence. A six-label decision can discard that coherence.

Keep the assumed independent composition with the homogeneous packet in R598. Use the isotropic quadratic channel for the selected positive wave numbers $l=1000m/N$, retaining both real quadratures. The two cases have the same slice spacing, pressure law, background histories and upper wave number.

| Positive wave numbers retained | Result in the specified channel |
|---|---|
| $2\le l\le500$ | $L_N=\Theta(1/N)$ |
| $`0<l\le500`$ | $\lim L_N=1-\sum_n p_n^2=0.951411887244\ldots$ |

The second answer is a formal asymptote. The estimate proving it becomes informative far beyond any justified small-perturbation regime. Section 5 quantifies that problem. Neither row is a prediction about an arbitrary spacetime.

## 2. The fixed lower cutoff

For the [four-site Dicke code](../Draft-R598/Many.md) set $M=N/4$. Retaining the short waves introduces a cross term with the fixed alternating pattern. The [transfer bounds](Transfer.md) put all six alternating angles within $.0021$ radians of $-99.9327$. Undo this one calibrated rotation without knowing the gas. The dephasing and quadratic-phase matrices have norms below $.024$ and $.358$, respectively. These satisfy the hypotheses of [Carrier, section 7](Carrier.md) with room to spare. Its common recovery has spatial root loss at most $d\sqrt{\mathbb E n^2/M}$ with $d=517$ for $M\ge250000$, or $d=80$ for $M\ge10^8$. The proof there bounds the norm distance of the purifications, so the [homogeneous amplitude terms](../Draft-R598/Rate.md) can be added. The latter give less than $6/\sqrt N$ for $N\ge4\cdot10^8$. Thus
$$
 0.6039 <\liminf NL_N\le\limsup NL_N\le 5.2\cdot10^{11}.
$$
The left side uses the independent homogeneous packet. The upper constant is deliberately loose. The much smaller R598 constant was for fewer waves.

There is a stronger obstruction within the four-site code family. At $l=250$ the phase repeats on each block. The difference of any two words with logical totals $n,n'$ has Fourier magnitude $9|n-n'|$ in integer units, independent of both arrangements. The two quadratures give a dephasing factor bounded above by $`\exp[-1109000000\,h_*^2(n-n')^2/N]`$ by [Transfer](Transfer.md). The factor at this mode depends only on the two totals. It therefore acts before the rest of the channel as logical dephasing. The projected residual vector for each total after any trace-preserving recovery has norm at most one. Bounding all pair overlaps by one gives

```math
 1-F_e\ \ge\ \sum_{n,n'}p_np_{n'}(1-\exp[-1109000000\,h_*^2(n-n')^2/N]).
```

The limiting coefficient exceeds 1,336,979. The [finite check](infrared.py) bounds the exponential above by $(1+z/65536)^{-65536}$ for exponent $-z$. At one million slices loss exceeds 49.34%. At 224 billion the bound is 5.968 parts per million. This is a floor for the specified motif even with perfect recovery. It is not a lower bound of that size for every encoder.

## 3. The prefix of a word

Use **every** nonzero spatial frequency through 500. For a real word $w$ let $n=\sum_i w_i$, $`b_i=\sum_{k<i}w_k-in/N`$ with $i=0,\ldots,N-1$, and $Z_i=b_i-\bar b$. Then $Z$ is periodic, has mean zero, and $Z_{i+1}-Z_i=w_i-n/N$. Use the unnormalized negative-sign Fourier transform. For $m\ne0$ the magnitudes satisfy

```math
 |\widehat w_m|=|e^{2\pi i m/N}-1|\,|\widehat Z_m|.
```

For a difference of words the positive exponent of the spatial damping is the quadratic form

```math
 Q_j(w)=\frac{h_*^2}{N}\sum_{0<|m|\le N/2}
 W_l^2 C_{j,l}|\widehat w_m|^2,\qquad l=1000|m|/N.
```

The two identical sampled endpoints are allowed here. Dropping one only weakens the lower estimate. By [Transfer](Transfer.md), $l^2 C_{j,l}\ge .04$. Also $W_l\ge2/\pi$ and $|e^{2\pi i m/N}-1|\ge4l/1000$. Parseval therefore gives

```math
 Q_j(w)\ \ge\ \gamma\|Z(w)\|_2^2,\qquad
 \gamma=7\cdot10^{-18}<h_*^2(.04)(2/\pi)^2(4/1000)^2 .
```

This holds on all real words. The remaining quadratic form is positive semidefinite. Diagonalizing it realizes its exponential damping as overlaps of translated Gaussian packets. Hence the channel admits a dilation with one independent bank of Gaussian pointers centered at $Z_i(w)$ of position variance $1/(8\gamma)$ and another environment for the remainder. Indeed translating a normalized square root of a normal density by $d$ gives overlap $\exp[-d^2/(8\sigma^2)]$. The remaining diagonal phases do not alter this factorization. These pointers are a mathematical representation of the same channel. No added measurement interaction has been postulated.

## 4. How a hidden total becomes visible

Measure the pointer positions in this representation. For an integer word the samples satisfy

```math
 y_r=Z_r+\epsilon_r,\qquad
 e^{2\pi i y_r}=e^{-2\pi i\bar b}\,e^{-2\pi i r n/N}\,e^{2\pi i\epsilon_r}.
```

Here $r$ labels a site. The integer prefix disappears modulo one. Only an unknown common angle and the slope set by $n$ survive. For each candidate $k$ average the wrapped readings against the opposite exponential of slope $k$. Conditional on the word, the correct complex average has mean of modulus $a=\exp[-\pi^2/(4\gamma)]$. Each other candidate has zero mean by the geometric series since the totals are distinct modulo $N$. Each average has mean-square fluctuation at most $1/N$ by independence. Choose the largest modulus. Chebyshev at $a/2$ and a union bound give uniform error
$$
 \delta_N\le\min(1,124/(Na^2)).
$$
The same bound holds for any encoded basis state. Tracing out the physical register gives a mixture of pointer distributions because distinct words are orthogonal, even with unaffected ancillas. Acting on the register alone cannot change this marginal.

Dilate the recovery to an isometry. For logical input $n$, project its output onto the desired logical basis state with the ideal phase removed and denote the remaining vector by $v_n$. Its norm is at most one. If $E_n$ is the environment projection guessing $n$, then $`\|(I-E_n)v_n\|\le\sqrt{\delta_N}`$ and $`\|E_n v_k\|\le\sqrt{\delta_N}`$ for $k\ne n$. Logical projection commutes with these tests. Insert $E_n+(I-E_n)$ into each off-diagonal overlap and apply Cauchy–Schwarz. Thus

```math
 F_e=\left\|\sum_n p_n v_n\right\|^2\le
 \sum_n p_n^2+2\sqrt{\delta_N}(1-\sum_n p_n^2).
```

Conversely, measuring the exact conserved total and returning its basis state gives $\sum p_n^2$ at every size. This procedure needs no knowledge of $j$. The bounds prove the second row, uniformly over all allowed encoders. Approximate calibration, finer level grids varying with $N$, missing modes, a different packet covariance or access to the outgoing fields require a new analysis.

**Scale matters.** Even the scale at which $124/(Na^2)$ reaches one has $\log_{10}N\simeq3.062\cdot10^{17}$. This loose bound gives no useful onset for a practical array. The [93 small examples](infrared.txt) test the algebra with artificially quiet pointers.

## 5. Check the physical approximation

There is a separate restriction on the same launch data. Work in the [fixed-area and proper-distance gauge](../Draft-R597/Spatial.md). Resolve the transverse expansion in the symmetrically orthonormalized frame. At launch the variation of $g^{1/2}Kg^{-1/2}$ cancels the commutator term in the mixed expansion, leaving
$$
 T=\tau I/2+\kappa(\pi_1 E_1+\pi_2 E_2),\qquad \kappa=1/3 .
$$
This frame can be specified by parallel transport along the initial axial line. In untwisted coordinates write the perturbed transverse metric as $I+H(z)$. The first-order spatial connection along the line is $H'/2$, and $I-H/2$ transports the ruler to that order. Apply the known background twist back to the components. A constant infinitesimal seed rotation adds a homogeneous change in that rotating frame. The quantity below compares expansion against the transported ruler. Independently diagonalizing the expansion at every point would give a different test.

Let $V_N$ be the spatial average of the sum of variances of the entries of the nonconstant part of $T$. Use the continuum average over the whole circle, with both orthonormal real quadratures even at the last frequency. Write $h=1/(\Omega N)$. A real quadrature of $\tau$ contains

```math
 -\tfrac34 h_{1,c}\ \pm\ (3/l)h_{2,s}+\kappa(\partial_z^{-1}\delta j)_c
```

and the other interchanges sine and cosine with opposite sign. This follows by substituting $\delta L$ in the momentum constraint. For each, rotate the two indicated metric coordinates to the unit direction of the displayed coefficients. Write $p'$ for its corresponding rotated momentum, $d^2=9/16+9/l^2$. The two pairs use disjoint metric variables. The magnitude of the commutator with $p'$ is $hd$. By the uncertainty inequality and arithmetic–geometric mean,

```math
 \tfrac12 \mathrm{Var}\,\tau+2\kappa^2\mathrm{Var}\,p'\ \ge\ \kappa h d .
```

Both rotated momenta fit within the available Frobenius variance. Parseval gives the bound even for entangled states with finite second moments,
$$
 V_N\ge 2h\sum_{m=1}^{N/2}\sqrt{l_m^{-2}+1/16}
 \ \ge\ \frac{2 H_{N/2}}{1000\Omega},
 \qquad l_m=1000m/N .
$$
Here $H_k=\sum_{m=1}^k1/m$. The first expression is the infimum in the linear canonical space without an energy or width constraint. Indeed take the rotated metric position and momentum variances $\kappa h/d$ and $hd/(4\kappa)$ and squeeze the orthogonal momenta toward zero. Both real matter currents commute. In the stream representation their commutator is proportional to $2ihl\sum w p$ with the sign set by the sine convention, and the launch has zero net longitudinal flux. The reader's two momenta commute as well. The independent commuting current combinations can be completed to canonical positions and squeezed toward zero separately from the metric. The unused conjugates become unbounded. This is a limiting sequence at each finite $N$. It does not describe the isotropic state used in section 4.

For that isotropic state each canonical variance is $h/2$. The stream weights sum to $W_s=301/64$ and $p^2=1$ on those streams. Current variance per quadrature is $(h/2)(1+W_s+W_s l^2)$ by the independent momentum and displacement contributions in [the launch map](../Draft-R597/adjoint.py). The entrywise expansion variance is $`\mathrm{Var}\,\tau/2+2\kappa^2(\mathrm{Var}\,\pi_1+\mathrm{Var}\,\pi_2)`$ per quadrature. Therefore
$$
 V_N^{\rm iso}=\frac{h}{2}\sum_{m=1}^{N/2}
 \left(\frac{5549}{576l_m^2}+\frac{1137}{576}\right).
$$
The [rational bounds](infrared.txt) put the rms fluctuation between .074473 and .074474 at 224 billion slices and between .497600 and .497601 at ten trillion. The background transverse norm is $\sqrt{234/64}\simeq1.912$. The variance grows linearly in $N$. Even the unconstrained infimum eventually diverges logarithmically. No assumption that one particular ratio defines a sharp breakdown is needed. Uniformly small expansion perturbations cannot justify taking this limit at fixed $\Omega$ and fixed transverse size.

The physical open question is whether a family with controlled stress, genuine transverse modes and operationally specified launch and readout retains the same long-wave transfer. The table in section 1 solves a channel problem. Extrapolating the second line to a physical universe would ignore the constraint on the observer's own initial fluctuations.

## 6. Verification boundary

[Prefix.lean](Prefix.lean) checks the cyclic prefix identities, the geometric sum, a decision inequality and supporting bounds. [infrared.py](infrared.py) checks constants, reference weights, the discrete Fourier identity and a separate toy decoder. [Transfer](Transfer.md) records the computer-assisted assumptions. The dilation, channel limit, continuum uncertainty calculation and physical interpretation are paper arguments.
