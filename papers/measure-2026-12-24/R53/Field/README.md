# The omitted spatial waves cancel the distant signal

**R53 · Linear Einstein–fluid response on an expanding torus**  
[Guide](../README.md) · [Experiment](../Switch.md) · [Explore spatial resolution](index.html) · [Quadratic action](Action.md) · [Scalar algebra in Lean](Response.lean) · [Numerical replay](check.py) · [Results](results.txt)

The same pressure change that gives a nearly perfect remote message in the [single-clock experiment](../Switch.md) has a different leading response when the geometry can vary across space. In the model here, **keeping the spatial average recovers the offending phase coefficient exactly**. Including the local constraints and evolution cancels that coefficient everywhere beyond the sound cone. The cancellation has a reason. A material observer reads expansion at a given local density, and both the density and the spatial curvature contribute to that reading.

We use the classical linear scalar sector of Einstein gravity with one perfect fluid. We prescribe a small constitutive change with an advected spatial profile. This is a new model for the response during the middle window, with the same background and perturbing energy per volume as the shared-clock example. It assumes Einstein gravity, a continuum and the indicated pressure law. It does not extend the nonlinear finite apparatus calculation to all orders.

## 1. Material clock and free data

Use time and comoving length units $H_0^{-1}$, and density and pressure units $6K_g H_0^2$. Write $t$ for background proper time, a dot for $d/dt$, $y=\log b$, $v=b^3$. The background functions below include all contributions, including the constant vacuum. Treat the nonconstant material as one comoving fluid, an additional constitutive choice.
$$
 h=\dot y=1+2/v,\quad K=-h_y=6/v,\quad
 \rho=h^2,\quad p=-1+4/v^2,\quad
 w=\rho+p=2hK/3,\quad c_s^2=p_y/\rho_y=K/(3h).
$$
Thus $\dot h=-hK$, $\dot K=-3hK$, $vK=6$ and $`0<c_s^2=2/(v+2)<1`$. The background satisfies $\rho_y=-3w$.

Let $Y=\frac13\log(n_i/n)$ be a material clock formed from a conserved proper number density. Add $R(Y,\mathbf x)$ to $\rho(Y)$ at fixed $Y$ and hence $P=-R-R_Y/3$ to $p(Y)$. Here $\mathbf x$ labels a comoving element. Treat $R,P$ as first order and evaluate them at $y$ below. A sign multiplied by a smooth compact spatial profile is allowed. When this label is dormant it need not affect pressure or gravity. Start from zero scalar perturbations and zero rates before activation with $R=P=0$ there. No incoming scalar waves are imposed.

Choose comoving orthogonal coordinates to first order. With $\Delta$ the flat coordinate Laplacian, put
$$
 ds^2=-(1+2\phi)dt^2+
 b^2[(1+2\zeta)\delta_{ij}+2\partial_i\partial_j E]dx^i dx^j,\qquad
 Y=y+q,\quad q=\zeta+\Delta E/3 .
$$
The determinant gives the last identity for initially uniform particles per coordinate volume. Write $u=\dot q-h\phi$ for the perturbation of the expansion scalar divided by three. The perturbation at **equal material clock**, measured relative to $h(Y)$, is
$$
 L=u+Kq .
$$
A shift of time slicing changes $u$ by $-\dot h$ times the shift and $q$ by $-h$ times that shift, leaving $L$ unchanged.

## 2. Solve the constraints without instantaneous action

In these conventions the linear scalar equations include

```math
\begin{aligned}
 \delta\rho&=-3wq+R,& \delta p&=-3wc_s^2 q+P,\\
 w\phi&=-\delta p,&\dot\zeta&=h\phi,\\
 2hu-\frac{2\Delta\zeta}{3b^2}&=\delta\rho,&
 \ddot E+3h\dot E&=(\zeta+\phi)/b^2 .
\end{aligned}
```

