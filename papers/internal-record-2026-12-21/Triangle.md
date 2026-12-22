# One reversed link

Can a connected network fail to carry a slowly written sign even if the links are lossless? This test isolates a particular part of [the autonomous model](Mechanism.md). It uses externally timed constant couplings and one field. It does not simulate the full clock or gravitational dynamics.

**[D]** Analytical calculation with numerical cross-checks, awaiting independent review.

## 1. Exact comparison

On a triangle let $D_\sigma$ be the signed difference matrix with equal unit weights. Put $K=D_\sigma^tD_\sigma$. Prepare a spin in $+X$ at site 2, all nonzero field modes in their ground states and, when present, the total translation momentum in a centred Gaussian of standard deviation $s=0.1$. The strength and sign of the impulse at site 1 are $j=\pm1$. In detector branch $z=\pm1$ use
$$
 H_z=\tfrac12(P+d_z)^t(P+d_z)+\tfrac12u^t K u,\qquad d_z=j e_1-z\kappa e_2.
$$

Under free evolution set $S(t)=\sin(t\sqrt K)/\sqrt K$, with value $t$ on a zero mode. The free displacement $\Delta u=u(t)-u(0)$ has commuting components. Completing the square gives
$$
 e^{itH_0} e^{-itH_z}
 =e^{-id_z\cdot u(t)} e^{id_z\cdot u(0)}
 =e^{-id_z\cdot\Delta u-i d_z^t S d_z/2}.
$$
Here $H_0$ means zero shift. The last equality follows from the scalar canonical commutator.

Hence the coherence $C=\langle e^{itH_-}e^{-itH_+}\rangle$ is
$$
 C=\exp[2i j\kappa S_{21}(t)-2\kappa^2\mathrm{Var}(\Delta u_2)] .
$$
In each positive normal mode of frequency $\omega$ the displacement variance contributes $(1-\cos\omega t)/\omega$ times the square of its normalized component at 2. In the all-positive case the free mode adds $t^2s^2/9$. Measure $-Y$ with the convention $C=2\rho_{+,-}$. Its mean equals $`\mathrm{Im}\,C`$.

## 2. The difference between two otherwise identical triangles

For all signs positive the squared frequencies are $0,3,3$ and $S_{21}=(t-\sin(\sqrt3 t)/\sqrt3)/3$. Reverse the closing edge only. Now the squared frequencies are $1,1,4$, so at $t=2\pi$ every displacement and every shift phase returns to zero. The latter statement holds for any initial field state.

Choose $t=2\pi,\ \kappa=3/8$. Predict $j$ using the sign of the observed binary outcome. With all links positive the ideal success probability is **0.9333367**. With one reversed link it is **0.5000000**. Changing signs at both edges incident on one site is a relabelling provided the local reference is transformed too. [The calculation](triangle.py) checks the two branch evolutions independently by finite oscillator matrices and free-mode quadrature.

**Proposed check.** Randomize both signs of the input within each connection setting. Use separately calibrated mode frequencies and readout errors to predict the complex coherence at held-out times too. Compare against a model using graph connectivity alone and an ordinary harmonic model. A nonzero sign contrast at the predicted return outside the independently fixed timing, frequency and readout allowances would challenge this implementation. Standard quantum dynamics makes the same prediction with these couplings. A successful trial would not select the trace law over ordinary quantum mechanics.

A tiny defective edge can take a long time to reveal itself. For fixed positive weight on the reversed closing link, $S_{21}/t$ tends to zero because there is no zero mode. Set the weight to zero before taking the time limit and it tends to $1/3$. The two limits disagree. At short times an apparently conserved signal can therefore be a slow oscillation.
