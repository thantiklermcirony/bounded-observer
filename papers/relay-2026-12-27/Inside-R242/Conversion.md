# A second conversion test for the original calibration

**Daniel John Murray · The Bounded Observer · R242 · A threshold logarithm and a hidden coupling**

[Guide](README.md) · [Matrix construction](Channels.md) · [Contact calculation](spectrum.py) · [Fourier checks](channels.py)

This is a diagnostic for the original material calibration. It provides an independent way to test it in its local stable range. The new mixture changes the calibration and a prediction of this test.

## 1 · Which amplitude?

Use the four canonically normalized massless modes of [Production §1](Production.md) with $H=a+T$. Let $x=s/(4H)$ where $s>0$ is invariant energy squared. Use ordered slots, right mover then left mover. Write the elastic block as

$$
 S(x)=I+i x L+o(x).
$$

Species 1 and 2 are material. The other two are signals. The test asks about the small complex amplitude $S_{11,22}$ for a pair of material quanta of the first kind to emerge as a pair of the second kind. The direct order-$`x`$ amplitude is zero. Going through the signal modes can still leave a measurable trace.

Assume reciprocity in the real basis, so $S$ is symmetric, and real scalar crossing in this normalization. With $\Gamma$ the interchange of the two left indices, $`(\Gamma M)_{ij,kl}=M_{il,kj}`$, require

$$
 S(-x)=\Gamma\overline{S(x)}.
$$

