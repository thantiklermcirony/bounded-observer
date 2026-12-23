# What changes if the observer can read a field?

**R66 · Material velocity, a local record and an active counterexample**  
[Velocity and phase checks](check.py) · [Numerical output](results.txt) · [Lean identities](Medium.lean) · [Compiler output](Lean-log.txt) · [Quantum control paper](Control.md)

The previous observer read changes in shape. A material element with direct access to scalar velocity has an earlier signal. In the classical solution the velocity difference is of order $\epsilon^3$, while the shape response starts at order $\epsilon^4$. A second result in [Control](Control.md) changes what the apparatus can *do* to the scalar. This changes the cost even more.

The first experiment below is local but classical at the source, with a semiclassical recording option. The second is quantum and shares a gravitational energy constraint with waves, but still uses a global memory. Their assumptions cannot be interchanged.

## 1. Local clock and signal

Use the homogeneous classical Einstein and wave-map solution of [R63 §§1–2](../../R63/Memory/README.md) with the unforced material from [R65 §1](../../R65/Coupled/README.md), no fluctuating modes, and $c=8\pi G=1$. Let $Y^A$ be the three material labels, $B^{AB}=\partial_\mu Y^A\partial^\mu Y^B$, $n=\sqrt{\det B}$ normalized to one at launch, and $u$ the future unit tangent that annihilates each $Y^A$. A material observer can use

```math
 V=1/n,\qquad d\tau=n\,dt,\qquad P=\frac{u^\mu\partial_\mu\sigma}{n}
```

where $t$ is proper time. In the comoving homogeneous solution $V$ is the product of the three scale factors. It is a **local relative volume**, independent of the coordinate size of the torus. A density reading and one scalar derivative at the observer suffice. A local solution with exactly the same data on a domain of dependence gives the same reading there if the field evolution is unique in that domain. We make no extension of the bounds to arbitrary gradients.

Use the trace-free stretches $x_i=\log a_i-\log V/3$ and their canonical momenta $p=x'$ with primes denoting $\tau$ derivatives. Set $F=(2-V)^3$, $E_0=15/16+F/16+(V-1)^2/256$, $S=3V(F/16+1/256)$, $B_0=3VF(V-1)^2/2$, $b_i=V^{4/3}e^{-2x_i}$. The radicand is
$$
 D=(|p|^2+P^2)/2+V E_0+S |x|^2/2+
 \beta\epsilon^4 B_0 x_1+\epsilon^2 (b_1 f_K^2+b_2+b_3)/2.
$$
Here $f_K=\cosh,1,\cos$ in order $K=-1,0,+1$. The three angle gradients are $\epsilon$ along their respective axes. At launch $V=1,\sigma=0,P=\epsilon,x=p=0$. Allow $0<\epsilon\le1/8$ and $|\beta|\le1$. The expanding constraint and field equations give

```math
 V'=V\sqrt{3D},\qquad \sigma'=P,\qquad
 P'=K\epsilon^2 b_1\,G_K(\sigma),
```

where $G_{-1}=\sinh(2\sigma)/2$, $G_{+1}=\sin(2\sigma)/2$ and one may use $G_0=\sigma$. This identity follows from $`P'=-\epsilon^2 b_1 f_K f'_K`$. A changing density would redshift the proper velocity even in the flat control. Dividing by $n$ cancels exactly that effect.

An immediate infinitesimal test is $P''(0)=K\epsilon^3$. It requires differentiating data twice. The finite test below avoids those derivatives.

## 2. Uniform error budget

**Claim.** In the entire event window $3/2\le V\le2$, $P-\epsilon=0$ if $K=0$, and otherwise

```math
 .009\,\epsilon^3<K(P-\epsilon)<.44\,\epsilon^3 .
```

At $V=2$ the lower coefficient improves to $.028$.

Complete the square in the material energy, using $S/(2V)\ge 3/512$ and $|\beta\epsilon^4 B_0/V|\le 3\epsilon^4/2$. The energy per initial volume exceeds $.937$. Consequently $\tau(2)\le2(1-1/\sqrt2)/\sqrt{3(.937)}<.35$. The constraint gives $|dx/d\log V|\le\sqrt{2/3}$, and since the coordinate projections in the trace-free plane have norm $\sqrt{2/3}$, $|x_i|\le(2/3)\log V$. Thus $|x|<.57$ and $1\le b_i\le2^{8/3}<6.4$.

Until a first exit at $|P|=1.1\epsilon$ we have $|\sigma|\le1.1\epsilon\tau<.05$. On this interval $|G_K(\sigma)|\le1.01|\sigma|$ and for positive arguments $G_K(\sigma)\ge.99\sigma$ by the sine and hyperbolic sine series. Integration gives
$$
 |P-\epsilon|\le6.4(1.01)(1.1)(.35)^2\epsilon^3/2<.44\epsilon^3<.01\epsilon .
