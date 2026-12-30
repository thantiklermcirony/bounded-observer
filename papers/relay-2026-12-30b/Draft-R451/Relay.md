# Can one detector write a second record without a scheduled read?

**Daniel John Murray · Bounded Observer R451 · 30 December 2026 · Written proof for review**

[Main](Main.md) · [Local](Local.md) · [Closed](Closed.md) · [Code](relay.py) · [Numbers](relay.txt)

Put a second detector beside the first. Let the first detector's boundary site control the second detector's first bond. The second can then acquire a record even if nobody intervenes between launch and the final inspection. Its presence also changes how the first detector evolves. The order in which we choose their response scales matters.

We give a single fixed laboratory Hamiltonian for any finite number of stages. The error bound includes arbitrary finite sequences of ideal late inspections. The result still assumes the initial preparation, an interval in which the records should be available and a source law. It supplies a mechanism for the internal transfer. It leaves the physical implementation of any external inspections open.

## 1 · One interaction for the whole relay

Use unit duration and $\hbar=1$. At each stage $1\le i\le r$ take the [finite chain](Local.md) with integer $M_i\ge2$, $m_i=2M_i-1$ sites and one excitation. Write $u_i$ for its starting vector with site zero occupied,
$$
 P_i=|u_i\rangle\langle u_i|,\qquad Q_i=I-P_i,\qquad A_i=Q_iJ_iQ_i.
$$
Blank is $P_i$ and lit is $Q_i$. The tridiagonal matrix $J_i$ has energies $M_i+\pi j$ for $`0\le j<m_i`$, with the triangular spectral weights at $u_i$ from Main. In particular
$$
 M_i I\le J_i\le W_i I,\quad W_i=M_i+2\pi(M_i-1),\quad
 M_iQ_i\le A_i\le W_iQ_i .
$$
Let $\Pi_\pm$ be the sign projections of the port qubit. Suppressing identity factors, the fixed generator is
$$
 \boxed{C=\Pi_+\otimes A_1+\Pi_-\otimes J_1
     +\sum_{i=1}^{r-1}\big(P_i\otimes A_{i+1}+Q_i\otimes J_{i+1}\big).}
$$
The terms overlap and need not commute. The controlled terms are operators. No measurement of the controlling site or classical decision about switching is made. In the spin implementation, each stage contributes an ordinary row of bonds away from its head. Its head energy and first bond are controlled by the preceding head, or by the port for stage one. The resulting graph of neighbors is an input.

Prepare
$$
 \Omega=|+\rangle\otimes u_1\otimes\cdots\otimes u_r .
$$
All terms annihilate this vector. The first term pair dominates $M_1(I-\Pi_+P_1)$, and each subsequent pair dominates $M_{i+1}Q_{i+1}$. These lower bounds commute. With $g=\min_i M_i$ their sum dominates $g(I-|\Omega\rangle\langle\Omega|)$. Thus $\Omega$ is the unique zero-energy state of $C$ and the gap is at least $g$ **in the sector with one excitation in each row**. We use no property of the ground space in other sectors. Each allowed evolution or read preserves the sector.

Only the first stage sees the port directly. For example, after one flip let $C_-$ denote the resulting minus block and put $U_0=\bigotimes_i u_i$. Then $Q_2 C_- U_0=0$ for $r\ge2$, whereas
$$
 Q_2 C_-^2 U_0=(Q_1J_1u_1)\otimes(Q_2J_2u_2)
                      \otimes\bigotimes_{i>2}u_i .
$$
The leading probability of lighting the second detector after a short uninterrupted delay $s$ is $`s^4\|Q_1J_1u_1\|^2\|Q_2J_2u_2\|^2/4`$. The squared norms are $\pi^2(M_i^2-1)/6$. Replacing the second controlled pair by $I\otimes A_2$ leaves the second detector blank throughout.

## 2 · What must be readable

Fix $`0<T\le1`$. Allow any nonempty finite sequence of ideal projective inspections in $[T,1]$, each addressing any individual stage. A simultaneous inspection of several stages can be written as commuting individual inspections at the same time.

* Under the **fresh law**, Poisson events of rate $\lambda>0$ apply $Z$ to the port. The rate and operation are postulated to remain unchanged by the relay. Let $L_{\rm miss}$ be the joint probability of at least one event by $T$ and at least one blank result.
* Under the **closed law**, a time-independent $H$ on the port and an independent private register replaces the injected events. Center it by subtracting a scalar so that $`\|H\|\le K`$. Let $F_{\rm any}$ be the probability of at least one lit result. The laboratory still uses the same $C$.

For the fresh law define
$$
 E=4\sum_{i=1}^{r-1}\frac{W_{i+1}}{M_i},
 \qquad S=\sum_{i=1}^r\frac{1}{M_i},\qquad c_0=1+3\pi .
$$
We will prove
$$
 \boxed{L_{\rm miss}\le 2E^2+4\lambda c_0 S.}
