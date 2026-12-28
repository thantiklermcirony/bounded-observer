# An exchange in one direction fixes the whole quadratic form

**Daniel John Murray · Bounded Observer · R340 · Exact theorem and ways to test its premises**

[Guide](README.md) · [Algebra](Exchange.lean) · [Error bound](Robust.md) · [A switch that can borrow energy](Catalyst.md)

A clock can read twice as fast simply because its coupling is twice as strong. In R339 this made agreement between two devices ambiguous. Now ask whether the two carriers themselves can exchange energy without borrowing from a third. Here is a setting where the exchange has a stringent consequence.

## 1. The exact statement

Use additive Hermitian families $A(p),B(p)$ on separate finite tensor factors. The label $p$ is in a common real control space with no preassigned metric. Subtract the two scalar traces, which commute with everything. Suppose

$$
A(p)^2=q_A(p)I,\qquad B(p)^2=q_B(p)I.
$$

These are the centered square laws tested in R338 and R339. For real linear families it is sufficient to test the axes and each pair sum, since the traceless part of the square is quadratic. Affine families are treated by adjoining a constant coordinate. In that case exact tests at zero, both signs of each axis and each positive pair sum give the homogeneous coefficient identities. Arbitrary nonlinear families are outside this inference.

Let one fixed $V$ commute with $A(p)+B(p)$ at every generating setting. Commutation then holds on the real span by linearity. Suppose $[A(u),V]\ne0$ **at one setting**. The operator can be a contact Hamiltonian, a unitary pulse or another intertwiner. In the unitary case the witness means the pulse can change the A energy for some input while preserving the sum. Merely causing entanglement is insufficient.

**Then $q_A=q_B$ on the whole control space.** The two polarized forms agree as well. No invertibility of either metric is needed.

## 2. Proof without eigenvectors

Fix $p$, abbreviate $a=q_A(p), b=q_B(p)$ and write $D_A X=[A,X]$. Since $A^2=aI$, $A$ anticommutes with $D_A X$ and $D_A^3=4aD_A$. The analogous relation holds on B. The two derivations commute because the carriers are separate. Thus with $R=(D_A+D_B)V$ one has

$$
(D_A^2-D_A D_B+D_B^2-4bI)R=4(a-b) D_A V .
$$

This is just the sum of two cubes. At exact conservation the right side is zero. Whenever $D_A V$ is nonzero, $a=b$.

If the direction $p$ is inactive, both $u+p$ and $u-p$ are active. The parallelogram identity for the two squares recovers their equality at $p$ from these two and $u$. Thus the entire forms agree. Subtracting the pure squares from the square at a sum yields

$$
A(p)A(q)+A(q)A(p)=B(p)B(q)+B(q)B(p)
$$

as scalar operators on the joint space. [Exchange.lean](Exchange.lean) checks the residual, the scaled version, the additive-family conclusion and this last identity.

If conservation holds only for $sA+tB$ with nonzero constants, the conclusion is $s^2 q_A=t^2 q_B$. It is the **actual generator** that matters. Our result can calibrate the two responses against each other when the physical interaction fixes the coefficients. An unknown rate conversion can still hide a mismatch in nominal parameters.

## 3. A single mean-energy check can warrant conservation at a setting

There is a way to check the strong commutation assumption without observing every transition. It needs a strictly ordered input. For a unitary contact $V$ let $H=A+B$ have energies $E_i$. Prepare a normalized diagonal state with probabilities $p_i$ equal on equal energies and strictly decreasing with energy. If there are distinct energies, set

```math
m=\min_{E_i<E_j}\frac{p_i-p_j}{E_j-E_i}>0.
```

The mean energy increase $W$ in the bare sum satisfies

```math
W=\mathrm{Tr}(H V\rho V^\dagger)-\mathrm{Tr}(H\rho)
\ \ge\ \frac m2 \|[H,V]\|_F^2 .
```

Here the Frobenius norm uses the **ordinary** trace. In particular zero mean increase is equivalent to conservation on all states.

**Proof.** Put $h_i=p_i+mE_i$. This list is still nonincreasing in ascending energy order. The transition matrix $T_{ij}=|V_{ij}|^2$ is doubly stochastic. Each sum of the first $k$ entries of $Th$ is at most the sum of the first $k$ entries of $h$ since it takes weights between zero and one of total $k$. Summation by parts gives $E^t(Th-h)\ge0$. Substitute $p=h-mE$ and use row and column sums to write $m E^t(E-TE)=m\sum_{ij}T_{ij}(E_i-E_j)^2/2$. This proves the result. For exactly affine populations $p_i=c-mE_i$ equality holds. See [Koukoulekidis and colleagues](https://arxiv.org/abs/1912.07968) on the underlying passivity principle.

A product of Gibbs states at the same positive inverse temperature obeys the premise. This is one possible preparation. Establishing its common temperature and resolving the bare energies costs calibration. A maximally mixed state always gives zero mean cost even for a wrong scale. With a carrier-local change measured separately, the joint test and a witness supply the inputs for [the quantitative bound](Robust.md). The [simulation](passive.py) includes a flat-state failure.

## 4. How this touches spacetime

For homogeneous momentum responses with two centered branches, equality means identical directional splittings and the same quadratic cone after removing scalar tilt. If three independent controls represent momenta, the centered relation is $\omega^2=p^t G p$. Time, momentum interpretation, common settings and the absence of other modes remain premises. For affine controls including a rest term the theorem identifies the **whole** quadratic, including its minimum. It would predict equal masses in common frequency units. One must not apply that version indiscriminately to different massive particles.

In particular, two particles colliding in nature can change momentum. A battery can supply a difference. An interaction can be tuned separately at every setting. Conservation of the full interacting Hamiltonian is automatic for a closed static system and does not give this theorem. [The boundary cases](Network.md) show the distinctions. [The endpoint theorem](Catalyst.md) allows nonconservation during transit, subject to an independent assumption at the marks.
