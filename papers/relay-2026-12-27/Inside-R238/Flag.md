# A complete comparison without a handedness convention

**Daniel John Murray · The Bounded Observer · R238 · Autonomous extension in the reduced quantum theory**

[Guide](README.md) · [One crossing](Crossing.md) · [Reference costs](Reference.md) · [Circuit and propagation tests](flag.py)

## 1 · The overlooked reflection

In the single circular [reference example](Reference.md), reflection of both pointer angles and of the first array indices takes $m$ to $-m$. The real entangled input is invariant. If every terminal effect is also invariant, both signs give the same distribution. The ideal imaginary off-diagonal comparison is odd. The signed decision uses an orientation.

More generally let $U$ reflect the apparatus and intertwine the histories. For an invariant effect the change in outcome probability is at most $D(\rho,U\rho U^\dagger)$, the trace distance of the two apparatus preparations, by moving the reflection to the input. This gives success at most $(1+D)/2$. The conclusion requires the stated symmetry of all remaining inputs and operations.

Ask instead whether two signs agree. Use a single common clock and two copies of the pointer, circular reference and neutral wave pair in [Crossing](Crossing.md). The unknown signs are $m_1,m_2=\pm1$. The desired bit is their product. A simultaneous reversal cannot change it. There must still be a way to compare the two frames. Invariance under independent reversals of the two sources and all their associated devices would erase even the relation.

## 2 · An allowed interaction and what it presupposes

The following construction adds a two-state memory with zero free Hamiltonian and a bounded exchange operation on each pointer and reference pair. These are explicit new resources of the **reduced quantum model**. They do not follow from the smooth wave-map action of the crossing alone. No Hamiltonian is switched by an external time signal.

Write $X_j$ for exchange of *the entire two circular rotors* in pair $j$ and $X_f$ for a bit flip. These are self-adjoint involutions. The exchanges conserve the sum of the two charges and the sum of their free kinetic energies for equal inertias. On the subspace of opposite momenta with labels $\pm N$, each $X_j$ interchanges its two branches. Define
$$
 K_{\rm in}=\frac{\pi}{4}(X_1+X_2),\qquad
 K_{\rm out}=\frac{\pi}{4}(1-X_1 X_2)X_f .
$$
Both norms are at most $\pi/2$, independent of wave number. They commute with a simultaneous reversal and do not need a distinguished positive angle.

Start the flag at zero. With equal probabilities start **both** pairs in branch $a=+1$ or both in branch $a=-1$, where a branch denotes $|aN,-aN\rangle$. This is a mixture of product states with classical correlation, invariant under simultaneous reversal. The choice is independent of the waves. It supplies alignment between the apparatuses. If each apparatus uses an independent random sign, this protocol loses the bit. Preparing the input still requires definite, opposite, large momentum labels.

In the clock interval before the wave interaction apply $e^{-iK_{\rm in}}$. On each pair this makes $(|a\rangle-i|-a\rangle)/\sqrt2$, an entangled state of its two rotors. In the ideal pulse the two branches $s=\pm1$ then acquire $e^{ism_j\pi/4}$. Their final state is an eigenvector of $X_j$ with eigenvalue $-a m_j$. Hence $X_1 X_2$ has eigenvalue $m_1m_2$. Finally $e^{-iK_{\rm out}}$ preserves the flag if the signs agree and flips it with phase $-i$ if they differ.

The separable ceiling in [Reference](Reference.md) is imposed **at entrance to the sensing pulse**. The first operation explicitly creates entanglement before that entrance.

## 3 · One Hamiltonian with the clock inside

Use the same $g_0$ and $\epsilon=1/N$ as before. With $P=-i\epsilon\partial_\chi$ let
$$
 A_0=\frac{P^2}{2}+\frac12\sum_{j=1}^2
 \left[(p_{R_j}-g_0(\chi)L_{x_j})^2+p_{S_j}^2\right].
$$
All wave terms $h_w$ are retained for both copies. Choose a smooth real step $b_0(x)$, zero for $x\le0$ and one for $x\ge1$. Use

```math
 W(\chi)=
 e^{-i b_0(\chi-1)K_{\rm out}}\,
 e^{i(1-b_0(\chi+1))K_{\rm in}},
 \qquad A=W A_0 W^\dagger .
```

