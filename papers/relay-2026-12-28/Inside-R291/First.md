# The first possible perfect deadline can still carry an error

R291 · First decision bound · [Numerical checks](first.py) · [Output](first.txt) · [Common clock](Apparatus.md)

Fix identity versus a rotation by $-\chi$, with $0<\chi<\pi/2$. Allow computational blanks, permutations, computational measurements, classical randomization and finite feedback. There is no supplied coherent state, extra reader, bypass or rejected trial after contact. Let $n=\lceil\pi/(2\chi)\rceil$ be the first deadline the unrestricted angle bound permits. Set $c=\cos\chi$, $s=\sin\chi$.

**Claim.** At most $n$ calls give optimal equal-prior error $p/2$ and optimal worst-label error $p/(1+p)$, where

```math
 p=\min\{\cos^2(n\chi),\ c^2\cos^2((n-1)\chi)\}.
```

Use arbitrary classical probabilities for the exact minimax result, or take the infimum over finite fair coins. At 12° and eight calls this gives **99.4773055%** maximum equal-prior success. A known reader in R290 can reach 100% after successful preparation. Thus the resource comparison retains a nonzero margin when imperfect decisions are allowed.

## Reduction

Fix the classical seed. Identity has a deterministic path. Retain all measured coordinates and discarded wires, unroll that path and pad other histories with arbitrary permutations and calls on spare wires. Once a frozen outcome differs it cannot rejoin the chosen path. Undo cumulative basis permutations in the description. As in [R290](bare.py), each layer has the form $cI+sJ_i$, a signed pairing of basis labels with $J_i^2=-I$. Identity ends at the original basis vector $e$. Its amplitude under rotation is a component of a transcript that yields the same guess. Bound its absolute value below by $\sqrt p$. Fewer than $n$ contacts give amplitude at least $\cos((n-1)\chi)$ by the angle triangle inequality.

## Runs of a common partner

Record the unsigned basis label paired to $e$ by each $J_i$. A run of length $r$ preserves the plane of $e$ and this partner, turning by a signed sum of $r$ angles. With only one run the absolute return is either $|\cos(n\chi)|$ or at least $\cos((n-2)\chi)$. With two runs of lengths $r,n-r$, the return is the product of their cosines by evolving the last run backward from $e$. Both are positive and the product is at least $c\cos((n-1)\chi)$ by the cosine product identity. These two mechanisms attain the two candidates with all signs aligned, by reusing one blank or starting a second blank for the last contact.

## At least three runs

Write $r,h$ for the first and last run lengths. If $r+h\le n-2$, group the first run with the next call, and the last run with its preceding call. These blocks are disjoint. The first block has return at least $c\cos(r\chi)$ since the new partner differs. Its angle from the initial vector is at most $\arccos(c\cos(r\chi))$. The same argument applies backward from the end. Each block saves at least half a contact angle from naive addition. Indeed $\arccos(c\cos x)-x$ is nonincreasing on $[\chi,\pi/2]$, since the derivative of the first term is $c\sin x/\sqrt{1-c^2\cos^2x}\le1$. Also $\arccos(c^2)\le3\chi/2$ since $1-c^2=\sin^2\chi\le2\sin^2(3\chi/4)$ by sine concavity. The angle triangle inequality across both blocks and all intervening slots caps the total by $(n-1)\chi$.

If $r+h=n-1$ there is one middle call with a different partner from either end. Let $\alpha,\beta$ be the accumulated signed angles at the ends. For identical end partners the middle pairing maps their plane to its orthogonal complement. The return is $c\cos(\alpha+\beta)$ in a shared orientation. With distinct end partners only the following pieces can contribute. The cosine terms give $c\cos\alpha\cos\beta$. A transfer between the two end partners contributes at worst $-s|\sin\alpha\sin\beta|$. Since $n\ge3$ implies $s\le c$, the result is at least $c\cos((r+h)\chi)$. This exhausts the cases.

## Decisions

Let $q$ be the fraction of seeds that guess rotation on the identity transcript. The error pair is at least $(q,(1-q)p)$ componentwise. Both bounds are achieved simultaneously by using the better construction, guessing rotation on every differing output and randomizing on the identity output. For identity prior $\lambda$ this gives minimum Bayes error $`\min\{\lambda,(1-\lambda)p\}`$. Equalize the two errors for the minimax result. The two constructions exchange optimality at $\tan((n-1)\chi)\tan\chi=2$.

The [calculations](first.txt) cover 24 angles by exact enumeration of matching choices on four words with floating-point comparison, plus larger random tests. The width-independent statement above remains a paper argument.
