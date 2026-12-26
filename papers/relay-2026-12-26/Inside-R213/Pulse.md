# A finite pulse tests whether two fields share a front

**Daniel John Murray · The Bounded Observer · R213 · 26 December 2026 · Analytical draft**

[Guide](README.md) · [Finite readings](Samples.md) · [Closed energy budget](Exchange.md) · [Nine directions](Alignment.md)

## 1 · The failure we want to understand

In R212 two scalar fields could exchange energy and still have different propagation cones. That rules out an inference from the existence of interaction. Here we ask what a speed difference lets the fields **do**. We find an equivalence in a specific class. Their cones agree precisely when neither field, sent as a finite plane pulse, can amplify pairs of opposite modes of the other by the process below. A single pulse shape on each leg suffices. The shapes need neither match nor be chosen in perturbation theory.

This is a theorem about the linear response of exact classical backgrounds. [Exchange](Exchange.md) derives a finite-energy consequence in the nonlinear system. Quantization of the response equation has a further interpretation as pair production. We distinguish that calculation from a proof of the lifetime of a quantum particle in the full interacting theory.

## 2 · One dynamical model

Let $V$ have four translation coordinates. Choose a time form $\tau$ and a time vector $e$ with $\tau(e)=1$. For each species take a constant real Lorentz-signature quadratic form $g_a$ on covectors normalized by $g_a(\tau,\tau)=1$, negative definite on forms annihilating $e$. The positive root in the $\tau$ direction is future. These are supplied wave operators, each allowed its own tilt and spatial coefficients. There is no prescribed common Euclidean spatial metric. With a fixed volume convention take

$$
 L=\tfrac12 g_X(dX,dX)+\tfrac12 g_Y(dY,dY)-\tfrac{\lambda}{2}X^2Y^2,\qquad \lambda>0 .
$$

The fields are real and massless. Use units absorbing any field normalizations. For any nonzero future $X$-null covector $p$, any nonzero real smooth compact profile $F$ gives an exact solution $X_0(x)=F(p(x)),\ Y_0=0$. Compactness is along the pulse, with infinite plane extent at this step. Both equations are autonomous. Perturb $Y$ while holding the incoming $X$ fixed. Differentiating the equations gives

$$
(\Box_{g_Y}+\lambda F(p(x))^2)y=0,\qquad \Box_{g_X}\delta X=0.
$$

Here $\Box_g$ has coefficients $g^{\mu\nu}$ multiplying second derivatives. There is no externally programmed variation of the mass. The perturbation sees the pulse made of the other field.

The sign of $d=g_Y(p,p)$ gives three cases. Use coordinates adapted to $g_Y$ for this calculation only. This need not be a symmetry of $X$. In a spatial direction specified by a covector $k$ annihilating $e$, write $p=r_X(k)\tau+k$. Since the two $Y$ roots have opposite signs, $d>0$ is equivalent to $r_X(k)>r_Y(k)$. This compares plane fronts with the same phase convention. It compares neither particle group speeds at finite momentum nor a laboratory's speed along an assumed spatial normal.

## 3 · The three cases

**Slower, $d<0$.** The pulse is a static spatial barrier in a $Y$ frame, by choosing a timelike vector in the kernel of $p$. Time translation there conserves frequency. The nonnegative potential cannot mix positive and negative frequencies. Reflection and Doppler energy transfer in a different frame remain possible. These are not the pair signal.

**Matched, $d=0$.** Take null coordinates $u=p(x),v$ with wave operator $2\partial_u\partial_v-\Delta_\perp$. At fixed transverse momentum $q$ and nonzero conserved $v$-frequency $b$, put $y=e^{-ibv+i q\cdot x_\perp}h(u)$. Then

```math
 h'=-i\frac{|q|^2+\lambda F(u)^2}{2b}\,h .
```

Crossing adds a phase only. The sign of $b$ distinguishes the two frequency sheets. The exceptional parallel light ray $b=0$ is excluded. It has measure zero for ordinary packets and cannot supply an open band of crossing modes.

**Faster, $d>0$.** Use the $Y$ time coordinate $s=p(x)/\sqrt d$. Then $p$ is pure time, and after shifting the origin $`V(s)=\lambda F(\sqrt d\,s)^2`$ has support in $[0,T]$. A spatial mode of frequency $k=|\mathbf k|>0$ solves

