[All studies](../../ORDER.md) · [Original source](../../collection/Clock-Sky/Sky.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# From an expanding universe to a two-clock response

**[D] Conditional reconstruction in a homogeneous model · 21 December 2026**  
[Guide](README.md) · [Clock compatibility](Quarter.md) · [A working memory](Device.md) · [Data calculation](Evidence.md) · [Countermodel computation](../../collection/Clock-Sky/cross.py)

One clock can respond to the load borne by another. A telescope can measure how quickly the universe expanded at different redshifts. Could these two observations constrain the same mathematical function? Here is one setting in which the answer is yes, and a second in which a complete expansion history cannot answer the clock question.

## 1. A shared dynamics, with its cost exposed

Assume a homogeneous expanding volume $V>0$, log volume $`\alpha=\log(V/V_*)`$, conjugate momentum $p_\alpha$, lapse $N$, and **one** density variable $\rho$ to which all apparatus energy is added. Write $y=-p_\alpha/V$. Take the classical constraint Hamiltonian

$$C=NV[\rho-G(y)]=0,\qquad G'>0.$$

The form assumes no additional gravitational mode, separate spatial curvature variable or memory. In particular the gravitational part per volume depends on $y$ alone. Set $c=\hbar=1$. The units used for the Einstein example also set $8\pi G_{\mathrm{Newton}}=1$. Define $F=G^{-1}$. Hamilton's equation gives

$$3H=\dot\alpha/N=G'(y),\qquad F'(\rho)=1/(3H).$$

Take the reduced expanding branch before quantization. Its generator in $\alpha$ is $V F(\hat\rho)$ and in $V$ it is $F(\hat\rho)$. This choice is related to [volume time](https://arxiv.org/abs/1508.07664). Different constraint quantizations or choices of physical clock are additional hypotheses. The link between the classical function and the quantum generator is an explicit input.

For fixed commuting branch labels $`a,b\in\{0,1\}`$, write

```math
\rho_{ab}(V)=x(V)+a\lambda g(V)+b\mu h(V),\qquad
\Phi_{ab}=\int F(\rho_{ab}(V))\,dV.
```

The two extra loads are additive in the matter energy. They carry no direct pair term. Their profiles are chosen to vanish outside a finite observation window so the branches can be compared in the same degenerate registers. The reduced phases include the loads themselves. Changes in $\Phi$ are read relative to a reference branch. Common phases drop out. The [clock test](Quarter.md) uses

$$D=\Phi_{11}-\Phi_{10}-\Phi_{01}+\Phi_{00}.$$

For smooth $F$ the exact finite formula is

```math
D=\int dV\int_0^{\lambda g(V)} ds\int_0^{\mu h(V)}dt\, F''(x(V)+s+t).
```

Thus any strictly concave $F$ gives a negative increment for overlapping nonnegative, nonzero loads of positive amplitudes and positive overlap measure. Non-overlap or an affine $F$ gives zero. The sign comes from response curvature, not from a supplied pair interaction. In particular $F=2\sqrt{(\rho+\Lambda)/3}$ gives $3H^2=\rho+\Lambda$ and a nonzero increment. The apparatus in [Device](Device.md) realizes that choice. We have not derived it from a trace law.

**[P] What exhaustive checks could identify.** Localize the weak profiles within arbitrarily short windows where $x$ is known. The limit $D/(\lambda\mu)$ measures $`\int gh F''(x)\,dV`$. If two continuous second derivatives disagree anywhere in the sampled open density interval, one can choose overlapping profiles where their difference has fixed sign. Agreement for all such profiles therefore fixes $F$ up to addition of $a\rho+b$. One calibrated slope fixes $a$. The remaining common phase $b$ drops out of all matter differences. This result requires access to those independent changes of load. The tensor rule alone gives no such access.

## 2. A finite comparison with distance data

Use a dust background $x(V)=M/V$ with $V/V_0=(1+z)^{-3}$. Treat a constant vacuum contribution as part of $F$. Take $`z_0<z_1<z_2`$ and let $L(z)$ be zero outside these nodes, linear from zero to one over the first interval and back to zero over the second. Match the two probe profiles by

$$g(V)h(V)=-x'(V)L(z(V)).$$

Units can be carried by the two strengths. One possible convention gives $g$ and $h$ units $\sqrt{\text{density}/\text{volume}}$. The tent is an idealized profile. Smooth positive approximations converging in integral give the same limiting answer on a compact regular interval with bounded $F''$. Rapid variation may cost physical resources.

With $r_d$ a fixed comoving sound horizon and $d(z)=1/[r_d H(z)]$, define the **scaled joint response** $\mathcal C=(3/r_d)\lim_{\lambda,\mu\to0}D/(\lambda\mu)$. Integration by parts gives

```math
\mathcal C=-\frac3{r_d}\int L\,\frac{dF'(x(V))}{dV}\,dV
=-\int_{z_0}^{z_2} L'(z)d(z)\,dz.
```

The sign comes from the decreasing redshift as volume grows. No derivative of a noisy measured expansion rate appears. In a spatially flat FLRW background $m(z)=D_M(z)/r_d$ has derivative $d(z)$. Hence

$$\boxed{\mathcal C=
\frac{m(z_2)-m(z_1)}{z_2-z_1}-
\frac{m(z_1)-m(z_0)}{z_1-z_0}.}$$

This identity relates a **model response in the weak-load limit** to a finite combination of three sky readings. It avoids fitting an interpolating polynomial. It does not convert those readings into a measured qubit phase. The density history and the relation of a clock perturbation to that history are essential.

## 3. Which dynamics have actually been selected?

On an open dust interval with positive $F'$ the following are equivalent for constant $A>0$ and $B$.

1. The squared expansion rate in sound-horizon units is $d(z)^{-2}=A(1+z)^3+B$ throughout the interval.
2. Writing $\rho_0=M/V_0$, the function is
$$F(\rho)=\frac{2r_d\rho_0}{3A}\sqrt{A\rho/\rho_0+B}+\mathrm{constant}.$$

Substitute the first expression into $F'=r_d d/3$ and integrate, or differentiate the second. Thus the homogeneous square-root response follows if the straight-line law holds throughout. It cannot be inferred uniquely from six points or from the existence of clocks. This is a family of backgrounds. It does not establish the four-dimensional Einstein field equations.

## 4. [F] Even a complete sky need not determine the joint phase

Drop the single-density restriction. Give the system a second conserved momentum $U$ with a cyclic conjugate variable, and put $u=U/V$. Invert the alternative branch function at fixed $u$ to define its constraint locally,

$$\widetilde F(\rho,u)=F(\rho)+k(\rho-u)^2,\qquad
\widetilde G(y,u)=\widetilde F(\cdot,u)^{-1}(y).$$

Choose $U=M$ and vary the probe loads at fixed $U$. The value and both first derivatives of the added term vanish throughout the original dust trajectory. Consequently the expansion history, all its redshift derivatives and single weak clock responses are identical. Local invertibility is guaranteed near the trajectory by $F'>0$. The mixed response changes by exactly

```math
\widetilde D-D=2k\lambda\mu\int gh\,dV.
```

Choose $k$ to cancel the weak joint response for the selected window, or choose a smooth coefficient depending on $u$ to cancel the second derivative along the entire background. In fact the tangent extension $\widetilde F(\rho,u)=F(u)+F'(u)(\rho-u)$ matches the same data along the curve and cancels **every** finite mixed increment at fixed $u$. This supplies a smooth local constraint with different physical content. Its global completion as a covariant field theory has not been shown.

In the [numerical example](../../collection/Clock-Sky/cross.txt), the base scaled response is −0.226165305. A constant $k=0.0023657684$ in the chosen units drives the weak response to zero. The perturbations approach both limits independently. This is a failure of inference from expansion alone. It is a reason to vary matter independently of the background.

**Connection to the original project.** Earlier work showed [two skies can match at an event](https://github.com/thantiklermcirony/bounded-observer/blob/c6bf12fe34bd38f21261844b8117775915718c28/papers/clock-control-2026-12-20/TwoSkies.md). Here the competing homogeneous constraints agree over the whole observed history, even on the first response, while disagreeing about a two-load comparison. Observable information perpendicular to the observed family is missing. A concrete experiment would have to establish which physical degree of freedom is held fixed.
