# How much of the device can this observer reach?

**Daniel John Murray · Bounded Observer R396 · Reconstruction on the accessible space**

[Guide](README.md) · [Delayed questions](Delays.md) · [Timing theorem](Fringes.md) · [Checks](reachable.py) · [Log](reachable.txt)

The preceding proof assumed that every part of the device has some initial weight. An observer inside a world has no obvious way of preparing such a state. We can eliminate this requirement by changing the scope of the conclusion to precisely the part the observer can reach. There is also a hard limit on replacing reachability by practical detectability.

## 1. A random preparation made from the existing operations

Use the model of [Delays](Delays.md), starting repeatedly from the **same arbitrary density matrix** $\rho_0$, possibly pure. No spectrum or support information is supplied. The device has a finite, unknown dimension $d$. Use these elementary operations before each test.

* Run $D$ or one $D+A_a$ for either $\pi/8$ or $\sqrt3\pi/8$ units of time.
* Ask one of the binary questions with the specified Lüders instrument and discard the answer.

At each step choose from the entire list with fixed strictly positive probabilities. Write $\Phi$ for the average channel. Before each step stop with probability $1-\alpha$ and otherwise perform that step, for a fixed $0<\alpha<1$. Ignore the preparation history when doing the usual experiment. The average state is
$$
 \sigma=(1-\alpha)\sum_{n=0}^\infty\alpha^n\Phi^n(\rho_0).
$$
Choices are independent of the table entry to be tested and the preparation starts again on every launch. This is an ordinary mixture because all record probabilities are linear in the input. Taking $\alpha=1/2$ costs one preliminary operation **on average**, uses no step counter and terminates almost surely. There is no fixed upper limit on the number of steps.

**Theorem.** Let $\mathcal R$ be the smallest common reducing subspace for the free generator, the controls and the effects that contains the support of $\rho_0$. With this preparation the exact tables of Delays hold if and only if the conclusions of its reconstruction theorem hold on $\mathcal R$. Every history constructed from these controls, arbitrary waiting times and the specified measurements stays in $\mathcal R$. The remaining sector is irrelevant to every such record.

## 2. Proof

Write $K_j$ for the finite list of Kraus matrices of $\Phi$, including probability factors. They are nonzero scalar multiples of the chosen unitaries or of the positive square roots of the two effects for each question (zero effects can be omitted). For a word $w$ write $K_w$ for the ordered product. A vector $v$ is orthogonal to the support of $\sigma$ precisely when

```math
 \langle v,\sigma v\rangle
 =(1-\alpha)\sum_{n\ge0}\alpha^n\sum_{|w|=n}
 \|\sqrt{\rho_0} K_w^\dagger v\|^2=0 .
```

All terms are nonnegative and every finite word has positive scheduling weight. The support is therefore the span of $`K_w\mathrm{ran}\,\rho_0`$ over all words, including the empty word. It is invariant under each elementary matrix. A finite-dimensional invariant subspace of a unitary is reducing, as is an invariant subspace of a Hermitian matrix.

The subspace reduces the effects by squaring their square roots. For each tested $H=D,D+A_a$, the two exponentials have exactly the same **joint** eigenspaces as $H$. Indeed a difference of two distinct energies cannot be a multiple of $2\pi$ after multiplication by each of two times with irrational ratio. A projection commuting with both exponentials therefore commutes with $H$. Subtracting $D$ gives the assertion for the controls. Conversely $\mathcal R$ reduces all elementary matrices by functional calculus. Thus $`\mathrm{supp}\,\sigma=\mathcal R`$ and $\sigma$ is faithful there. Restrict every operator to this common space and apply Delays, including the initial repeatability test. This proves both directions without assuming the effects are already projections.

If an upper dimension bound $d$ is available, it suffices to give positive weight to lengths zero through $d-1$. The spans through successive lengths increase strictly until the first equality, after which the span is invariant and cannot grow. A known smaller upper bound on the reachable dimension works too.

## 3. Why no fixed maximum length works at unknown dimension

Consider the matching on four labels. Take the usual two-qubit visible generators $B_1=X_1,B_2=Z_1,B_3=X_2,B_4=Z_2$ and the partner questions. Append a hidden path with sites $0,\ldots,L$ starting at zero. Color its consecutive edges periodically $1,2,3,1,2,3,\ldots$. Let $C_i$ on the path be the sum of the hopping matrices $|j\rangle\langle j+1|+|j+1\rangle\langle j|$ on edges of color $i$. Set $D=0$ and
$$
 A_i=B_i\otimes I+ I\otimes C_i\quad(1\le i\le3),\qquad
 A_4=B_4\otimes(I+2|L\rangle\langle L|).
$$
Use visible questions tensored with identity and any faithful visible input times the pure hidden start. The reachable space is the whole space. Starting with the visible space at site zero, apply each successive edge's generator and subtract its already available visible term to obtain the next site. However the fourth visible generator, extracted by its question's odd part, has squared eigenvalue nine at site $L$. The required conclusion fails there.

A preliminary step uses at most one edge color. Its connected components have size at most two, so a step advances by at most one site even for an arbitrarily long wait. A table trial then uses at most two colors with a **single fixed generator**, whose path components have at most three sites. Intermediate questions do not move the hidden coordinate. With fewer than $L-2$ preliminary steps, the trial cannot encounter the final site. All its records are identical to those obtained by replacing $A_4$ by $B_4\otimes I$. This second device obeys the entire ideal table everywhere.

Consequently any fixed preparation cap fails for some finite device. With the geometric rule the total variation distance between the two one-launch records is at most $\alpha^{L-2}$ by coupling identical choices up to that tail. For $N$ independent launches it is at most $N\alpha^{L-2}$. Equal prior error below $1/3$ requires $N>\alpha^{-(L-2)}/3$. This is a bound for this protocol. An observer allowed targeted sequences or simultaneous application of all three colors could face a different cost.

## 4. The limit of the inference

The binary test menu of Delays is finite. The geometric preparation uses a finite set of elementary instructions with unbounded possible running time. Exact probabilities refer to its full distribution. Finite data alone cannot exclude the path example at all lengths. Even an exact reconstruction can speak only about the named operations and their reachable space. Adding a new operation can expand that space.

This matters for the larger programme. The same algebra can describe a world in which a distinction can never affect an observer and a larger world in which the distinction is merely extremely hard to reach. The two cases lead to different predictions once access is changed. We still assume a reset, random scheduling, a time standard and access to the prescribed measurements. Deriving such resources for an observer living under one autonomous physical law remains an open step.
