# A flat target can copy a whole observer history

**Daniel John Murray · The Bounded Observer · R239 · Analytical countermodels**

[Guide](README.md) · [Numerical check](limits.py) · [Transcript](limits.txt)

## 1 · Which requirement does the work?

Work with $ds^2=e^{2\sigma}(dt^2-dz^2)-t(dx^2+dy^2)$ and fields independent of the two transverse coordinates. Use $z$ of period $2\pi$. For a Euclidean target the scalar and Einstein equations reduce to

$$
 \Phi_{tt}+t^{-1}\Phi_t-\Phi_{zz}=0,\qquad
 \sigma_t=-1/(4t)+t(|\Phi_t|^2+|\Phi_z|^2)/2,\qquad
 \sigma_z=t\Phi_t\cdot\Phi_z .
$$

The scalar equation gives $\partial_t\sigma_z=\partial_z\sigma_t$ directly. Periodicity of $\sigma$ requires the conserved integral $`\int t\Phi_t\cdot\Phi_z\,dz`$ to vanish. The same global constraint applies to curved targets with the corresponding inner product.

For an encoding $F(y,\theta_+,\theta_-)$, $y=\log t$, $\theta_\pm=\theta_\pm(t\mp z)$, required to solve the map equation **pointwise for all profiles**, the coefficient test is strong. It gives $\nabla_y F_y=0$, $\nabla_y F_i=-F_i/2$, $\nabla_+F_-=0$. With the convention $R(U,V)=[\nabla_U,\nabla_V]-\nabla_{[U,V]}$ one gets $R(F_y,F_i)F_y=F_i/4$. Thus flat targets cannot realize even one nonzero channel this way. This is a local result. On a periodic space a pure pair must also balance the two integrated directional energies. Locally independent jets remain possible by adjusting the profiles away from the patch.

The distinction is between this identity on an open region and an observer recovering both incoming functions. We test the latter in two ways.

## 2 · Same local field data, same clock, flat scalar theory

Take arbitrary $C>0$, $f_\pm>0$ and the desired metric

```math
 C\,dy^2+e^{-y}\sum_i f_i^2 d\theta_i^2 .
```

Choose an integer $k$ sufficiently large and use the two adjacent frequencies $n=k,k+1$. With complex entries standing for pairs of real scalars, put

```math
 r_{in}=f_i/(\sqrt2 n),\qquad c^2=C-\tfrac14\sum_{i,n}r_{in}^2>0,\qquad
 B=(cy,\ (r_{in}e^{-y/2}e^{in\theta_i})_{i,n}).
```

This is an isometric embedding. The $y$ derivative is orthogonal to all angle derivatives and each squared angle speed is $e^{-y}f_i^2$. The two unit phases recover $e^{i\theta_i}$ by division, so there is no multiple covering. The induced metric is curved while the ambient space is Euclidean. Substitution of $B$ itself into the free field equation throughout space would fail.

**Construction.** Fix $`0<T<1`$. Given smooth profiles, prescribe on $z=0$ the two data

$$
 \Phi(t,0)=B(t,0),\qquad \Phi_z(t,0)=B_z(t,0)
$$

using the composed $B$ above. Extend the profiles smoothly as needed to $1-\rho\le t\le1+\rho$ for $T<\rho<1$. In this symmetry reduction solve sideways, with $z$ as the evolution variable. For $`v=\sqrt t\,\Phi`$ the equation is

$$
 v_{zz}-v_{tt}=v/(4t^2).
$$

This is a one-space-dimensional wave equation with bounded coefficient on the diamond $|t-1|+|z|<\rho$. Integrating the source over characteristic triangles gives a convergent iteration since the $`n`$th iterate is bounded by a constant times $M^n|z|^{2n}/(2n)!$ where $M$ bounds the coefficient. Smooth data give smooth solutions by differentiating the equation or the integral. Both signs of $z$ are allowed. This argument depends on the exact transverse symmetry.

Extract the ordinary Cauchy data at $t=1$. Keep them on $|z|\le T$ and cut them smoothly to zero before $|z|=\rho$. Continue periodically. If the total longitudinal momentum is $P$, add a free scalar with initial value a nonconstant bump $W$ outside this region and initial velocity $-P W'/\int (W')^2 dz$. It cancels the momentum exactly and cannot reach the observed segment. Ordinary forward uniqueness gives the prescribed value, time derivative and axial derivative on $1\le t\le1+T$, $z=0$.

