# Exact verifier memory at every word length

**Daniel John Murray · R530 · Paper proof for review**  
[Protocol and even-length proof](Verifier.md) · [Checks](noise.py) · [Transcript](noise.txt) · [Lean components](Noise.lean)

Keep the [verifier contract](Verifier.md). In particular the sampled mask must be exactly uniform for each possible word. No other information can cross the delay outside the counted memory. For $n\ge2$ the minimum storage measured in **whole qubits** for a perfect answer is

$$
\boxed{q_{\min}=\lceil n/2\rceil+1.}
$$

For one bit the minimum is one qubit. The minimum classical bit count is $n$ throughout. This resolves the whole-qubit question, including odd lengths. There is still a gap in the minimum Hilbert dimension at many lengths.

There is a finite penalty below the threshold. For $N=2^n$ words, quantum register dimension $D$, verifier bias $b=1-2\Pr(\text{wrong})$ and $x_+=\max(x,0)$,

```math
\boxed{2(N|b|-1)_+^2\le(D-1)(ND-1).}
```

For a 16-bit word the bound forces **more than 14.713% errors** with only eight qubits. The nine-qubit construction is perfect in the model. This concerns the verifier's own answer, separate from the three readers' error rates. Exact uniformity is essential to this bound. The [rank test](Verifier.md) permits arbitrary mask frequencies.

## 1. Every nonzero mask has to distinguish both signs

Use the notation of Verifier. Compress to the support of the average state $\bar\rho$, on which we take inverses. Let $D$ be this support dimension. The bound also holds for a larger device since the right side increases with $D\ge1$. Write

$$
F_v=E_{v,+}+E_{v,-},\quad B_v=E_{v,+}-E_{v,-},\quad
R_v=N^{-1}\sum_u H_{uv}\rho_u,\quad c_v=\mathrm{Tr}(B_v R_v).
$$

Then $b=\sum_v c_v$, $R_0=\bar\rho$, and $\mathrm{Tr}(\rho_u F_v)=1/N$ for all $u,v$. The unsigned effects sum to identity. Define $z_v=\mathrm{Tr}(\bar\rho^{-1}R_v^2)$. Orthogonality gives

$$
\sum_v R_v^2=N^{-1}\sum_u\rho_u^2\le \bar\rho,\qquad
\sum_v z_v\le D,\qquad z_0=1 .
$$

For each $v\ne0$ abbreviate $R=R_v$, $F=F_v$ and set $X=\sqrt F R\sqrt F$. This Hermitian matrix has zero trace, because $H_{uv}$ averages to zero over $u$ while $\mathrm{Tr}(F\rho_u)$ is constant. Write $`s=\|X\|_1`$. Since $-F\le B_v\le F$, the signed effect has the form $\sqrt F T\sqrt F$ for a Hermitian contraction $T$ on the support of $F$. Thus $|c_v|\le s$.

If $s>0$, the density matrix $\sigma=|X|/s$ has largest eigenvalue at most $1/2$. The positive and negative eigenvalues of $X$ each account for half its trace norm. Hence $\mathrm{Tr}(\sigma F)\le\mathrm{Tr}(F)/2$. With the inverse of $F$ on its support,

```math
\begin{aligned}
\|R\sqrt F\|_1
&\ge \|F^{-1/2}X\|_1\\
&\ge \mathrm{Tr}[\mathrm{sign}(X)F^{-1/2}X]\\
&=s\mathrm{Tr}(\sigma F^{-1/2})
\ge s\sqrt{2/\mathrm{Tr}\,F}.
\end{aligned}
```

The first step is left projection onto the support of $F$, the second is trace duality, and the last uses scalar Jensen in the eigenbasis of $F$ for the convex function $x^{-1/2}$. The estimate is automatic at $s=0$.

On the other hand, the trace norm of $R\bar\rho^{-1/2}\bar\rho^{1/2}\sqrt F$ is at most the product of the two Hilbert–Schmidt norms. Its square is therefore at most $z_v/N$. Combining the estimates,

