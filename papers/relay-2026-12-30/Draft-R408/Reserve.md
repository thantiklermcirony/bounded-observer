# Certifying the shorter explanations on imperfect hardware

**Daniel John Murray · Bounded Observer R408 · 30 December 2026 · Working mathematical draft**

[Earlier design](../Draft-R407/Design.md) · [Whole intervals](Interval.md) · [Finite data](Sampling.md) · [Calculation](device.py) · [Results](device.txt)

R407 gave a test that could exclude a common four-time classical tree. The existence of classical simulations of every shorter list depended on knowing the device dynamics. Here we give an **open region** of channels where both claims follow even when the actual device has a different interaction. A small amount of deliberately random output gives us room to accommodate the errors.

## 1. Model and result

As in [R407](../Draft-R407/Hierarchy.md), the observer can prepare any qubit input and read the output at one chosen time per fresh launch. A simulator can pass the visible qubit and unrestricted classical labels. It can choose a different ordered instrument tree for each list. There are no intermediate interventions.

Use the six states $\rho_{i,\pm}=(I\pm\sigma_i)/2$, $i=X,Y,Z$, and three Pauli readouts. Write
$$
 d(A,B)=\max_{i,j,\pm}|\mathrm{Tr}(\sigma_j(A-B)(\rho_{i,\pm}))|.
$$
The 18 expectations determine the channel. This error in a signed mean is twice the corresponding probability error.

**Theorem.** There is an explicit finite, closed, constant-Hamiltonian target $C_t$ with a 20-level environment. Write $\tau=\pi/60$, $`I_*=[57\tau,60\tau]`$. Let $S$ be **any** subset of $`I_*`$ containing $57\tau,58\tau,59\tau,60\tau$. If the actual qubit channels $A_t$ satisfy
$$
 d(A_t,C_t)\le 0.009 \qquad(t\in S),
$$
every list of at most three times in $S$ has an exact classical explanation. The four specified times have none. This includes a test of four maps only and, if a uniform bound is established, a whole interval.

This is a new design. The directions, noise and contrast differ from R407. The previous shot count does not apply.

## 2. The target

Use the Fourier clock and five-level switch from [Clock](../Draft-R407/Clock.md) with clock energies $0,30,60,90$ and knot times $t_l=(57+l)\tau$ for $0\le l\le3$. Define
$$
 a(t)=\cos^2(t/2),\quad
 p_l(t)=\left|\frac14\sum_{h=0}^3 e^{-30ih(t-t_l)}\right|^2.
$$
The $p_l$ sum to one and at a knot the corresponding component has unit weight. Take $B_0=R$ the positive $Z$ reset. Let $B_1,B_2,B_3$ measure along **orthogonal** axes $X,Y,Z$ at visibility $\eta=1/\sqrt2$, then prepare the signed $Z$ eigenstate. Write $D$ for replacement by $I/2$. Use
$$
 C_t=a(t)\mathrm{id}+(1-a(t))
       \left(0.95\sum_l p_l(t)B_l+0.05 D\right).
$$
Each active channel $0.95B_l+0.05D$ is a qubit channel, so four Kraus slots suffice. The R407 dilation still applies with spectral width $90+1=91$, including the switch. The noise is inside the active channel, so the dynamics starts at identity.

## 3. A uniform reserve for ordinary records

Put $\lambda=0.049$. Throughout $`I_*`$ one has $a(t)\le\sin^2(\pi/40)<0.007$. Consequently $0.05(1-a(t))>\lambda$. Subtract $\lambda D$ and divide by $1-\lambda$ to get a channel $L_t$. Its identity fraction $a(t)/(1-\lambda)$ is nonincreasing and at most one. Its remaining part is a convex mixture of $R,D,B_1,B_2,B_3$.

