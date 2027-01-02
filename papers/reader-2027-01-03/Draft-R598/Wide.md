# A fixed five-site record fails when more waves can respond

**R598 · An inequality for separated sources and a decision bound for every joint readout**

[Model](../Draft-R597/Band.md) · [Response calculation](broad.py) · [Intervals](broad.txt) · [Bound checks](frame.py) · [Output](frame.txt) · [Lean](Limit.lean)

## 1. Change one assumption

R597 isolated waves with $2\le l<2.001$. Keep these and also admit **every** longitudinal mode in $[4,32]$. Use the same $N=10^6 r$ slices, $r$ a positive integer, $l_n=n/(1000r)$, slice factor $W_l=\sin(\pi l/1000)/(\pi l/1000)$ and independent isotropic packets. For the negative result only the added interval is needed. Arbitrary additional independent dephasing and phase shifts on the same level strings are permitted. The receiver may measure the entire encoded register and receives no environmental data.

For a difference $u_i$ in the centered level at site $s_i$, define
$$
 P_n=\sum_i u_i e^{2\pi i n s_i/N},\qquad
 Q_j(u)=\frac2N\sum_{4\le l_n\le32} C_{j,l_n}W_{l_n}^2 |P_n|^2 .
$$
Here $j$ labels one of the six gas preparations. After tracing out the spatial fluctuations, the matrix element between the two strings is attenuated in magnitude by $\exp(-Q_j(u))$ or more. Both real quadratures of each positive frequency enter the normalization. This follows directly from the displacement formula in [R597](../Draft-R597/Spatial.md).

These are model assumptions. The new interval still represents a projection. Its shortest wavelength spans 31.25 slices, considerably longer than a single slice. We did not fit its endpoints to data, and we do not infer a physical short-distance cutoff from them. The construction below was chosen using the calculated response, so this is a mathematical stress test. There has been no prospective experiment.

## 2. Continuous bounds on the coupled response

The [reverse interval solver](../Draft-R597/Reverse.md) differentiates the equations for the metric, gas, light and reader. We repeat it for 16 closed subintervals, with Taylor terms through degree seven at the left end of each reverse-time step and degree eight enclosed on the entire step. The time step is at most $1/64$. All six central orbits use the R595 polynomial evolution to the pressure cutoff. Each of the 96 interval integrations encloses a continuum of wave numbers. A separate [forward code](small.py) checks 54 sample values.

Write $a_{jl}$ for the real derivative with respect to the sine displacement of the reader for the cosine source, in the convention of R597. Since $`C_{jl}=80000000\|\ell_{jl}\|^2`$, one component suffices for a lower bound. We use $W_l\ge1-(\pi l/1000)^2/6$. Direct interval arithmetic on the full squared norm can overestimate the width badly at high frequency. The component stays positive even when the interval extension of the squared norm has a negative left endpoint.

For all six labels the [checks](frame.py) give
$$
 W_l^2 C_{jl} > 81000000\left[1-\left(\frac{l-18}{14}\right)^2\right],
 \quad C_{jl}<3.2\cdot10^9,\quad |\Lambda_{jl}|<77000000 .
$$
For the first inequality the maximum of the parabola on each subinterval is tested against the minimum displacement response there. Two more useful lower bounds on $W^2C$ are 21 million on the whole interval and 105 million at $l=25$. The [energy test](Strain.md) uses the positive component without assuming isotropy.

## 3. Why moving the sites apart cannot rescue a fixed sign pattern

Suppose any two occupied sites are at least $g$ grid steps apart around the ring, including across the seam. For $g=50$ we prove
$$
 Q_j(u)\ge 1870000\sum_i u_i^2 .