Consequently on the observer line,

$$
 \sigma_t=(C/2-1/4)/t+\sum_i f_i^2(\theta_i')^2,\qquad
 \sigma_z=-f_+^2(\theta_+')^2+f_-^2(\theta_-')^2.
$$

Choosing the same initial $\sigma$ gives identical proper time, both metric derivatives and both recovered phase histories. This equality concerns the embedding coordinates and the metric data on one line. It does not give the same responses to arbitrary local perturbations. The shaped Cauchy data are computed from the prescribed profiles before launch. There is no universal pointwise encoding on a neighborhood and no claim of online preparation from messages yet to arrive.

**A weaker demand costs less.** If only the same values on the line are required, prescribe $\Phi_z=0$ there instead. This is an even launch. It realizes the minimum allowed by positivity at fixed trace,

$$
 \sigma_t=(C/2-1/4)/t+\tfrac12\sum_i f_i^2(\theta_i')^2.
$$

For $A=C/2-1/4$ and proper time $\tau$ on the line, $d(t^A dt/d\tau)/d\tau=-t^A\sum_i f_i^2\dot\theta_i^2/2$. Cauchy–Schwarz hence gives half the directional winding bound when the same windings are completed. This sharpens the distinction between a temporal trace and a directional signal. Imposing the spatial derivative restores the other half. Equality in the weighted time inequality additionally requires the angular rates to be proportional to $t^{-A}$ in proper time. Here a dot denotes $d/d\tau$.

## 3 · Ordinary incoming pulses and causal recovery

There is also a flat example without tailored cancellation of the tail before launch. Let $p$ be smooth and supported inside $(0,T)$, extended by zero. At $t=1$ prepare one scalar with $`v=\sqrt t\,\Phi`$ as

$$
 v(1,z)=p(-z),\qquad v_t(1,z)=p'(-z).
$$

For the other use $q(z),q'(z)$ on a separate scalar. The two flux integrals sum to $\int(q'^2-p'^2)dz$ since the extra terms from differentiating $\sqrt t$ integrate to zero. Equal energies suffice, or the remote bump above handles arbitrary inputs. Let $r=t-1$. The free part propagates as $p(r-z)$. Integration over the past triangle gives the trace at the origin

```math
 \begin{aligned}
 Y(r)&=v(1+r,0)=p(r)+(Kp)(r),\\
 (Kp)(r)&=-\int_0^r\int_{-(r-s)}^{r-s}
             \frac{v(1+s,z)}{8(1+s)^2}\,dz\,ds.
 \end{aligned}
```

The right side defines a linear operator on the incoming profile by repeated substitution of the same wave formula centered on each $(1+s,z)$. Every contributing free argument is at most $r$, and negative arguments give zero. For each substitution the time majorant is integration against $(r-s)/4$. Thus term $n$ is bounded by $`\|p\|_\infty r^{2n}/(4^n(2n)!)`$. In particular,

```math
 \|K\|_{\infty\to\infty}\le\cosh(T/2)-1<0.128.
```

The bound extends to continuous inputs vanishing at zero on $[0,T]$ by using only the observed prefix. The convergent series $\sum_{n\ge0}(-K)^n Y$ recovers $p$ exactly and causally. The sup norm amplification is at most $1/(2-\cosh(T/2))$ for additive errors in the scaled trace in this space. The left-moving pulse obeys the same formula after reflection. This decoder can use its entire past. Stable recovery by this operator does not establish a finite-memory implementation.

Finally scale both incoming fields by $\lambda>0$, scaling the balancing field too. The matter contributions to the Einstein constraints shrink as $\lambda^2$, while a calibrated noiseless receiver can still divide by $\lambda$ and recover both profiles. Its absolute error amplification grows as $1/\lambda$. No amplitude-independent gravitational cost follows from exact noiseless recoverability alone. A fixed target radius, tolerance to absolute noise or a prescribed physical detector would change the question.

## 4 · Numerical check

Run **python -B limits.py** with NumPy. For $T=3/8$ the check constructs the initial data by characteristic diamonds in the sideways equation, then evolves forward with half the time step. A guard region keeps wrapped stencils out of the comparison. The [transcript](limits.txt) shows second-order convergence of the scaled trace and axial derivative. The global flux repair and recovery bounds are analytical.
