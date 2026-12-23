# What still escapes the memory?

**R64 · The leading error of the three-level read**  
[Main theorem](../Return.md) · [Packet estimates](../Packet/README.md) · [Interval calculation](check.py) · [Results](results.txt)

The three phases separate perfectly in the limit of the [specified growing apparatus](../Return.md). At small but nonzero strength the quantum shape and field variables carry a little information about which level was involved. Here we calculate the first term of the resulting error for a fixed Fourier measurement. A particularly simple lower bound comes from the very second moment that provides phase separation.

All calculations use the coherent initial packet of Return §2. Throughout, $\tau=\tau_0$, $T=\tau_0(2)$ and $d\tau=dV/R_0$. Here $D_0$ is the radicand on the reference path at zero strength. We take $h=\gamma\epsilon^4$ exactly, with the exact calibration of Return §4. The size and shape settings are held to the accuracy assumed there. This expansion is not a bound on arbitrary equipment.

## 1. A fixed frame for the calculation

For each branch remove the carrier, its action and the common-dilation coordinates of its *flat unbiased* trajectory. Subtract the exact scalar phase from the difference of the two symbols evaluated at that reference center as in (5) of Return. The remaining equation acts on scaled fluctuations with $[Q_i,P_j]=i\delta_{ij}$. The initial envelope is the unit-width product Gaussian $\varphi$. The classical carrier position, momentum and action are common at exit, so this comparison does not hide terminal separation in a branch-dependent translation. The true packet can move relative to this frame.

In zero-strength time the scaled generator on a transported Gaussian times any fixed polynomial has the form
$$
 \mathcal Q_{0,j}+\epsilon\mathcal Q_{1,j}+O(\epsilon^2).
$$
This statement is in the norm of its action on these states. The operators need not be bounded on the full rescaled space. More explicitly, use the scaled Weyl Taylor bound in [Packet §2](../Packet/README.md). The third-degree remainder of the reference symbol after division by $h$ is $O(\sqrt h)=O(\epsilon^2)$. For the difference symbol the linear term in the $\sigma$ direction is order $\epsilon^3/\sqrt h$, all other linear terms are $O(\epsilon^4/\sqrt h)$, and the quadratic remainder is $O(\epsilon^2)$. Replacing $\tau_\epsilon$ by $\tau$ in the time multiplier costs order $\epsilon^2$. Equivalently work in $V$ and use $dV=R_0 d\tau$ throughout. The order-zero operator is the reference quadratic evolution of Return §5 at $\epsilon=0$.

To verify first-order perturbation theory, insert the zero-order solution plus its first integrated interaction-picture correction into this scaled equation. These vectors are Gaussians times polynomials of degree at most two with uniformly bounded Schwartz seminorms on this interval. The terms of order zero and one cancel. The remaining error is $O(\epsilon^2)$ by the same estimates, including when applied to the polynomial. Unitarity integrated over the fixed interval makes the final vector error $O(\epsilon^2)$. The scalar phase left out of the limiting Fourier convention differs by $O(\epsilon^2)$ as well. No uniform Dyson series for an unbounded Hamiltonian is needed.

## 2. Two kinds of residual information

Let $(Q,P)$ be the initial scaled scalar operators and $(Q_e,P_e)$ the initial scaled shape operators projected on the branch unit vector $e=n_j/|n_j|$. In the interaction picture the scalar propagates freely, with position $Q+\tau P$. The first-order generator has two parts.

**Scalar displacement.** The $\sigma$ derivative in the previous estimate produces
$$
 -\frac{K}{\sqrt\gamma}X_j(\tau)\tau(Q+\tau P),\qquad
 X_j=V^{4/3}e^{-2l_j z}.
$$
Define $`a_j=\int_0^T X_j\tau\,d\tau`$, $`b_j=\int_0^T X_j\tau^2\,d\tau`$. Their contribution is linear, changing the parity of the scalar Gaussian. The nuisance parameter $\beta$ has no $\sigma$ derivative and enters only at higher order after phase cancellation.

**Correlation with shape.** In the Hessian of the square root the only order-one-in-$`\epsilon`$ term after the constant part comes from the cross between $`P_*=\epsilon`$ and the longitudinal derivative pair $(-d,v)$ in Return §5. Its coefficient in $\mathcal Q_{1,j}$ is
$$
 -\frac{P}{2D_0}(v p_y-d y).
$$
The $\epsilon$ derivative of the remaining coefficients at zero vanishes since the designed material and volume rate depend on $\epsilon^2$. Here $y=b_0 Y$, $p_y=(P_Y+mY)/b_0$ are longitudinal fluctuations in the zero-order flow. Define $C_q,C_p$ by

```math
 C_q Q_e+C_p P_e=\int_0^T\frac{v(P_Y+mY)/b_0-d b_0 Y}{2D_0}\,d\tau ,
```

where $`\dot Y=P_Y,\ \dot P_Y=-3VLF\,Y`$ and initial values are $Q_e,P_e$. The scalars $C_q,C_p$ are the same for each branch by cyclic symmetry. The integrated correction to the state, after removing a common endpoint unitary, is $i\epsilon L_j\varphi$ where
$$
 L_j=\frac{K}{\sqrt\gamma}(a_j Q+b_j P)+P(C_q Q_e+C_p P_e).
$$
Both terms have zero expectation. They are orthogonal on the initial product state because the first leaves the shape state unchanged and the second is odd in the shape variables.

## 3. Probability loss and a measurement-independent lower bound

Remove the ideal phase of the true label. Projection of the three-branch state onto the other two labels subtracts the mean of the three branch vectors. Squaring the norm gives