All triples of $L$ have a classical tree. Sample one uniform activation threshold and use identity until the threshold exceeds the decreasing identity weight. Preselect active components. If the first is a reset, measure the parent for the remaining questions immediately and store their replies while outputting the reset. If the first is binary or $D$, sample its unitary realization, remember the unitary and undo it at the next selected time before measuring the parent. $D$ is a uniform Pauli mixture. Later resets and $D$ need no input information. At most two binary directions remain. A repeated direction can reuse one result. For different directions $i,j$ use the parent effects
$$
 [I+\eta(b\sigma_i+c\sigma_j)]/4,\qquad b,c=\pm1.
$$
They are positive because the axes are orthogonal and $\eta\sqrt2=1$. This includes the cases with fewer than three times.

## 4. Put the errors into one shared measurement

Set $\Delta_t=A_t-C_t$. Use the common six-outcome measurement $M_{i,b}=\rho_{i,b}/3$ at launch and remember $(i,b)$. The reconstruction operators $F_{i,b}=2\rho_{i,b}-\rho_{i,-b}$ satisfy

```math
 \rho=\sum_{i,b}\mathrm{Tr}(M_{i,b}\rho)\,F_{i,b},
```

by substituting $\rho=(I+x\cdot\sigma)/2$. These operators have a negative eigenvalue. They enter only the calculation of physical preparations. On outcome $(i,b)$ prepare at each requested time
$$
 Q_{t,i,b}=I/2+\Delta_t(F_{i,b})/\lambda .
$$
It is Hermitian with trace one. Each Bloch coordinate of the perturbation has magnitude at most $3d(A_t,C_t)/\lambda$. The length is bounded by $3\sqrt3(0.009)/0.049<1$, so the preparations are physical. Their mixture reproduces $D+\Delta_t/\lambda$ exactly. Conditional re-preparation is an ordered classical tree for **any** number of times.

With probability $\lambda$ use this record and otherwise use the preceding tree for $L$. The result is exactly $A_t$ on every input at each requested time. More generally all that is needed here is that the three-coordinate vector of $\Delta_t(F_{i,b})$ has Euclidean norm at most $\lambda$ for each $(i,b)$ at every tested time. This can be checked more efficiently than the box bound. The simulator may depend on the actual channels. This proof certifies existence without estimating a unique tree from finite data.

## 5. Four times still rule out one tree

Let $s_z$ be the first $Z$ mean on $I/2$ and let $W$ average the three later signed contrasts, using $\pm X,\pm Y,\pm Z$ respectively. For all classical trees
$$
 W+(2/\sqrt3)s_z\le\sqrt3.
$$
Indeed refine the first instrument with $K_i^\dagger K_i=p_i(I+r_i v_i\cdot\sigma)$ as in [R407, Design](../Draft-R407/Design.md). The contribution to the signed score along axis $j$ is at most $p_i\sqrt{1-r_i^2+r_i^2 v_{ij}^2}$ by the two-by-two trace norm. Average the three orthogonal axes, using $\sum_jv_{ij}^2=1$ and concavity of the square root. The result is at most $p_i\sqrt{1-2r_i^2/3}$. Its tangent bound at $r_i=1$ is $p_i(\sqrt3-2r_i/\sqrt3)$. Sum and use $s_z\le\sum_i p_i r_i$.

At the chosen times the target gives
$$
 s_z=0.95\cos^2(\pi/40),\qquad
 W=\frac{0.95}{3\sqrt2}[1+\cos^2(\pi/60)+\cos^2(\pi/120)].
$$
The last direction is $Z$, but the identity weight at its knot vanishes. The score exceeds the bound by about $0.02914666$. Moving each channel by at most $0.009$ in $d$ changes $s_z,W$ by at most $0.009$ each, since they are signed averages. The remaining excess is greater than $0.0097$. Verify with $\cos^2 x\ge1-x^2$, $\pi<22/7$, $\sqrt2<1.414214$ and $\sqrt3<1.732051$, as in the [script](device.py).

The assumption that there is one well-defined qubit channel per time, independent of hidden knowledge of the preparation choice, matters throughout. This argument gives no exemption from checking leakage, calibration, selection effects and correlations across trials. It is a prospective mathematical certificate, with no hardware data.