```math
 f''+(k^2+V)f=0,\qquad
 f(s)=\begin{cases}
 e^{-iks}&s<0,\\
 \alpha(k)e^{-iks}+\beta(k)e^{iks}&s>T.
 \end{cases} \tag{1}
```

The conserved Wronskian gives $|\alpha|^2-|\beta|^2=1$. A positive-frequency incident mode now has a component on the other sheet if $\beta\ne0$. For a real field this is observed by resolving two opposite spatial momenta in the pulse frame. One can also take two real quadratures of the input. The measurable number for an isolated incident travelling mode is the new opposite-mode intensity in canonical units, $|\beta|^2$. No observer made of the slow material needs to travel alongside the faster pulse.

## 4 · No open band can be completely dark

The following proof uses only $V\ge0$, $V\in L^1[0,T]$ and $M=\int V>0$. The incoming solution at complex frequency $z$ is given on $[0,T]$ by the Volterra equation

```math
 f_z(s)=e^{-izs}-\int_0^s\frac{\sin z(s-t)}{z}\,V(t) f_z(t)\,dt .
```

The kernel at zero is its continuous limit. Iterating on compact frequency sets gives a factorial bound from the ordered integrals, so the solution is entire in $z$. Define

```math
 B(z)=\int_0^T e^{-izs} V(s)f_z(s)\,ds,\qquad
 B(k)=-2ik\beta(k).
```

At $z=i\kappa$ put $h(s)=e^{-\kappa s} f_{i\kappa}(s)$. For $\kappa>M/2$,

```math
 h(s)=1-\int_0^s\frac{1-e^{-2\kappa(s-t)}}{2\kappa}V(t)h(t)\,dt,\qquad
 1-\frac M{2\kappa}\le h(s)\le1 .
```

Indeed before a first zero the upper bound follows from positivity. Substitution yields the positive lower bound through the supposed first zero, a contradiction. Therefore

```math
 B(i\kappa)=\int_0^T e^{2\kappa s}V(s)h(s)\,ds
 \ge M(1-M/(2\kappa))>0. \tag{2}
```

This imaginary frequency is a proof device. The experiment uses real frequencies. A nonzero entire function has isolated zeros. Thus **every open band of positive frequencies has a nonzero pair response**, and every closed subinterval away from zero has at most finitely many exactly blind frequencies. This holds for any coupling strength in the linearized equation, including very strong pulses. It also holds for a massive receiving field on accessible frequencies $k=\sqrt{|\mathbf k|^2+m^2}>m$ if the emitting field remains massless.

A familiar check is a square potential of height $a>0$ on $[0,T]$. A direct oscillator match gives

$$
|\beta(k)|=\frac{a|\sin(T\sqrt{k^2+a})|}{2k\sqrt{k^2+a}} .
$$

There are infinitely many isolated blind frequencies. The square is a control for (1). Its discontinuous amplitude is not a smooth finite-energy preparation of the nonlinear fields.

## 5 · What breaks if the pulse has tails?

The profile $V(s)=2b^2\mathrm{sech}^2(bs)$ is positive with finite integral and no compact support. In (1) replace the two exterior equalities by asymptotic conditions. Direct differentiation verifies

$$
 f_k(s)=e^{-iks}\frac{ik+b\tanh(bs)}{ik-b}.
$$

It has purely incoming positive frequency on the left, and purely positive frequency with coefficient $(ik+b)/(ik-b)$ on the right. It can come from an exact $X$ pulse by taking its square root with the corresponding scaling. Thus **finite energy per area alone does not force the signature**. Cutting off a distant tail restores compact support but can leave arbitrarily weak signals on any fixed band away from zero. Absolute integrability and the Volterra bound on the real axis give continuity under $L^1$ changes on such bands. [Finite readings](Samples.md) shows exactly where support width enters.

The result is consistent with the established theory of [scattering on the line for compact potentials](https://arxiv.org/abs/math-ph/0402021) and [one-dimensional scattering and oscillator bounds](https://arxiv.org/abs/quant-ph/9901030). [Agarwal, Bhatt and Sondhi](https://arxiv.org/abs/1710.09840) use a moving mass front to prepare a state. [Kofman, Linde and Starobinsky](https://arxiv.org/abs/hep-ph/9704452) analyze amplification by repeated changes of an effective mass in cosmology. Here the proposed use is a two-way comparison of unknown characteristic forms in one coupled system. We claim no priority for the underlying scattering mechanisms.