They are the work law, Euler equation, momentum and Hamiltonian constraints and vanishing anisotropic stress. For comparison see [Malik and Wands, equations 8.16–8.17, 8.28 and 8.32–8.33](https://arxiv.org/pdf/0809.4944), with their spatial potential $\psi=-\zeta$, zero shift and vanishing velocity potential. Choose the spatially constant lapse convention to extend Euler to the mean. With the homogeneous expansion constraint and blank solution, the mean momentum relation is then consistent. The constant part of $E$ has no metric effect.

Introduce
$$
 F=\frac R{3w}=\frac R{2hK},\quad
 Q=q-F,\qquad \chi=\zeta-F,\qquad
 \dot F=KF-hP/w .
$$
The last equality follows from the work law and $\dot w=-(3h+K)w$. Put $D=\Delta/(3hb^2)$. Direct substitution gives
$$
 \boxed{\dot Q=D\zeta,\qquad \dot\chi=KQ,\qquad
 \zeta=\chi+F,\qquad L=KF+D\zeta .}
$$
At equal coordinate time $\delta\rho=-3wQ$ and $u=D\zeta-KQ$. Equivalently $\dot q=D\zeta+R/(2h)-hP/w$ and $\dot\zeta=Kq-hP/w$. The [Fourier replay](check.py) evolves these *unshifted* variables, called Q and Z in that file.

**Consistency check.** Differentiating $u$ gives
$$
 \dot u+3hu=\frac{\Delta(\zeta+\phi)}{3b^2}.
$$
Thus $u-\Delta\dot E/3$ decays as $b^{-3}$ and remains zero. Since $\dot q=\dot\zeta+u$, the volume determinant is preserved. One can obtain $E$ point by point from its evolution equation, with no spatial inverse Laplacian. Using Euler and the Hamiltonian constraint in the same identity gives the remaining trace equation
$$
 \dot u-\phi\dot h=-2hu-\tfrac12(\delta\rho+3\delta p)+\frac{\Delta\phi}{3b^2}.
$$
The work law ensures energy conservation. The perturbations are purely scalar, so no free vector or tensor data are needed at this order. This reconstruction also checks the mean mode. On a torus $\overline Q=\overline\chi=0$ from the shifted equations and blank data. Hence $\overline q=\overline\zeta=\overline F$, $\overline u=0$ and $\overline L=\overline R/(2h)$.

## 3. Why the distant effect vanishes exactly

Eliminate $Q$ to obtain one driven wave equation with speed $a=c_s/b$ in the chosen coordinates,
$$
 \boxed{\ddot\chi+3h\dot\chi-a^2\Delta\chi=a^2\Delta F.}
$$
For smooth data on the torus, Fourier modes give linear ordinary differential equations with smooth coefficients on any finite time interval. The homogeneous energy estimate below with the source term added and Cauchy–Schwarz gives bounded energy for each spatial derivative controlled by the differentiated source. Smooth spatial data thus give a smooth solution. The stated finite-regularity example also has enough derivatives for classical evaluation.

Fix a spacetime point outside the expanding support of the source. In its backward sound cone the equation is free. Integrate $(\dot\chi^2+a^2|\nabla\chi|^2)/2$ over the shrinking balls of radius $`\int_t^{t_*}a\,dt'`$. The surface contribution is nonpositive since

```math
 a^2\dot\chi\,\partial_n\chi\le \tfrac a2(\dot\chi^2+a^2|\nabla\chi|^2).
```

The volume terms are $-3h\dot\chi^2+a\dot a|\nabla\chi|^2\le0$. With blank initial conditions the energy stays zero. Lift locally to the periodic cover as needed. Thus $\chi=0$ there, so $Q$ and $L$ vanish at the receiver as well. The [Lean file](Response.lean) proves the flux inequality and scalar reductions. The integral argument is written here.

The argument gives a positive result too. In any patch where $F$ is spatially constant throughout that cone, $\Delta F=0$ there. The answer is precisely the homogeneous one for the **local** value, $L=KF=R/(2h)$, until a disturbance arrives from an edge. At launch $x_0=1/b_0$, even the entire remaining sound radius is bounded by

```math
 \int_0^{x_0}\frac{\sqrt 2\,x^{3/2}}{(1+2x^3)^{3/2}}\,dx
 \le\frac{2\sqrt 2}{5} x_0^{5/2}.
```

## 4. The same phase coefficient in the two descriptions

Use the middle pulse from the [finite model](../Switch.md), $z=(v-1+2\log v)/3$, $`1<z<2`$,

```math
 f=f(z-1),\quad f(s)=(2s-1)[4s(1-s)]^3,\qquad
 R_B=t_B\epsilon_B\,h^2 f S_B(\mathbf x)/2 .
```

Here $t_B=\pm1$, $\overline S_B=1$ and $\epsilon_B$ is small. Let $L_B$ denote the expansion response per unit $t_B\epsilon_B$. The receiver tests a proper energy gap $\mathcal A\epsilon_A v h^2 f$ in units of $H_0$ at its location, following the pulse as a function of its own $Y$. For a distributed receiver average the resulting phase with a fixed material profile $S_A$ of mean one. Take $\epsilon_A,\epsilon_B$ as independent small parameters. The question is the **mixed coefficient** at zero, with fixed $\mathcal A$.

The relative exponent of the amplitudes is minus the integral of this gap against $dY/(h+t_B\epsilon_B L_B)$ to first order in the source. The unperturbed contribution vanishes by reflection. Since $`dz=v h\,dy`$, the mixed term at a point is

```math
 d_{t_B}^{(2)}= t_B\mathcal A\epsilon_A\epsilon_B J/4,\qquad
 J(\mathbf x)=\int_1^2 4 f(z-1)\frac{L_B(z,\mathbf x)}{h(z)}\,dz .
```

In the mean, $L_{B,0}=h f/4$, exactly. Hence
$$
 J_0=m=\int_0^1 f^2ds=\frac{1024}{45045}.
$$
This gives precisely the term $t_B\mathcal A\epsilon_A\epsilon_B m/4$ from expanding the global square root. But for every receiver outside the sound cone $L_B=0$ and **$J=0$**. Therefore the other modes there sum to $-m$. This statement is about the whole spatial solution, not the accuracy of any truncated sum.

The [quadratic action](Action.md) gives the same response to a source variation. The [quantum calculation](Quantum.md) explains why a supported local interaction with this field has no remote channel and where quantum noise enters. No bound on the higher-order terms of nonlinear gravity at the large $\mathcal A$ of the bit test is inferred from the mixed derivative.

## 5. Reconstruct the missing response

For [the numerical illustration](index.html) take a slab on the same torus. Only one coordinate varies. It uses $S_B=(3003/128)(1-16x^2)^6$ for $|x|<1/4$, extended by zero and repeated every four. This profile is $C^5$ with mean one. It is a smooth-edged slab in place of the two sharp cubes. At launch the profiles have no active stress. Here the scalar front during the pulse travels about 0.050498 from the nearest edge and light travels about 0.080732.

| Location from center | Mean mode only | Sum through $n=\pm2048$ | Physical reading within the model |
|---|---:|---:|---|
| 0.26 | 0.0227328 | −0.00607264 | Outside slab, inside sound front |
| 0.28 | 0.0227328 | −0.00002474 | Inside sound front |
| 0.31 | 0.0227328 | $3.89\times10^{-14}$ | Exact zero, past the sound front |
| 2 | 0.0227328 | $-2.55\times10^{-15}$ | Exact zero at the antipode |

The [results](results.txt) show both time and spatial refinement. For example, keeping just the first 16 harmonics in both directions gives a spurious $-0.172$ at the antipode, larger in magnitude than the mean result. The very small residuals in the full table are numerical. $J$ is a phase coefficient, not a probability.

### Why finite global truncation cannot protect every observer

A finite Fourier reconstruction of this response on the periodic line is a trigonometric polynomial. If it vanished on an open arc it would vanish identically, since multiplication by a sufficiently large power of the circle variable yields an ordinary polynomial. Its nonzero constant Fourier coefficient $m$ precludes that. Every finite truncation preserving the mean therefore leaks **somewhere** on every open forbidden arc. Particular points can still be exact zeros.

More generally, if the linear response to all translates of the slab factored through a fixed finite-dimensional vector, these translates of $J$ would span a finite-dimensional space. Integration of a translate against each Fourier character projects out the corresponding harmonic, so only finitely many harmonics could be present. This contradicts the support result. The argument also applies to the derivative of a differentiable finite-dimensional summary and differentiable readout with the postulated linearization. It concerns exact reconstruction for continuously many locations. It leaves room for finite accuracy, finite graphs and localized observers who never need to reconstruct the entire response.

In the model the missing information is a field. The mean is correct as an average, yet incorrect as a substitute for what every observer can read.
