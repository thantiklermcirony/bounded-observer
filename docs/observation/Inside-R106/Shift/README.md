[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R106/Shift/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# Can the same electric energy avoid marking the path?

[R106](../README.md) · [Six-pair comparison](../Finite/README.md) · [Inverse theorem](../Inverse/README.md) · [Check](../../../../papers/observation-2026-12-24/Inside-R106/Shift/check.py) · [Output](../../../../papers/observation-2026-12-24/Inside-R106/Shift/results.txt)

**Yes in a spatially uniform sector.** The electromagnetic kinetic coefficient is only one way to change stored energy. A polarization that shifts electric displacement gives the same homogeneous phase Hamiltonian while leaving every nonzero Maxwell mode free in the specified reduction. The price is material structure and control of the flux sector. A change of variables in the original model could not produce this difference in other channels.

## 1. Write down a local interaction

Use signature $(-,+,+,+)$ on a unit comoving torus, scale factor $a$, conformal time $\eta$, and the ordinary Einstein and Maxwell actions. Retain three independent Abelian fields with strengths $\mathcal F^I=dA^I$, $I=1,2,3$. Use a dust current density $J^\mu$ with comoving labels $X^I$ of unit period. These name the flow lines. Include $`\int J^\mu\sum_I B_I\partial_\mu X^I\,d^4x`$ in the current action. The $B_I$ enforce advection. For the current formulation see [Brown](https://arxiv.org/abs/gr-qc/9304026). The new interaction makes these particular material coordinates physical. Arbitrary relabelling of the axes need not preserve it.

Let $s$ be the scalar and $z$ a unit complex selector carried by the current. Choose the orientation $d\eta\wedge dx^1\wedge dx^2\wedge dx^3$ and add

```math
S_{\rm pol}=\sum_{(IJK)\ {\rm cyclic}}\int
\Theta(s,z)\,\mathcal F^I\wedge dX^J\wedge dX^K .
```

No metric is used in this term. It is gauge invariant as written. Constant $\Theta$ gives a local total derivative. During switching it instead supplies a conserved polarization current, because the three-form $d\Theta\wedge dX^J\wedge dX^K$ is closed.

To specify the other terms precisely, take the matter density

```math
-\tfrac14\sqrt{-g}\,(\partial s)^2
+J^\mu\left[\partial_\mu\alpha+P_m\partial_\mu Q_m+B_I\partial_\mu X^I
+\tfrac i2(z^\dagger\partial_\mu z-\partial_\mu z^\dagger z)
-z^\dagger R(s)z\,\partial_\mu s\right]
-|J|\, m_{\rm eff},
```

where $|J|=\sqrt{-g_{\mu\nu}J^\mu J^\nu}$ and $m_{\rm eff}=z^\dagger M(s) z$. Here the rest energy is in units of a fixed material action. If an explicit oscillator is wanted multiply $m_{\rm eff}$ by $(P_m^2+Q_m^2)/2$ and use initial action one. In the first convention the internal pair $P_m,Q_m$ can be held constant. The norm constraint on $z$ has the usual multiplier. The matrices $M,R$ are defined in [Finite](../Finite/README.md). With $J^0=1,J^i=0$ the scalar kinetic energy is $(P+z^\dagger Rz)^2/V$ and the rest energy is $z^\dagger Mz$.

Take $X^I=x^I$, $B_I=0$, homogeneous $s,z$, and electric fields with spatial potentials $`A^I=A_I(\eta)\,dx^I`$. The label variation of the new term vanishes since $d\Theta$ and $\mathcal F^I$ each contain $d\eta$. The label equations and spatial current equations therefore hold with the stated initial data. The temporal current equation fixes the homogeneous potential $\alpha$. The isotropic electric stress follows by summing three equal orthogonal electric fields, each with one longitudinal tension and two transverse pressures of the same magnitude. The new term has zero direct metric variation. Scalar and selector work arise through the changes of electric field.

## 2. Match the source including its derivatives

Each homogeneous Maxwell Lagrangian in conformal time is
$$
\mathcal L_I=\tfrac12(A_I')^2+\Theta A_I',\qquad
D_I=A_I'+\Theta,\qquad \mathcal H_I=(D_I-\Theta)^2/2 .
$$
Gauss' law holds and the three canonical displacements are constant. Choose $D_I=D_0>0$, $3D_0^2/2=q^{1/3}$. For $b=z^\dagger b_{2/3}(s)z$ with unit baseline define
$$
\Theta=D_0(1-\sqrt b).
$$
Then
$$
\sum_I\mathcal H_I=q^{1/3} b,\qquad
d\sum_I\mathcal H_I=-3(D_0-\Theta)d\Theta=q^{1/3}db
$$
at fixed flux. Thus the proper energy $\sum_I\mathcal H_I/a$ and its variation agree with the switched electric term of the kinetic model. The pressure in either construction is one third of the electric energy density. The unmodified Maxwell principal part on a specified material background keeps the metric light speed. No general claim about the coupled matter characteristics is needed.

This choice solves for a coupling given the target energy. Its square root, three directions, homogeneous labels, flux normalization and synchronization are inputs. It does not explain their selection.

## 3. Why the nonzero modes give a different answer

For homogeneous $\Theta$ and the chosen labels the integral of the new term over a spatial slice is just $`\Theta\sum_I\int\mathcal F^I_{0I}\,d^3x`$. Spatial gradients integrate to zero. Every nonconstant Fourier harmonic disappears. Equivalently the Maxwell Hamiltonian contains the squared displacement relative to a uniform vector. The cross term with any mean-zero transverse displacement integrates to zero. Only the uniform component is shifted. All nonzero modes retain exactly the ordinary free quadratic Hamiltonian in this sector, at every switching rate.

A sharp flux can be normalized. For example use a gauge holonomy with period $2\pi/D_0$ and eigenfunction proportional to $e^{iD_0 A_I}$, with other fluxes integer multiples of $D_0$. A fixed smaller unit works if $D_0$ is an allowed multiple. The sector and normalization are chosen. Quantize the selector by taking $\Theta(s)=D_0(I-b_{2/3}(s)^{1/2})$ through the positive matrix square root, restrict to the fixed flux, form the Hamiltonian, **then** compress. The copy gate acts with $b=I$. In this order, [Finite](../Finite/README.md) gives the free-oscillator control exactly in the retained mode sector. The sector quantization is an extra prescription. A classical average over selectors would give a different joint theory.

## 4. Two ways this protection can fail

1. With common flux error $\epsilon$, conformal energy gains $3D_0\epsilon\sqrt b+3\epsilon^2/2$. Two flux values can therefore store different relative phases. For an equal mixture or coherent superposition of offsets $\pm\epsilon$ and a subsequent trace over flux, the residual visibility factor is

```math
\left|\cos\left(3D_0\epsilon\int(\sqrt{b_0}-\sqrt{b_1})\,d\eta\right)\right|.
```

This assumes prescribed pulse timing. Even the spatially uniform degree of freedom may matter.

2. A material cell operated for a finite time has edges in space as well. A varying polarization drives waves and adds a longitudinal constraint field. [Patch](../Patch/README.md) calculates exactly which local prescribed controls can return the Maxwell field to the same state, and what information such a return excludes.

The construction establishes a choice between two field completions with identical homogeneous electric costs. Matter fluctuations, preparation of the sharp flux, communication of a control across a slice, spatial gravity constraints and a quantized controller that pays for the switching remain outside this equivalence.
