# The farthest regular endpoint of Painlevé I

**Daniel John Murray · The Bounded Observer · R220 · Analytical draft for independent review**

[Guide](README.md) · [Reference design](Sharp.md) · [Rational certificate](Certificate.md)

The optimal reference problem has a second interpretation that can be checked without accepting any quantum assumptions. Take all real classical solutions of

$$
 w''=6w^2+z
$$

defined on a whole interval $(-\infty,z_0)$. This is the standard first Painlevé equation. [NIST DLMF, equation 32.2.1](https://dlmf.nist.gov/32.2.E1) How far right can any such interval reach?

### Result

The greatest possible endpoint is

```math
 z_*=\frac54\left(\frac{J_0}{6}\right)^{1/5},\qquad
 3.00016<z_*<3.00020 . \tag{10}
```

A unique solution reaches that endpoint from the left. It diverges there with $`w(z)\sim1/(z_*-z)^2`$. Here $J_0$ is the minimum of the second-order Fisher-type functional on the nonnegative half-line with unit mean, defined by testing across the boundary in [Sharp](Sharp.md). The higher-derivative information functional has a prior literature. [Bobkov, Fisher-type information involving higher order derivatives](https://arxiv.org/abs/2412.10200) The interval in (10) follows from a [rational certificate](Certificate.md) together with the argument below. Related work by Joshi and Kitaev examines real Dirichlet problems in the reflected variable on nonpositive segments. [Joshi and Kitaev](https://www.maths.usyd.edu.au/u/pubs/publist/preprints/2003/joshi-4.pdf) We have not established priority for this extremal problem or its solution.

This problem concerns regularity on an entire half-line. No particular named solution or initial value has been chosen. The number is dimensionless and refers to this normalization of the differential equation.

## 1 · A unique minimizing density with no interior zeros

We recall that $J_0$ is attained, and can be approached by mean-one compact densities supported strictly above zero, by section 3 of [Sharp](Sharp.md). For any law $\nu$ of finite $I$, optimization over scalar multiples of a test gives

```math
 \left|\int \psi''\,d\nu\right|\le\sqrt{I(\nu)}\|\psi\|_{L^2(\nu)} .
```

Thus $\nu''=g\nu$ as distributions with $`\int g^2\,d\nu=I(\nu)`$ by Hilbert space representation and density of smooth tests. The right-hand side is a finite signed measure. Locally integrating twice against the kernel $`(x-t)_+`$ shows that $\nu$ is a continuous density $f$ up to an affine term, also a density locally. Now $`g\nu=gf\,dx`$ is integrable. Therefore $f$ is continuously differentiable with locally absolutely continuous derivative and $f''=gf$ almost everywhere. Its extension by zero on the negative axis satisfies $f(0)=f'(0)=0$. We use $g=f''/f$ wherever $f>0$.

For a minimizer $f$ mix in any smooth unit-mean half-line density $h$ positive on $(0,\infty)$ with finite information, for instance a normalized $x^6 e^{-7x}$ on $x>0$. Write $g_h=h''/h$ and $f_t=(1-t)f+th$. Pointwise completion of squares gives

```math
 (1-t)I(f)+tI(h)-I(f_t)=t(1-t)
 \int_{\{f>0\}}\frac{fh}{f_t}(g-g_h)^2dx.
```

The left side is at most $t(I(h)-J_0)$. Divide by $t$ and take the lower limit by Fatou. On any compact interval strictly inside the positive half-line, $g$ is square integrable on the positivity set because $h$ is bounded below there. Extend $g$ by zero elsewhere. A zero of $f$ at a positive point would give zero derivative by nonnegativity. The equation $f''=gf$ with locally integrable coefficient has a unique solution for these zero data, by the integral equation and Gronwall. This would make $f$ identically zero. Thus $f>0$ on $(0,\infty)$.

If two minimizers existed, their mixture would also minimize, forcing equality in the square identity and identical $g$ almost everywhere. Their Wronskian is constant and vanishes at zero. Positivity and normalization give identical densities.

## 2 · The minimizing density produces a regular solution

For a compactly supported smooth variation $\psi$ in the positive half-line write $M=\int\psi$ and $D=\int x\psi$. The variation $f+t\psi$ stays nonnegative for small signed $t$. After normalizing and rescaling to unit mean, its information is

```math
 \frac{(1+tD)^4}{(1+tM)^5}
 \int\frac{(f''+t\psi'')^2}{f+t\psi}\,dx .
```

Differentiate at zero. The denominator is bounded below on the varying support and the local derivatives are square integrable. Stationarity gives

$$
 \int(2g\psi''-g^2\psi)=J_0\int(5-4x)\psi,
 \qquad 2g''-g^2=J_0(5-4x). \tag{11}
$$

The equation holds first in distributions. Since $g^2$ is locally integrable in the interior, two integrations and then substitution give a smooth representative. Put $c=(J_0/6)^{1/5}$, $z=c(5/4-x)$ and $g(x)=12c^2w(z)$. Equation (11) becomes $w''=6w^2+z$ throughout $z<5c/4$. This proves attainability of the proposed endpoint.

At zero, $g$ cannot stay bounded, or the zero Cauchy data for $f$ would again be impossible. Equation (11) makes $g$ strictly convex near zero. Its tangent lines bound it below, hence $g\to+\infty$ with $g'<0$ near zero. Multiplying by $g'$ and integrating over a short interval using monotonicity gives $(g')^2=g^3/3+O(g)$ since the forcing is bounded. Therefore $(g^{-1/2})'\to1/\sqrt{12}$ and $g\sim12/x^2$. Rescaling proves the claimed divergence.

## 3 · No real solution extends farther

Conversely, suppose any real solution is regular for every $`z<z_0`$, with $z_0>0$. Set $c=4z_0/5$, $J=6c^5$ and $G(x)=12c^2w(c(5/4-x))$. This gives $2G''-G^2=J(5-4x)$ on $x>0$. For any mean-one trial density $q$ with compact support strictly inside that half-line and finite information,

```math
 I(q)-J=\int_{\{q>0\}}q\left(\frac{q''}{q}-G\right)^2dx \ge0 .
```

In fact the cross term integrates by parts twice using $q''$ in distributions, and $\int(5-4x)q=1$. The approximations in Sharp give $J\le J_0$, proving the opposite direction in (10). No tail estimates on a Painlevé solution have been assumed.

If $`z_0=z_*`$ take compact trials $q_i$ with information tending to $J_0$ and weak limit the minimizer $f$. Such trials follow from the approximation construction. The last square integral tends to zero. For every compact test in the positive interior,

```math
 \left|\int(\psi''-G\psi)q_i\right|
 \le \|\psi\|_\infty\sqrt{I(q_i)-J_0}\to0 .
```

Taking weak limits gives $f''=Gf$ there. Since $f>0$, $G=g$, proving uniqueness of the extremal solution.

## Why this is useful

The equation and the reference problem bound one another in both directions. A regular solution reaching beyond the certified interval would invalidate at least one step in these arguments. An improvement in the endpoint estimate immediately constrains the best reference design. Neither argument uses a physical experiment to infer a new constant of nature. The link to a quantum observer requires the additional assumptions, scaling limit and readout permissions in [Sharp](Sharp.md).
