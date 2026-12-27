# What one bit of calibration can tell a bounded observer

R288 · Bounded Observer programme · Daniel John Murray · Working mathematical paper · 27 December 2026 UTC

[Guide](README.md) · [Interactive comparison](index.html) · [Direct tests](boundary.py) · [Five-level application](Decision.md)

## Question and result

A box accepts a quantum system and returns a signal. It can keep a private memory, change its operation from one contact to the next and release information we will never see. Suppose the observer knows just one relation between an input question and an output question, up to measurable error. How much can the observer reliably learn about which of two relations holds?

On the input fix two rank-one projectors $P_0,P_1$ with angle $\chi=\arccos|\langle d_0|d_1\rangle|$ between their unit rays. On the output fix one binary question $Q$, a nontrivial orthogonal projector. Under hypothesis $j$ the box should carry the answer to $P_j$ into the answer to $Q$. An error is a disagreement of these two bits. The definition below specifies the histories on which this is tested. There is no demand that the box retain the input quantum state.

For equal priors, let $`p_*`$ be the greatest success probability guaranteed over all devices satisfying the respective promises, using $n$ contacts. In the regime $0\le n\chi\le\pi/2$, if the promised mean mismatch probability is at most $\sin^2\zeta$, $0\le\zeta\le\pi/2$, the answer is

```math
 \boxed{p_*=\frac{1+\sin\!\left(n\max\{\chi-2\zeta,0\}\right)}{2}}.
```

At zero mismatch and any $n$, replace the sine argument by $\min(n\chi,\pi/2)$, with the reference preparation specified below. One retained control qubit suffices. Even an unlimited observer cannot improve the worst-case guarantee. For positive mismatch beyond the first regime we give bounds, not a full minimax formula.

This gives a boundary that applies before specifying the dynamics inside the box. At $\zeta\ge\chi/2$ the two promises admit a common device. No universal decision advantage survives. The two angles are defined by quantum state overlaps, with no assumption about space, propagation speed, a phase landscape or the dimension of the hidden memory.

## What the observer must be able to do

Use a specified initial preparation independent of the observer's private randomness. Model contact $t$ under hypothesis $j$ as an isometry $V_{jt}$ on input and hidden systems, keeping all unused environments for the proof. They can include purifications, a clock and arbitrary history. The same map acts on both branches of an external control. The only way to influence it is through the declared input. The observer can coherently control a phase on either input answer and on either output answer, then discard the output. Classical outputs can be used in this construction if their recorded bit can control a phase on the retained qubit. If the operations must conserve charge, take the two input rays in the same sector, $Q$ commuting with charge and the control in a degenerate pair.

Define $W(P)=I+(e^{i\alpha}-1)P$, and abbreviate $W_j=W(P_j)$ and $W_o=W(Q)$. On the two-ray plane $W_1 W_0^\dagger$ has determinant one and trace $2-4\sin^2\chi\sin^2(\alpha/2)$. Take a unit eigenvector $\psi$ for eigenvalue $e^{i\phi}$ with

```math
 \phi=2\arcsin(\sin\chi\,\sin(\alpha/2)),\qquad 0\le\alpha\le\pi.
```

When $n\chi\le\pi/2$ use $\alpha=\pi$ and $\phi=2\chi$. In coordinates with real input rays at angles zero and $\chi$, a circular superposition is an eigenvector. When $n\chi>\pi/2$ tune $\sin(\alpha/2)=\sin(\pi/(2n))/\sin\chi$ so that $\phi=\pi/n$. Identical rays are trivial.

**The calibration promise.** At time $t$ feed $\psi$ for the preceding $t-1$ contacts without conditioning on any output. On the current input $\psi$, measure $P_j$ just before the device and $Q$ after it, keeping both outcomes. Define $p_{jt}$ as their mismatch probability. Every rejected, missing or out-of-code event must be accounted for by the chosen model. Require $n^{-1}\sum_t p_{jt}\le\sin^2\zeta$ under the actual hypothesis. Equivalently sample a uniformly random stopping contact in repeated preparations. Each calibration history ends with this invasive check. It is a different run from the coherent decision experiment. There is no assertion about measurements after a rare selected history. The input and reference history depend on the prescribed tuning. Reusing a calibration from a different tuning needs justification.

The promise describes classes of devices. It does not give the observer the hidden label during the decision. A physical calibration could use labelled reference devices or an independently validated specification. The $n$ contacts count discrimination queries alone. No finite number of successful calibrations proves a probability is exactly zero.

## One qubit implements the lower bound

Start the control in equal superposition. At each contact send $\psi$. On branch one only, apply $W_0^\dagger$ before the device and $W_o$ after it. No action on the hidden systems. Discard the outgoing signal. Write $\phi_0=0,\phi_1=\phi$. The eigenvector relation says $W_0^\dagger\psi=e^{i\phi_j}W_j^\dagger\psi$ for either hypothesis.

At one step let $v$ be the vector on the reference branch including the incoming $\psi$, the store and everything previously discarded. Suppress indices. Resolve the two input and output subspaces. The only terms of $W_o V W_j^\dagger-V$ are the two mismatches, with coefficients $e^{\pm i\alpha}-1$ and orthogonal outputs. Thus

```math
 \|(W_o V W_j^\dagger-V)v\|^2
 =4\sin^2(\alpha/2)\big(\|(I-Q)VP_jv\|^2+\|QV(I-P_j)v\|^2\big)
 =4\sin^2(\alpha/2)p_{jt}.
```

