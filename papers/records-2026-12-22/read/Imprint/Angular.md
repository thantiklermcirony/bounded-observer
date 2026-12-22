[All studies](../../ORDER.md) · [Original source](../../collection/Imprint/Angular.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# What first reveals the curved reference system?

[Guide](README.md) · [Original separation](../Structure/Split.md) · [Gravitating radiation](Bath.md) · [Calculation](../../collection/Imprint/angular.py) · [Output](../../collection/Imprint/angular.txt)

**Density and bulk motion can follow flat equations exactly on the closed sphere. A freely travelling radiation field also responds to the changing directions of the reference system.** Its first direct coupling in the variables below is a quadrupole, a difference between intensities along different axes. We give the reciprocal coupling, its sign, an energy check and a limit on its direct size.

## 1. Before and after subtracting the marker velocity

Use the unit round sphere, $a=a_0/y$, $w=a_0^{-2}=10^{-7}$, scalar harmonic $Y$ of degree $n\ge2$, $\ell=n(n+2)$ and $k^2=\ell/a^2$. Use cosmic time and longitudinal coordinates as in [Scalar](../Structure/Scalar.md). Divide non-marker energy, pressure, momentum and stress by $\kappa=4K$. Write

```math
 h_j=\rho_j+p_j,\qquad \delta T^0{}_i=-U_j D_iY,\qquad
 \delta T^i{}_k=\delta p_j\,Y\delta^i_k+(\pi_j/2a^2)(D^i D_kY)_{\rm TF}.
```

Sum over species if no subscript appears. Assume separate conservation. The background obeys $\dot H=-h$ since the identity marker stress cancels the curvature term. Repeating the constraint and trace-free steps of Scalar gives
$$
 \Psi-\Phi=4r+\pi,\qquad \ddot r+3H\dot r+k^2r=-\pi/a^2 ,
$$
$$
 \dot\Psi+H\Phi=U+\dot r,\qquad
 -k^2(\Psi-r)=\delta\rho+3H(U+\dot r).
$$
Conservation gives
$$
 \dot{\delta\rho_j}+3H(\delta\rho_j+\delta p_j)=3h_j\dot\Psi-k^2 U_j,
\qquad \dot U_j+3H U_j=h_j\Phi+\delta p_j-(\ell-3)\pi_j/(3a^2).
$$
In particular $`D_i(D^iD_kY)_{\rm TF}=-2(\ell-3)D_kY/3`$ by the sphere Ricci tensor.

Put $\tau=3\dot r/k^2$, so $\dot\tau=-H\tau-3r-3\pi/\ell$. Define
$$
 P=\Psi-r+H\tau,\quad F=\Phi-\dot\tau,\quad
 \widehat{\delta\rho_j}=\delta\rho_j-\dot\rho_j\tau,\quad
 \widehat{\delta p_j}=\delta p_j-\dot p_j\tau,\quad
 \widehat U_j=U_j-h_j\tau,\quad \Pi_j=(1-3/\ell)\pi_j.
$$
Then
$$
 \boxed{\dot P+HF=\widehat U,\quad -k^2P=\widehat{\delta\rho}+3H\widehat U,\quad P-F=\Pi}.
$$
In conservation replace the perturbations by their hats, $\dot\Psi$ by $\dot P$, $\Phi$ by $F$ and $(\ell-3)\pi_j/a^2$ by $k^2\Pi_j$. These equations are exact. The energy cancellation uses $k^2\tau=3\dot r$, $\dot\rho_j=-3Hh_j$. The momentum cancellation uses $\dot h_j=-3Hh_j+\dot p_j$.

When the pressure and interaction rules close in these variables with no shear stress, each allowed scalar mode obeys the corresponding **flat** evolution at its discrete frequency. This includes perfect radiation and pressureless matter with their usual linear equations, and the phase when its own wave equation is retained. An initial marker wave still changes raw metric measurements. Shear stress needs an evolution rule, which need not agree with a flat theory.

## 2. Which angular information is missing?

Consider a freely propagating massless species with isotropic thermal background. Let $d\eta=dt/a$, $\mathcal H=a'/a$, $T=\tau/a=3r'/\ell$. Primes denote conformal time. Write $\mathcal D$ for streaming one unit of distance in direction $e$ with the direction parallel transported. Use the temperature shift $\Theta$ in the local normal frame. With $e$ pointing along propagation,
$$
 (\partial_\eta+\mathcal D)\Theta=\Psi'Y-\Phi\mathcal D Y.
$$
This follows from first-order gravitational redshift, or the collisionless limit of [Ma and Bertschinger](https://arxiv.org/abs/astro-ph/9506072). Define $\widehat\Theta=\Theta+\mathcal H T Y+T\mathcal D Y$. Its first two angular moments give the adjusted density and momentum above. Since $\Psi=P+r-\mathcal HT$ and $\Phi=F+T'+\mathcal HT$,
$$
 \boxed{(\partial_\eta+\mathcal D)\widehat\Theta=P'Y-F\mathcal D Y+
 T\left(\mathcal D^2Y+\ell Y/3\right)} . \tag{1}
$$
The last bracket is $`e^i e^j(D_iD_jY)_{\rm TF}`$. Its angular mean and dipole vanish. The quadrupole is unchanged by either correction to $\Theta$. Take the trace-free second moment of the left side. It is $`2T(D_iD_jY)_{\rm TF}/15`$ by the unit-sphere fourth moment. Projecting onto the known Hessian recovers $T$ without separating $P'$ and $F$. Scattering adds a collision term that must be measured or modelled. The recovered coefficient must satisfy
$$
 T''+2\mathcal H T'+(2\mathcal H'+\ell)T=-3\pi'/\ell .
$$
This follows by differentiating the marker equation. An observer at one position and time cannot obtain all the derivatives in (1) from a temperature power spectrum alone.

## 3. The reciprocal coupling

Use angular mean and spatial integral with $\int Y^2=1$. Let $Q_j$ contract the order-$`j`$ symmetric trace-free derivative of $Y$ with $j$ directions $e$. Thus $Q_0=Y$, $Q_1=\mathcal D Y$, $Q_2$ is the bracket in (1). In this basis
$$
 \mathcal D Q_j=Q_{j+1}-d_j^2 Q_{j-1},\qquad
 d_j^2=\frac{j^2(\ell+1-j^2)}{4j^2-1}.
$$
One verification uses the scalar representation on the three-sphere. The degree-$`n`$ harmonics restrict along a great circle to frequencies $-n,-n+2,\ldots,n$. The direction average of a propagated harmonic equals $Y\sin((n+1)t)/[(n+1)\sin t]$ at distance $t$ by the zonal addition rule. Thus the spectral measure of $-i\mathcal D$ at $Y$ is uniform on that grid. Orthogonalizing successive derivatives gives the monic orthogonal polynomials on the grid. The recurrence above is equivalently the scalar hierarchy of [Hu et al.](https://arxiv.org/abs/astro-ph/9709066) in an orthonormal convention.

For detail, on $x=0,\ldots,n$ the monic order-$`j`$ polynomial is $j!\Delta^j[x^{\underline j}(x-n-1)^{\underline j}]/(2j)!$, using falling factorials and the forward difference. Summation by parts $j$ times kills lower degrees since the product vanishes on the first $j$ and the next $j$ points beyond $n$. Pairing with $x^j$ gives squared sum $(j!)^4\binom{n+j+1}{2j+1}/(2j)!$ by the binomial convolution. Take the ratio of consecutive squared sums and multiply by four for the grid spacing. This gives $d_j^2$. Traces of covariant derivatives reduce to lower derivatives by constant curvature and $\Delta_\gamma Y=-\ell Y$. Orthogonalization therefore gives $Q_j$, with leading coefficient one and lower angular degrees removed. At $j=n+1$ the norm vanishes. Thus $E_j=Q_j/(d_1\cdots d_j)$ has a finite skew streaming matrix.

For a species with coefficients $X_j$ of $\widehat\Theta$ in $E_j$ and density $\rho$ in units of $\kappa$, (1) gives
$$
 X_j'=-d_jX_{j-1}+d_{j+1}X_{j+1}+
 \delta_{j0}P'-\delta_{j1}d_1F+\delta_{j2}\frac{3d_1d_2}{\ell}r'.
$$
The fractional intensity is $4\Theta$ at first order. Its trace-free stress gives $\pi=16a^2\rho X_2/(15d_1d_2)$ for this species. Sum the stresses in $r''+2\mathcal H r'+\ell r=-\pi$. The signs can be checked without choosing a gravitational driving history. The cross terms proportional to $r' X_2$ in the derivative of
$$
 \mathcal E=\sum_{\rm species}\rho\sum_j X_j^2+
 \frac{\ell-3}{4a^2}(r'^2+\ell r^2)
$$
cancel exactly since $(d_1d_2)^2=4\ell(\ell-3)/45$. With $P'=F=0$ and no collisions only expansion losses remain. This quadratic estimate concerns the direct exchange. It is not the Hamiltonian of all perturbations.

## 4. An upper bound that does not truncate the hierarchy

Start with zero marker perturbation and velocity at $y=Y_i$. Let $M$ bound the absolute temperature quadrupole coefficient for each free-streaming species on this interval. Allow all radiation to supply such a stress up to $\sum\rho\le 3R y^4/2$, $R\le1.3\cdot10^{-7}$. The homogeneous marker propagator contracts the norm of $(\sqrt\ell r,r')$ in expansion. Thus $|r'(t)|\le\int^t|\pi(s)|ds$ with conformal limits. Free streaming preserves the Euclidean norm in the orthonormal angular basis. Compare the intensity with the solution omitting **only** the last term of (1), with the same initial data and same prescribed $P,F$. Its change in that norm is at most
$$
 \frac{24 R M}{5\ell}\int_1^{Y_i}\frac{z^2 dz}{H(z)}
       \int_1^z\frac{du}{H(u)}
 \le\frac{48 R M}{5\ell C_{\min}}
 \left[\tfrac23(Y_i^{3/2}-1)-(Y_i-1)\right].
$$
Here $`d\eta=-\sqrt w\,dy/H`$, $a^2=1/(wy^2)$ and $C_{\min}=0.00033(1-0.00005)$ from [Bath](Bath.md). At $b=\sqrt{w\ell}\ge2.5$ the result is below $4.34\cdot10^{-5}M$ from 10600, or $1.33\cdot10^{-6}M$ from 1060. This excludes large direct amplification by this route alone. It does not bound changes through $P,F$, scattering, the initial independent marker, spatial projection or the difference of curved and flat streaming matrices.

Run `python angular.py` for spectral and energy checks, a frozen-coefficient illustration of the exchange and the analytical margins.
