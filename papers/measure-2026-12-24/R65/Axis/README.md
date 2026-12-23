# The sound wave remembers which axis moved

**R65 · Longitudinal mode on the repaired R64 background**  
[Calibration](../../R64/Sound/README.md) · [Homogeneous dynamics](../../R64/Return.md) · [Interval certificate](check.py) · [Transcript](results.txt)

A memory level can leave the average shape exactly as it found it while changing the spread of a wave in the material. The change in spread distinguishes all three memory levels, even when the wave began in its ground state.

## Result

Use the R64 sixth-order profile with permanent stiffness $\eta=1/256$. Prescribe its three classical metrics at launch parameter $\epsilon=0$. Keep the quadratic material-label action, with no perturbations of the metric. Choose the **same** wave in each branch, propagating along coordinate axis 1 with longitudinal polarization, comoving wave number $k>0$ and a common launch vacuum. Here $k$ denotes a wave number of a disturbance, distinct from the winding strength of the background. It equals the physical wave number at launch in the chosen units.

Let $a$ be the drive amplitude, $Q$ the position quadrature scaled to initial variance $1/2$, and $v_j$ its variance when the relative volume reaches two. The [interval calculation](results.txt) gives, for $j\ne l$,

```math
 \begin{split}
 0<a\le 1/4096,\quad 0<k\le5:\qquad
 &0<v_j<0.53,\qquad |v_j-v_l|>2.5\,10^{-5}\,a k^2,\\
 a=1/4096,\quad 0<k\le5:\qquad
 &|v_j-v_l|>1.3\,10^{-8} k^2 .
 \end{split} \tag{1}
```

These inequalities hold for allowed discrete torus modes in the interval, and for the equation interpolated to continuous $k$. They exclude a common final Gaussian state. They do not mean a single observation of a random displacement identifies the branch with certainty.

## 1. The mode action

Write the proper-time metric as $-dt^2+\sum_i a_i(t)^2(dy^i)^2$, with $a_i=V^{1/3}\exp x_i$ and $\sum_i x_i=0$. Use [the material law](../../R64/Sound/README.md) in which the energy per reference volume $E$ depends only on the local strains formed from label gradients. Set $Y^1=y^1+\xi(t,y^1)$, $Y^2=y^2$, $Y^3=y^3$. Reflections about axes 2 and 3, accompanied by the corresponding label reflections, decouple the longitudinal polarization in the quadratic action. The perturbed material Gram entry is
$$
 B^{11}=a_1^{-2}[(1+\partial_1\xi)^2-a_1^2(\partial_t\xi)^2].
$$
The perturbed material volume equals $V$ divided by the square root of the bracket. Thus only the local first logarithmic stretch changes, by minus the logarithm of that square root. In the coordinate action density the same square root multiplies $-E$. Expanding through second order, the term linear in $\partial_1\xi$ integrates to zero by periodicity. Write $T_1=(1,0,0)-\mathbf 1/3$ and $D_1=V\partial_V+T_1\cdot\nabla_x$. Then
$$
 \mathcal M=E-D_1 E,\qquad \mathcal K=(D_1^2-D_1)E .
$$
These are the inertia and longitudinal stiffness of [R64](../../R64/Stiffness/README.md). No term without a derivative of $\xi$ occurs. A physical displacement $a_1\xi$ would itself have time-dependent normalization.

Take a real sine or cosine of coordinate norm one with coefficient $q$. In the reference clock $`dt=V\,d\tau`$, dots denoting $\tau$ derivatives, the action is
$$
 S=\frac12\int\left(\frac{\mathcal M a_1^2}{V}\dot q^2
                       -V\mathcal K k^2q^2\right)d\tau.
$$
At launch $\mathcal M=19/16$ and $\mathcal K=33/64$. The common impedance factor is $Z=\sqrt{(19/16)(33/64)}$. For the conjugate momentum $p$ and action unit $\hbar$, put

```math
 Q=\sqrt{k Z/\hbar}\,q,\qquad P=p/\sqrt{k Z\hbar}.
```

These quadratures have $[Q,P]=i$. The initial instantaneous ground state has symmetrized covariance $\Sigma=I/2$. The equations for $(Q,P)^\top$ have matrix $kJ$ with