```math
2N c_v^2\le (\mathrm{Tr}\,F_v) z_v\qquad(v\ne0).
```

We have $|c_0|\le1/N$ and $`\mathrm{Tr}\,F_0\ge1/N`$. Sum over nonzero masks and apply Cauchy–Schwarz to obtain

```math
2N(|b|-1/N)_+^2\le (D-1/N)(D-1).
```

This proves the bound. The last aggregation is [Noise.weighted and Noise.mask](Noise.lean). Use the weighted statement with scale $2N$.

## 2. Exact dimension obstruction and a matching qubit count

For a perfect sign, rearranging the bound gives $D(D-1)\ge 2N-4+(D+1)/N$. The left side is an even integer, so

$$
1+\binom D2\ge N .
$$

For even $n=2k\ge2$ this rules out dimension $2^k$. For odd $n=2k+1\ge3$ put $m=2^k$. A register of $k+1$ qubits has dimension $2m$ and $1+\binom{2m}2=2m^2-m+1<2m^2=N$. At least $k+2$ qubits are required.

**Upper bound.** Split the indices into lengths $\lfloor n/2\rfloor$ and $\lceil n/2\rceil$. Let the corresponding alphabet sizes be $l,r$ with $lr=N$. Use two orthogonal lists of basis vectors $L_a,R_b$ and store

$$
\frac{\sum_a\chi_i(a)L_a}{\sqrt{2l}}+
\frac{\sum_b\chi_j(b)R_b}{\sqrt{2r}} .
$$

Use the outer products of $L_a/\sqrt{2r}\pm R_b/\sqrt{2l}$ as effects. Summing both signs and all pairs gives identity. Each correct sign has probability $1/(lr)$ and each incorrect sign has probability zero. The two zero-index amplitudes are in a fixed ratio. Compression to their common constraint gives dimension $l+r-1$. For odd lengths this is $3m-1$, fitting $k+2$ qubits. At one bit the construction uses just dimension two. At three bits it uses dimension five, also the exact minimum by the integer obstruction.

## 3. A separate argument from the rank of the unsigned effects

This comparison records an earlier route and a weaker error bound. Let $r_C$ be the real rank of the signed probability matrix from [Verifier](Verifier.md), $`f_v=\|F_v\|_{\rm op}`$ and $T=\sum_v f_v$. Uniformity makes every $F_v-I/N$ perpendicular to the span of the input states. The latter has dimension at least $r_C$. Thus the $F_v$ span at most $D^2-r_C+1$ dimensions. For each $v$ take a top eigenstate $\sigma_v$ of $F_v$. The matrix $W_{vj}=\mathrm{Tr}(\sigma_v F_j)$ is row stochastic, with trace $T$. Each eigenvalue has modulus at most one. The number of nonzero eigenvalues counted with multiplicity is at most the rank. Therefore $`T\le\mathrm{rank}\, W\le D^2-r_C+1`$.

The bound $`\|\sqrt F R\sqrt F\|_1\le\sqrt{f_v}\|R\sqrt F\|_1`$ gives $Nc_v^2\le f_v z_v$ on all masks. Summing as above gives $Nb^2\le TD$. Since $Nb^2\le r_C$ also, we have $Nb^2(D+1)\le D(D^2+1)$. For eight qubits and 16 bits this alone would force an error rate of only about 0.097%. Accounting for the equal positive and negative trace masses in section 1 makes a large difference.

## Boundaries

The numerical [checks](noise.py) include 360 quantum examples with uniform questions and the rectangular construction through nine bits at odd lengths. They do not prove optimal accuracy at a smaller dimension or establish that a physical device samples correctly. Exact uniformity conditional on each word is stronger than uniformity in a pooled file. A proof that tolerates errors in both that conditional law and the sign would be useful for a verifier calibration experiment.