In particular a perfect rule on these actual reference histories suffices. There is no need for an operator identity on unused states. In the ideal case the control acquires phase $0$ or $n\phi$ and separates perfectly when $n\phi=\pi$.

For error, use the real spherical angle $`\arccos\mathrm{Re}\,\langle x,y\rangle`$ of unit vectors, retaining the relative phase. Pull out $e^{it\phi_j}$ from branch one after step $t$. Compare the two branches by first applying the same corrected isometry to the two old states and then comparing the operations on the reference state alone. Isometries preserve angle, so the triangle inequality gives a final separation at most

$$
 2\Gamma_j=2\sum_{t=1}^n\arcsin\big(\sin(\alpha/2)\sqrt{p_{jt}}\big).
$$

This handles entanglement with discarded outputs. Treating the final control as necessarily pure would miss part of the error.

Let the off-diagonal coherence of the control, using its lower-left entry times two, be $w$. It belongs to the unit disc and $\mathrm{Re}(e^{-in\phi_j}w)\ge\cos(2\Gamma_j)$ when $2\Gamma_j\le\pi$. Read the equatorial component $\mathrm{Im}(e^{-in\phi/2}w)$ with positive sign for hypothesis one. Set $a=n\phi/2\le\pi/2$. For $2\Gamma_j\le a$ the signed component is at least $\sin(a-2\Gamma_j)$. Indeed the projection parallel to the intended phase is at least $\cos(2\Gamma_j)$ and the transverse component has magnitude at most $\sin(2\Gamma_j)$. This proves a separate success bound for each label.

**Why the mean is enough.** If $\sum_t u_t\le1$, $u_t\ge0$, then $\sum_t\arcsin\sqrt{u_t}\le n\arcsin\sqrt{\bar u}$. To see it, hold a pair sum $c\le1$ fixed. For $`0<x<c/2`$, $x(1-x)\le(c-x)(1-c+x)$, hence the sum of the two arcsines increases on replacing the pair by their average. Use continuity at endpoints and repeatedly average the largest and smallest terms, driving variance to zero. For the relevant case $\zeta\le\chi/2$, $n\chi\le\pi/2$, one has $n\sin^2\zeta\le\pi^2/(16n)<1$. Hence $\Gamma_j\le n\zeta$, proving the stated guarantee. Above that noise level the observer can guess fairly.

## Matching obstruction

Set the input coordinate angles to $0,\chi$. Rotate the two declared directions toward each other by $b=\min(\zeta,\chi/2)$ to angles $b,\chi-b$. A memoryless rival for each hypothesis maps that adjusted ray by a real plane rotation to the common yes output and its perpendicular to a common no output. Additional input dimensions go to no with orthogonal environment flags, identically under either label. The probability of bit mismatch for the original declared question is at most $\sin^2 b$ on **every** input, since each wrong plane transition has squared amplitude $\sin^2 b$. This includes the calibration histories.

Even granting all those environments, the two operations on a common state have inner product with real part at least $\cos(\chi-2b)$. A common strategy can be purified, including its classical records. The angle after $n$ calls is at most $n(\chi-2b)$ by successive replacement and the triangle inequality. When this is at most $\pi/2$, the trace distance of the two final states is at most $\sin(n(\chi-2b))$. This proves the upper bound. At or beyond the noise threshold the same midpoint rotation serves both labels. The angle accumulated by the control is therefore optimal in this worst-case problem. Known fixed devices can be easier.

## Beyond the first regime

The tuned circuit remains valid subject to the calibration on its chosen $\psi$. If $n\sin^2\zeta\le1$, set $g=n\arcsin(\sin(\alpha/2)\sin\zeta)$. When $g\le\pi/4$, success is at least $\cos^2 g$. This is a lower bound. Even for larger noise a useful bound can sometimes be obtained from the individual $p_{jt}$.

For $\chi>0$ and any $\zeta>0$ a perfect finite guarantee generally fails. Mix the ideal rotation with the common midpoint rotation independently on each use, the latter with probability $r=\min(1,\sin^2\zeta/\sin^2(\chi/2))$. The average mismatch promise holds for all inputs. The two processes have an identical all-midpoint component with probability $r^n$. No strategy can exceed $1-r^n/2$ in equal-prior success on this pair. This illustrates why the exact result is singular at zero error.

## Numbers and interpretation

At $\chi=\pi/630$ and $n=315$, exact calibration gives perfect separation. A mismatch ceiling of one in a million lowers the worst-case success to about **90.40%**. At $\sin^2(\pi/1260)$, about 6.22 in a million, it is already **50%**. These are worst-case model calculations, not a measured noise level for any device. The [direct check](boundary.txt) tests inward rotations, time-dependent interactions with hidden memory and tuned perfect decisions.

The angle is a property of specified tests. It is inferred within ordinary quantum theory. The theorem does not derive the quantum formalism, select a spacetime metric or prove that subjective experience is necessary for the effect.

### Relation to prior work

Optimal unitary discrimination by sequential queries is established. [Duan, Feng and Ying](https://arxiv.org/abs/quant-ph/0601150) give the unitary setting. [Puchała et al.](https://arxiv.org/abs/1810.05122) study repeated measurements including perfect discrimination. [Hidden-channel discrimination](https://arxiv.org/abs/2304.02053) concerns access through a restricted subsystem. The claim to examine here is the mean-mismatch guarantee under an explicit one-history promise with arbitrary hidden memory and a matching adversarial construction. No priority claim or independent peer review.
