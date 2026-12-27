# When a chain is a description of the record

[Guide](README.md) · [Algorithm](chain_test.py) · [Numerical replay](chain_test.txt) · [How to ask a stronger question](Mask.md)

A single scalar answer can recover a complete ordered list of couplings in a particular representation. Even exact recovery does not establish the existence of that arrangement in the original system. Here is a direct reconstruction that makes the ambiguity explicit.

## 1 · What comes from the one law

The project's [one-law equivalence](https://github.com/thantiklermcirony/bounded-observer/blob/e7bde25d3a1c12d7f879b53a19da8494da3028f5/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean#L257) supplies a finite matrix trace representation of its loop values under its stated axioms. Additionally choose a reversible unitary tick $V$ and a nonzero tag $B$ in the representation. Consider just the normalized real returns

```math
f_j=\mathrm{Re}\,\mathrm{Tr}(B^\dagger V^j B)/\mathrm{Tr}(B^\dagger B).
```

In the real Hilbert space of matrices with real Hilbert-Schmidt inner product, left multiplication by $V$ is orthogonal. Therefore $f_j=v^\top O^j v$ for a real unit vector $v$ and a real orthogonal $O$ acting on the cyclic span. In particular $f_0=1$, $f_{-j}=f_j$ and the Toeplitz Gram matrices $`G_j=(f_{r-s})_{0\le r,s\le j}`$ are positive semidefinite, of bounded rank.

Conversely any such two-sided real even sequence with $f_0=1$, positive Toeplitz matrices and finite rank has this representation. Form the real span of formal integer positions with those inner products, quotient the null space and shift indices by one. Translation preserves the form and has an inverse. The result is cyclic and its dimension is the supremum of the finite Gram ranks. A matrix model with $V=O$ and $B=vv^\top$ gives back the trace formula. This reverse construction reproduces the selected sequence only. It makes no assertion about other loop values.

## 2 · A canonical chain with two layers

Take $n$ sites and write $W=LM$, with $M$ applied first. On bond $k,k+1$ put the real rotation

```math
J_k=\begin{pmatrix} c_k & \sqrt{1-c_k^2}\\ -\sqrt{1-c_k^2}&c_k\end{pmatrix}.
```

$L$ contains the odd bonds, $M$ the even bonds. $M$ fixes site 1. At the last site the layer which would have contained bond $n$ instead has the scalar $c_n=\pm1$. For earlier bonds require $`-1<c_k<1`$. The observable is $e_1^\top W^j e_1$. This is a real two-layer form related to [CMV matrices](https://arxiv.org/pdf/math-ph/0510045#page=3) and [Floquet Krylov models](https://arxiv.org/abs/2311.15116).

**First arrival.** In $j$ steps there are $2j$ half layers. The first fixes the initial site. To sense bond $j$ and reach site 1 again requires at least $j-1$ outward hops, one reflection and $j-1$ inward hops. They use up all remaining half layers. The route is unique. Each outward and inward hop pair contributes $-(1-c_i^2)$. Crossing the last bond instead of reflecting returns too late. Thus

```math
f_j=P_j(c_1,\ldots,c_{j-1})+
(-1)^{j-1}\prod_{i<j}(1-c_i^2)\,c_j .
```

This holds also at a terminating reflector. In particular $f_1=c_1$ and $f_2=c_1^2-(1-c_1^2)c_2$. The prefix fixes the midpoint $P_j$ by averaging the two truncated $j$-site models with $c_j=\pm1$. The slope is nonzero until termination.

## 3 · Why the proposed rotations always exist

Assume $G_{j-1}$ is positive definite. In $G_j$ only the opposite corners remain to be supplied. Project positions zero and $j$ onto the middle $j-1$ vectors. The two projection lengths agree by reversal symmetry. Their residuals each have the same strictly positive squared length $r$. The allowed inner product of the residuals ranges from $-r$ to $r$, with singular Gram matrix exactly at either end. This includes the empty middle when $j=1$.

By induction, the two truncated chains with opposite terminal signs match every earlier moment. They give singular $G_j$ because $j+1$ vectors occupy $j$ sites. By the first-arrival formula their two next moments are distinct. They therefore supply exactly the two endpoints of the positive interval. Linear interpolation fixes the unique $c_j$ in the required range. At an interior point continue. At an endpoint the first dependence determines all subsequent moments by translation. A finite rank $n$ forces that endpoint at step $n$.

No orthogonal realization can use fewer than $n$ coordinates because of Gram rank. Any two minimal cyclic realizations are related by the well-defined isometry identifying corresponding orbit vectors. This is uniqueness of a marked representation after the chain convention has been chosen. It says nothing about distances between physical bodies.

## 4 · The distinction that matters

The ordinary and fermionic swaps of [the tape example](Tape.md) both give $1,0,1,0,\ldots$. The reconstruction returns $c_1=0,c_2=-1$ in both cases. It is correct forever as an echo predictor. Only the fermionic system passes the additional operator test with faithful weights. In the other system the chain represents the echo without representing how the port acts on all inputs.

The real part of a complex return can double the minimal real dimension. A single complex phase can appear as a two-dimensional real rotation. The rank here concerns the real record, while the dimension in [the main theorem](Mask.md) concerns a complex operator span. Neither is a count of physical spatial dimensions.

[Fourteen numerical examples](chain_test.txt) include real and complex systems, repeated frequencies and unobserved complements. Each gave the correct rank and 24 further values. A positive prefix can leave a whole interval open, as for $1,0,0$ followed by either sign. The proposed prefix $1,0.8,-0.6$ fails positivity. Near termination the slope can be arbitrarily small. No uniform numerical stability claim follows.
