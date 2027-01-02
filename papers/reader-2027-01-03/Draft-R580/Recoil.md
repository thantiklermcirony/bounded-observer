# What if the converter can recoil?

**R580 · Finite translation labels and the cost of a hidden shift**  
[Position test](Delay.md) · [Arithmetic checks](orders.py) · [Results](orders.txt) · [Cycle proof](Return.lean) · [Log](Return-log.txt)

The position test identifies a spectrum up to a shift. A converter might trade momentum with its own memory. On some finite networks this can hide a real difference between the two laws at the chosen origin. We can count when the shift persists.

## 1. A second route to the exchange equation

Use the two-state walks and the grid and range assumptions of [Delay](Delay.md). Assume $S(1)=W(1)=I$ at the chosen origin. The receiver has an irreducible characteristic polynomial. Add a memory with fixed commuting representations of the spatial translations and the free tick. Its joint labels are $g=(g_x,g_t)$, a grid momentum character and a unit complex phase. Write $d$ for an upper bound on the number of distinct labels. Degeneracies do not count twice. The apparatus may be coherent across these labels.

For each use take a linear successful block from sender plus memory to receiver plus memory. Assume it has displacement range $M$ in the **record** and intertwines the joint spatial translations and joint free tick. The memory can be moved, altered, correlated and discarded at the end of the run. During the run include every participating exchange of the conserved labels. Earlier outputs are set aside and each new input is in the sender port. No intermediate source can replace the memory. Different uses can have different transfer matrices.

This is a separate conservation hypothesis, stronger than the probability test in Delay. An autonomous time-dependent scattering region or a stationary marker does not automatically commute with the incoming and outgoing **free** steps. A common set of sites does not supply that premise.

Take a nonzero matrix element in the memory indices from label $g$ to $h$. Spatial conservation sends momentum $z$ to $uz$ with $u=g_x/h_x$. Tick conservation gives

$$
 W(uz) K(z)=aK(z) S(z),\qquad a=g_t/h_t.
$$

Spatial range makes $K$ Laurent. The grid and irreducibility argument of Delay implies equality of the complete characteristic polynomials after this shift. This conclusion needs only a nonzero component. It does not need full input coverage.

## 2. A cycle counts the memory

For a pair of labels $(u,a)$ transform a band diagram by replacing $W(z)$ with $a^{-1}W(uz)$. Transformations multiply componentwise. The shifts preserving the characteristic polynomial of $W$ form a subgroup $H$ of the grid shifts times the phase circle. If any one shift $\delta$ matches the sender, all matching shifts form exactly the coset $\delta H$. So every nonzero transition of the memory takes the **same** step $\bar\delta$ in the quotient,

```math
 \bar g=\bar h\,\bar\delta.
```

Suppose a run of $d$ consecutive transfers has nonzero success probability. Expand the successful product by memory labels at its cuts. A nonzero amplitude needs at least one path of nonzero matrix elements. This implication does not treat coherent histories as classical probabilities. Along such a path, $d+1$ memory labels are visited among at most $d$. A repeated label forces $\bar\delta^k=1$ for some $1\le k\le d$. Thus the order of the matching shift modulo symmetries is at most $d$. [Lean](Return.lean) checks the path calculation, finite repetition and coprime case.

Project now onto spatial shifts modulo the spatial projection of $H$. This quotient has exponent dividing $L=\mathrm{lcm}(L_i)$. If every positive integer up to $d$ is coprime to $L$, the projected shift must be identity. Some matching shift then has $u=1$. Its phase is also one since both origins have matrix $I$. **The entire spectra agree at the same labels.** For example, if all axes have the same prime period, a memory with fewer joint labels than that prime cannot maintain a nontrivial shift through $d$ successful exchanges. Grid resolution is still necessary. Handedness at a prescribed node needs the additional alignment condition in [Sense](Sense.md).

A localized body can require many distinct translation labels even when it stores very few internal bits. A pinned laboratory can also export momentum to the substrate. The theorem gives no permission to ignore either resource.

## 3. This obstruction can be attained

Let $X,Z$ be Pauli matrices. Fix an odd prime $r$, set $\alpha=2\pi/r$, and give the first axis period $5r$ and the second period 13. With $A=e^{ixZ}$, $B=e^{i(x-\alpha)X}$ define

$$
 W(x,y)=A B A^\dagger B^\dagger e^{iyX},\qquad S(x,y)=W(x+\alpha,y).
$$

Both have identity at zero. The receiver has identity also at $(\alpha,0)$. Each has Fourier radius at most four. Differentiating gives the following splitting matrices in the same two coordinates, with $s=\sin^2\alpha$.

```math
 q_W=\begin{pmatrix}4s&0\\0&1\end{pmatrix},\qquad
 q_S=\begin{pmatrix}4s&-2s\\-2s&1\end{pmatrix}.
```

For example, the first derivative generator is $Z-BZB^\dagger$ at zero and $AXA^\dagger-X$ at $\alpha$. The second generator is $X$ at both nodes. Both forms have rank two for the indicated primes. They agree on the coordinate axes but disagree on their sum. The characteristic polynomials cannot coincide without a shift.

The shift $(\alpha,0)$ has order $r$ and matches with unit phase. Since $r$ is prime and the unshifted match fails, its order in the quotient is also $r$. Use memory levels $j=0,\ldots,r-1$ with spatial momentum $(-j\alpha,0)$ and tick phase one. At every conversion take

$$
 (x,y,j,\psi)\ \longmapsto\ (x+\alpha,y,j+1\bmod r,\psi).
$$

These labels are momenta, with the two-state internal vector $\psi$ unchanged. The record shift is multiplication by a phase at each site, hence has zero record displacement. Extend the map by swapping the two port subspaces in opposite directions. It is unitary and preserves the joint translations and free tick. The memory cycles indefinitely and the two origins have different quadratic forms. This is a finite reference represented by $r$ momentum labels. It does not supply a spatially local preparation of a global apparatus register.

The [controls](orders.txt) check every momentum and memory label for $r=3,5,7,11$, both derivatives and the unique matched shift. They also retain a grid failure. On a ring of six sites, walks $e^{iyX}e^{i(y\pm3x)Z}$ have identical samples even though the two unwrapped forms have cross coefficients $\pm3$. The strict resolution condition matters.

## 4. A position-only lower bound for the two-speed network

A different check needs no momentum conservation. Suppose a successful amplitude $K$ has axial range $M$. Compare $K S^t$ with $W^t K$, where the incident fast signal is in the localized right-moving beam of [Web](Web.md). Extra memory factors can undergo their own internal free steps, so long as they do not extend record support. The first result is supported in $[2t-M,2t+M]$ and the second in $[-t-M,t+M]$. For $t=2M+1$ and circumference greater than $3t+2M$, these intervals are disjoint even on the ring.

Write $p_t,p_0$ for the success probabilities of the two orders. The difference of the joint output vectors has norm $\sqrt{p_t+p_0}$. By telescoping the one-tick mismatch of a **fixed** converter, this is at most $`t\|KS- WK\|`$ including any free memory steps in the two unitaries. At radius one, circumference at least twelve and success at least 99% in both orders, the norm defect is at least 0.46904. This result uses a common amplitude implementation. [The probability test](Pulse.md) does not need one.

This analysis concerns what a reusable converter must absorb. It cannot infer that ordinary biological observers conserve the free tick during an exchange or that all actual propagation laws are equivalent.
