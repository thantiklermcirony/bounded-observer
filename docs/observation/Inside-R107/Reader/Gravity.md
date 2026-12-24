[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R107/Reader/Gravity.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# Include the clock, the field and the switch in the expansion

[R107](../README.md) · [Geometry and readings](README.md) · [Finite apparatus](Device.md) · [Arithmetic](../../../../papers/observation-2026-12-24/Inside-R107/Reader/check.py) · [Output](../../../../papers/observation-2026-12-24/Inside-R107/Reader/results.txt)

The same unknown scale $R$ that modulates the signal evolves under the energy and pressure of the reader. This is a **homogeneous semiclassical model**. We vary a single scale using integrated energy. Quantum expectation values source that classical variable. This is an explicit choice of joint dynamics. Local curvature, gravitational fluctuations, anisotropic gravitational modes and the gravitational response to individual outcomes have not been included.

## 1. One constraint and the energy account

Use the proper-time Hamiltonian constraint
$$
\mathcal C=-Vg(p_V)+\frac{D}{V}+\frac{3d^2(32A)^3}{2R}
                  +\frac{\langle\psi,\mathcal H(R)\psi\rangle}{A}=0,
\qquad V=(32A)^3 R^3 .
$$
Here $D>0$ is the stiff source strength, $g=p_V^2$ or $\sin^2(\lambda p_V)/\lambda^2$ with $\lambda=2A/v$. The last two terms are the uniform Maxwell flux and the [apparatus with all retained wave modes](Device.md). Evolve $(V,p_V)$ canonically and $i\partial_t\psi=\mathcal H(R)\psi$, $t=\tau/A$. The norm of the state is preserved. The state contribution to the derivative of the expected energy at fixed $V$ vanishes since $\mathcal H$ commutes with itself. Thus the constraint is preserved by the Hamilton equations. Apart from geometric work there is no external power term. This accounts for use of prepared resources, not the creation of the initial state.

Let $\rho_{\rm tot}$ be the sum of the three positive matter energies divided by $V$ and $P_{\rm tot}$ the pressure obtained by minus the volume derivative at fixed state. Then
$$
\dot V=-Vg'(p_V),\qquad \dot p_V=g+\ P_{\rm tot}=\rho_{\rm tot}+P_{\rm tot}.
$$
Dots are proper-time derivatives. The stiff component has pressure equal to density. Flux has one third its density as pressure. Write $h=\langle\mathcal H\rangle$, so $P_{\rm app}V=-\langle R\partial_R\mathcal H\rangle/(3A)$.

## 2. Positivity and a bound on apparatus stress

For $1/2\le R\le3$ write $T=A H_\gamma/R$, $M=A\Gamma d/R^2$, $X=A\Gamma E_\rho/R^2$ and $`U=A\Gamma^2\|\rho\|_2^2/(2R^3)`$. Use these as quadratic forms before compression. We have $0\le M\le 10^{12}$, $0\le U<1$. For the fluctuating cross term,
$$
|\langle X\rangle|\le \epsilon\langle T\rangle+\epsilon^{-1}\langle U\rangle .
$$
Indeed the annihilation coefficients of $E_\rho$ have squared norm at most $`\|\rho\|_2^2/2`$ after division by $\sqrt k$. Apply Cauchy–Schwarz to the annihilation expectation with $\Gamma\psi$ on the other side, double for the adjoint, then use $2ab\le\epsilon a^2+b^2/\epsilon$. Restriction of the form to any finite subspace preserves this estimate. No norm of the largest retained mode occurs.

At $\epsilon=1/2$, positivity of the shifted clock, $G$ and $M$ gives $h\ge S-1+\langle T\rangle/2$. At $\epsilon=1/4$,
$$
|\langle R\partial_R\mathcal H\rangle|
\le 1.5\langle T\rangle+2\cdot10^{12}+11\le3h .
$$
Hence $|P_{\rm app}|\le \rho_{\rm app}$ for the homogeneous pressure and $|d\log h|\le3|d\log R|$. In the initial state $h_i<4\cdot10^{28}$ from the clock band, pulse norms and vacuum. The positive E trajectory is increasing in volume. The B trajectory has at most one minimum since $p_V$ increases on its chosen branch. Inside the trial scale range the log variation is at most $2\log6$, giving
$$
h\le6^6 h_i < 2\cdot10^{33}.
$$
This estimate includes any excitation generated during the switch. It does not bound a pointwise energy density.

## 3. Consistent initial data

Start at $t_i=-1/16$ with $R_i=R_{\rm template}(t_i)$. Use $p_V<0$ in E with $1/(A\sqrt{\rho_i})=2/u+2t_i$. For B take $-\pi<\lambda p_V<0$ and $-\cot(\lambda p_V)=Y(t_i)=w+v(t_i-1)$. This sets $\rho_i=g(p_V)$ in both cases. Choose the scalar energy as the positive residual in the constraint. Since
$$
A^2\rho_i R_i^6=\frac{u^2}{4}\quad\text{or}\quad \frac{v^2}{4[1+(w-v)^2]}\ \ge\ \frac1{37},
$$
and the two extra components together satisfy
$$
A^2(\rho_{\rm flux}+\rho_{\rm app})R^6
=\tfrac32 b^2\kappa^2R^2+\frac{hR^3}{32^3A^2}
<6\cdot10^{-9},
$$
we have $A^2\rho_{\rm stiff}R^6>1/40$ initially, and this product is conserved. Throughout this trial range the extra fraction $f=(\rho_{\rm flux}+\rho_{\rm app})/\rho_{\rm tot}$ is below $10^{-6}$. In particular
$$
0\le e=1-\frac{\rho_{\rm tot}+P_{\rm tot}}{2\rho_{\rm tot}}\le f .
$$

## 4. Close the scale estimate without assuming the desired trajectory

In E introduce $Z=1/(A\sqrt{\rho_{\rm tot}})=-1/(Ap_V)$. In B use $Y_{\rm act}=-\cot(\lambda p_V)$. With derivatives in $t$ the exact equations give
$$
Z'=2(1-e),\qquad Y_{\rm act}'=v(1-e)
$$
in their respective models. They are regular at the B minimum. Starting from the prescribed initial conditions the errors relative to $Z_0=2/u+2t$ and $Y=w+v(t-1)$ are at most $8\cdot10^{-6}$ and $12\cdot10^{-6}$ over a duration below four. Since $Z\ge3/8$, the log density change relative to E's template is at most $16\cdot10^{-6}/(3/8)$. In B the density is proportional to $(1+Y_{\rm act}^2)^{-1}$ with log slope at most one. This gives at most $12\cdot10^{-6}$.

The product $\rho_{\rm tot}(1-f)R^6$ is constant. Its initial comparison to the corresponding template product contributes the ratio $(1-f_i)/(1-f)$, whose log is below $2\cdot10^{-6}$ in modulus. Thus on the trial region
$$
\boxed{|\log(R/R_{\rm template})|<10^{-5}} .
$$
Both template scales stay between $0.54$ and $2.4$ by the parameter ranges. The perturbed solutions stay strictly inside $[1/2,3]$, so a first exit is impossible. The finite equations are smooth there, the state stays on its unit sphere and the finite momentum coordinates stay bounded. Existence continues through $t=3$. This proves the estimate used by the register calculation without first assuming negligible response.

## 5. Scope of the word local

The source that carries the switch and memory has support in one comoving cube. The background flux is a resource supplied throughout the model. Integrated stresses and a comoving profile do not prove a relativistic microscopic device can enact the joint interactions. The initial energy carried by each preparation is included, but producing that preparation is a separate problem. An exact Einstein initial-data example with spatial structure is given in [Loading](../Loading/README.md). Its sources are classical. It cannot be substituted for the quantum apparatus above. A fully local theory for B remains especially problematic.
