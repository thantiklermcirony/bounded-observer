# Can three readings inside a finite region rule out flat space?

**R56 · A local curvature test from the momentum constraint**  
[Whole-slice calculation](README.md) · [Radial example](local.py) · [Numbers](local.txt) · [Lean inequalities](Local.lean) · [Compiler log](Local-log.txt)

**Yes, conditionally.** A sufficiently large correlation between a weighted expansion reading and a known spatial pattern forces negative spatial Ricci curvature in some direction somewhere within the pattern. This conclusion does not require a constant-curvature assumption, a whole-universe average or information outside the chosen region.

The argument uses a spatial metric and derivatives, three-dimensional geometry, a simultaneous slicing and a known or bounded momentum constraint. A measured expansion history alone cannot supply those. No astronomical observations have been used.

## 1. Three numbers

Take a smooth test function $\phi$ of compact support inside a measured patch $\Omega$. The function and its derivatives vanish near the patch boundary. On one proper-time slice obtain three integrals with the same volume measure,

```math
 Y=\int_\Omega(\Delta\phi)^2,\qquad B=\int_\Omega h\,\Delta\phi,\qquad
 S=\int_\Omega\|\sigma\|^2 .
```

Here $h$ is one third of the trace of the expansion tensor and $\sigma$ its trace-free part. The sign convention is $`\Delta=\mathrm{div}\,\nabla`$. A uniform offset in $h$ drops out since the integral of a compact Laplacian vanishes. $S$ is the full squared tensor norm. Take $Y,S>0$.

With the [zero-flux momentum constraint](https://arxiv.org/pdf/gr-qc/9906015#page=4) the sufficient test is
$$
 \boxed{\mathcal T=\frac{6B^2}{Y S}>1 .}
$$
A score at or below one does not confirm spatial flatness. The statistic loses power when there is shear unrelated to the chosen spatial pattern. Negative Ricci curvature somewhere does not imply negative scalar curvature everywhere, a particular topology, or a globally hyperbolic spatial metric.

## 2. Why the test works

Allow $`\mathrm{div}\,\sigma=2\nabla h+j`$. Define $I=\int_\Omega\mathrm{Ric}(\nabla\phi,\nabla\phi)$, $Z=\int_\Omega|\nabla\phi|^2$, and $q=-\int_\Omega j\cdot\nabla\phi$. If $j$ is not known to vanish, the method needs an independent bound $|q|\le d$.

Put $A=\nabla^2\phi-g\Delta\phi/3$. Integration by parts gives

```math
 \int_\Omega \sigma:A=2B+q,\qquad
 \int_\Omega\|A\|^2=\tfrac23Y-I.
```

The second identity follows by integrating the divergence of the Hessian, $\nabla\Delta\phi+\mathrm{Ric}(\nabla\phi,\cdot)$, against $-\nabla\phi$ and subtracting the trace square. There is no boundary term. Cauchy–Schwarz gives the exact implication

```math
 (2B+q)^2\le S(2Y/3-I),\qquad
 I\le\frac23Y-\frac{(\max\{2|B|-d,0\})^2}{S}.
```

If the upper bound is negative, its ratio to $Z$ bounds the minimum directional Ricci curvature from above. In particular the zero-residual test follows. With errors use lower bounds on $|B|$ and upper bounds on $Y,S,d$. Demand $`2|B|_{\rm low}>d_{\rm high}`$ and

```math
 3(2|B|_{\rm low}-d_{\rm high})^2>2Y_{\rm high} S_{\rm high}.
```

The mathematical method has established precedents. See [De Lellis and Topping, Almost-Schur lemma](https://arxiv.org/abs/1003.3527) and [Xu Cheng, theorem 1.7 and its proof](https://arxiv.org/pdf/1208.2152#page=5). On a closed connected nonnegatively Ricci-curved slice the latter, with tensor $\Theta$, dimension three and divergence coefficient one, gives the integrated variance bound directly. Here we keep the Ricci integral, choose a test with finite support instead of solving for a potential on the complete slice, and include flux uncertainty. We make no priority claim.


## 3. An example that attains the bound

On a space of constant sectional curvature $K$, set
$$
 \sigma=A,\qquad h=H+(\Delta\phi+3K\phi)/3
$$
for a uniform positive $H$. The spatial Ricci tensor is $2K g$, so the divergence identity gives $`\mathrm{div}\,\sigma=2\nabla h`$. Integrating once gives
$$
 I=2KZ,\qquad S=\tfrac23(Y-3KZ),\qquad
 B=(Y-3KZ)/3,\qquad \mathcal T=1-3KZ/Y
$$
when $S>0$. Cauchy–Schwarz is an equality because the two tensors coincide. The Hamiltonian constraint defines the dust density through $`8\pi G\rho=3h^2+3K-\|\sigma\|^2/2-\Lambda`$. For this bounded perturbation take $H$ sufficiently large to keep the density positive, with $\Lambda$ fixed, for example zero. This constructs initial data. The argument makes no assumption that the curvature stays constant as the data evolve.

Take $K=-1$ in curvature-radius units. For radial distance $r$ in the metric $`dr^2+\sinh^2 r\,d\Omega_2^2`$ choose

```math
 w(r)=r(1-r^2/R^2)_+^8,\qquad
 \phi(r)=w(r)/\sinh r .
```

Use the limiting value one at the centre. The function is smooth at the centre and $C^7$ at $R$, more than sufficient for the integrations. Choose the measured patch a little larger than the ball. For $r>0$, $\Delta\phi=(w''-w)/\sinh r$. Integration over the sphere gives the volume factor $4\pi\sinh^2 r$. Since $w(0)=w(R)=0$, integration by parts gives two polynomial integrals,

```math
 \frac{Y}{4\pi}=\int_0^R(w''-w)^2\,dr,\qquad
 \frac{Z}{4\pi}=\int_0^R((w')^2+w^2)\,dr .
```

The [rational calculation](local.py) at $R=8$ gives $\mathcal T=57607/19335\approx 2.97942$. With independent intervals of **±25% of each reported aggregate** $Y,S,B$, plus $d\le0.01(2|B_{\rm reported}|)$, the conservative test still excludes nonnegative Ricci curvature throughout the patch. At 26% it passes and at 27% it is inconclusive. These percentages apply to integrals, with no claim about errors on pixels or individual sources.

Size matters. For $R=1$ the same profile has a score of only 1.06688. Even with zero residual the symmetric relative tolerance is about 1.61%. The [output](local.txt) gives five radii. The large margin occurs for a region extending across several curvature radii. These are deliberately constructed data with a known answer.

## 4. Where the measurement problem begins

A real test would have to reconstruct spatial distances, rates and shear on a common slice, bound the projected momentum term and propagate their errors through the integrals. Fixing a spatially flat metric in the reconstruction could preclude the result by assumption. Light arriving today samples different emission times. Turning that information into simultaneous measurements requires a further model and a check for bias. No such reconstruction or observational detection is claimed here.

The [Lean file](Local.lean) verifies the algebraic implications after the geometric inequalities have been supplied. The integrations and the initial-data construction above remain analytic arguments.
