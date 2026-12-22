[All studies](../../ORDER.md) · [Original source](../../collection/Quantum-Write/Decision.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# What can an observer actually decide?

[Guide](README.md) · [Propagation](Write.md) · [Unbounded delay](Escape.md) · [Memory](Bit.md) · [Selection test](Selection.md)

Use the four-field lattice Hamiltonian without the additional spins initially. Set $\delta^2=C(\eta/b^2+b^2)$ as in [Write (7)](Write.md). The statements below compare either sign with **its own** classical solution. These are concentration bounds. They do not require a joint distribution for noncommuting operators.

## 1. A finite readout

In the last strip $101500\le t\le101600$ of [Lift](../Local-Record/Lift.md), the classical momentum density $P_W=W_s$ exceeds $0.8729$ for the negative pulse, and has absolute value below $0.224536$ for the positive pulse. In the symmetric classical geometry $W_s=R(\nabla W\cdot\nabla R)/(\nabla R)^2$ with $R=t$ the orbit area. It is calibrated by the geometry. On the lattice we use the equal-area momentum operator. The sign rule is to answer negative for $P_W>0.55$.

For a set $I$ of total cell length $d>0$, the mean of this observable has squared error from its sampled classical mean bounded by $\delta^2/d$ by Cauchy–Schwarz. The wrong-answer probability is thus at most $\delta^2/(0.32^2d)$. At $T=101600$, one can require **also** that the mean clock position exceed $`10^6(\chi_*+0.015)`$, adding at most $\delta^2/(800^2d)$ since the classical clock exceeds that value by more than 800. These two operators commute. This is a test made on an area slice. It does not condition on an exact first-passage time of a quantum clock.

Alternatively the momenta $P_C$ and $P_W$ commute. At $T$ use the linear comparator $P_W-0.53P_C/10^6$. Its classical margins exceed 0.30 in both directions and its mean-square error on $I$ is bounded by $(1+0.53^2/10^{12})\delta^2/d$. Here $P_C=a^2 C_s$ classically and $a=1$ at the sampled points. The clock position is not measured in this second test.

For simultaneous tests at **every cell**, apply the union bound to the sum of the cell errors already bounded in Write. For example the first pair of tests fails anywhere with probability at most
$$
 \frac{\delta^2}{b}\left(\frac{1}{0.32^2}+\frac{1}{800^2}\right).
$$
There is no further factor $N$. Thus $\eta=o(b^2)$ suffices for fixed positive length, and $\eta=o(b^3)$ suffices for this all-cell guarantee. Neither is a lower bound on resources for just one successful yes/no test. The estimate on the strong tracking error in Write is sharper in that different problem. The classical light cone controls the launch in Lift. We have not deduced an exact quantum causal cone at finite spacing.

## 2. Arbitrarily late access

After $T$ the free expanding lattice has conserved mean momenta because its bond forces telescope. For the full interacting model [Escape](Escape.md) gives a uniform state-norm comparison with that free evolution. It follows that the **whole-interval** mean momentum decision still has error tending to zero uniformly in the delay. The comparison transfers probabilities since a projection has norm at most one.

There is also a local position test. The bounds of [Bit §3–4](Bit.md) are for the free comparison before rotation and already work at $\eta=o(b^2)$. Uniformly for $u=\log(t/T)\ge1$, except for a vector of norm $o(1)$, every site has $`W_i-0.53(\chi_i-\chi_*)>0.1`$ for the negative launch and less than $-0.1$ for the positive one. These position tests commute at the same time. Escape transfers the all-site claim to the actual four-field model. It needs absolute field calibration. Writing the result into extra spins before repeated inspections is a different task, covered by Bit. No nonlinear evolution at fixed positive commutator and vanishing lattice spacing is inferred.

## 3. What reaches gravity

The classical reduced constraints of Lift in the canonical chart are
$$
 \sigma_s=(P^T A P+t^2 Q_x^T G Q_x)/(4K)-1/4,\qquad
 \sigma_x=P^T Q_x/(2K).
$$
Through $S=\log T$ reconstruct the first source from the kinetic form on each site and the spatial form on each bond, sharing each bond equally between its two sites. In the second take the real part of the pairing between the momentum applied to the state and the centered spatial difference applied to it, with reflected ghost cells. Both definitions are for expectations of forms. The corresponding classical sampling errors are $O(b)$ in spatial $L^1$, including at the ends by reflection.

In either squared term expand the two outside factors around their classical values. The terms with two deviations have summed absolute expectations $O(\delta^2)$ by bounded coefficients. The cross terms are $O(\delta)$ by Cauchy–Schwarz. Between two classical factors the change of coefficient is $O(\delta)$ in integrated expectation by Lipschitz continuity. The mixed source has the same bound by the product estimate and the boundedness of centered differences in the forward difference norm. Thus both piecewise constant mean sources converge in spatial $L^1$ uniformly through $S$, with error $O(b+\delta+\delta^2)$.

One can recover the mean of $\sigma$ by integrating the averaged time source from the given initial data and then reconstruct each profile by integrating the spatial source and adjusting its mean. The result converges uniformly on this finite interval. The two source derivatives agree in the limit in distributions by classical integrability. There is no claim that the finite lattice has exact constraint propagation, that the metric is a quantum operator, or that the unbounded stress after an arbitrarily long delay is controlled by state-norm comparison. These estimates concern the four fields before adding any register.