$$
Every probability bound can be capped at one. If a conditional miss probability is desired, divide the joint bound by $1-e^{-\lambda T}$. A first event after $T$ may also produce a light. The record does not by itself date the event.

## 3 · Starting the later stages

Fix an event history with first flip $t_1\le T$. Take $t_2=\infty$ when there is no second flip. Let
$$
 x=\min(t_2,T)-t_1,\qquad s=t-t_1 .
$$
Here $s$ is the elapsed time since the first event, including all later plus intervals. The laboratory stays in its initial state before the first event.

For $0\le s\le x$ compare the actual pointer evolution to the product
$$
 \Theta(s)=\bigotimes_i\theta_i(s),\qquad
 \theta_i(s)=e^{-iJ_i s}u_i.
$$
This comparison lets all stages start at once. Responding to the first jump in the actual experiment requires the preceding stages to change. In the differential equation the difference on $\Theta$ is the sum of terms $P_i\otimes(J_{i+1}-A_{i+1})$ acting on that product. At each stage

```math
 f_i(s)=\langle u_i|\theta_i(s)\rangle,\qquad
 |f_i(s)|=\left(\frac{\sin(M_i\pi s/2)}{M_i\sin(\pi s/2)}\right)^2
          \le\min\{1,(M_is)^{-2}\}.
```

This follows from the triangular weights and $\sin(\pi s/2)\ge s$ on the unit interval. In particular $\int_0^x|f_i(s)|ds\le2/M_i$. Since $`\|J_{i+1}-A_{i+1}\|\le2W_{i+1}`$, integration of the residual by variation of constants gives norm error at most $E$ at time $t_1+x$. This estimate includes the effect of attaching each new observer on the earlier stages.

## 4 · Preserving the records

From elapsed time $x$ onward compare with the generally unnormalized vector
$$
 V(s)=\bigotimes_i v_i(s),\qquad v_i(s)=Q_i\theta_i(s).
$$
The projection costs at most $\sum_i |f_i(x)|$ in norm by telescoping the product. Every term after the first stage now acts on $V$ as $J_{i+1}$ on its target, since $Q_i v_i=v_i$. The first sign may still change arbitrarily. Include its actual sign in the comparison.

For clarity set $D_i=J_i-(M_i+\pi(M_i-1))I$ and $g_i(s)=\langle u_i|e^{-iD_i s}|u_i\rangle$. Thus $|g_i|=|f_i|$. As in [Local](Local.md), the residual for $v_i$ under $J_i$ has norm at most $`\|D_i\||g_i|+|g_i'|`$. The scalar energy shift cancels in the commutator. Under $A_i$ the residual is just $Q_iJ_iP_i\theta_i$, bounded by $`\|D_i\||g_i|`$. When $M_ix\ge1$, differentiating the centered sine ratio on $x\le s\le1$ gives $|g_i'|\le2\pi/(M_i s^2)$. Thus either residual is at most $3\pi/(M_i s^2)$. Every other factor of the product has norm at most one.

At an inspection coherently copy the inspected binary result into a fresh transcript bit. This computes the same joint probabilities as the sequence of projective reads. The comparison always writes lit. Its distance from the actual vector is preserved by each copy, and also by each common port flip. Integrating the product residual and adding the projection and startup costs gives, for $M_i x\ge1$ at all stages,
$$
 \text{norm error}\le E+\sum_i\left(|f_i(x)|+
                   \int_x^1\frac{3\pi}{M_i s^2}ds\right)
              \le E+\frac{c_0 S}{x}.
$$
There is no factor for the number of inspections. A projection onto transcripts containing any blank annihilates the comparison. The conditional probability of any blank is therefore bounded by

```math
 \min\{1,(E+c_0 S/x)^2\}
 \le 2E^2+2\min\{1,(c_0 S/x)^2\}.
```

When some $M_i x<1$, the cap of one already applies. The null case $x=0$ can be omitted. As in [Main](Main.md), the subdensity of $x$ on the early-event histories is $\lambda e^{-\lambda x}$ on $[0,T]$. Integrate and use $`\int_0^\infty\min\{1,(d/x)^2\}dx=2d`$ for $d>0$ to obtain the bound in Section 2. The all-lit branch also supplies the fixed sequence needed when choices depend only on earlier results.

## 5 · A light without injected flips

**One inspection.** Let $R=I-|\Omega\rangle\langle\Omega|$ extended by identity on all private systems. For a normalized purified launch $\psi$ and $U(t)=e^{-it(C+H)}$, conservation of the generator norm gives

```math
 g\|RU(t)\psi\|\le\|CU(t)\psi\|
 \le\|(C+H)\psi\|+\|H\|\le2K .
```

In a single simultaneous inspection with no previous readings, every event requiring at least one lit result has probability at most $4K^2/g^2$. This includes all stages lit. The same bound applies to an all-lit transcript with later reads by restricting to its first reading. Repeated searches for **any** light require more care.

