# Can two fields keep and exchange records without a shared geometry?

**Daniel John Murray · The Bounded Observer · R213 · 26 December 2026 · Research draft**

[Guide](README.md) · [Energy and duration](Cost.md) · [Numerics](record.py) · [Results](record.txt)

**Yes for this finite task.** Each field starts with an independently chosen bit. It keeps its own bit and develops a local reading that distinguishes the other bit. Either field contains enough information to recover both. There is a nonzero error budget. The speed limits can differ by a factor of two. The same interaction used in the [amplifier test](Pulse.md) carries the information.

This rules out deriving common geometry just from this level of reliable mutual recording. Autonomous preparation, regeneration, self-repair and a complete reader constructed inside the dynamics remain separate requirements. The two signals occupy the same region. Long-distance communication is a different test.

## 1 · A local exchange

Use the massless model with potential $\lambda X^2Y^2/2$, $\lambda>0$. For a scale $a>0$ write $X=au$, $Y=av$ and multiply time and spatial labels by $a\sqrt{\lambda}$. The normalized wave equations become

$$
 \Box_X u=-uv^2,\qquad \Box_Y v=-vu^2 .
$$

The spatial coefficients and drifts need not agree. Consider a compact region through time $T=1/8$ in these units. Prepare constant initial data on its entire backward domain, extending smoothly to zero farther out. A common upper bound on both propagation velocities suffices, including mixed paths. By uniqueness and finite propagation the fields there obey

$$
 u''=-uv^2,\qquad v''=-vu^2.
$$

Pick independent levels $`i,j\in\{1,2\}`$. Initial values differ from their targets by at most $1/32$. Initial speeds have magnitude at most $1/64$. In the box $7/8\le u,v\le17/8$, acceleration magnitudes are below 10. Each field stays within

$$
 1/32+T/64+5T^2=57/512<1/8
$$

of its target. A first exit from the box is impossible. Each retains its own bit with margin at least $3/8$ about the threshold $3/2$.

The other bit appears in the velocity. At the first field read

```math
 S_u=-8u'(T)=-8u'(0)+\frac1T\int_0^T uv^2\,dt .
```

For a low partner the integrand is at most $1377/512$ throughout. For a high partner it is at least $1575/512$, independent of the first bit. The initial velocity and additional error at most $1/32$ on the scaled reading shift the mean by at most $80/512$. The threshold $1476/512$ therefore distinguishes the partner with margin at least $19/512$. Exchange the fields for the reverse direction. [Record.lean](Record.lean) verifies the scalar bounds and decisions given the integration relations.

For a prescribed physical duration choose $a$ so that $1/(8a\sqrt\lambda)$ equals that duration. The spatial preparation grows as $1/a$ and physical velocity sensitivity scales as $a^2\sqrt\lambda$. There is no claim of indefinite storage at fixed size and absolute precision.

## 2 · Failure of a single velocity reading

Take zero drift, speeds 2 and 1, $a=\lambda=1$, and radial data in three dimensions. Within radius one set

$$
 d(r)=0.01\cos(7r),\qquad (u,v,u_t,v_t)=(i+d,j-d,d/2,-d/2).
$$

Continue into a compact cutoff farther out. The disturbance fits the pointwise initial tolerances above but breaks spatial uniformity. For $(i,j)=(2,1)$ the first field gives a point score near **3.396** at $r=1/8$, over the **2.883** threshold. It reports a high partner when the partner is low. Refining the mesh preserves the error. Spatial curvature also changes velocity.

The levels themselves survive. Within radius $1/2$ through $T$ the backward domains lie inside radius one. For speed $c$, the free wave is $`\partial_t(t\,\mathcal M_{ct}u_0)+t\,\mathcal M_{ct}u_1`$, where $\mathcal M$ averages over a sphere. Thus the free error is bounded by

$$
 0.01+ct(0.07)+0.005t\le0.028125 .
$$

