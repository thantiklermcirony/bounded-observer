# What the edge of the switch costs

[R60 work estimate](../Work.md) · [Collection geometry](../Collect/README.md) · [Numerical checks](check.py) · [Transcript](results.txt) · [Lean identities](Switch.lean) · [Axiom log](Lean-log.txt)

**For the specific widened switch below, two different calculations give $E_h\simeq1590.61709$** in the model's units. This is the flat energy of the first variation from a single constant unit input. The late weak-angle cost of the switch in the loop case is therefore approximately $`1590.61709\,g^2 C_P`$ for this shape, conditional on the analytic estimates in Work. It excludes the later receiver, the cost of driving the switch, and gravity sourced by the read.

In a separate central one-dimensional calculation a uniform rotation deposits zero energy. A spatially bounded rotation leaves energy at the transitions. The ratio of the simulated energy to the weak-angle prediction reaches 0.999971 at angle $1/32$. The calculation at $\pi/2$ instead gives about 0.947. These are checks on a finite-angle evolution in one dimension. Only the linear response below is computed in all three spatial dimensions.

## Exact profiles used

Write $L(u)=0$ for $u\le0$, $L(u)=1$ for $u\ge1$ and

```math
 L(u)=\frac{e^{-1/u}}{e^{-1/u}+e^{-1/(1-u)}}\quad(0<u<1).
```

With $(x,y,z)=(X_1,X_2,X_3)$ use the [collection switch](../Collect/README.md),
$$
 c(x)=L(5-|x|),\quad h_2(y)=\mathrm{sgn}(y)
 L\left(\frac{0.8-\big||y|-2\big|}{0.1}\right),\quad
 h=c(x)h_2(y)c(z).
$$
The pulse $p$ is the unit-integral normalization of $\exp[-1/(1-u^2)]$ for $|u|<1$, zero otherwise, where $u=(s+0.0625)/0.0575$. Its support is $[-0.120,-0.005]$. It is even around the center. The two transmitting unit cubes lie inside opposite plateaus. The switch extends farther in $x,z$ than the original two-cube example.

## First calculation, periodic spatial modes

For the retarded solution of $W_{ss}-\Delta W=p'h$, the final energy follows from the oscillator solution and integration by parts. In a periodic box with sides $(12,8,12)$ and volume $V$, let $h_k=V^{-1}\int h(X)e^{-ik\cdot X}d^3X$ at angular wave numbers $k_j=2\pi n_j/L_j$. Then
$$
 E_h=\frac V2\sum_k |k|^2 |h_k|^2 |\widehat p(|k|)|^2 .
$$
The continuum periodic answer equals the isolated answer. At final time the affected region extends by at most 0.120 beyond the support of $h$, leaving at least 0.88 to any face. The numerical calculation approximates these Fourier coefficients on grids. It folds each real transform with multiplicity two except the constant and Nyquist bins. The three spatial factors separate. Grouping $n_x^2+n_z^2$ avoids allocating the full three-dimensional array.

The time transform uses Gauss–Legendre quadrature on the centered pulse. Its phase from the center drops out. Four-point cubic interpolation in $|k|$ uses the surrounding nodes with offsets $-1,0,1,2$ from the lower bracket. For ideal arithmetic the fourth derivative of the normalized cosine quadrature is bounded by $0.0575^4$, so interpolation alone costs at most $`9(0.0575\,\Delta k)^4/(16\cdot24)`$ in amplitude. The printed discarded bound is the discrete static energy in omitted $c$ bins, an upper estimate on the corresponding filtered energy since the exact pulse transform has modulus at most one. The four runs remove bins of folded squared coefficient below $10^{-16},10^{-18},10^{-19},10^{-20}$ respectively. No $y$ bins are removed.

Independent physical-space quadrature gives $`\|\nabla h\|_2^2/2\simeq2629.46175`$. The switch leaves about 60.49% of that static upper estimate.

## Second calculation, spatial correlations on the line and sphere

This calculation uses no spatial Fourier transform. Put
$$
 r(d)=\int p(s)p(s+d)ds,\qquad
 C(X)=\int\nabla h(Z)\cdot\nabla h(Z+X)d^3Z,\qquad
 \bar C(d)=\frac1{4\pi}\int_{S^2}C(dn)d\Omega.
$$
Then

```math
 E_h=-\int_0^{0.115} d\,r'(d)\bar C(d)\,dd .
```

Indeed the spherical average of a Fourier phase is $\sin(|k|d)/(|k|d)$. Differentiating $d$ times this average produces $\cos(|k|d)$. Integrate by parts and use the even autocorrelation of the pulse, whose transform is $|\widehat p|^2$. As a normalization check $`-\int_0^{0.115} d\,r'(d)\,dd=1/2`$.

For each factor $f=c,h_2$, tabulate the integrals of $f(v)f(v+d)$ and $f'(v)f'(v+d)$. The former equals $`\|f\|_2^2-\|f(\cdot+d)-f\|_2^2/2`$. Over this lag range distinct ramps do not overlap in either difference or derivative products. Each gradient term uses one derivative correlation and two ordinary correlations. The code averages the sum over the first octant by symmetry, using Gauss–Legendre quadrature in the polar cosine and azimuth. Refinement from orders 48 to 128 gives the [reported agreement](results.txt). Agreement is a numerical check, without a rigorous continuum error enclosure.

## Finite rotation on the central line

For all causal inputs to $x=z=0$ over the pulse, $c=1$. Write $F=M+iB$, $Z=(\partial_s-i\theta p h_2)F$. Start from $F=1$, $Z=0$. The full flat equation gives
$$
 F_s=Z+i\theta p h_2 F,\qquad Z_s=F_{yy}+i\theta p h_2 Z .
$$
The integrator applies a local half rotation to **both** variables, an exact free Fourier wave step, and the remaining half rotation, with the pulse sampled at the midpoint. The free step on a Fourier mode of frequency $k$ is
$$
 (F,Z)\mapsto
 \left(\cos(kd)F+\frac{\sin(kd)}k Z,\ -k\sin(kd)F+\cos(kd)Z\right)
$$
for step $d$, including the continuous zero-frequency value. At pulse exit $Z=F_s$, and the remaining free interval conserves energy. On the central cube projections the continuum final state is exactly $(e^{\pm i\theta},0)$ by finite propagation. Both signs are checked. A homogeneous gate has zero final energy.

The one-dimensional reference energy per transverse area is $`E_{1d}=\|p*h_2'\|_2^2/2\simeq19.41297888`$, computed by direct quadrature over four separated ramps and independently by Fourier summation. The angle sweep uses 2048 cells and 512 time steps. The separate full-exchange refinement doubles both. This line test does not include the energy in the transverse edges.

## Reproduction and formal scope

Run `python -B check.py` with assertions enabled. The recorded run used Python 3.12.14 and NumPy 2.3.5, setting `OPENBLAS_NUM_THREADS=1` before import. The transcript rounds numerical diagnostics.

The [21 Lean theorems](Switch.lean) include the normalized scalar work limit with error terms, the finite loop limit and winding divergence, the gain–noise product and a lower bound, uniform rotation and spatial derivative identities, the plateau jump, and the scalar two-by-two vacuum block cancellation. They take the field and geometric estimates as inputs. The PDE comparison, infinite-dimensional operator estimates, quadratures and finite evolution are outside that formalization. The [log](Lean-log.txt) records Lean 4.37.0-rc2 with warnings as errors and printed axiom dependencies.