```math
 1-p_K=\frac{\epsilon^2}{3}\sum_j\|(L_j-\bar L)\varphi\|^2+O(\epsilon^3),
 \qquad \bar L=\tfrac13\sum_j L_j .
```

The unit vectors $e$ sum to zero. Each initial quadrature has variance $1/2$ and the symmetrized position-momentum covariance is zero. Let $`\mathrm{Var}_3`$ denote variance with weights $1/3$. The result is

```math
 \boxed{\quad
 1-p_K=\epsilon^2\left[\frac{C_q^2+C_p^2}{4}
 +\frac{K^2}{2\gamma}(\mathrm{Var}_3 a+\mathrm{Var}_3 b)\right]
 +O(\epsilon^3).\quad} \tag{1}
```

This includes an error common in size to the three laws from the correlations with shape, and a larger term for either curved law. In particular $b_j-\bar b=2j\Delta$ by design. For $|K|=1$ this one term forces the error coefficient to be at least
$$
 \frac{4\Delta^2}{3\gamma}=\frac{16\pi^2\gamma}{27}>0 .
$$
The second moment that makes the labels different also prevents the leading scalar displacement from being identical.

**Can another measurement of the same memory remove this loss?** For equal prior weights the answer at this order is no. Let $\rho_K$ be the reduced memory matrix and $v_K$ its ideal label. Since every $L_j$ has zero expectation, tracing out the packet removes the entire first-order correction. Thus $`\rho_K=v_Kv_K^*+O(\epsilon^2)`$ in operator norm. In the splitting along $v_K$ and its orthogonal complement write its blocks as $p_K$, off-diagonal vector $d=O(\epsilon^2)$ and block $B=O(\epsilon^2)$. The largest eigenvalue $\lambda$ is at least $p_K$ and tends to one. The eigenvector equation gives $`\lambda-p_K=d^*(\lambda I-B)^{-1}d=O(\epsilon^4)`$, so changing a projector by following this eigenvector cannot repair the quadratic loss.

For a general three-effect measurement $M_K\ge0$ with $\sum M_K=I$, let $d_K=1-\langle v_K,M_Kv_K\rangle$. It suffices to consider measurements at least as good on average as the Fourier read. Since the matrices differ from ideal by $O(\epsilon^2)$, these measurements have $\sum d_K=O(\epsilon^2)$. Completeness and positivity give
$`\sum_K \mathrm{tr}[(I-v_Kv_K^*)M_K]=\sum_K d_K`$ and the off-diagonal block norm of $M_K$ is $O(\epsilon)$ by Cauchy–Schwarz. Hence
$$
 \mathrm{tr}(\rho_K M_K)
   \le p_K(1-d_K)+O(\epsilon^3)\le p_K+O(\epsilon^3).
$$
The Fourier measurement therefore attains the optimum **average** success through quadratic order. This is a statement about access to the three-level memory alone, for this initial packet. It does not bound a different preparation or a measurement also accessing the gravitational and scalar degrees of freedom.

## 4. A numerical target for independent checks

The [enclosures](results.txt) give the following leading coefficients, rounded for display. The second column of values uses the [repaired material](../Sound/README.md). In §§1–3 use its recalibrated profile and moments, with $D_0=V(M+LF+\eta s^2)$, $\dot P_Y=-3V(LF+\eta)Y$ and $\eta=1/256$. The symmetry and parity arguments are unchanged.

| Quantity | Original | Revised |
|---|---:|---:|
| Flat coefficient of $\epsilon^2$ | $`1.09752\,10^{-13}`$ | $`3.90872\,10^{-19}`$ |
| Either curved law, coefficient of $\epsilon^2$ | $`4.04853\,10^{-6}`$ | $`4.36310\,10^{-9}`$ |
| Analytic floor for either curved law | $`3.66551\,10^{-7}`$ | $`4.39403\,10^{-10}`$ |
| Curved coefficient times volume coefficient | $64.5980$ | $58.0748$ |

For either curved law multiply the calibrated volume per action unit by the error probability and by $\epsilon^2$. Equation (1) gives
$$
 \lim_{\epsilon\to0}\epsilon^2
 \frac{\mathcal V}{\hbar_{\rm eff}}(1-p_K)
 \ \ge\ \frac{16\pi^2}{27}\simeq5.84865 .
$$
The same cancellation of $\gamma$ applies to any fixed design satisfying the moment identities and error expansion above. The lower bound concerns the specified packet and read. It is independent of how the drive amplitude enters $\gamma$. Here the repair multiplies the calibrated volume by 834.20 and divides the leading curved error coefficient by 927.90. The smaller error at equal launch strength comes with a larger apparatus. This comparison does not optimize over materials, packets or joint observations.

Those very small numbers do **not** justify quoting a finite success percentage. Higher terms can dominate at accessible launch strengths, especially since $\gamma$ is small. Preparing a packet and calibrating the relative energy offsets to the necessary accuracy are additional physical problems.

The [replay](check.py) imports the calibrated enclosures from [Cycle](../Cycle/check.py) and [Sound](../Sound/check.py). It solves the two real basis solutions for $Y,P_Y$ with the power series recurrence, using 96 volume boxes. On each it encloses the time and four oscillator variables by the starting values enlarged by four times the step on each side. A strict integral first-exit test checks all five. The coefficients of the antiderivative through order 15 use the start enclosures. Order 16 is bounded using the entire box. Extra series terms cover differentiation of the path and the positive dilation. The determinant of the endpoint basis matrix must enclose one, and all three identities for $b_j-\bar b$ are checked. The proof concerns small $\epsilon$ with the exact phase settings. Numerical enclosures are of the coefficients, not of a simulation of a full quantum universe.