$$
There is no requirement of equal spacing or a common subgrid. This is a finite weighted version of the separation argument in [discrete Ingham inequalities](https://epubs.siam.org/doi/10.1137/050630015). The following elementary proof also gives the constants used here.

Center the Fourier index at $n_0=18000r$. Let $\theta=2\pi(n-n_0)/N$ reduced to $[-\pi,\pi]$, $\theta_0=2\pi(14/1000)$ and $\eta=1-\cos\theta_0$. Use a short sequence $f_h=h(g-h)$ for $1\le h\le g-1$ and zero elsewhere. Define
$$
 F(\theta)=\sum_h f_h e^{ih\theta},\qquad S=\sum_h f_h,\quad
 V=\sum_h f_h^2,\quad T=\sum_h f_h f_{h+1}.
$$
The weight
$$
 m_n=81000000\left(1-\frac{1-\cos\theta}{\eta}\right)
                    \frac{|F(\theta)|^2}{S^2}
$$
is nonpositive outside the band. Inside, $|F|\le S$ and
$$
 \frac{1-\cos\theta}{1-\cos\theta_0}\ge(\theta/\theta_0)^2
$$
by concavity of sine on $[0,\theta_0/2]$. Hence $m_n$ is a lower bound on the frequency weights extended by zero to **all** residues modulo $N$. We can replace them by $m_n$ in the sum without increasing it.

The Fourier support of $|F|^2$ is within $[-g+2,g-2]$. The cosine adds at most one to either end. Translation by $n_0$ changes phases only. Thus every term with $i\ne k$ in $\sum_n m_n |P_n|^2$ vanishes by the geometric sum of roots of unity. The average of $|F|^2$ is $V$ and the average of $\cos\theta |F|^2$ is $T$. This proves
$$
 Q_j(u)\ge \frac{2\cdot81000000}{S^2}\left(V-\frac{V-T}{\eta}\right)\sum_i u_i^2.
$$

| Required minimum gap | 36 | 37 | 40 | 45 | 50 | 60 or larger |
|---|---:|---:|---:|---:|---:|---:|
| Conservative coefficient | 15,000 | 290,000 | 930,000 | 1,560,000 | 1,870,000 | 2,070,000 |

Each column uses a separate sequence. The last column uses $g=60$ even for larger gaps. For one site all are available. The proof does not assert impossibility below 36 steps or optimality of the coefficients.

[Lean](Limit.lean) verifies the finite quadratic comparison given the diagonal kernel hypothesis. The Fourier support argument establishing that hypothesis is on paper.

## 4. Turn the loss into a bound for any receiver

Use the [31 nominal populations](../Draft-R595/Spectrum.md). The logical variable $x$ is encoded by a fixed word with entries $\sigma_i x$, signs $\sigma_i=\pm1$ with sum one, elsewhere zero. For $k$ occupied sites the bound gives $Q_j\ge D(x-x')^2$ with $D$ equal to $k$ times the relevant coefficient. The sign choices disappear on squaring. Let $M_j$ be arbitrary measurement effects on the encoded register, including any common quantum recovery before measurement. In the word basis

```math
 \sum_j |(M_j)_{xx'}|
 \le\sum_j\sqrt{(M_j)_{xx}(M_j)_{x'x'}}\le1 .
```

The first step uses positivity on a two-dimensional subspace and the second uses completeness and arithmetic-geometric means. This also holds for measurements compressed to the word subspace. If all six reduced density matrices obey $|\rho_{j,xx'}|\le\sqrt{p_xp_{x'}}g_{xx'}$, average success is at most
$$
 P_{\rm success}\le\frac16\sum_{x,x'}\sqrt{p_xp_{x'}}g_{xx'}.
$$
Take $g_{xx'}=\exp[-D(x-x')^2]$. The [rational check](frame.py) replaces each exponential by the upper bound $(1+D(x-x')^2/65536)^{-65536}$ with outward rounding. The same proof handles the inverse-square-root envelope of [Strain](Strain.md). Any printed value above one gives only the trivial bound one.

| Encoding | $D$ used | Mean success at most | Worst error at least |
|---|---:|---:|---:|
| One site | 2,070,000 | 31.5390% | 68.4610% |
| [Original five](../Draft-R597/Five.md) | 9,350,000 | 30.6310% | 69.3690% |
| [Nine, gap 150](Nine.md) | 18,630,000 | 29.7141% | 70.2859% |
| Twenty-five, original two factors | 46,750,000 | 27.9560% | 72.0440% |

Probabilities use equal priors for the mean. Comparing two upper bounds cannot rank the true accuracies. The 25-site pattern has offsets $50(i+7j)$ for $0\le i,j<5$. The nine-site comparison uses single slices, independent of the wide plateaux in the optical test. A joint measurement cannot reverse information already lost to the inaccessible environment. The result also survives composing the homogeneous R596 packet, because each extra overlap has modulus at most one.

At one million slices R597 bounds worst error for the original five below 25 per million in the narrow projection. Admitting the added band forces at least 693,690 per million for the same encoding. This **rules out transferring the narrow-band guarantee** to that larger model. It leaves many-string encodings open. [A constructive recovery](Many.md) uses exactly that freedom. [The rate theorem](Rate.md) quantifies the remaining cost.
