# A spatial average from one observer’s history

**R70 · Daniel John Murray · Bounded Observer programme**  
[Overview](../README.md) · [Signal and metric](../Wave/README.md) · [Energy from clocks](../Clock/README.md) · [Calculation](check.py) · [Results](results.txt) · [Lean](Window.lean) · [Compiler](Lean-log.txt)

The same station that sees a rapidly changing, unreliable local angle can recover an exact spatial average. The weights tell us which wave law makes the inference possible. This is an inverse problem with a calibrated clock and an assumed signal speed.

## A positive formula and its converse

Let $\theta$ be a sufficiently smooth real periodic lift obeying $\theta_{tt}+\theta_t/t=\theta_{xx}$. Write $f(t)=\theta(t,0)$. For $`0<R\le\pi`$ and $T>1+R$, let $\omega$ be uniform on the ordinary unit sphere in three auxiliary coordinates. Then

```math
\boxed{\quad \frac{1}{2R}\int_{-R}^R\theta(T,x)dx
=\mathbb E\, f\!\left(\sqrt{(T+R\omega_1)^2+R^2\omega_2^2}\right).\quad}
```

Only the record from $T-R$ to $T+R$ is needed. A bounded error in the lifted trace produces at most the same error in this average. For $R=\pi$ the station sees the whole spatial mean, retrospectively. Odd modes vanish at the station and in every centered average.

**Proof.** Introduce $z\in\mathbb R^2$ and $u(z,s)=[\theta(|z|,s)+\theta(|z|,-s)]/2$. The radial Laplacian is $\partial_t^2+t^{-1}\partial_t$, so $u_{ss}=\Delta_z u$ with $u_s(z,0)=0$. Consequently $v(z,s)=\int_0^s u(z,r)dr$ solves the two-dimensional wave equation with zero displacement and initial velocity $f(|z|)$. Apply [Poisson's wave formula](https://math.berkeley.edu/~zworski/Math126_notes.pdf#page=58) at $z=(T,0)$ and $s=R$. Dividing by $R$ gives the average on the left. On the right the disk has density $1/(2\pi R\sqrt{R^2-|y|^2})$ with respect to $d^2y$. This is the projection of uniform sphere area. The disk lies entirely at radii greater than one. These Euclidean auxiliary coordinates express a kernel. They impose no flatness on the physical spacetime.

**Converse.** Require the identity for every small $R$ around each station. The left side equals $f(T)+R^2\theta_{xx}(T,0)/6+o(R^2)$. The right equals $f(T)+R^2(f''+f'/T)/6+o(R^2)$ by the second moments of the sphere. Hence the identity implies the wave equation. Within the class $\theta_{xx}=u\theta_{tt}+v\theta_t+w\theta$ with independent local values of $(\theta_{tt},\theta_t,\theta)$ it selects $(u,v,w)=(1,1/T,0)$. A single launch or one radius cannot establish that premise. Translation to all spatial centers is needed for a global equation.

There is a physical ambiguity even with perfect agreement. For action density $B(t)(\theta_t^2-\theta_x^2)/2$ the test recovers $B'/B=1/t$, hence $B$ proportional to $t$. A change of transverse area and a compensating change of field stiffness can leave this product unchanged. The area interpretation in [Wave](../Wave/README.md) uses further assumptions.

**Controlled comparison.** At $T=6$ set $\theta=0$ and $\theta_t=\cos x$ on the whole slice. The arc average is exactly zero. At $R=1$ an ordinary uniform time average gives $-0.025302416$ in the expanding model. The radial estimate gives zero. In the undamped wave equation the uniform answer is zero and the radial one is $+0.025130873$. The small-radius discrepancy of the uniform estimate in the expanding model starts at $-R^2/(6T)$. [The calculation](results.txt) tests both rules on both laws. A physical test needs independently known initial data or a separate spatial measurement. It compares two wave laws, without ruling out all other explanations.

## Why a shorter record can fail

For any contiguous interval shorter than $2\pi$, prescribe at its midpoint a smooth bump of nonzero mean near $x=\pi$ with zero velocity. Choose the support radius smaller than $\pi$ minus the half-duration. The wave equation has finite propagation in either direction on this regular time interval. The two signs have identical zero station traces but opposite constant means. Their metrics can be identical. This proves a sharp duration for arbitrary smooth periodic lifts with no additional history. It does not give the earliest possible sign reading for a known pulse.

## Removing a drift without an external time signal

The full mean is $a+b\log T$. A single mean measurement does not isolate $a$. We design a control using only the material clock $C=\log t$. On $6\le T\le8$ let $\rho(T)=15(1-(T-7)^2)^2/16$, zero elsewhere, and use

```math
A(T)=\rho(T)+\partial_T[T\log T\,\rho(T)] .
```

Its integral is one. Its log moment vanishes by integration by parts. Define the late weight $h_L$ by applying the boxed formula with $R=\pi$ and integrating the result against $A(T)dT$. Thus $\int h_L f=a$ exactly. Its support lies in $[6-\pi,8+\pi]$. It is an ordinary density. To see this, randomize the center direction in the auxiliary plane, giving radial signed density $A(|z|)/(2\pi |z|)$. Convolve it with the projected sphere density and integrate in angle. This gives a continuous bounded time weight. Its absolute integral is at most $`\int |A|\le 2+\log8+8\log8\,(15/8)<36`$.

For an early reference let $\delta=1/4$, $g(v)=6v(1-v)$ on $[0,1]$, zero elsewhere, and define

$$
h_0(t)=\frac{(3/2)g(\log t/\delta)-(1/2)g(\log t/\delta-1)}{\delta t}.
$$

It has integral one, zero log moment, absolute integral two and support $[1,\sqrt e]$. This ends before the [pulse](../Wave/README.md) arrives. Put

$$
h=h_L-h_0,\qquad w(\log t)=-\int_1^t h(s)ds .
$$

The control starts and ends at zero. It stays at **one between the two windows**, retaining the intervening whole turns. The equation $\varphi_t=w\theta_t/4$ integrates by parts to give

$$
\varphi_{\rm final}=\tfrac14\int h f=\tfrac14\left(a-\int h_0 f\right).
$$

Any common lift shift cancels. Separately unwrapping the two windows can miss whole turns and invalidate the result. The derivative coupling avoids this ambiguity. With the prescribed remote data the early trace is zero and $a=\pm 2\pi$, so the pointer settles exactly at $\pm\pi/2$ by $t=8+\pi<11.142$. This holds with arbitrary initial velocity supported in the same remote region satisfying the periodic gravitational constraint. The example with initial velocity $0.35$ times the pulse has unbounded logarithmic drift and the same answer.

If a consistent lift has uniform error $\epsilon$ the final angular error is at most $38\epsilon/4$. The extra two units of center time smooth the filter. This is a sufficient schedule, with no claim to minimal noise or minimal duration. It assumes the material control and a stable orientation. [Quantizing the signal](../Quantum/README.md) changes the accuracy.

The Lean checks cover the radial identity, geometry of the window, hidden-data obstruction, moment algebra, error propagation and coefficient identification. The Poisson argument, Taylor limits and control construction are analytic proofs. The numerical checks integrate independent Bessel solutions, including both temporal phases, and test the end-to-end launch on finite bands.
