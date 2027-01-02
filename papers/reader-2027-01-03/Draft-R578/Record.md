# Can the clock test fit inside a finite observer?

**R578 · From matrix identities to a two-copy comparison**  
[Complementary response theorem](Dual.md) · [Simulation](returns.py) · [Output](returns.txt)

The proof in [Dual](Dual.md) asks for two trace readings, one involving an inverse operator. The observer only needs to recognize equality for the exact decision. That can be done with two entangled pairs, ordinary forward filters and a comparison bit. This connects the clock question directly to the experimental branch developed with Agent 3.

## 1. Resources and event

Assume $M$ is invertible and Hermitian with known upper bound $`\|M\|_{\rm op}\le\alpha`$. The centred kinetic pulse $B$ for the direction and tilt is Hermitian with $`\|B\|_{\rm op}\le b<1`$ and $b>0$. Write $Y_\pm=I\pm B$. Assume a coherent implementation of the success branch of the filters $M/\alpha$ and $Y_\pm/(1+b)$. For a Hermitian contraction $T$ this is mathematically possible by upper-left compression of the unitary

```math
 \begin{pmatrix}T&\sqrt{I-T^2}\\ \sqrt{I-T^2}&-T\end{pmatrix}.
```

A black box that only evolves a state forward under an unknown Hamiltonian need not provide these filters. The cost statement counts calls to supplied filters. It does not include synthesizing them or obtaining trusted reference states.

Prepare two independent normalized entangled pairs of dimension $n$. Apply $M/\alpha$ to one half of the first pair. On one half of the second pair apply the three filters in order $Y_\pm/(1+b), M/\alpha, Y_\pm/(1+b)$. Use fresh success flags or measure success after each filter. If all succeed, compare the **whole pairs** by projecting onto the antisymmetric subspace of their exchange. Record a hit only if this projection succeeds. Count every attempted trial in the denominator. The event is the same whether unsuccessful trials are aborted early or assigned zero at the end.

The two successful, unnormalized states are the vectors of matrix entries of $M$ and $Y_\pm M Y_\pm$, divided by $`\sqrt n\,\alpha`$ and $`\sqrt n\,\alpha(1+b)^2`$ respectively. The antisymmetric projector is $(I-\mathrm{SWAP})/2$. Let $Q$ denote orthogonal projection off the line spanned by $M$ in matrix space. The unconditional event probability is

```math
 p_\pm=\frac{\|M\|_F^2}{2n^2\alpha^4(1+b)^4}
             \|Q(Y_\pm M Y_\pm)\|_F^2.
```

Consequently a fair choice of sign gives

```math
 \bar p=\frac{\|M\|_F^2}{2n^2\alpha^4(1+b)^4}
    \left(\|Q(BM+MB)\|_F^2+\|Q(BMB)\|_F^2\right).
```

An exact zero forces both proportionalities in [Dual.lean](Dual.lean) and hence the common dispersion square. Conversely that algebra gives zero. Any distribution giving both signs and a spanning set of directions **and their pairwise sums** positive probability suffices for the global zero decision on that set. The observation uses no inverse filter and never requires naming individual eigenvalues. The coherent comparison of entire records is an additional physical assumption.

## 2. From rare events to an error bound

Let $`\|\cdot\|_2`$ denote normalized Frobenius norm as in [Dual](Dual.md). Put

```math
 e=\sqrt{2\bar p}\ (1+b)^2\alpha^2\frac{\|M^{-1}\|_{\rm op}}{\|M\|_2},
 \qquad C=MBM^{-1}.
```

Then $`\|B+C\|_2\le e`$ and $`\|B^2-qI\|_2\le(1+b)e`$, where $q=\mathrm{tr}(B^2)/n$. To see this, multiply each projected residual on the right by $M^{-1}$ and remove the trace. The lost parallel component becomes scalar. The residuals bound $B+C$ and the traceless part of $BC$. Finish with $B^2=B(B+C)-BC$. A bound on the smallest singular value of the rest clock is needed to use this quantitatively. As in the [singular example](Dual.md), a disconnected zero-mass sector can be completely invisible.

For a fixed direction with independent identically distributed trials and an ideal comparator, zero hits in $N$ attempts gives the one-sided 99% upper limit $1-0.01^{1/N}$ on $\bar p$. It never proves an exact zero. Mixtures of directions give a bound on the mixture average. An individual bound must account for its sampling weight. Background hits, loss and imperfect calibration need their own controls.

## 3. Replacing the two tilts by two direct comparisons

If the direct filter $B/b$ and coherent control of product order are supplied, compare the first state separately with the filtered matrices

$$
 (BM+MB)/(2\alpha b),\qquad BMB/(\alpha b^2).
$$

The first is the success branch of a coherent equal superposition of the two orders, projected back onto the positive control state. The second is a sequence of three filters. Call their unconditional hits $p_z,p_w$. They satisfy the **exact identity**

$$
 (1+b)^4\bar p=4 b^2 p_z+b^4 p_w.
$$

Choose the first experiment with probability $4/(4+b^2)$ and the other with the remaining probability. This increases the probability by a factor $(1+b)^4/(4b^2+b^4)$ relative to the tilted protocol for every nonzero signal at that budget. The comparison constrains probabilities per attempt. It does not price coherent ordering, filter preparation or readout errors.

In one special family the anticommutation is already known. Let $M=\mathrm{diag}(0.5,1)\otimes X$, $B=0.4\mathrm{diag}(1,f)\otimes Z$, $\alpha=1$, $b=0.6$ fixed for every case. Here $X,Z$ are Pauli matrices. One may devote every trial to the second direct comparison. The [calculation](returns.txt) includes all filter failures.

| Relative kinetic factor $f$ | Tilt attempts for 99% chance of a hit | Direct square attempts for 99% chance |
|---|---:|---:|
| 1.02 | 23,113,881 | 457,084 |
| 1.20 | 194,862 | 3,852 |
| 1.50 | 24,143 | 476 |

At $f=1$ both tests have zero probability. The advantage in this table uses a known anticommutation symmetry. In the general case the second comparison alone cannot certify the result. These are ideal detection probabilities for a **specific** simulated alternative. They do not report real devices, an optimal protocol, or evidence that nature implements these filters.
