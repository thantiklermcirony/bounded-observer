# Can the read use states with the standard short-distance singularity?

[Writer](Writer.md) · [Three-dimensional proof](Volume.md) · [Probe](Probe.md) · [Controls](Mass.md)

**Yes for the smooth massless experiment.** The simple oscillator prescription used for the numerical illustration alone does not justify a renormalized stress tensor. Here we give a second preparation. It is Hadamard, agrees with the specified covariances on as many low modes as needed, and preserves the decision guarantees including the numerical margins. The construction is for prescribed smooth background coefficients. It does not solve a semiclassical Einstein equation.

## 1. A regular initial state

Extend each metric to an auxiliary past as
$$
 ds^2=a(t)^2(-dt^2+dx^2)+r(t)^2(dy^2+dz^2).
$$
In a neighborhood of and after launch retain the original functions, so $r=\sqrt t$. In the remote past take $a=r=1$. Use any positive smooth interpolation, with the same $r$ on both backgrounds. Use a smooth auxiliary mass-squared coefficient equal to one in the remote past and zero near and after launch, chosen so that $a^2 m^2$ is identical on both backgrounds. Turn on no other interactions before launch. The interpolation specifies Cauchy covariances only. We impose no Einstein equation in that artificial past.

Start each field independently in the massive ground state on the flat static torus. This familiar Hadamard starting point can also be seen by periodizing the massive Minkowski two-point function. Its spatial Fourier coefficients are the sampled positive-frequency weights. Near coincidence the image at zero gives the usual singularity, the other images are smooth there, and the large-distance tail converges with all derivatives by exponential massive spacelike decay. For the stationary-state microlocal result see [Sahlmann and Verch, Theorem 5.1](https://arxiv.org/pdf/math-ph/0002021#page=20).

Evolve the covariances through the interpolation. The metric with compact spatial slices is globally hyperbolic. The field equations are real normally hyperbolic systems coming from a symmetric quadratic action. The smooth interaction in the writer adds a symmetric zeroth-order matrix. The smooth probe connection is skew with respect to the real field inner product, so gives a compatible connection in the wave operator. Hadamard form propagates through the smooth stages by [Sahlmann and Verch, Theorem 5.5](https://arxiv.org/pdf/math-ph/0008029#page=25). This also applies to a third initially independent field followed by a late compact probe pulse at any fixed trial time. The discontinuous mass controls in the separate comparison are excluded from this regularity assertion.

## 2. Keep the estimates at launch

Use $Y=r\phi$. For a nonuniform mode, writing $j$ for the transverse index, the past equation on the finite transition interval is

```math
 Y''+\{\Omega^2+a^2 m^2-r''/r\}Y=0,\qquad
 \Omega^2=(2\pi n)^2+(2\pi |j| a/r)^2 .
```

Throughout that interval $\Omega$ is comparable to the nonzero launch frequency $k=2\pi|(n,j)|$. Its logarithmic first derivative and $\Omega''/\Omega$ are bounded independently of the index. Apply [the phase transformation](Volume.md) with $a^2m^2-r''/r$ replacing $1/(4t^2)$. Its integrated perturbation in phase time is $O(k^{-1})$, as are both endpoint shears. The change of frequency from $\sqrt{k^2+1}$ to $k$ in the remote past alters the scaled pair by $O(k^{-2})$ in relative norm. Consequently the launch covariance in the original scaled coordinates is $`(\eta/2)L_{\mathbf n} L_{\mathbf n}^{\,t}`$ where each symplectic $L_{\mathbf n}$ differs from a rotation by $O(k^{-1})$. At $j=0$ all the past equations and covariances coincide between the backgrounds.

Pick a common finite index threshold above which $`\|L_{\mathbf n}\|\le1.002`$ for all three fields on both backgrounds. Below it, including the uniform pair, replace the Cauchy covariances by the original minimum-uncertainty pairs of [Writer §4](Writer.md). This changes the two-point function by a finite sum of products of smooth solutions. It preserves positivity and purity by the independent mode construction and preserves Hadamard form. Use the smooth coherent shifts already specified. Their contribution to the two-point function is smooth as well.

This gives an existence proof. The number of replaced modes depends on the auxiliary interpolation. The same choice works for all read times, without selecting modes depending on the message or measurement delay. The bound on the writer's linear functional before rounding is below $2.392$, and $2.392\cdot1.002<2.40$. Thus the identical variance bound and error guarantees apply. The two longitudinal output momentum laws still agree across geometries for a given sign. The independent probe difference has the same limiting variance because its high-mode covariance correction tends to zero and the total weighted sums in [Probe §2](Probe.md) are bounded.

The block symplectic map $L$ and its inverse are bounded on the initial displacement space. We use the representation obtained by applying the corresponding symplectic change to the Weyl arguments. It is irreducible because the map is onto. No assumption that $L$ is unitarily implemented in the initial illustrative vacuum is needed. The displacement continuity and vanishing-norm arguments of Volume use equivalent norms and still apply. The same is true for the momentum-disturbance argument in [Cost](Cost/README.md).

## 3. A finite energy difference per trial

After the switching ends, compare the switched and unswitched states on any common free future neighborhood. Use the same free fields, geometry and subtraction prescription. Both are Hadamard there, hence their two-point difference is smooth near coincidence. Applying the local stress differential operator to that difference gives a finite difference of expected stress on each final slice. The integral against its unit normal is finite on the compact torus at every fixed read time. The state-independent local renormalization terms cancel in this comparison. This is a difference of final field energies, not necessarily the work done by the controls in a time-dependent metric.

This conclusion supplies the regularity missing from bare instantaneous oscillator data. It gives no bound uniform in the delay or total cost of the source. Such a bound needs estimates on the smooth part of the two-point function, particularly in the spatial transition regions of the two rotations. There the connection cannot be removed by one time-dependent change of field coordinates. A classical estimate on the means alone leaves this question open.
