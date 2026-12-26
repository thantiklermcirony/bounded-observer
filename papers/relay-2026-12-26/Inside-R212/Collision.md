# A collision that the shared geometry cannot predict

[Guide](README.md) · [Two kinds of hidden dynamics](Context.md) · [Numerical replay](collision.txt)

Take two classical massless real fields $X,Y$ with standard kinetic terms, the same Lorentzian geometry, and $U=\lambda X^2Y^2/2$, $\lambda\ge0$. For every coupling they satisfy the [four contact conditions](Dynamics.md). Both the kinetic matrix and every small-disturbance front coincide. The linearized mass matrix at the origin vanishes for all couplings. In the regions where only one pulse is present, even the potential energy is identical.

Launch two plane pulses in opposite directions. Use $u=t-x$, $v=t+x$ with no transverse variation. Write $f(s)=\sin^4(\pi s)$ on $[0,1]$ and zero elsewhere. The incoming profiles are $X=f(u)$ and $Y=f(v)$ before overlap. The infinite plane idealization has finite energy per unit transverse area. Equally one can take the two transverse directions periodic. This is a local collision calculation on the overlap square, rather than a claim of a complete scattering theory.

The classical equations give

$$
4X_{uv}=-\lambda XY^2,\qquad 4Y_{uv}=-\lambda YX^2.
$$

With the incoming data on $u=0$ and $v=0$, define $`\mathcal I h(u,v)=\int_0^u\int_0^v h(s,t)\,dt\,ds`$. For $\lambda=1/32$ the solution on the square is the fixed point

$$
(X,Y)=(f(u),f(v))-\tfrac1{128}\mathcal I(XY^2,YX^2).
$$

On the closed ball of radius $R=9/8$ in the maximum norm of both continuous components, the map stays inside the ball since $`1+R^3/128<R`$. Its Lipschitz constant is at most $3R^2/128<1$ by telescoping three factors and using the area bound one. Contraction gives a solution and the integral equation gives the required derivatives. Its distance from the incoming pair is at most $R^3/128$.

After the first iteration the corner value for $X$ is

```math
-\frac1{128}\int_0^1 f(s)\,ds\int_0^1 f(t)^2\,dt
=-\frac1{128}\frac38\frac{35}{128}
=-\frac{105}{131072}.
```

The two integrals follow by reducing the even sine powers. The error from using this iteration instead of the exact solution is at most $3R^5/128^2$. Hence

$$
X(1,1)<-0.00047 .
$$

For $\lambda=0$ the reading is exactly **zero**. These are distinct field values for identical incoming waves with the same cones. The sign is a finite prediction distinguishing **two specified models** in the stated units. No assumption on the sign of $X$ throughout the square is used. [Lean](Collision.lean) verifies the scalar product and error estimates. [The calculation](collision.py) solves the integral equation on successively finer grids. The analytical separation uses no grid extrapolation.

With stronger access an observer could measure the initial acceleration with both fields nonzero and gradients fixed, which directly tests the local force. [Reconstruction](Inverse.md) generalizes that observation.