$$
No exit occurs, and $\sigma\ge.99\epsilon\tau$. For completeness the force on $p$ is the trace-free projection of $\epsilon^2 (b_1 f_K^2,b_2,b_3)-S x-\beta\epsilon^4 B_0 e_1$. Its norm is below $.42$ by $f_K^2<1.01$. Thus $|p|<.15$ and direct substitution gives $D<2.4$, $dV/dt<2.7$. These compact bounds and strictly positive expansion continue the solution through doubling. Hence $\tau(3/2)>.14$ and $\tau(2)>.24$. The bound $K(P-\epsilon)\ge.99^2\epsilon^3\tau^2/2$ for a curved law proves the claim.

Two readings of $P$, with combined absolute error below $.0045\epsilon^3$, permit a decision by comparing the difference with $\pm.0045\epsilon^3$. An event-time uncertainty is allowed throughout the window. Calibration still matters. An uncorrected density or velocity gain drift of order $\epsilon^2$ can generate an error of order $\epsilon^3$. A constant rescaling of the scalar multiplies both readings. An unknown reparametrization that makes the field coordinate nonlinear can distort them differently. We require the canonical field coordinate, a comoving density clock and the prescribed common momentum and winding. This is additional access beyond a gravitational reading alone.

## 3. A second reading using tidal traces

Consider access instead to the directional spacetime Ricci components in the comoving orthonormal frame and to the local material stretches. The common spatial trace term cancels in the difference. For the material, $V^2(p_1-p_2)=-S(x_1-x_2)-\beta\epsilon^4 B_0$, from logarithmic differentiation at fixed other lengths. The trace-reversed Einstein equations therefore give the directly corrected observable

```math
 C=V^2(R^1{}_1-R^2{}_2)+S(x_1-x_2)-\epsilon^2(b_1-b_2)
   =\epsilon^2 b_1(f_K^2-1)-\beta\epsilon^4 B_0 .
```

In the entire window $1.9\le V\le2$, $B_0\le.003$ and $\tau>.23$ by $\log(1.9)>.63$. Thus $|C|\le.003\epsilon^4$ in the flat trial. For each curved law,

```math
 -K C\ge(\,.99\cdot.99^2\cdot.23^2-.003\,)\epsilon^4>.048\epsilon^4 ,
```

using $\sin^2 \sigma\ge.99\sigma^2$ for $|\sigma|<.05$ and the corresponding hyperbolic inequality. At doubling the explicit bias vanishes exactly, even though it has already changed the solution. A combined error below $.020\epsilon^4$ permits a threshold of $.025\epsilon^4$ on the absolute reading, with the reversed sign assigned to $K$ above threshold. This is a local tensor identity. Realizing its accuracy needs a way to determine tidal traces, material response and stretch in the same frame. It illustrates why the direct velocity test, which has an absolute tolerance of order $\epsilon^3$, can have an advantage when both error floors are comparable in their respective dimensionless units.

## 4. Let a material element retain the difference

For a semiclassical example use the [mean-source convention of R63](../../R63/Memory/README.md). Within the material attach independent two-state memories to labels, with initial amplitudes equal in the eigenbasis of $J=\mathrm{diag}(1,-1)$. Let $w\ge0$ be a smooth window supported in $`3/2<V<7/4`$, normalized by $`\int w\,dV=1`$. Add a proper-time Hamiltonian for each register

```math
 H_{\rm cell}/\hbar=-g J\,w(V)\,[u^\mu\partial_\mu\sigma-\epsilon/V] .
```

Equivalently include its negative expectation in the material worldline action together with the usual quantum kinetic term. The observer's blank common energy is part of the original material. Since the populations stay equal, $\langle J\rangle$ and its derivatives vanish pointwise. At fixed internal amplitudes the added term therefore contributes zero to every classical Euler equation and stress component, including the variation of the velocity coupling. This is an exact self-consistent mean-source solution even if only a subset of comoving labels carry the interaction. The controlled term is local. The matter clock, scalar gradient and amplitude preparation are premises. No additional global signal is consulted. It is essential here that the derivative coupling is varied in the mean action. Taking the expectation of a separately Legendre-transformed quantum square would give a different model.

The accumulated phase per sign is $\phi=g\int w(P-\epsilon)d\tau$. At $g=1$, $\phi=0$ for $K=0$, while $`.0016\epsilon^3<K\phi<.44\epsilon^3`$ for a curved law by $`1/5.4<d\tau/dV<1`$. The record persists after switch-off. A measurement of $-Y$ in the usual Pauli convention on $(e^{i\phi},e^{-i\phi})/\sqrt2$ has mean $\sin(2\phi)$, of magnitude greater than $.003\epsilon^3$ on curved trials. This is a small statistical signal. The register is not a deterministic sign bit. For $N$ independent available copies the threshold $\pm.0015\epsilon^3$ on the sample mean has error at most $1/[N(.0015\epsilon^3)^2]$ by variance. That estimate assumes the records actually reach the reader. It grants neither many free probes in one cell nor a communication channel. Branch stress fluctuations, noise in the reference momentum and a fully quantized local measuring medium remain outside this construction.
