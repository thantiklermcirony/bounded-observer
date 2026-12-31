# A check from the multiplicities of the spectrum

[Guide](README.md) · [Implementation](spectrum.py) · [Transcript](spectrum.txt)

The central proof counts the entropy of symmetries under a change of probabilities. There is a second way to see why limited reach costs memory, using the number of low-energy levels. Energy in this note means the dimensionless operator $K=-\log\tau$ of the **reference** state. This argument assumes no physical energy conservation.

Use $N$ qubit inputs, $n$ private qubits and a 75–25 output target as in [the example](Example.md). Suppose all transported input algebras have supports of size at most $L$ with overlap at most $L$. Let $\eta$ denote total variation error. Then
$$
 D(\sigma\Vert\tau)/N\le\Delta_0=(n/N-1)\log2+H(p)+\eta\log3.
$$
Indeed $S(\sigma)\ge N\log2$ and the information observable has range $N\log3$. The local relative entropies $D_i$ sum to at most $NL\Delta_0$ as in [Orbit](Orbit.md).

Let $T_i$ be the transported Pauli twirls, $T$ their composition. The averaged operator $TK$ conjugates back to identity on all input ports tensored with a private operator. Hence its lowest eigenvalue has multiplicity at least $2^N$. If $k$ is the least integer with $2^n\sum_{j=0}^k\binom Nj\ge2^N$, the spectral shift satisfies $`2\|TK-K\|\ge k\log3`$ by eigenvalue perturbation at the first and $2^N$-th eigenvalues. Locally $`\|\tau_S-\sigma_S\|_1\le\sqrt{2D_i}`$ and $\sigma_S$ commutes with every conjugation. Comparing $\log\tau_S$ with its unitary conjugate by the log resolvent integral costs at most the inverse minimum eigenvalue $4^L$. Comparing $\tau_S$ with its conjugate via $\sigma_S$ adds a factor two. Averaging gives $`\|K-T_i K\|\le2\cdot4^L\sqrt{2D_i}`$. In fact the factor two can be removed by projecting orthogonally in Hilbert–Schmidt norm. Use the divided difference of the log, bounded by $4^L$, to bound the squared commutators, then average as in Orbit. This yields

```math
 \|K-T_i K\|\le 4^L\|\tau_S-T_i\tau_S\|_2
 \le4^L\sqrt{2D_i}.
```

The additive terms of $K$ outside $S$ are fixed. Contractivity of the twirls and telescoping now imply $`\Delta_0\ge(\log3)^2(k/N)^2/(8L\,16^L)`$.

## Improvement

Apply $T$ to a pure ground state of $K$. The result has operator norm at most $2^{-N}$. Its energy is at least the average of the lowest $2^N$ eigenvalues, simply by allocating allowed probability to the cheapest states first. By self-adjointness of $T$, this gives $`\|TK-K\|\ge\bar k\log3`$, where $\bar k$ is the mean shell index of those eigenvalues, using just enough of the final shell.

For distinct eigenvalues $x>y$ of $\tau_S$, $x/y=3^j$ for an integer $j\ge1$. Thus
$$
 |\log x-\log y|/|\sqrt x-\sqrt y|
 \le (\log 3) 2^L/(\sqrt3-1)
$$
by the geometric sum. Using this factor on the commutators and $`\|(I-T_i)\sqrt{\tau_S}\|_2\le\sqrt{D_i}`$ bounds $`\|K_S-T_i K_S\|_2`$. To pass to operator norm write $Y=K_S-T_i K_S$ and take a rank-one projector $P$ for a largest absolute eigenvalue. Then $`|\mathrm{tr}\,PY|=|\mathrm{tr}(P-T_iP)Y|`$. Since $T_iP$ is a mixture of four pure states it has purity at least $1/4$. So $`\|P-T_iP\|_2^2\le3/4`$ by orthogonality. Combining these estimates and applying Cauchy–Schwarz to $\sum_i\sqrt{D_i}$ yields

```math
 \Delta_0\ge\frac{4(\sqrt3-1)^2}{3 L\,4^L}(\bar k/N)^2.
```

At fixed rate $r=n/N\in(0,1)$ the two shell fractions tend to the smaller root of $h(x)=(1-r)\log2$. Indeed the cumulative binomial volume below $xN$, $`0<x<1/2`$, has log size $N h(x)+O(\log N)$ by the type bounds. Shells a fixed distance below the cutoff have exponentially small relative mass, even with partial final occupancy. The [transcript](spectrum.txt) includes exact finite enumeration at small sizes, then rounded Decimal comparisons and a limiting bisection. These bounds can be weaker than unrestricted finite word counts. [Depth](Depth.md) gives a stronger asymptotic dependence on growing $L$.
