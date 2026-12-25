# The idle quantum reference can be removed

**R160 · A binary measurement with optimal contrast in a specified class**

[Main theorem](README.md) · [Arithmetic](untagged.py) · [Transcript](untagged.txt) · [Lean steps](ReturnBand.lean)

The [return test](README.md) uses a stationary tag entangled with the measured system. Can an observer obtain exactly the same information without maintaining a second coherent system? Yes, if they can control the full input sector in a different way. One random choice per trial and a classical record suffice to choose between the following preparations. The first preparation also needs random relative phases.

## The experiment

Fix the input sector $P$ of dimension $N\ge2$, with orthonormal basis $|j\rangle$. Use the same named sector at readout. Evolution may take amplitude outside it. Let $A_\ell$ be the sector-to-sector blocks of Kraus operators of any trace-preserving evolution into the full output. The reference-assisted return probability is

```math
S=\frac{1}{N^2}\sum_\ell|\mathrm{Tr}\,A_\ell|^2 .
```

This follows by projecting each evolved joint amplitude onto the initial maximally entangled state and summing probabilities. For unitary evolution there is just one block. In each independent run choose a branch before applying the same unknown evolution once.

* With probability $N/(N+1)$ prepare $|\psi\rangle=N^{-1/2}\sum_j z_j |j\rangle$ with independent uniform phases from $`\{1,i,-1,-i\}`$. Report one if the output passes the projector onto this same $|\psi\rangle$.
* Otherwise prepare a uniformly chosen basis state $|j\rangle$. Report zero if the output is in the sector but orthogonal to $|j\rangle$. Report one on the complement of that event, **including leakage**. This branch needs the projector $P-|j\rangle\langle j|$. An unobserved detector failure is an unknown outcome. It cannot be counted automatically as leakage.

Keep the random choices in an ordinary record. Neither branch uses a tag that remains entangled with the system. In the second branch the bit is a correction to the first branch. Its value has no individual return interpretation.

Write $`O=\sum_{\ell,j\ne k}|(A_\ell)_{jk}|^2`$. The probabilities of a one on the two branches are

$$
p=S+O/N^2,\qquad q=1-O/N.
$$

Indeed expanding the absolute square in the first branch leaves the product of the two diagonal sums and the self-pair of each off-diagonal entry. Every other term has a factor with nonzero exponent of magnitude at most two, whose phase average vanishes. In the second branch sum the off-diagonal transition probabilities. Thus the raw probability and decoder are

$$
P_1=\frac{Np+q}{N+1}=\frac{1+NS}{N+1},
\qquad S=\frac{(N+1)P_1-1}{N}.
$$

The raw bit is bounded, and the price in absolute probability error is $(N+1)/N$. If a single rank-one comparison is easier than a sector test, draw two independent uniform indices $j,k$ in the second branch. Report zero only for $j\ne k$ and projection onto $|k\rangle$ after preparing $|j\rangle$. This gives $q'=1-O/N^2$. Equal branch probabilities then give $(1+S)/2$. The dimension cancels from this decoder.

## Why the first contrast is optimal

Consider any single use with no retained quantum reference, classical random choices of a state $\rho$ on $P$ and a final binary effect $0\le E\le I$ depending on those choices. Assume that averaging its bit gives $\alpha+\beta S$ for every unitary acting within $P$. This includes any device required to work for the larger channel class. We prove $|\beta|\le N/(N+1)$.

On the $N$ labels consider the $N^2$ cyclic translations composed with the diagonal phases $\exp(2\pi i b j/N)$ for $b=0,\ldots,N-1$. The identity has $S=1$. Each other unitary has $S=0$, by zero diagonal or the vanishing geometric sum. Averaging conjugation over the entire set kills the off-diagonal entries and averages the diagonal, producing $I/N$. Omitting the identity gives the alternative mean state $(N I-\rho)/(N^2-1)$.

For any one fixed preparation and effect, the absolute probability difference between the identity and this alternative is

```math
\frac{N^2}{N^2-1}\left|\mathrm{Tr}\, E(\rho-I/N)\right|
\le \frac{N^2}{N^2-1}(1-1/N)=\frac{N}{N+1}.
```

For a pure input diagonalize the difference along that vector and its orthogonal complement. Its positive and negative parts have equal trace $1-1/N$. Mixed inputs follow by convexity. Classical averaging preserves the bound. By the calibration condition the difference after averaging is exactly $|\beta|$. Our experiment attains it.

Entanglement with an idle tag gives contrast one. The bound concerns one call per binary trial and universal affine calibration. An instrument designed for a restricted family, multiple calls, or a nonlinear inference from many outcome types is outside the claim.

## Controls that matter

* Independent real signs are insufficient for the stated first branch. For the real matrix with rows $(0,1),(-1,0)$ every real input has zero return amplitude. The off-diagonal probability is positive. The correction would give a negative decoded value.
* If the second branch counts only return to the original basis state, a channel taking every input outside $P$ makes the decoder report $-1/N$. The proposed convention reports the correct zero.
* A uniform spectator or omitted branch still needs a justification. The scheme requires coherent preparation across the specified input sector, the matching readout and a channel independent of the random choices. If those controls cover only a subspace, the guarantee is restricted accordingly. When using the local packets of R159, keep the preparation choice independent of packet sign and delay, and budget the product of error multipliers.

For trace-preserving evolution confined to the sector the formula is the established relation between average gate fidelity and entanglement fidelity. See [Nielsen](https://arxiv.org/abs/quant-ph/0205035). The phase calculation also uses the off-diagonal variance of a stochastic trace estimate described by [Iitaka and Ebisuzaki](https://arxiv.org/abs/cond-mat/0401202). The purpose of the derivation is to give explicit controls, a leakage convention and a matching upper bound for this observer test. No priority or laboratory claim is made.
