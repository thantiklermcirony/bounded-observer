# What supplies the loss in the photon test?

[Sky constraints](Sky.md) · [Direct numerical check](width.py) · [Output](width.txt)

The kinematic bound in [Sky](Sky.md) requires a decay rate. A dispersion relation alone cannot give it. Here is a concrete gauge-invariant tree-level completion with the very same tilt and spatial coefficients. The choice of vertex is a physical assumption. In particular, using deformed electron energies with an unchanged spatial current could violate the Ward identity.

## 1 · Choose the charged equation

Use standard photon units and a preferred laboratory chart. For a frequency label $p=(E,\mathbf p)$ define

$$
 Cp=(E-d\cdot\mathbf p,S\mathbf p),\qquad S=(B+dd^T)^{1/2},\qquad J=\det S>0 .
$$

Use the positive square root. Then $(Cp)^2=g_e(p,p)$ in signature $(+---)$. Take the standard Maxwell action and one Dirac field with inverse propagator $`\not\!{Cp}-m`$. Couple by the covariant derivative in that same operator, so a photon with polarization covector $\epsilon$ has vertex $`e\not\!{C\epsilon}`$. Frequency and spatial labels here use the same sign convention on potentials and momenta. The time coefficient is the usual one. For a positive-energy electron the spinor measure uses $\tilde E=E-d\cdot\mathbf p=\sqrt{m^2+|S\mathbf p|^2}$. The positron has the same positive dispersion. This is a restricted constant-coefficient theory with no spin-dependent terms. For comparison see [Hohensee et al., photon decay appendix](https://arxiv.org/pdf/0809.3442) and [their isotropic rate](https://arxiv.org/pdf/0904.2031#page=3).

Let $k=E(1,n)$ be the photon, $\epsilon=(0,a)$ with $a\cdot n=0$ and $|a|=1$, $K=Ck$, $s=K^2=E^2 q(n)$. Put $A=C\epsilon$. With $P,Q$ the transformed final momenta, $K=P+Q$. Replacing $A$ by $K$ in $`\bar u(P)\not\!A v(Q)`$ gives zero by the two free Dirac equations. A complex polarization uses the conjugate polarization on the second leg of the squared matrix element.

## 2 · The width

In changing integration variables each final three-momentum brings $1/J$. The four-dimensional delta function brings $J$. The energy shift cancels by spatial momentum conservation. The external photon normalization remains $1/(2E)$ in lab units. The final measure is thus the usual invariant two-body measure for $P,Q$ divided by $J$. Assume $s>4m^2$, and put $v=\sqrt{1-4m^2/s}$. The integral of this usual measure is $v/(8\pi)$, from integrating the radial energy delta in the rest frame of $K$.

The spin trace without the charge factor is

$$
 4[P^\mu Q^\nu+Q^\mu P^\nu-(P\cdot Q+m^2)\eta^{\mu\nu}].
$$

In the transformed rest frame the time components vanish, and the spatial average of the trace is $\tfrac43(s+2m^2)I$ since $\langle P_i P_j\rangle=(s/4-m^2)\delta_{ij}/3$. This is a change of variables inside the pair integral, with no assumption that the original photon theory shares the charged cone. Contracting with $A$, the integrated result is $`v(1+2m^2/s)(|A\cdot K|^2-s A^*\cdot A)/(6\pi)`$. Thus with $\alpha=e^2/(4\pi)$, for each incident polarization,

```math
 \boxed{\frac{\Gamma_a}{E}
 =\frac{\alpha}{3J}v(1+2m^2/s)
 \left[q(n)\,a^*Ba+|a\cdot(d+Bn)|^2\right].}
```

Below threshold the rate is zero. The rate at threshold vanishes by phase space. For $B=b^2 I,d=0$, the bracket is $(1-b^2)b^2$, yielding the expected leading isotropic dependence as $b$ tends to one. The polarization correction is the square of a mixed front reading in [Sky](Sky.md). It cannot cancel the positive first term.

## 3 · Does either polarization escape?

At tree level the answer in this theory is no wherever the channel has open phase space. Using $`\sqrt{1-z}\,(1+z/2)\ge1-z`$ on $0\le z\le1$ gives

```math
\Gamma_a/E\ge\kappa[q(n)-4m^2/E^2]_+,\qquad
\kappa=\frac{\alpha\,\lambda_{\min}(B)}{3J}.
```

This supplies the rate hypothesis in [Sky §6](Sky.md) to leading order in this model. For a deliberately loose independent parameter box $\tfrac12 I\le B\le2I$ and $|d|\le1$, $J\le3^{3/2}$ gives $\kappa\ge\alpha/(18\sqrt3)$. For scale take $\alpha=1/137$. This is orders of magnitude above the illustrative $10^{-20}$ response needed there. The loose parameter box is an assumption, so this estimate does not use the answer of the six-source fit as its own input.

For a concrete challenge take the maximizing six-row model in [Sky](Sky.md). Its effective threshold towards M87 is about 8.06 TeV. At even 10 TeV the conservative rate in the parameter box predicts a microscopic attenuation distance on astronomical scales. [The code](width.py) calculates it and independently integrates the spin trace over the pair directions for complex and real polarization tests. [LHAASO reports a spectrum reaching roughly 20 TeV](https://arxiv.org/pdf/2410.15353#page=8), making M87 relevant to testing this **particular extremizer**. A reported bin energy is not a confidence bound on a sharp cutoff. The extremum changes if the data set changes. This comparison makes no claim of an independently preregistered prediction.

The stated inequality is for the **tree contribution**. It gives no all-orders lower bound in a general interacting theory. Independent propagation effects, additional species, vertex corrections, helicity dependence or a change of detector physics can alter the inference. In particular using spectral summaries from published photon models does not substitute for refitting the underlying response and likelihood. The angular bound assumes a global order of the two cones, independently of the decay calculation.