For the nonlinear forcing integrate $(t-s)$ times the spherical average of the source at radius $c(t-s)$. Until either field leaves the box this adds at most $5T^2$. The sum is less than $1/8$. Apply the first-exit argument on the whole backward domain using the common upper speed two. The loss is in the readout.

## 3 · A reading that accounts for the field's own propagation

Use a nonnegative spacetime weight $\phi$ of positive integral supported inside the region. The weight and first derivatives vanish at the boundary. Assume calibration of the receiving field's operator and scale. From the history of **only the first field**, compute

```math
 M=\int\phi u,\qquad N=-\int u\,\Box_X\phi .
```

Integrate over lab spacetime volume. Constant coefficients give the indicated adjoint even with mixed derivatives. Integration by parts twice yields the measurement identity

$$
 \boxed{\frac NM=\frac{\int\phi u v^2}{\int\phi u}} .
$$

Every derivative acts on a known weight. For positive $u$ the ratio is a positive weighted average of the square of the other field. It loses sign information. The two positive levels were chosen deliberately. A sign bit alone would be invisible through this interaction.

A low partner gives $N\le(81/64)M$. A high partner gives $N\ge(225/64)M$. Suppose measured integrals $m,n$ have errors at most $M/16,M/4$ respectively. Then

```math
 \begin{aligned}
 j=1&\implies n-2m\le -(23/64)M,\\
 j=2&\implies n-2m\ge (73/64)M .
 \end{aligned}
```

[Weak.lean](Weak.lean) checks the decision bounds. Reversing the fields gives the other bit using the second field's own operator. This works for unequal anisotropic operators whenever the level bands hold on the support.

**What precision does this need?** In the radial example take $\phi=h(t/T)w(r)$ with $h(s)=s^2(1-s)^2$ on $[0,1]$ and $`w=(1-r^2/R^2)_+^4`$, $R=1/2$. By integration, $\int h=1/30$ and $|h''|\le2$. The radial Laplacian has terms $-24(1-z)^3/R^2$ and $48z(1-z)^2/R^2$, $z=r^2/R^2<1$. Integrating their absolute values separately against spatial volume gives $\int|\Delta w|/\int w\le66/R^2$. Thus $\int|\Box_X\phi|/\int\phi\le60/T^2+4\cdot66/R^2=4896$. Since $M\ge(7/8)\int\phi$, a uniform amplitude error at most $4\cdot10^{-5}$ suffices for both budgets with exact weights and integration. This conservative guarantee trades precision and an array of measurements for robustness to gradients. Calibration and quadrature errors also need room in those budgets.

## 4 · Checks and limits

[The replay](record.py) tests all four level pairs and 64 extreme homogeneous preparations. It evolves the radial equations for $ru,rv$ using centered second differences in radius and fourth-order Runge–Kutta time steps. The endpoint at zero has $ru=rv=0$. The exterior cutoff is a quintic taper from radius one to $3/2$. Only the interior response is used. Composite Simpson quadrature computes the weak score from the receiving field. A separate direct integral uses both fields as a numerical reference.

| Initial levels | First field point score | First field weak score | Second field weak score |
| --- | ---: | ---: | ---: |
| 1, 1 | 2.4244 | 0.9982 | 0.9869 |
| 1, 2 | 5.3517 | 3.9876 | 0.9737 |
| 2, 1 | **3.3963** | **0.9850** | 3.9648 |
| 2, 2 | 9.1911 | 3.9352 | 3.9124 |

The point threshold is about 2.883. The weak ratio threshold is 2. Both weak decisions agree with the initial partner on all four meshes. At 256 intervals per radial unit the largest difference from the direct ratio is below 0.000082. The numerical results test the implementation. The inequalities above give the analytical separation in the continuum.

**What this resolves.** Finite local recording, reciprocal influence and error tolerance can coexist with the mismatch the pulse experiment detects. Explaining a single geometry requires a stronger physical condition or a separate dynamical mechanism.
