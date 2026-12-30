# When the readings themselves create an alarm

**Daniel John Murray · Bounded Observer R451 · 30 December 2026 · Counterexample for review**

[Main](Main.md) · [Closed](Closed.md) · [Calculation](revival.py) · [Transcript](revival.txt)

A large detector gap suppresses an isolated false reading. The same conclusion can fail for a sequence of inspections. The example uses two frequencies which return the pointer to its ready state together. Alternating free evolution with frequent blank checks rotates the port a little in every cycle. This effect survives as the detector gap tends to infinity.

## A finite test

The port has states plus and minus. The pointer has ready vector $u=(1,1)/\sqrt2$ and one perpendicular direction. The blank projector $P=I\otimes|u\rangle\langle u|$ keeps both port signs. A light is $I-P$. One can equivalently inspect copies of the flag in the encoding of [Main](Main.md). Use no hidden memory, no random jumps and the constant generator $C+H$, with
$$
 C_+=M(I-|u\rangle\langle u|),\qquad C_-=\mathrm{diag}(M,3M),
 \qquad H=K(|+\rangle\langle-|+|-\rangle\langle+|)\otimes I .
$$
Here $K>0$ is fixed and $M$ grows. The gap of $C$ and the standard deviation of $C_-$ in $u$ both equal $M$. The return amplitude in the minus sector is $e^{-2iMt}\cos(Mt)$, of modulus one at $t=\pi/M$. This violates the suppression of revivals used in the [closed-device bound](Closed.md).

Start in $|+,u\rangle$. Set a first inspection time $`0<T<1`$ and choose an integer $n$. Put
$$
 M=\frac{\pi(3n+1)}{2(1-T)},\qquad k=K/M,\qquad r=n^2.
$$
Use the following finite schedule, stopping at the first light.

1. Inspect at $T$.
2. Repeat $n$ cycles. Each cycle begins with a free interval $\pi/M$ and an inspection. Then split an interval $\pi/(2M)$ equally into $r$ parts, inspecting at the end of every part.
3. Wait another $\pi/(2M)$ and inspect at time 1.

These are ideal projective inspections. Their timing, number and energy requirements are supplied. Each duration is positive and the schedule fits exactly in the stated time. The total read count is $2+n(1+n^2)$.

## Why the rotation accumulates

Write $A(s)=P\exp[-is(C+H)/M]P$ restricted to the blank plane in plus, minus order. The argument $s$ is time in units of $1/M$. Products of these matrices act on the **unnormalized** branch on which all inspections so far have given blank. Its squared norm is the joint probability of that branch. With $D=\mathrm{diag}(1,-1)$ and $X$ the two by two exchange matrix,
$$
 A(\pi)=D-\tfrac43 k X+O(k^2),\qquad
 A(\pi/(2r))^r=D-kX+O(k^2+r^{-1}).
$$

For the free interval the first-order transition coefficient at scaled energy $E$ is $(e^{-i\pi E}-1)/E$. Averaging over $E=1,3$ gives $-4/3$. The reverse coefficient agrees by symmetry and the perturbation is off diagonal in the port. For the short intervals the compressed scaled generator is $B=\mathrm{diag}(0,2)+kX$. A Taylor expansion gives $A(h)=e^{-ihB}+O(h^2)$ uniformly for bounded $k$. Telescoping $r$ contractions at $h=\pi/(2r)$ costs $O(1/r)$. The first-order transition of $e^{-i\pi B/2}$ at energy 2 is $-1$.

The cycle therefore satisfies

```math
 A(\pi/(2r))^r A(\pi)
 =I+\tfrac{k}{3}J+O(k^2+r^{-1}),\qquad
 J=\begin{pmatrix}0&-1\\1&0\end{pmatrix}.
```

The product of $n$ cycles differs from $e^{nkJ/3}$ in operator norm by $O(nk^2+n/r)=O(1/n)$, again by telescoping contractions. Its limiting rotation angle is
$$
 \theta=\frac{2K(1-T)}{9\pi}.
$$

Up to a phase, the launch at the first inspection still differs from $|+,u\rangle$ by $O(k)$. Indeed, conservation of the norm of the total generator applied to the evolving vector gives $`\|C\psi(T)\|\le2K`$ and the gap of $C$ is $M$. Projecting onto blank preserves this estimate on the state error. The rotation limit is unitary, so the probability of a light **before** the final interval tends to zero.

During the final interval, at $k=0$ the minus energies acquire phases $-i$ and $i$. They carry $u$ to its orthogonal direction, while plus with ready pointer is stationary. The perturbation changes this last evolution by $O(k)$ in norm. Hence
$$
 \lim_{n\to\infty}\Pr(\text{first light at the last inspection})
 =\lim_{n\to\infty}\Pr(\text{any light})=\sin^2\theta .
$$
For fixed $K=9\pi^2/[4(1-T)]$ the limit is **one**, although a single inspection at any time has probability at most $4K^2/M^2$ of a light. Repeated inspections can supply back-action and change the energy. This example concerns the event of at least one light. The probability of seeing a light at every inspection still cannot exceed its probability at the first one.

The [finite calculation](revival.py) uses the four-dimensional exponential and powers of its two-dimensional blank compression. Matrix powers represent the full schedule without physical or computational repetition of billions of inspections. At $T=0.7$ and $n=2048$ the [example targeting one](revival.txt) gives about 0.9834 for first light at the last inspection and 0.9996 for any light. These are model probabilities. The transient approach to the limit depends on the schedule and clock precision.