**Repeated inspections.** Here is a bound for that case too. Put $b_0=4+2\pi^2$ and take $W_2=0$ for $r=1$. Then
$$
 \boxed{
 F_{\rm any}^{1/2}\le
 \sqrt{\frac{2b_0 K^2(1+K)}{M_1}}
 +\frac{b_0 K(1+K)^2 W_2}{M_1}.}
$$
We compare with a device in which only the first link to stage two is disabled. Replace $P_1\otimes A_2+Q_1\otimes J_2$ by $I\otimes A_2$. In the comparison all stages after the first remain ready, including under blank projections. Its first pointer with the hidden register is precisely the system in [Closed](Closed.md), with only the inspections of stage one retained. Thus its probability of any light is at most $2b_0 K^2(1+K)/M_1$.

Let $b(t)$ be its unnormalized branch with all readings blank up to time $t$. We also need an estimate **between** readings. Sections 2 and 3 of Closed compare this branch to a plus component with pointer $u_1$ and a driven minus component $z(t)$ of norm at most $b_0 K(1+K)/M_1$. The norm error to time $t\le1$ is at most $`K\sup_s\|z(s)\|`$, by the same residual integration and contraction at all blank projections. Hence

```math
 \|Q_1 b(t)\|\le b_0 K(1+K)^2/M_1.
```

This holds even if nobody inspects stage one.

To calculate the probability of a first light, stop each branch when a light occurs. One can keep the current blank branch and an orthogonal history component for each possible first light. At a read of stage $i$ map the continuing vector $w$ to $P_iw$ on the continuing branch and $Q_iw$ in a fresh stopped component. Leave the previous stopped components unchanged. This is an isometry. Let only the continuing branch evolve between inspections. The sum of squared norms in the stopped components is exactly the probability of at least one light.

Both devices undergo the same isometries. Their generator difference on the comparison branch is $Q_1\otimes(J_2-A_2)$ for $r\ge2$. Its norm on $b(t)$ is at most $`W_2\|Q_1 b(t)\|`$ since both $J_2$ and $A_2$ lie between zero and $W_2 I$. There is no difference on the stopped components. Integrating over a duration at most one bounds the total vector discrepancy by the second term in the box. Projecting onto the stopped components and applying the triangle inequality proves the result. For decisions based on earlier outcomes use the schedule on the unique all-blank branch. This calculation does not assume that the inspections conserve energy.

## 6 · A choice of scales and what it costs

Fix the number of stages $r$ and take an integer $L\ge2$ with
$$
 M_i=L^{r+2-i},\qquad 1\le i\le r .
$$
The last stage has $M_r=L^2$. The preceding stages become progressively faster toward the input. We have
$$
 g=L^2,\quad S\le\frac{1}{L(L-1)},\quad
 E\le\frac{4(r-1)(1+2\pi)}L .
$$
For fixed $\lambda,K,r$ both $L_{\rm miss}$ and $F_{\rm any}$ are $O(L^{-2})$, uniformly over finite late inspections. Indeed $M_1\ge L^2$ and $W_2/M_1\le(1+2\pi)/L$ whenever the second stage is present. The single simultaneous false-light probability is at most $4K^2/L^4$. For any chosen nonempty inspection schedule the fresh-minus-closed difference in all-lit probability is at least
$$
 1-e^{-\lambda T}-L_{\rm miss}-F_{\rm any}.
$$

The resource cost grows rapidly with the number of observers. Before counting private systems or transcripts the occupied sector has dimension $2\prod_i(2M_i-1)$ and the corresponding spin space has dimension $2^{1+\sum_i(2M_i-1)}$. The sector width is at most $\sum_i W_i=O_r(L^{r+1})$. Even the first boundary hop alone has strength $\pi\sqrt{(M_1^2-1)/6}$. This is a sufficient construction. It leaves open the smallest cost for a given reliability and number of stages.

## 7 · What was checked

The [code](relay.py) studies two pointers, including a control with the first link removed. In the [numbers](relay.txt), one prescribed flip at time $0.10$ with $(M_1,M_2)=(48,8)$ gives a probability of about $0.01021$ for the second pointer to be lit at $0.12$ and $0.99963$ at $0.70$ in separate trials with no prior inspections. For $(4,24)$ its probability at $0.70$ is about $0.00501$. Attaching a much faster second detector can change the behavior of the first.

The script includes five no-event controls, five disconnected controls, twelve comparisons with explicit port evolution in the spectral basis and 108 single-time closed gap checks over private launches. It also compares several inspection orders. These are synthetic calculations. The many-stage proof and the repeated closed estimate are written arguments. The script does not test their full scope.

The transfer between stages requires no externally scheduled copy or intermediate observation. The preparation, the Hamiltonian, the unchanged Poisson law, a finite time horizon and any later inspection operations are still supplied. A detector that remains usable indefinitely or that obtains all of those resources from a common underlying physics would require further work.