The first transition lies in $[-1,0]$, the sensing pulse in $[0,1]$ and the final transition in $[1,2]$. $W$ is the identity on the pulse. Away from the pulse it commutes with the rotor energy and all wave terms. Consequently $A$ is exactly the positive generator above with clock momentum replaced by
$$
 P+\epsilon b_0'(\chi+1)K_{\rm in}+\epsilon b_0'(\chi-1)K_{\rm out}.
$$
The square includes the derivative and ordering terms. The additional connection has norm $O(\epsilon)$ for fixed steps. A small coefficient multiplying a momentum is not a small bounded Hamiltonian on the entire Hilbert space.

The full reduced law is $H_b(t)=b/(4t)+\sum_j h_{w,j}(t)/b+A/(bt)$. Unitary conjugation gives its evolution exactly, including the $b$ derivative of the propagator for the gravitational observable, because $W$ is independent of $b,t$. The $A$ part is time independent in the logarithmic clock variable. Its input and output compare the same fixed product instruments. A change of basis removing the clock connection would have to transform their preparation and readout as well. In that representation the two operations appear directly at the endpoints. The specification of those operations is a real assumption.

Prepare the clock envelope $f(\chi+1)$ on $[-2,-1]$ with the same plane wave as in Crossing. Thus $W^\dagger$ at the input gives exactly the entangling operation. At the output, on $\chi\ge2$, $W$ gives the flag operation. Between them evolve with $A_0$. At either end the interaction vanishes locally. An exact wave packet can have tails in the interaction region. The following error bound counts them.

## 4 · A reliable bit and an exactly blind geometry

Choose a normalized $b$ packet supported on $[0.95,1.05]$. The interval $4.2\le\log t\le4.75$ ensures $4\le u=\log t/b\le5$. For each pair of pointer branches put $k=s_1m_1+s_2m_2$, so $|k|\le2$. After removing the free rotor energy the clock generator is $P^2/2-\epsilon k g_0+\epsilon^2g_0^2$. Compare with $e^{i(\chi-u/2)/\epsilon}e^{ikG(\chi)}f(\chi+1-u)$.

The residual calculation in Crossing now gives a norm at most $\epsilon^2$ times

```math
 \tfrac12\|f''\|+2\|g_0\|_\infty\|f'\|+
 \|g_0'\|_\infty+3\|g_0\|_\infty^2<49 .
```

All four orthogonal branches have this bound. Thus the norm error of the superposition after the final unitary is at most $245/N$. The comparison packet is wholly beyond the second transition. For either alignment and every choice of input signs,

```math
 \Pr\{\text{wrong flag or clock short of exit}\}\le \min(1,(245/N)^2).
```

The same estimate controls the actual bit alone. It uses no selection on successful arrival. The flag projectors are fixed throughout this interval. They need not commute with the interaction at earlier positions. This proves storage over a specified interval and does not prove permanent stability.

The longitudinal geometry cannot distinguish agreement from disagreement, **even exactly**. Strip off $W$ in the partial trace at the final time. This acts only on the traced systems and is the same for every $b$. The prepared pointer branch weights after the initial transformation are all $1/4$ for either alignment. For any wave signs the multiset of $k$ is $-2,0,0,2$. Thus every clock overlap between two $b$ fibers averaged over branches is identical. The two wave overlaps for those fibers are separately independent of the signs by reflection of their isotropic oscillators. The resulting density kernel on $b$ is identical at every time, although the flag becomes distinguishable. The statement concerns the longitudinal geometry observable algebra of this reduction.

## 5 · Where the cost went

The initial mean wave energy per volume is eight in the selected units and $A$ contributes $2+1/2+2\pi^2/(3N^2)$ at the entrance. The two free circular references contribute one of those units. They add $(\log t)\langle 1/b\rangle$ to the expected dilation relative to subtracting their kinetic coefficient on these branches. The total energy scales with $V$. That accounting does not price the construction of the exchange device.

The exchange unitary has bounded norm, but transfers a growing number of angular momentum units. It is a permutation of entire rotor states, which is nonlocal in their configuration coordinates. In this model the gate is a supplied quantum operation on collective modes. The constant norm is not proof that bounded local couplings in a covariant field theory can realize it. The two-state memory is also an additional assumption. [The network study](Network.md) gives another implementation under different locality assumptions. The open issue is to supply these operations in one local, gravitating dynamics with a finite deadline.

The [finite test](flag.txt) checks both assignments of alignment and all four signs, the exact symmetry, conditional phases, and a numerical evolution in which the same clock drives both records. It includes the reversed-alignment control. The proof above controls the quantum packet independently of those numerics.