```math
 J=\begin{pmatrix}0&A\\-B&0\end{pmatrix},\quad
 A= Z V^{1/3}e^{-2x_1}/\mathcal M,\quad B= V\mathcal K/Z .
```

The zero mode has no such vacuum and is excluded.

## 2. Evaluating the exact shape derivatives

Use $s=V-1$, $d=2-V$, $L=1/16$, $M=15/16$ and
$$
 E_0=M+Ld^3+\eta s^2,\quad H=3(Ld^3+\eta),\quad
 D=VE_0,\quad R=V\sqrt{3D},\quad d\tau=dV/R .
$$
In each branch $x=n z$, $`z=s^4d^6(s-c_*)`$ with the recalibrated center from [Sound §3](../../R64/Sound/README.md). Put $N^2=|n|^2$, $\ell=n_1$, $w=\dot z$, $u=\ddot z$. Primes below mean total derivatives with respect to $V$ along the reference curve. Subscripts on $E$ indicate partial derivatives before evaluating on that curve.

To remove any division by the amplitude in [the focusing prescription](../../R64/Return.md), define
$$
 f=w^2/(2D),\quad b=1-N^2 f,\quad
 m=-R f'/(2b)-wu/(2D),\quad
 r=(VH f-R m'+N^2m^2)/b+u^2/(2D).
$$
The dilation parameter called $m$ in R64 is $N^2m$ here. Substituting the prescribed value, gradient and Hessian of the interaction gives

```math
 E=E_0-N^2w^2/(2V),\quad E_x=-n u/V,\quad
 E_{xx}=H I + r\,nn^\top/V
```

on the trace-free shape plane. Differentiate the first identity, subtracting $E_x\cdot n z'$ to obtain $E_V$. Differentiate the second and subtract $E_{xx}n z'$ to obtain $E_{Vx}$. The results are
$$
 E_V=E_0'+N^2w^2/(2V^2),\qquad
 E_{Vx}=n G,\quad G=-(u/V)'-(H+N^2r/V)z',\qquad
 E_{VV}=(E_V)'-N^2G z'.
$$
In particular the two mode coefficients require

```math
 \begin{split}
 \mathcal M&=E_0-VE_0'-N^2 w^2/V+\ell u/V ,\\
 \mathcal K&= V^2 E_{VV}+2V\ell G+2H/3+r\ell^2/V+\ell u/V .
 \end{split} \tag{2}
```

Differentiating the energy only along the trajectory would miss the mixed term.

## 3. A gap uniform in drive amplitude

The first entries $\ell$ of the three cyclic permutations are $a+t,-t,-a$, with the exact adjustment $t$ solving the spacing equation of [Return §4](../../R64/Return.md) for this profile. For all $`0<a\le1/4096`$, $`0<t<a/4`$. Here are details of the small-amplitude continuation. Denote the phase function in that equation by $G_{\rm ph}$, and its negative derivative at zero by $R_{\rm ph}$. Since $T=\tau(2)<0.35$, $|z|\le1/256$ and $V^{4/3}<3$, for $|\ell|\le r_0=1/2048$,

```math
 |G_{\rm ph}'(\ell)+R_{\rm ph}|
 \le d_0=\frac{2r_0 e^{2r_0/256}}{256}\frac{3T_{\rm max}^3}{256}
 <3\,10^{-9},\qquad T_{\rm max}=0.35.
```

At $`a_*=1/4096`$ the calibrated positive spacing $`\Delta=G_{\rm ph}(-a_*)-G_{\rm ph}(-t_*)`$ yields $`R_{\rm ph}\ge \Delta/a_*-d_0>6\,10^{-7}`$. The mismatch $G_{\rm ph}(-a)+G_{\rm ph}(a+t)-2G_{\rm ph}(-t)$ decreases strictly in $t$, starts positive by strict convexity, and is at most $a(-3R_{\rm ph}+11d_0)/4<0$ at $t=a/4$. The implicit function theorem also gives $t'(0)=0$.

It follows that $N^2=2(a^2+at+t^2)\le3/4096^2$, $|\ell|\le5/16384$ and every two entries differ by more than $a/2$. Treat $\ell$ as a scalar interpolation variable in (2) at fixed $N^2$. On this entire rectangle the certificate bounds

```math
 \frac{\partial_\ell \Sigma_{QQ}(2)}{k^2}<-5\,10^{-5},
 \qquad 0<k\le5 .
```

This proves the first inequality on differences in (1) by the mean value theorem. At $\ell=N^2=0$ the leading derivative as $k\to0$ is approximately $`-5.42546\,10^{-5} k^2`$. The launch normalization is independent of $\ell$.

**An incomplete measurement can miss the distinction.** At $a=1/4096$ the symmetrized $QP$ covariance difference exceeds $10^{-9}k$ in magnitude for all pairs when $`0<k\le2`$. For the pair $(-1,0)$ it vanishes somewhere near $k=2.9703$. The other pairs also have sign changes nearby. The position variance difference remains strictly nonzero there. The [transcript](results.txt) gives enclosing brackets for crossings of the continuous wave-number equation. No claim is made that such a root is a mode of a specified finite torus.

## 4. Checking the propagation

The covariance satisfies $\dot\Sigma=k(J\Sigma+\Sigma J^\top)$. Write $\Sigma=\sum_{j\ge0} k^j S_j$, $S_0=I/2$. For $j>0$ the initial value vanishes and the derivative is $JS_{j-1}+S_{j-1}J^\top$. Even coefficients are diagonal and odd coefficients have only the off-diagonal entries. The same recursion differentiated in $\ell$ adds $J_\ell S_{j-1}+S_{j-1}J_\ell^\top$. The generator derivatives use
$$
 A_\ell=A(-2z-u/(V\mathcal M)),\qquad
 B_\ell=V(2VG+2r\ell/V+u/V)/Z .
$$

The [program](check.py) uses Arb intervals through python-flint. First it encloses the exact calibration using the pinned R64 computation. On 128 volume boxes it checks $`0<A,B<2`$ and $|A_\ell|,|B_\ell|<12$ directly. Thus $C=4T_{\rm max}=1.4$ bounds the integrated norm of the covariance generator with $k$ factored out. Iterated integration over the ordered simplex bounds

```math
 \|S_j\|\le C^j/(2j!),\qquad
 \|\partial_\ell S_j\|\le 6j C^j/(2j!).
```

In the second inequality one of the $j$ generator factors is differentiated. These bounds justify the convergent expansion and enclose all coefficient values throughout each box.

The recursion in $V$ uses the rates divided by $R$. At each left endpoint its Taylor series give the terms of orders 1 through 15 of the step increment. Repeating the recurrence on the full box with the preceding uniform bounds for the unknown starting values encloses the order-16 Taylor remainder. This integrates the full coefficients, with no sampling of wave phases. The program also checks that the power series of $\det\Sigma$ encloses $1/4$ through degree 46.

With $m=46$ and $`0<k\le5`$, the omitted covariance tail divided by $k^2$ is bounded by
$$
 \frac{C^{m+1}5^{m-1}e^{5C}}{2(m+1)!}.
$$
For the derivative multiply that bound by $6(m+1)$. Horner evaluation in $k^2$ on 20 subintervals bounds the position variance and its normalized derivative over the whole amplitude rectangle. At the fixed amplitude we integrate all three entries separately and compare their polynomials over 160 wave-number subintervals. For the $QP$ difference divided by $k$, the remainder bound is twice the single covariance bound above times five. Bisection keeps certified opposite signs.

## 5. Scope

The same longitudinal mode, compared in the same coordinate basis, has different density matrices between branches. For normalized pure wave states, the modulus of their overlap is bounded above by the integral of the square root of the product of their position densities. For centered Gaussians with variances $v,w$ this is $(4vw/(v+w)^2)^{1/4}<1$ whenever $v\ne w$. Integrating over all directions or permuting the labels of modes before comparison could hide this difference.

The calculation tests the linearized material in a prescribed branch metric. At $\epsilon=0$ it measures information about which level moved. It gives no direct signal about internal curvature at zero launch strength. Extending the effect to a positive density of modes needs continuity away from the axis and the torus mode count. Including metric perturbations, gravitational constraints, the stress of the waves or a measurement able to access the waves changes the question.
