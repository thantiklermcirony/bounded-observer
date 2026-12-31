# Is the mass an internal clock?

**R472 · [Walk](Walk.md) · [Tests](clock.py) · [Output](clock.txt)**

Let the fourth transport shift a finite register with $N$ positions. Once around it acquires a phase $e^{i\phi}$. In the Fourier basis
$$
 T_4^N=e^{i\phi}I,\qquad \mu_j=(\phi+2\pi j)/N,\qquad
 m_j^2=2-2\cos\mu_j,\qquad j=0,\ldots,N-1 .
$$
In the [twenty-component walk](Walk.md) these are exact squared singular parameters at rest, with $m_j^2=64h_j^2$. They are not equal to the observed phase gaps, which are given there by $g(\mu_j)$. For the untwisted register the zero mode persists. No law here says which mode will be populated, or which periods or twists exist.

## One physical interpretation can be exactly invisible

If every other operation, including the readout, acts on this register only through functions of its shift, all accessible histories are block diagonal in the same phase basis. An initial site has weight $1/N$ in each eigenspace. Tracing the register eliminates all cross terms. The result is exactly reproduced by choosing one *static* phase uniformly from that finite list and keeping it for the entire history. With arbitrary initial populations the corresponding weights replace $1/N$. This holds for external coherent controls, inverse calls, feedback and outcome probabilities because each branch of the protocol preserves the same decomposition. It assumes no unmodelled initial correlations with the reader, or otherwise requires the corresponding conditional external states in the mixture.

In particular finite-clock evidence is not evidence of a literal revolving object. To separate those models requires an operation that mixes the shift sectors or a direct measurement in another basis, plus restrictions on how the alternative may respond.

For real $k,\mu$ in the free model the **spectrum** does not distinguish $\mu$ and $-\mu$. For the raw return family conjugating by $i\Gamma_1\Gamma_2\Gamma_3$ preserves the three spatial generators and flips the fourth. This also reverses the choice of $\chi$. A calibrated oriented experiment has more information. For instance the ordinary raw return at $k=(\pi,0,0)$ is $(5-4\cos\mu)/49$. Offsetting the fourth control by $+\delta$ and $-\delta$ gives a difference $8\sin\mu\sin\delta/49$. The offset and its sign must be physically available.

## Exact mass lists and their limits

Let $T_\ell$ now denote a Chebyshev polynomial, $T_\ell(\cos x)=\cos(\ell x)$. A proposed finite list $0\le m_j\le2$ can appear among the modes of one twisted $N$-cycle exactly when all $T_N(1-m_j^2/2)$ have the same value. Indeed a common value fixes $\cos\phi$ and every angle then agrees with a root up to reflection. This is a support test, allowing repeated use of a mode, arbitrary occupations and no constraint on unobserved modes. Specified multiplicities or localized launches require more. With no bound on $N$, a uniform grid approximates any finite list to angular error at most $\pi/N$. The same bound holds for $m$ since $2|\sin(\mu/2)|$ is one-Lipschitz. Fitting known masses with a sufficiently large cycle is weak evidence.

For a localized launch the complete distribution is constrained. Its folded moments obey

```math
 \mathbb E\,T_\ell(1-m^2/2)=
 \begin{cases}
 0 & N\nmid\ell,\\
 \cos(\ell\phi/N)& N\mid\ell .
 \end{cases}
```

This is the finite geometric sum. For example repeated raw returns at the spatial half turn give moments of $(1+2m^2)/49$ and thus of $m^2$, as long as each successful read preserves the same register. Exact algebraic inversion need not be statistically efficient.

Even all folded moments have an ambiguity. The first positive order with nonzero value is $N$ except when $\cos\phi=0$, in which case it is $2N$ and the value is $-1$. Thus a cycle of size $N$ and $\cos\phi=0$ agrees with size $2N$ and $\cos\phi=-1$ at every order. Apart from this pairing and reflection, that first nonzero value and its order fix the possibilities. The statement is about ideal moments. A small $\cos\phi$ is difficult to distinguish from zero experimentally.

## When can any bounded reader distinguish the list from a continuous phase?

Compare a localized $N$-cycle to a single static uniform phase on the full circle. Permit $q$ coherent uses of a controlled forward, idle or reverse shift, interleaved with arbitrary phase-independent control on the reader. The known-flux maximum trace distance, half the trace norm of the output difference, is
$$
 \boxed{1-\frac1{1+\lfloor2q/N\rfloor}.}
$$
This is an operational comparison of two distributions. The finite static list above remains an exact imitation.

**Upper bound.** Purify external processing, deferring measurements. At phase $z$ the output has form $\sum_{a=-q}^q z^a v_a$. The continuous mixture is $\rho_\infty=\sum_a v_av_a^\dagger$. The discrete one combines vectors coherently in residue classes modulo $N$, including the twist phases. Each class has at most $l=1+\lfloor 2q/N\rfloor$ elements. By Cauchy–Schwarz, $\rho_N\preceq l\rho_\infty$. Thus $\rho_\infty$ contains a mixture weight $1/l$ of $\rho_N$, giving the claimed upper bound. The $l=1$ case is equality of states.

**Attainment.** Route an equal superposition of orthogonal paths through exponents $-q,-q+N,\ldots,-q+(l-1)N$. Each fits within the query budget. For a cycle the path state is pure with known relative phases. The uniform alternative gives the maximally mixed state on those paths. Projection onto the pure state attains the bound. The first possible distinguishing call count is $\lceil N/2\rceil$.

**Unknown twist.** Averaging over a uniform unknown $\phi$ exactly restores the continuous alternative, so no single-clock decision has a positive worst-case advantage for equal priors. For two separately initialized clocks with the same unknown twist versus two independent continuous phases, the same boxed distance is attainable in the worst-case decision sense with $q$ calls **per clock**. Use exponents $(a,-a)$ so the twist cancels. For the upper bound average over $\phi$ again. Surviving coherences have equal residues in both coordinates and identical total exponent. Fixing those data leaves at most $l$ possibilities. Repeat the mixture argument. This conclusion depends on the shared twist and the alternative's independence.

[Replay](clock.txt) includes exact rational moments for 60 spectra, 156 size and query combinations and 98 circuits with nonorthogonal path amplitudes. None measures a physical clock.
