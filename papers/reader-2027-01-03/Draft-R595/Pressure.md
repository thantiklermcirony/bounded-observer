# A pressure cost for an observer made of the expanding matter

**R595 · A restriction on physical records, including noncommuting internal dynamics**

[Model](Material.md) · [Frequency certificates](Spectrum.md) · [What happens if the levels leave a trace](Leak.md)

## 1. What must fluctuate?

A finite reader rides with a material element and interacts with its environment through a local density-dependent Hamiltonian $H(D)$. Could every internal branch exert precisely the same pressure throughout a perfect measurement? Under the following assumptions that would make a persistent reading impossible.

Let $x=1-D$ increase from zero to a fixed $b$. Histories $j$ have proper-time rates $r_j(x)=dt_j/dx>0$. These may be obtained by solving coupled equations including the apparatus. Use the same differentiable Hermitian matrix $H(x)$ and same normalized initial state in each case,

```math
 i\hbar \psi'_j(x)=r_j(x)H(x)\psi_j(x).
```

No commutation is assumed between different values of $x$. Assume the energy uncertainty at the end vanishes for each final ray. This holds, for example, if all levels become degenerate. A freely running phase observed at an externally chosen instant does not satisfy that endpoint condition in general.

Write $\sigma_j(K;x)$ for the standard deviation of $K$ in the internal state of history $j$ at $x$. The material pressure operator for the action in [Material](Material.md) is $`\widehat p=-n_* D^2 H'(x)`$. The gravitational source in that model uses its expectation. **The following inequality concerns the operator statistics of one element.** It does not equate a quantum variance with classical fluctuations of the geometry.

For histories $i,j$ and either $a=i$ or $a=j$,

```math
 \boxed{
 \hbar\,\arccos|\langle\psi_i(b)|\psi_j(b)\rangle|
 \le\int_0^b |r_i(x)-r_j(x)|
   \int_x^b\frac{\sigma_a(\widehat p;y)}{n_*(1-y)^2}\,dy\,dx .}
```

For perfectly distinguishable records the left side is $\pi\hbar/2$. In particular, exactly sharp pressure on even **one** of the two histories throughout this interval forbids perfect identification and actually forces identical final rays.

**Proof.** Pass to the frame of the propagator on history $i$. The other state's generator becomes $(r_j-r_i)U_i^\dagger H U_i$. The norm of the tangent orthogonal to the ray is $|r_j-r_i|\sigma_j(H)/\hbar$. Its integral bounds the angle between the initial and final rays. This is the elementary projective speed argument in the spirit of the [quantum speed limit](https://arxiv.org/abs/0905.3417). Exchanging histories gives the version with $\sigma_i$.

To bound the internal energy spread, transport $H(x)$ into the initial frame of branch $a$. Differentiating $U_a^\dagger H U_a$ gives exactly $U_a^\dagger H' U_a$ since the instantaneous generator commutes with $H(x)$. The standard deviation is the norm of the component of the transported operator applied to the initial vector perpendicular to that fixed vector. This component vanishes at $b$. Integrating its derivative back from $b$ gives $`\sigma_a(H;x)\le\int_x^b\sigma_a(H';y)\,dy`$. Substitution proves the result. Piecewise smooth functions with continuous $H$ work by summing the integrals.

A mechanism coupling directly to velocity, curvature, a second clock or an additional field may evade the assumptions. In a bigger system it matters which operators source stress. An operator sharp only at the endpoints does not remove the integral cost.

## 2. How costly are the six calibrated readings?

For the commuting model with $\omega_l=(M/\hbar)(\alpha_l-1/16)$, orthogonality for a pair requires
$$
 \sigma_\omega |S_i-S_j|\ge\pi/2 .
$$
Here we use the direct generator in action space, which is sharper than replacing signed rate differences by their absolute values. The closest pair in the calibrated example is $-1/2$ and $-1/3$. Its action gap is below $2.58\times10^{-7}$, so $\sigma_\omega>6.08\times10^6$ in model units. This estimate uses only two cases. The separate [six-case optimization](Spectrum.md) concerns occupied span, a different resource.

The mean pressure during the write is $2D^2(D-c)/16$ in the normalized units. For one material element the relative pressure standard deviation throughout $D>c$ is
$$
 \frac{\sigma(\widehat p)}{\langle\widehat p\rangle}
 =\frac{\sigma_\omega}{20\times10^6}.
$$
It must exceed $0.304$ here. For the corrected design with a separate blank the [variance enclosure](blank.txt) gives about **0.393**. To obtain it, let $P$ denote the inverse midpoint matrix from [Spectrum](Spectrum.md), $v$ the vector of squared positive nodes and $u$ the nominal weights. The correction to $v^Tu$ is bounded by $|v^TP|E(u+\mathbf 1 b/(1-r))$ with that paper's notation. The mean is fixed by sign symmetry.

For independent, identically prepared cells at a common classical density the relative spread of their averaged pressure scales as $1/\sqrt{N}$. About 15.44 million copies would reduce this particular ratio below $10^{-4}$. This is a resource estimate for independent copies. Gravitationally correlated cells need their covariances included. In the normalized torus volume $(2\pi)^3$, with initial material energy density one, each cell has mean launch energy $M=320\times10^6\hbar$. Fitting 15.44 million such cells into the whole budget requires numerical $\hbar$ of order $5.02\times10^{-14}$ or smaller in these units. A local observer may have access to far less material. No assignment of these units to a laboratory has been made.

## 3. Where the joint theory has to decide

If all records of the internal spectral index disappear into an environment that perfectly distinguishes the levels, the reader is left with the same diagonal populations for every message. Any fixed decision on that state has uniform-prior success $1/6$. [Lean](Intervals.lean) checks this last probability identity. Partial leakage requires more care. [The independent bound and counterexample](Leak.md) handle an environment that can respond differently to the six sources.

The pressure uncertainty above is necessary for this mechanism. It does not imply the spatial metric measures the individual level or decoheres it. Conversely, treating the pressure expectation as an exact gravitational source does not establish preservation of the phases in a joint quantum dynamics. A candidate law should predict which information reaches gravity, when that information can be erased, and what record remains in the matter. These are distinct quantitative tests of the same coupling.
