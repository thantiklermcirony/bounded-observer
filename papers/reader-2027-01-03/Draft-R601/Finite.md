# Evolving the finite wave through the clock

**R601 · Synchronous linear response, numerical method**

[Sign test](Signs.md) · [Eulerian source](finite.py) · [268 and 512](finite.txt) · [346](odd.txt) · [Independent power series](Parity.md)

## Experiment

Take the [R595 material](../Draft-R595/Material.md) and the [R600 transverse momentum launch](../Draft-R600/Transverse.md) at wave vector $r(\cos\phi,\sin\phi,0)$. Use complex amplitudes, with separate real and imaginary launches understood. We integrate to the unperturbed proper-density cutoff with the active-side derivative. The moving endpoint contributes zero at first order. The observable is the first variation of the local material action. The hidden gas label is used by the simulator and withheld from the decision rule.

The background is [the R597 orbit](../Draft-R597/waves.py). At each time the coframe spatial metric is $g=\mathrm{diag}(g_1,g_2,g_3)$ and the mixed expansion $B$ is diagonal. The first two coframe axes rotate with angular rate 2 in the axial coordinate. Derivatives below are ordinary Cartesian partials with the answer expressed in that coframe. For harmonic $m$ in $\exp(2imz)$, the axial partial is $2im$ minus $J$ acting in each tensor slot, $J_{12}=2=-J_{21}$. The horizontal partials are multiplication by $ir(\cos(2z-\phi),-\sin(2z-\phi))$. The code shifts coefficient arrays without circular wrap. Start from the scalar iteration in Transverse section 3 with $u=1$, use 45 iterations and retain Cartesian displacements of up to 15 steps of four. Rotate both tensor indices. The zero-radius comparison continues the same direction.

## Equations implemented

Write $h=\delta g,\ T=\delta B,\ H=\mathrm{tr}(g^{-1}h)/2$. With the usual Cartesian Christoffel formula its variation is
$$
 C^k_{ij}=\tfrac12 g^{kl}(\partial_i h_{lj}+\partial_j h_{il}-\partial_l h_{ij})
 -(g^{-1}h)^k_l\Gamma^l_{ij}.
$$
Compute $\delta R^i_j=g^{il}(\nabla_k C^k_{lj}-\nabla_j C^k_{lk}-h_{la}R^a_j)$ with background covariant derivatives. Then

```math
 \dot h=2(gT+hB),\quad
 \dot T=-\mathrm{tr}(B)T-B\,\mathrm{tr}(T)-\delta R+
 \kappa[\delta S+I(\delta\rho-\mathrm{tr}\delta S)/2].
```

Here $S$ is the mixed stress. The final action is a separate scalar.

Resolve both transverse signs in each of the previously paired streams, retaining the two radiation pencils. For each stream let $p$ be covariant momentum, $V=g^{-1}p$, $E^2=m_s^2+p^TV$, $v=V/E$. Write $z_s$ for Eulerian perturbation of $p$ and $\sigma$ for the fractional perturbation of coordinate number. For the Cartesian components
$$
 \delta E=v^Tz_s-\tfrac12 v^T h V,\quad
 \delta v=[g^{-1}(z_s-hV)-v\delta E]/E,
 \qquad \dot\sigma=-\mathrm{div}(v\sigma+\delta v),
$$
$$
 \dot z_s=-(v\cdot\partial)z_s-(\delta v\cdot\partial)p+\delta F,\qquad
 F_i=\tfrac12 v^T(\partial_i g)V .
$$
Vary all three factors of $F_i$. In the momentum advection the derivative of the rotating background momentum must be retained. Per stream of weight $w$, add the first variations of $Dw(E,vp^T,p)$ to energy, mixed stress and covariant current, using fractional weight change $\sigma-H$. Here $D=1/\sqrt{\det g}$ on the background.

For reader coordinate number perturbation $b$ and momentum $P$, take $\delta D=D(b-H)$, $\delta p=p'(D)\delta D$ and $\mu=\rho'(D)$ using the material pressure and density. Evolve
$$
 \dot b=-\mathrm{div}(g^{-1}P)/\mu,\quad
 \dot P=-\partial\delta p/D,\quad
 \dot{\delta A}=2(D-3/8)\delta D .
$$
Add $\mu\delta D,\delta p I,DP$ to the respective gravitational sources. The material is at rest on the background so the perturbation in the path through the homogeneous integrand vanishes at first order.

## Checks and limits

The [first table](finite.txt) has 54 cases. The [second](odd.txt) adds 36. For each, propagate with harmonic radii 12 and 17 and time-step caps 0.025 and 0.012. The first calculation aligns the input with the first axis. The second uses the actual angle and transforms the measured phases back. The two calculations agree within $10^{-13}$ on the three printed coefficients before rounding. At nine time slices the Hamiltonian and momentum residuals and tensor symmetry defects stay below $`3\,10^{-11}`$. The checks also test the absent odd harmonics and the conjugate sides, and compare the continued zero launch to the R600 intervals.

The [power-series implementation](jets.py) instead integrates a hierarchy using the covariant metric rate and stream labels. Its six estimated zeros predict every measured sign in the two selected schedules. Both formulations use the same background and field equations. These are consistency checks. There is no validated enclosure of the full finite-frequency solution, no measured detector output and no empirical choice among physical theories.

The [additional bias](seventh.py) keeps all streams, replaces their weights by the same prescription at $1/12$, and recomputes the background and its density event. It has no precomputed R595 benchmark. The sign failure and the extra magnitude veto appear in [the decision argument](Signs.md).
