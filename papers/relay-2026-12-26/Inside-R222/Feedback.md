# How much can feedback expose beyond a passive observation?

**Daniel John Murray · R222 · Main quantitative argument · For independent review**

[Guide](README.md) · [Passive test](Port.md) · [Sharp example](Echo.md) · [Finite samples](Sampling.md)

A label appears to survive every passive check made so far. A reader that sends the returning particle back into the apparatus can still expose a difference. How well do we need to check the passive signal to place a bound on **all** such readers?

## 1 · Quantifiers and result

Use the [port](Port.md) of fixed dimension $D=ad$, $d\ge2$. Take $H\ge0$ after subtracting a common scalar floor. Let $E$ bound the expectation of this shifted Hamiltonian on every normalized port input. This is a bound on the quadratic form. Neither a second moment nor a high-frequency cutoff is needed. Set $B=ET$, $T>0$. Let $r$ bound the number of distinct visible energies in the matrix spectral measure of the port, or omit this restriction by taking $r=\infty$. Write

```math
 \bar p=\frac1{2T}\int_0^{2T}p(t)\,dt\le P,\qquad
 p(t)=\frac{\|K(t)-\Pi K(t)\|_{\rm HS}^2}{D}.
```

The interval used for checking is twice as long as the allowed feedback run. The check is a population probability at a uniformly randomized age. The time itself need not be recorded. The two clocks in this statement use the same units.

A reader has one excitation initially at the port, an arbitrary finite auxiliary memory and at most $N\ge1$ propagation intervals of total length at most $T$. It may keep extra accessible storage modes for that excitation, with known evolution, and make arbitrary coherent interventions on the port, storage and memory at the chosen times. On the hidden part an intervention leaves the particle alone, with an arbitrary memory-only unitary there. It may read the auxiliary memory even when the particle is absent. By storing outcomes coherently this includes measurements and feedback on a common time grid. The grid is arbitrary, possibly uneven, fixed before the run. Programs with an unrestricted number of alternative times, operations on hidden sites, fresh signal particles and simultaneous changes to $H$ between contacts are outside this bound.

Define $S$ by taking the supremum over allowed worlds and readers of the absolute change in a final binary event probability when the actual world is replaced by the comparison world $\Pi K$ of Port section 3. Each comparison uses the same reader and initial input. We claim, for $2\le r\le\infty$ and $0\le P\le1$,

```math
 \boxed{S\asymp
 \min\{1,\ NB,\ N^2\sqrt{rDP},\ N^{5/3}(BDP)^{1/3}\}.} \tag{2}
```

Omit the third term for $r=\infty$. The constants are universal, including in $D$ for $d\ge2$. Take a finite $r$ integer. For $r=1$ the evolution on the reachable system is scalar. For zero energy or zero $P$, $S=0$. The lower bound is an explicit family in [Echo](Echo.md) and holds up to constants even for the distance to the **best** common-label world, using a single reader against all such worlds. The theorem concerns outcome differences, twice the equal-prior success advantage over chance for a specified pair. It does not assert every violation is amplified by this much.

## 2 · Remove the exponential count of histories

Use $t_0=0\le t_1\le\cdots\le t_N\le T$, and allow identity operations to pad a shorter grid. Purify the input. The known accessible bypass modes can be absorbed into an enlarged port with a common identity block in the free evolution, using an interaction picture. A memory-only action on the hidden branch can likewise be removed by factoring a common memory unitary and conjugating later controls. Thus each intermediate operation is a unitary $C_j$ on the accessible component with its memory, extended by identity elsewhere. Here and below the return defect is unchanged by bypass blocks, and tensoring it by the memory identity preserves its operator norm. The energy estimates on this enlarged input space use the same $E$.

Use subscripts 0 for the comparison and 1 for the actual system. In world 0 let $x_0$ be the launched vector. At each $j=1,\ldots,N-1$ let $y_j$ be the incoming accessible vector and put $x_j=(C_j-I)y_j$. Thus $`\|x_j\|\le2`$. The exact incoming state at $t_j$ is the sum of the freely propagated earlier injections. In particular $`y_j=\sum_{i<j}K_0(t_j-t_i)x_i`$. Force the **same** injections in the actual free dynamics, initially disregarding whether they are compatible with its controls. The resulting incoming accessible discrepancy is

```math
 e_j=\sum_{i<j} R(t_j-t_i)x_i,\qquad L=\sum_{j=1}^N\|e_j\|.
```

Let $\tilde\psi$ be the final forced state of world 1 and $\psi_1$ its true state. At step $j$ the forced path differs from applying the correct unitary to its own incoming state by $(C_j-I)e_j$ up to sign. Free propagation and actual interventions preserve norms. Therefore $`\|\tilde\psi-\psi_1\|\le2L`$. The projected final accessible components of $\psi_1$ and $\psi_0$ differ by at most $3L$.

To account for retained memory on the absent branch, test an arbitrary memory contraction $M$ on the whole particle space. If $L\le1$, the difference between the true and forced expectations in world 1 is at most $2L(2+2L)$, since $`\|\tilde\psi\|\le1+2L`$. Between forced world 1 and world 0 expand the double sum of propagated injections. The diagonal terms cancel. In each triangle group terms by the later injection. The difference from an earlier group is an inner product of $x_j$ with $(I\otimes M)e_j$ or the corresponding adjoint expression, because memory is fixed under free propagation. Thus the total difference is at most $4L$. An accessible effect has one block for the returned particle and a memory effect for absence. Subtract the latter extended to both sectors. What remains is an accessible contraction, contributing at most $6L$ more. These estimates give

