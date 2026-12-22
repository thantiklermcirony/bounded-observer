[All studies](../../ORDER.md) · [Original source](../../collection/Charge/Evidence.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# What the published calculations can tell us

[Guide](README.md) · [Charge test](Selection.md) · [Transcribed numbers](../../collection/Charge/gaps.py) · [Arithmetic](../../collection/Charge/gaps.txt)

## A separate test of the length change

The charge calculation showed that one common scattering phase acts on a zero-momentum level as an extra length $\lambda\mathcal E$, where $\mathcal E=E/m$ and all lengths are in units of $1/m$. A natural question is whether a small ring can even possess a real vacuum if $\lambda$ is large.

For this question make a **stronger assumption**. Use the full positive $T\bar T$ deformation of the reference continuum theory, with the same infinite-line vacuum subtraction fixed before deforming. The [finite-volume flow equation, Eq. 4](https://arxiv.org/pdf/1805.07386#page=2), at zero total momentum and in our units, is $`\partial_\lambda\mathcal E=\mathcal E\,\partial_\ell\mathcal E`$ with $\lambda=m^2\ell_{\rm dress}^2/2$ in that paper's convention. On the branch continued from the undeformed spectrum the characteristic equation is
$$
 \mathcal E_\lambda(\ell)=\mathcal E_0(\ell+\lambda\mathcal E_\lambda(\ell)).
$$
Here the energies are **individual levels**, vacuum included. Applying this equation directly to an energy difference would be incorrect.

Write $A(x)=-\mathcal E_{\mathrm{vac},0}(x)>0$. It is nonincreasing in $x$ when the two cycles of the reference periodic bosonic torus can be interchanged. Indeed, $A(x)$ is the limit of the log of the thermal trace per unit length in mass units. Each Boltzmann factor decreases with inverse temperature after setting infinite-line vacuum energy density to zero. Equivalently, subtract the finite-box ground energy in this trace and then use the vanishing ground energy per length in the infinite-line limit. The reference vacuum calculation uses this interchange in [Gromov, Kazakov and Vieira, §2](https://arxiv.org/pdf/0812.5091#page=8).

For a real solution with positive effective circumference $x$ at any target $\ell$, one needs
$$
 \ell=x+\lambda A(x).
$$
Take $\ell=1/8$, a size at which a finite mass gap has been reported for the spin model below. Use the [reference numerical vacuum energies, Table 1](https://arxiv.org/pdf/0812.5091#page=15), $A(0.1)=11.2733646$, $A(0.5)=1.74046938$ in mass units. If $x\le0.1$ then $\lambda\le\ell/A(0.1)$. Otherwise $`0.1<x\le\ell<0.5`$ and $\lambda\le(\ell-0.1)/A(0.5)$. Thus

```math
 \boxed{\lambda\le\max\{0.125/11.2733646,\ 0.025/1.74046938\}<0.01437 .}
```

Even replacing the two numerical inputs by the lower values 11.26 and 1.73 gives a ceiling of 0.01446. These are necessary conditions under the stated inputs. The numerical vacuum table carries no rigorous error enclosure here. Satisfying the bound does not guarantee that a real branch exists.

This test can be more restrictive than the [large-ring charge check](Selection.md). It applies to the specified full deformation. The earlier four-factor example is **not** the pure length deformation. A different vacuum convention, additional states, a modified short-distance law or a breakdown of the continuum interpretation can change the inference. A finite mass gap supplies evidence that the reference system exists at this size. It does not measure the absolute vacuum energy.

## Check against the independent lattice data

We compared the dimensionless gap $u=m_{\rm gap}(L)L$ at $\ell=m_\infty L$. The simulation source is [Hasenbusch and Horgan, Table 8](https://arxiv.org/pdf/hep-lat/9511004#page=19). The continuum finite-volume calculation is [Balog and Hegedűs, Table 4](https://arxiv.org/pdf/hep-th/0309009#page=26). The latter repeats the Monte Carlo numbers in a separate column. We count them once. Several entries occur twice in the original step-scaling table. We take the larger printed uncertainty at repeated central values.

| $\ell$ | Lattice estimate | Reference calculation | Lattice minus reference, in units of quoted lattice error |
|---:|---:|---:|---:|
| 1/8 | 0.863 ± 0.002 | 0.8648334 | −0.92 |
| 1/4 | 1.011 ± 0.003 | 1.0110649 | −0.02 |
| 1/2 | 1.228 ± 0.003 | 1.2255987 | +0.80 |
| 1 | 1.584 ± 0.004 | 1.5821717 | +0.46 |
| 2 | 2.309 ± 0.010 | 2.3087261 | +0.03 |
| 4 | 4.132 ± 0.010 | 4.0611160 | **+7.09** |

The last row is a material disagreement in the printed numbers. Its origin remains unresolved. The values are linked by scale-setting and extrapolation, and the comparison includes no full systematic error budget or covariance matrix. The last ratio should not be interpreted as an independent significance test. No row was removed to improve agreement.

These are calculations of a two-dimensional spin model, not observations of elementary particles in our universe. They check the scale and reference theory in a different sector. They do not measure the energies at charge 60 or 128, nor settle the high-density transfer assumption.
