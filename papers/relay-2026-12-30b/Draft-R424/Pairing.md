# A counterexample at equal density

**Daniel John Murray · Bounded Observer R424 · 30 December 2026 · Written result for review**

[Sharp bound under free motion](Symmetry.md) · [Direction test](Exchange.md) · [Calculation](exchange.py) · [Transcript](exchange.txt)

Does stationarity of the unmarked gas alone impose the failure floor for the marked particle? No. At **one prescribed instant** a highly nonlocal interaction can use a single occupied site to move a particle across with probability tending to one even when both sides have the same density. A single uncertain-site term at two **exact** settings can select whether it moves.

This comparison deliberately discards the free-motion, bounded-arity and finite-window requirements. It keeps a time-independent generator, number conservation, reversibility, rank order at the endpoints and the conditional preparation. It tests a proposed extension of the obstruction. It is not a competing solution of the full task.

## 1. Pair configurations instead of propagating independent orbitals

Use site zero and $n$ sites to its right. Inert left sites with the same density can be added. For each $0\le k\le n$ pair as many configurations as possible between these two lists.

* The source has site zero occupied and a $k$-subset occupied on the right.
* The destination has site zero empty and a $(k+1)$-subset occupied on the right.

The lists have lengths $\binom nk$ and $\binom n{k+1}$ with an empty list at $n+1$. Each side can be ordered lexicographically and paired by index. Different pairs are disjoint. The total count agrees. Identify particles by their ranks from the right, so the old particle at zero ends up as the leftmost of the new right group. Put a flag at the cut and toggle it on the move of that mark, undoing the flip on the inverse. This is an isometric extension by labels of the same permutation for both flag values. It makes no claim about a path of nearest-neighbor hops.

With site zero occupied and tagged, all remaining sites independent at probability $p$, the fraction that can be transferred by this pairing is exactly

```math
 F_n(p)=\mathbb E_{K\sim{\rm Bin}(n,p)}
 \min\!\left(1,\frac{n-K}{K+1}\right).
```

The binomial law of large numbers and bounded convergence give $F_n(p)\to\min(1,(1-p)/p)$ for $`0<p<1`$. In particular it tends to one for $p\le1/2$. At $p=1/2$ the number of unpaired sources telescopes to the largest binomial coefficient. The exact failure probability is $\binom n{\lfloor n/2\rfloor}/2^n$.

## 2. One static Hamiltonian, two exact settings

On each pair take

```math
 H_d=\begin{pmatrix}d&g\\g&0\end{pmatrix},\qquad
 g=1/\sqrt{12},\qquad t_*=\pi/(2g).
```

Include the flag flip in the off-diagonal block for marked transfer. Leave unpaired states diagonal with energy $d$ times occupancy at zero. The energy shift is just $d n_0$ globally. The off-diagonal operator has norm $g$ despite the unbounded number of sites it touches. The pair transfer probability is

```math
 \frac{g^2}{g^2+d^2/4}\sin^2\!\left(t_*\sqrt{g^2+d^2/4}\right).
```

It is one at zero and zero at one. With the complementary flag interpretation the two errors are $1-F_n(p)$ and zero. No measurement of the initial occupancy list was used to choose a pair.

## 3. The missing hypothesis

Without forcing occupancy at zero, the equal-density state is constant within each particle number. It remains stationary under the uncolored dynamics and the positive and negative transfer probabilities are equal. At the active setting each is $pF_n(p)$. At $p\le1/2$ the unforced probability of negative transfer tends to $p$, even as the marked failure tends to zero. Thus the insertion inequality used in [Exchange](Exchange.md) fails. A single change to the launch can switch an entire configuration pairing. Equilibrium of a comparison ensemble does not settle the performance of a selected observer.