$$
 |\Delta\Pr|\le\min(1,18 L). \tag{3}
$$

For $L>1$ use the trivial probability bound. In particular a uniform defect $\delta$ in operator norm over all lags through $T$ costs at most $18N^2\delta$, since $`\|x_0\|=1`$ and $`\|x_i\|\le2`$ thereafter. This estimate did not require a finite hidden spectrum. Nor does a controller have to disassemble its feedback paths to apply it.

## 3 · When the number of frequencies is known

In the span of the at most $r$ visible exponentials on $[0,T]$ take an orthonormal basis $f_i$ for ordinary integral measure. The diagonal sum $h(s)=\sum_i|f_i(s)|^2$ has integral at most $r$. Some $s$ has $h(s)\le r/T$. For any $t\in[0,T]$, every entry of $u\mapsto R(t+u-s)$ belongs to that span. Evaluate at $u=s$ and apply Cauchy–Schwarz to its coefficient vector. Summing over entries gives

```math
 \|R(t)\|_{\rm HS}^2
 \le (r/T)\int_{-2T}^{2T}\|R(v)\|_{\rm HS}^2\,dv
 \le4DrP .
```

The extension to negative time used the adjoint identity. The extra passive interval permits a translated window and avoids an endpoint penalty. This is a leverage-score argument for sparse exponentials, a subject with an existing literature. [Erdélyi, Musco and Musco](https://arxiv.org/abs/2006.07340) Combining with (3) gives the third bound in (2).

## 4 · The mean-energy constraint

For $s\ge0$, by $|e^{-is\lambda}-1|\le s\lambda$ and spectral Cauchy–Schwarz on two port vectors,

```math
 \|K(t+s)-K(t)\|\le Es,\quad
 \|R(t+s)-R(t)\|\le2Es,\qquad
 \|(U(s)-I)V\|\le\sqrt{2Es}.
```

The last bound follows from $2(1-\cos x)\le2|x|$. The same estimate holds for $U(-s)$, so transfer from hidden to accessible or the reverse over a step of length $s$ has norm at most $\sqrt{2Es}$.

For each world compare to an identity free evolution. The hidden amplitude norm at step $j$ is at most $\sum_{i=1}^j\sqrt{2E(t_i-t_{i-1})}$ since controls do not transfer particles across the boundary. The error in the visible state gains at most $E(t_j-t_{j-1})$ plus this step's transfer bound times the previous hidden norm. Summing by the square of the sum gives a final visible error at most $NB$. The final hidden probability is at most $2NB$ by Cauchy–Schwarz. Probabilities on the two branches therefore differ from the identity experiment by at most $4NB$ in each world. This proves the second term of (2).

## 5 · Arbitrarily many frequencies and uneven times

The remaining term in (2) uses both the passive integral and the energy. Simply multiplying a worst instantaneous error by $N^2$ loses a power of $N$. Very close interventions cannot all inject new amplitudes of the same sign.

Fix one row $j$ in (3). Partition its earlier lags $t_j-t_i$ into bins of width $hT$, starting at zero, with $`0<h\le1`$. Include a full final bin even if it crosses $T$. For each nonempty bin $b$ write $X_b=\sum_{i\in b}x_i$ and $R_b$ for the ordinary average of $R$ on the bin. A bin contains consecutive interventions. Telescoping their outgoing minus incoming visible vectors leaves two endpoint vectors of norm at most one and the intervening free changes of the accessible projection. Each free change over length $s$ is bounded by $\sqrt{2Es}$ by section 4 applied to the adjoint. For a bin of $m_b$ injection times we obtain

```math
 \|X_b\|\le2+\sqrt{2m_b B h}.
```

This includes the initial launch by taking its incoming vector to be zero. Replacing $R(t_j-t_i)$ by its bin average costs at most $4NBh$ per row by Lipschitz continuity. By disjointness and the passive integral,

```math
 \sum_{b\ {\rm occupied}}\|R_b\|^2\le2DP/h,\qquad
 \|e_j\|\le4NBh+(2+\sqrt{2NBh})\sqrt{2DNP/h} .
```

Here the second estimate uses at most $N$ occupied bins. Suppose $B,P>0$. It suffices to treat the regime $N^{5/3}(BDP)^{1/3}\le\min(1,NB)$, because otherwise sections 2 and 4 already bound the outcome by a constant times this term. In this regime choose

$$
 h=(DP/(NB^2))^{1/3}\le 1/N,\qquad
 NBh=N^{2/3}(BDP)^{1/3}\le1/N .
$$

Both contributions to the row are now $O(N^{2/3}(BDP)^{1/3})$. Sum over $N$ rows in (3). This proves the upper bound for (2), including a continuous spectrum. The proof uses no minimum spacing of interventions and no sparsity of free frequencies.

The [matching construction](Echo.md) singles out two labels, a small-weight hidden spectrum, and ordinary reflections at the port. [Sampling](Sampling.md) explains what a finite sample of the passive experiment buys and why the control grid assumption matters.
