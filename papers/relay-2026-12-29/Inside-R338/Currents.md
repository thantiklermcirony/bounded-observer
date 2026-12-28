# A meter that reads a winding current

**Daniel John Murray · Bounded Observer · R338 · A proposed measurement inside a finite model**

[Guide](README.md) · [Four modes](Speeds.md) · [Shared register](Seam.md) · [Numerics](current.py)

R337 showed that different periodic laws can agree on every matrix entry of a small room. A longer hop and a shorter hop can end at the same place. What if a physical device couples to the crossing *before* the two amplitudes are combined?

## A reversible meter

Give an oriented hop of winding $w$ on a periodic cut a simultaneous tag rotation $\exp(i\epsilon w Z)$, with its adjoint on the reversed hop. Use a real linear combination of winding coordinates for a selected direction. The whole Hamiltonian is Hermitian and diagonal in the tag basis. Its two conditional generators are the opposite twists $H(\epsilon),H(-\epsilon)$. A tag eigenstate enacts a phase. A superposition of both can retain a record. This follows the spin-counter idea of [Levitov, Lee and Lesovik](https://arxiv.org/abs/cond-mat/9607137). The phase is calibrated, and the prepared meter is an additional system.

If different crossing sites are spatially separated, [Seam](Seam.md) shows how to make their actions indistinguishable using a distributed register. A superposition of the two identical-label strings implements this tag, since every local phase has the same action in their span. For a readable change with exact anonymity on an $n$-site ring, at least $\lceil n/2\rceil$ layers of disjoint nearest-neighbour gates are required from independent sites and as many for collection at one site. A preset phase needs no such shared record.

## Error in reading a weak response

Write $P$ for an isolated zero eigenspace projection of $H_0$ and $Q=I-P$. Let $\gamma>0$ be the smallest absolute energy on the complement. Suppose

```math
\|H(\epsilon)-H_0-\epsilon B\|\le C\epsilon^2,\qquad
\eta=|\epsilon|\|B\|+C\epsilon^2,\qquad J=PBP|_{P}.
```

A differentiable rephasing adds a commutator with $H_0$ to the derivative after identifying bases at zero. Its compression vanishes. Thus the physical current $J$ is independent of that convention up to basis change.

Start a unit vector in $P$. For the evolved state $\psi(s)$ at any time, conservation of $`\|H(\epsilon)\psi(s)\|`$ gives $`\|H_0\psi(s)\|\le2\eta`$. Hence $`\|Q\psi(s)\|\le2\eta/\gamma`$. The projected equation has generator $\epsilon J$ plus a forcing vector of norm at most $C\epsilon^2+2\eta^2/\gamma$. Integrate against the projected unitary. At $\epsilon>0$, with common hold time $\tau/\epsilon$, the vector errors of the two conditional branches relative to $e^{\mp i\tau J}$ are each bounded by

$$
\mathcal E=\frac{2\eta}{\gamma}
+|\tau|\left(C\epsilon+\frac{2\eta^2}{\gamma\epsilon}\right).
$$

The argument holds in operator norm from $P$, including a passive reference. For successive holds add the bounds by telescoping the two unitary products, comparing at each stage to the ideal state in $P$. A projection probability changes by at most the vector norm error for normalized states. The [network calculations](current.txt) compare full evolutions to their compressed predictions. For the entrywise twists $L_{ij}e^{i\epsilon w_{ij}}$ in a lower block one may take $`C=\|(|L_{ij}| w_{ij}^2)_{ij}\|_F/2`$ from the exponential remainder.

Starting the meter in equal superposition gives a branch overlap $\langle\psi|e^{-2i\tau J}|\psi\rangle$ in the limit. Its real and imaginary parts can be read with the two transverse tag observables, up to the choice of sign. Each overlap error is at most $2\mathcal E$. For a $J$ eigenvector the ideal system returns up to phase. Other inputs can become entangled with the tag. The [two-wait test](Return.md) uses a separate full return probe or equivalent trace readout. An idle reference must be supplied and kept stable for that task.

Convergence costs time proportional to $1/\epsilon$. Uniform control requires bounds on the gap and remainder. A single finite room with merged alternatives may never supply these couplings. This static device models a hold. Preparation, switching, readout, an autonomous time standard and reset still require physical explanation.

## A sharp price for recording paths

Let $k\ge2$ equal-amplitude alternatives leave normalized tags $u_i$. Expand each in orthogonal outcome spaces indexed by the guessed path $j$, with components $u_{ij}$. A general measurement can be realized this way by keeping its output label coherently. Use aligned source phases, $`P_{\rm guess}=\sum_i\|u_{ii}\|^2/k`$ and bright-port probability $`F=\|\sum_i u_i\|^2/k^2`$. Then

$$
\sqrt F\le \sqrt{P_{\rm guess}/k}+
\sqrt{(k-1)(1-P_{\rm guess})/k}.
$$

Separate the diagonal contribution and the rest in each column. The first combined norm is $\sqrt{kP_{\rm guess}}$. Cauchy–Schwarz over the other $k-1$ entries bounds the second by $\sqrt{(k-1)k(1-P_{\rm guess})}$. Divide the triangle inequality by $k$. Real tags with diagonal entries $\sqrt{P_{\rm guess}}$ and other entries $\sqrt{(1-P_{\rm guess})/(k-1)}$ attain equality. These tags can be cyclic shifts of one initial tag. [Dual.lean](Dual.lean) proves the bound and attainment. The input is the success of a specified decision rule, with the bound applicable also to an optimal rule. See [Coles on multipath duality](https://journals.aps.org/pra/abstract/10.1103/PhysRevA.93.062111) for related work.

For example two paths of windings $+1,-1$ leave tags with overlap $\cos(2\epsilon)$. The best equal-prior discrimination probability is $(1+|\sin(2\epsilon)|)/2$, by diagonalizing the difference of the two pure state projections. Perfect discrimination reduces the aligned bright probability to one half. An anonymous register preserves interference between sites with the same winding. It still changes interference between different recorded windings.
