# A receiving region with a strict margin

[Coupled experiment](Drive.md) · [Numerical and symbolic checks](Aperture/check.py) · [Results](Aperture/results.txt) · [Lean algebra](Aperture/Aperture.lean)

The free controls in the first variation vanish throughout a neighborhood of the read. A wave in the second variation remains. This is why sampling a ball instead of a single mathematical point still works.

Write $\langle\cdot\rangle$ for uniform spherical average. Let $U_p(t,x)$ be the free solution with displacement $p$ and zero velocity. The three-dimensional spherical mean formula is
$$
 U_p=\partial_t\left[t\langle p(x+t\omega)\rangle_\omega\right].
$$
Indeed integrating the Laplacian over concentric balls gives the radial wave equation for the spherical mean of the initial profile as a function of radius and center. Multiplying by the radius removes the radial first derivative. The expression in brackets then has displacement zero and initial speed $p$, which proves the formula.

Use $11/4\le t\le13/4$ and $|x|\le1/5$. Every sampled radius lies strictly between 2.5 and 3.5, so every radial step is on its plateau. Project the sphere centered at $x$ onto directions $e$ based at the origin. Put
$$
 a=x\cdot e,\qquad q=|x|^2-a^2,\qquad L=\sqrt{t^2-q},\qquad R=L+a .
$$
A ray reaches the sphere at $Re$. The dot product of its direction with the surface normal is $L/t$, hence $`t\,d\Omega_\omega=R^2d\Omega_e/L`$. The bracket for data $r^j h_0(e)$ is $\langle h_0(e)R^{j+2}/L\rangle_e$.

### The two control waves

The angular functions of both $c$ and $k_\pm$ are odd under inversion. The odd parts of the kernels for $j=0,2$ are respectively
$$
 2a,\qquad 4a(t^2-q+a^2).
$$
The first has no time dependence. Only $4at^2$ in the second could contribute, but its average against the angular part of $k$ vanishes. That angular profile is odd separately in each of the three coordinates, so all its first moments vanish. Thus $U_c=U_{k_\pm}=0$ on the full open region where these shell conditions hold.

### The product wave

The initial product is $(r^2/9)hP_\pm$ in this shell. The angular weight is even under inversion. The even part for $j=2$ is
$$
 W=L^3+6a^2L+a^4/L .
$$
By (1) of Drive the incoming time derivative is $-\langle h P_\pm \partial_t^2W\rangle/18$. Differentiating and using $t^2=L^2+q$ gives
$$
 \partial_t^2 W=6t+
 \frac{3q^2}{L(t+L)^2}
 -\frac{6a^2q}{L^3}
 +\frac{a^4(2t^2+q)}{L^5}.
$$
In particular the entire second-order error in spatial displacement has cancelled. As $L>27/10$ and $q\le1/25$, $2t^2+q<3L^2$. Thus
$$
 \frac{|\partial_t^2W-6t|}{18}
 \le \frac{12|x|^4}{18 L^3}
 <\frac1{10000}.
$$
By exchange of the first two axes the mean of $hP_-$ is zero. The mean with $P_+$ is $\beta\ge3/8$. It follows that
$$
 -\partial_t b_+\ge (11/12)(3/8)-10^{-4}>0.343,\qquad
 |\partial_t b_-|<10^{-4}.
$$
These are bounds on the leading fields. Uniform remainders and the conversion to proper time in Drive give the two curvature thresholds there. At the exact center and arbitrary positive time in the slab, restore the radial factors to get

```math
 \partial_t b_+(t,0)=-\frac{\beta}{18}\partial_t^2\!\big[t^3 L_0(2(t-2))L_0(2(4-t))\big],
 \qquad \partial_t b_-(t,0)=0 ,
```

where $L_0$ is the smooth step of Drive. The angular oddness still cancels the controls at the center. This is the weak signal used in the [exhibit](Demo/index.html).
