# Which observation actually measures the journey?

**R68 · Daniel John Murray · Bounded Observer programme**  
[Overview](../README.md) · [Two streams](../Meeting/README.md) · [Conservation test](../Shell/README.md) · [Calculation](check.py) · [Results](results.txt) · [Lean](Ages.lean) · [Compiler](Lean-log.txt)

Here is a control for the timing problem. Use the same gravitational trajectories and a different clock. A common shift of the two ages has no effect. A change in their difference changes the pointer. This comes at a measurable cost in the spectral width needed for the two alternatives to interfere at a local read.

## 1. A minimal clock

Use the same $\mu,2\mu$ and $L$ as in Meeting. Replace the internal rotors by two equal-gap two-state systems with $\omega=10/L$. Give the bare masses the values $`\mu-\omega/2,\,2\mu-\omega/2`$. Prepare one shared excitation in
$$
 |+\rangle=(|10\rangle+|01\rangle)/\sqrt2 .
$$
Either excitation location has the same combined rest energy. Each local mean excitation is $\omega/2$. The trajectory and source equations are exactly those of Meeting in the expectation-value model. Propagation gives
$$
 |\psi\rangle=(e^{-i\omega\tau_A}|10\rangle+e^{-i\omega\tau_B}|01\rangle)/\sqrt2.
$$
At reunion swap the logical qubit with a degenerate two-level pointer on A prepared in its own $|+\rangle$. Extend by identity outside the one-excitation sector. The carriers regain their original joint state. Their two local mean energies are unchanged for these inputs, so the same normal energy and momentum fluxes continue. The gate commutes with total internal rest energy, while changing individual excitation operators. The stable pointer has
$$
 P_-=\sin^2\left[\omega(\tau_B-\tau_A)/2\right].
$$
No programmed delay or spectral implementation of the gate is needed for this formula. The incoming entanglement, known gap, prepared pointer and ideal contact are inputs.

On the example path, recomputing the ages independently using the [compact equations](../Return/README.md) gives $(\tau_B-\tau_A)/L\simeq0.162691878317$ and **$P_-\simeq0.5280465$**. The elementary bounds on the trip alone give $`0.4<P_-<0.8`$. Equal elapsed times predict zero. A common addition to both ages cancels. Each separate excitation measurement gives a fair coin, independent of both ages.

## 2. An exact energy obstruction at the meeting

The preceding result uses classical momenta and gravity sourced by expectation masses. Now demand exact relativistic energy conservation in a separate local collision calculation. Write $r$ for the physical momentum magnitude at contact and $E(m)=\sqrt{m^2+r^2}$. With $d=\omega/2$, the two alternatives at fixed opposite momenta have total energies
$$
 E(\mu+d)+E(2\mu-d),\qquad E(\mu-d)+E(2\mu+d).
$$
Their difference in magnitude is $\Delta=g(2\mu)-g(\mu)$ with
$$
 g(m)=E(m+d)-E(m-d)=\frac{4md}{E(m+d)+E(m-d)} .
$$
For $r>0$, $E''(m)=r^2/(m^2+r^2)^{3/2}>0$, so $\Delta>0$. In the selected range $r=\mu/a(T)$ we enclose $1.6< L\Delta<2$. Equal total rest energy has thus missed a distinction resolved by the moving-frame Hamiltonian.

For sharp unequal energies, any effect commuting with the total energy has zero off-diagonal matrix element between them. Indeed $(E_1-E_2)M_{12}=0$. An energy-conserving collision followed by a degenerate stable pointer gives such an effect. The relative phase then disappears from every outcome probability. Use exact eigenstates in a discrete idealization or disjoint energy supports in the continuum. The statement assumes no additional coherent reference carrying the mismatch.

## 3. A physical variable that restores interference at one event

Restrict to the zero total three-momentum sector at the event. Above the common threshold $3\mu$ both channels are open. In a common energy-normalized basis $|E,j\rangle$, the two channels have different relative momenta fixed by the two-body mass shells. The [momentum formula](../Record/README.md) supplies these. Apply the logical swap **within each common energy sector**. The direct integral of the swaps is unitary, conserves total energy and total momentum, and permits recoil. It acts trivially on unopened sectors.

For normalized incident energy envelopes $f_0,f_1$ with assigned relative phase $\phi$, the resulting pointer satisfies

```math
 P_-=\tfrac12\left(1-\mathrm{Re}\,[e^{i\phi}\langle f_0,f_1\rangle]\right).
```

The overlap is the visibility for this readout. Choose equal real first Dirichlet sine envelopes of width $W$ with centres at the two incoming energies. For $t=|\Delta|/W\le1$, direct integration gives
$$
 \langle f_0,f_1\rangle=(1-t)\cos(\pi t)+\sin(\pi t)/\pi
 \ge1-\tfrac12(\pi t)^2 .
$$
The inequality follows from the norm of a translation bounded by the distance times the derivative norm. For $t\ge1$ the overlap vanishes. With $W=1024/L$ the supports lie safely above $3\mu$ since $P=2^{34}$ and both energies exceed $3.5\mu$. The overlap exceeds 0.99998, so the probability changes by less than $10^{-5}$ from the matched-envelope prediction **given that same incoming phase across the bands**. This is an exact energy-resolved contact calculation. A scan of overlap at controlled input phase is a quantitative test of the gate model.

## 4. The connection to propagation

The first calculation gives a self-gravitating trajectory and a phase in the hybrid description. The last gives an energy-conserving measurement for specified incident wave packets. A coherent pair of finite-width orbital packets must still propagate to that meeting with the required overlap, spatial coincidence and relative spectral phase. If they spread, separate by charge, or leave a distinguishable gravitational record, the assumption can fail. A complete calculation must obtain the complex overlap at the event from the launch data. In particular the number 0.5280465 is a prediction of the hybrid experiment. It has not been established for a quantized orbit or measured in nature.

[The follow-up](../Flight/README.md) obtains that overlap on a continuous covering line with a prescribed metric and an ideal energy-sector collision. The compact interacting problem remains open.

[The tests](check.py) cover the age integral, logical swap, spectral split and overlap formula. The [formal statements](Ages.lean) check the common shift, rest degeneracy, energy difference, disappearance of a cross term and visibility algebra.