Assume holomorphic continuation through an upper half-disk with continuous bounded boundary values near zero, and no missing loss at order $x^2$ in the four-mode block. More precisely let $I-S^\dagger S=o(x^2)$ on the positive side and assume the remainder regularity in §3. Loss of order $x^4$ is permitted. These are additional scattering assumptions. [Flux Tube S-matrix Bootstrap](https://arxiv.org/abs/1906.08098) gives context for this kind of two-dimensional massless test. No flux-tube identification is intended.

## 2 · What is determined by the vacuum measurement?

Use $\delta=c_\perp^2=1-\eta$. Assume the same speed for every material direction and signal polarization. The mixed Hessian of [Production](Production.md) must be

```math
 B_{ia,jb}=\eta\,\delta_{ij}\delta_{ab}+\nu\,\epsilon_{ij}\epsilon_{ab},
```

where $\epsilon_{12}=1$ in each two-dimensional basis. This follows by subtracting the isotropic tensor, then polarizing the vanishing quadratic on rank-one inputs in each factor. Only the term antisymmetric in both index pairs remains. In the action it is $\nu\det J$, invisible to the single transverse speed test.

Write $t=T/H$. The four-leg coefficients from the material and mixed terms are

```math
 L_{ij,kl}=t\,\delta_{ik}\delta_{jl},\qquad
 L_{ij,ab}=-\tfrac12(\delta\,\delta_{ij}\delta_{ab}+\nu\,\epsilon_{ij}\epsilon_{ab}) .
```

Indices $i,j,k,l$ here are material and $a,b$ are signals. In particular the mixed variation uses $B_{ib,ja}$ with crossed signal indices. No vertex has three material legs and one signal leg. The purely signal action need not be selected to compute the following two entries,

```math
 (L^2)_{11,22}=\delta^2/2,\qquad
 (\Gamma(L^2))_{11,22}=(L^2)_{12,21}=-\nu^2/2 .
```

Summing the two signal labels supplies the factor two. This is the two-cut identity checked in [Lean](Record.lean). The sign of the hidden term is consequential. It can **increase** the contrast below. Choosing that coefficient cannot cancel it.

For nonuniform speeds one can instead reconstruct the symmetric stiffness in the material directions from polarizations. Write $K_{11}=A+C$, $K_{22}=A-C$, $K_{12}=K_{21}=B_s$, each a symmetric signal matrix, so the mixed amplitude is $-(K_{ij}+\nu\epsilon_{ij}\epsilon)/2$. Direct contraction gives

```math
 4(L^2-\Gamma(L^2))_{11,22}
 =\|A\|_F^2-\|C\|_F^2-\|B_s\|_F^2+2\nu^2 .
```

The isotropic positive bound cannot simply be assumed in an anisotropic experiment.

## 3 · Why a logarithm is forced

Put $D=I-S$ and $`A=\mathrm{Re}\,D`$ entrywise. By symmetry, $2A=D^\dagger D+I-S^\dagger S$ on the physical real boundary. Hence $A$ starts at $x^2 L^2/2$ on the positive side and $x^2\Gamma(L^2)/2$ on the negative side. Require the two one-sided remainders and their derivatives to be $O(|x|^{2+\alpha})$ and $O(|x|^{1+\alpha})$ for some $0<\alpha<1$.

Locally the harmonic conjugate of $A$ is its Hilbert transform with kernel $1/[\pi(x-u)]$ plus a real-analytic term. One way to see this is to cut off the boundary data smoothly, form its Cauchy integral, then reflect the difference with vanishing real part across the interval. Direct integration gives

```math
 {\rm PV}\int_0^R \frac{u^2}{x-u}\,du
 =-R^2/2-Rx+x^2\log|x|-x^2\log|R-x| .
```

On $[-R,0]$ the logarithmic coefficient reverses sign. The remainders contribute a Taylor polynomial through order two plus $O(|x|^{2+\alpha})$ near the positive threshold. Subtract the first three terms of the kernel expansion in $x/u$ for $|u|>2|x|$ to bound the tail. In the inner region subtract the remainder at $x$ in the principal value and use the derivative bound near the pole. The inner integrals of the subtracted Taylor terms satisfy the same estimate. Thus for an unknown real constant $C_0$,

```math
 \boxed{\frac{\mathrm{Im}\, S_{11,22}(x)}{x^2}
 =-\frac{\delta^2+\nu^2}{4\pi}\log x+C_0+O(x^\alpha).}
```

The sign uses $D=I-S$ and the positive-delay convention of R241.

## 4 · Remove the unknown offset

Subtract the same quantity at $2x$ and divide by $\log2$. The limit is at least $c_\perp^4/(4\pi)$. Equality holds precisely at $\nu=0$ under these assumptions. A pair of real readings still requires control of the remainder to set a finite error allowance.

There is an intensity-only version. Let $P_{11}(x)$ and $P_{12}(x)$ denote summed probabilities into all two-signal ordered slots from the indicated two-material inputs. Then $(P_{11}+P_{12})/x^2\to(\delta^2+\nu^2)/2$. Since the imaginary logarithm dominates the bounded real part after dividing by $x^2$, the modulus has the same asymptotic slope when the contrast is nonzero. For $p(x)=|S_{11,22}(x)|^2$,

$$
 \boxed{\lim_{x\downarrow0}
 \frac{2\pi}{\log 2}
 \frac{\sqrt{p(x)}-\sqrt{p(2x)}/4}{P_{11}(x)+P_{12}(x)}=1.}
$$

One must compare invariant energies squared in ratio two. No absolute $H$ or choice of basis scale enters this ratio. The unknown smooth phase and the real part can slow the approach of the magnitude. A low signal, a threshold for the rod, a resolution cut, extra loss of order $x^2$ or violation of the calibration can spoil the inference. At zero contrast the ratio is undefined.

The [mixture](Mixture.md) has a different coefficient of the interaction between the two kinetic contractions. Its order-$`x`$ amplitude from two rods to two signals vanishes. The log diagnostic in this channel then has zero predicted coefficient for that action, and the intensity ratio above does not apply. [Bridge](Bridge.md) gives a nonzero higher-order test there.

The [finite calculations](spectrum.txt) verify all ordered contact entries, and [Channels](Channels.md) tests the logarithmic behavior by reconstructing analytic responses from boundary data. Neither is an experimental observation.
