# Can a carrier time its own experiment?

**R222 · An autonomous realization of the motion tests**

[Guide](README.md) · [Moving probes](Motion.md) · [Local inference](Patch.md) · [Checks](clock.py)

The motion argument uses a long flight between two controlled operations. If the clock already carries the desired geometry, the test risks circularity. The following model can use **one more particle with the very dispersion being tested** to control both reversals. The energy stays bounded as the flight grows. The apparatus grows in extent and supplies a collective interaction.

## 1 · The trap in simply adding a battery

Write $F$ for the target particles' free energy, $S$ for either momentum involution, $\Delta(P)=F(SP)-F(P)$. A rigid switch $J$ commuting with the combined free Hamiltonian $H_0$ of targets and battery obeys

$$
 J^\dagger e^{-itH_0} J=e^{-itH_0}.
$$

The inverse switch acting on the same stored reference cancels the signal. Distinct switch origins matter. For example with battery energy $e\ge0$ exchange $(P,e)$ with $(SP,e-\Delta(P))$ where both energies are allowed and leave unmatched states alone. This gives a measure-preserving involution $J$ commuting with $F+e$. The second switch $e^{-iLe}J e^{iLe}$ composed after the first gives exactly $e^{-iL\Delta(P)}$ on paired inputs. The free intervening wait drops out. Here $L$ was written into the switch. Where does it come from physically?

## 2 · A static apparatus

Use the hypotheses and packets of [Motion](Motion.md). Each launch support and its image together lie on an invariant momentum set with $|\Delta|\le\epsilon=K\delta^2$ for some fixed $K>0$. This follows from both uniform expansions even on a failing band. The transformation of momentum variables acts as a self-adjoint unitary $S$ there.

Add a timer with free dispersion $h(D)$ on its own coordinate space, $D=-i\nabla_x$. Choose any momentum $k$ with nonzero velocity. Use affine coordinates making that velocity the first coordinate vector. Call the corresponding position coordinate $q$. No relation between velocities of different species is used. We require

$$
 |h(k+\xi)-h(k)-\xi_1|\le L|\xi|^2 .
$$

Any band twice continuously differentiable near $k$ with globally bounded gradient meets this condition by Taylor expansion locally and linear growth outside. Thus we can take any of the admissible dispersions in Motion, including its explicit failing example. Coordinate norms for estimates can be changed with the constants.

Use a smooth angle $\theta(q)$ rising from zero to $\pi$ on $[-b,0]$ and from $\pi$ to $2\pi$ on $[T,T+b]$, constant elsewhere. Scale fixed ramp shapes so derivatives of orders one and two are bounded by constants times $b^{-1},b^{-2}$. Put

$$
 G=(I-S)/2,\quad W(q)=\exp(-i\theta(q)G),\qquad
 V(q)=i W'(q)W(q)^\dagger=\theta'(q)G .
$$

Since $G$ is an orthogonal projection, $W$ is identity outside the two stations and their intervening flight, and is $S$ on the plateau. The static generators on the paths of a degenerate bit are

$$
 H_0=F+h(D),\qquad H_1=F+h(D)+V(q).
$$

The interaction is positive, supported on the ramps, with norm $O(1/b)$. Both generators are self-adjoint and semibounded by bounded perturbation. The direct sum conserves its full energy. The interaction preserves the targets' total momentum. The spatial profile supplies a rest frame and can exchange timer momentum.

Launch a smooth normalized envelope of radius $b$ centred at $q=-3b$, with carrier $e^{ik\cdot x}$, using a fixed compactly supported shape scaled in all timer coordinates by $b$. Use the same timer in superposition on both arms and trace it out after passage. For fixed central target momenta the initial mean energies are bounded independently of flight length, by the finite target supports and growth bound on $h$. Conservation and positivity of $V$ then bound mean free energy throughout. This excludes the cost to fabricate a profile of growing length.

## 3 · Proof with a controlled error

First replace $h(D)$ by its tangent at $k$. Removing the carrier and its scalar phase gives translation at speed one. On arm 1 conjugation by $W$ removes the potential since $W D_q W^\dagger=D_q+V$. The new generator on envelopes is $D_q+Q(q)$ with $Q=W^\dagger F W$. Arm 0 has $Q=F$. The conjugations act trivially on the initial and final translated supports at time $t_f=T+6b$.

Along each characteristic the solution is the translated envelope times the unitary $U(q,q-t)$ obtained by integrating $Q$ from $q-t$ to $q$, then multiplied by $W(q)$ on arm 1. Write $f=(F+SFS)/2$. This commutes with $S$ and all $Q$. Thus $`\|Q-f\|\le\epsilon/2`$ and $`\|Q'\|=O(\epsilon/b)`$ on the invariant set. Differentiating the endpoints gives

```math
 \partial_q U=-i Q(q)U+iUQ(q-t),\qquad
 \|\partial_q U\|\le\epsilon,\quad
 \|\partial_q^2 U\|=O(\epsilon^2+\epsilon/b).
```

The $f$ terms cancel before either estimate. The translated envelope has first and second derivative norms $O(1/b)$ and $O(1/b^2)$, as does $W$ in operator derivative norms. Thus the full ideal envelope's second derivative norms are $O(b^{-2}+\epsilon/b+\epsilon^2)$ uniformly throughout the flight, also in transverse directions.

By Fourier transformation the true dispersion minus its tangent on this ideal evolving packet has norm bounded by a constant times that second derivative bound. Integrate the residual against the true unitary by Duhamel's formula. This costs $O((T+6b)(b^{-2}+\epsilon/b+\epsilon^2))$ in state norm. The tangent serves only in this estimate. The model timer always has its original semibounded energy.

In the translated solution every characteristic crosses the full plateau, where $Q=SFS$. Replacing the ramps by free $F$ in this conjugated frame costs at most $2b\epsilon$ by the integrated difference of generators. The resulting relative unitary is $e^{-iT\Delta(P)}$, independently of the initial timer coordinate, since $F$ and $SFS$ are commuting multiplication operators. The common timer factors out. Consequently the error in fringe contrast is at most

$$
 O\big(b\epsilon+(T+6b)(b^{-2}+\epsilon/b+\epsilon^2)\big).
$$

Take $b=(T/\delta^2)^{1/3}$. Under $T\delta^3\to\infty$ and $T\delta^4\to0$ we have $b/T\to0$ and the error is $O((T\delta^4)^{1/3})$. At $T=\delta^{-7/2}$ this is $O(\delta^{1/6})$. The proof is uniform over the launch packets and passes to mixtures. The same estimate holds in a final read window of width $b$ about $t_f$ since all translated packets are then past the second ramp and additional evolution is common. A position check beyond the last ramp there succeeds with probability tending to one.

## 4 · The remaining physical premise

This realizes the limiting test without ideal pulse timing or a fresh coherent battery. It works for dispersions that fail the visibility requirement too. That rules out deriving relativistic motion from the mere ability to build the timer. The experiment still assumes the controlled collective momentum operation, preparation and readout, the static profile and one parameter of unitary evolution. Locality in the timer coordinate says little about operating on spatially separated targets. The [separate-station protocol](Separate.md) replaces this operation with individually programmed momentum kicks. It still needs a physical phase profile.

Autonomous quantum control by clocks has extensive precedent. For a finite-dimensional construction and a different resource regime see [Woods, Silva and Oppenheim](https://arxiv.org/abs/1607.04591). The calculation here concerns the specific small energy differences, spatial scaling and general timer dispersion above. It uses no measured visibility data.
