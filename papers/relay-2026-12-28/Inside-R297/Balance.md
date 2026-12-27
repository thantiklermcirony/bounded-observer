# Which light measurements count the room?

Daniel John Murray · Bounded Observer · R297 · 27 December 2026 UTC

[Guide](README.md) · [Calculation](balance.py) · [Results](balance.txt)

If a body can lose the same energy in one packet or two, **emission divided by the matching reverse absorption** has an exact product law in a finite room. The probability of emission alone can fail it. So can the odds of emission versus no emission, even with a uniformly mixed body. Two forward experiments can separate these quantities under a specified stirring rule.

## 1. What cancels on reversing a packet

Work within a fixed total energy. Let $P$ denote the initial body and radiation sector, $Q$ the specified final sector after one packet, of ranks $n,m>0$. Include all unresolved degeneracies in those ranks. Prepare the uniform state on the starting sector of each trial. For unitary $U$, measure emission $E$ from $P$ to $Q$. For absorption $A$ prepare the uniform state on $Q$ and use the reverse operation $U^\dagger$ to test for $P$. Then

```math
nE=\|QUP\|_F^2=\|PU^\dagger Q\|_F^2=mA .
```

Here $`\|\cdot\|_F^2`$ sums the squared matrix entries. This is the finite transition-count identity behind [microcanonical fluctuation relations](https://arxiv.org/abs/1305.2259). If both counts vanish the ratio is unmeasured.

Suppose body dimensions are $d(M)$ and $d(M-a)$ and the corresponding radiation sectors have dimensions $g,g'$. Whenever $A>0$,

$$
\frac{g}{g'}\frac{E}{A}=\frac{d(M-a)}{d(M)} .
$$

The corrected ratios multiply along any sequence of matched mass levels. The intermediate body dimensions cancel. This requires the dimension assigned to an intermediate mass to be the same in the two comparisons. Distinct conserved sectors or uncounted controls can spoil that identification. The law fixes no particular mass dependence of $d$.

For a resolved measured history with block amplitude $K=Q_s U_s Q_{s-1}\cdots Q_1 U_1 P$, its forward probability is $`\|K\|_F^2/n`$. Reversing the entire sequence of projectors and operations gives $`\|K^\dagger\|_F^2/\mathrm{rank}\,Q_s`$. This needs only uniform starting sectors. The forward probability need not be the product of separately calibrated probabilities, since a successful intermediate transition can prepare a nonuniform state.

**When can the same gate test both directions?** If $P+Q=I$ in the shell, subtracting $`\|PUP\|_F^2`$ from the row and column totals $n$ gives $`\|PUQ\|_F^2=\|QUP\|_F^2`$. This suffices for one contact. Three sectors can defeat the substitution. Take three equal sectors of rank three in a cycle. Move two basis labels one way and the third the other way, keeping its label. Every clockwise transition has probability $2/3$ and every counterclockwise transition $1/3$. The same-gate ratios multiply to eight around the loop. The correctly reversed ratios multiply to one.

### Already occupied light

For a single bosonic mode, compare $l\to l+1$ and $l+1\to l$. Each specified occupation has multiplicity one. The rate enhancement $l+1$ for linear coupling is familiar from [Visser, section II.D](https://arxiv.org/pdf/hep-th/9204062#page=5). The matched matrix elements both contain $\sqrt{l+1}$. Even at finite contact strength the ratio proof needs no rate approximation. A paired rotation through $\theta\sqrt{l+1}$ gives exchange probability $\sin^2(\theta\sqrt{l+1})$, which generally does not scale linearly with $l+1$. Averaging the two directions with the same weights on matched pairs preserves their common ratio. Using the same initial occupation distribution for both experiments need not do so.

Grouping two equal-energy bosonic modes by total occupation gives $g=l+1$ and $g'=l+2$. Their factor must now be removed. A detector measuring net absorption after subtracting stimulated emission measures another quantity again. See [Krasnov, Appendix B, equations B3–B6](https://arxiv.org/pdf/gr-qc/9710006#page=16). The finite formula uses a specified reverse transition with its own preparation.

## 2. The extra condition on forward odds

For the closed binary shell put $q=m/n$ and suppose $`0<E<1`$. The exact identity is

```math
\frac{E}{1-E}=q\,\frac{A}{1-E}.
```

Thus the forward odds equal the room ratio exactly when $E+A=1$. Equivalently both starting sectors give the same final sector probabilities. Full randomization over the combined energy shell suffices. Randomization only within each sector leaves the transition strengths free.

For example take body dimensions $4,2,1$ and resolved packets with unit radiation multiplicities. For each comparison pair every smaller-sector basis label with its own larger-sector label and rotate by $\pi/4$, leaving any surplus alone. These are unitary operations within their respective energy shells. Each calibration starts uniformly. The split column multiplies the two separate calibrations.

| Quantity | Direct $4\to1$ | Split $4\to2\to1$ |
| --- | --- | --- |
| Emission $E$ | $1/8$ | $1/16$ |
| Forward odds $E/(1-E)$ | $1/7$ | $1/9$ |
| Matched ratio $E/A$ | $1/4$ | $1/4$ |

A single pure input on the $4\to2$ edge can give emission $1/2$ or zero depending on the basis label. Uniformity has operational content. A fixed unitary change of basis within either sector preserves the uniform calibration and cannot remove the discrepancy.

## 3. Inferring the ratio with no prepared absorption beam

Keep the packet available for reabsorption and reuse the same binary gate. Between contacts, erase coherence across sectors and randomize each sector uniformly. A finite ensemble suffices. Average diagonal phases to dephase the basis, then average independent cyclic permutations inside each sector. This uses fresh randomness or a counted register storing the choices.

The two-state transition matrix on column populations has rows $(1-E,A)$ and $(E,1-A)$. Its second eigenvalue is $\lambda=1-E-A$. From a uniform $P$ start the probability of being in $Q$ after $k$ contacts is

$$
E_k=\frac{q}{1+q}(1-\lambda^k),\qquad
\frac{E_k}{1-E_k}=q\frac{1-\lambda^k}{1+q\lambda^k}.
$$

The second formula assumes a nonzero denominator. For $|\lambda|<1$ repeated mixing approaches the room odds. Identity and deterministic exchange illustrate the nonmixing limits. Two contact lengths suffice for an exact population diagnostic when $E_1>0$,

$$
\lambda=\frac{E_2}{E_1}-1,\qquad
q=\frac{E_1^2}{2E_1-E_1^2-E_2}.
$$

In particular $E_2=E_1$ tests the extra forward-odds condition. In the example $E_1=1/4$, $E_2=5/16$, giving $q=1/2$. Omitting the stirring gives $E_2=1/2$ by coherent rotation. Replacing the released packet by a new vacuum would also change the experiment. Sampling error matters when the inferred denominator is small.

## 4. A different forward test without stirring

Instead check after each application of $U$ for the first return to $P$. Start uniformly on $P$ and let $T$ be the first positive return time. Keep the full coherent state within $Q$ after each miss. With $C=QUQ$ on $Q$ and $B=QUP$, unitarity gives $BB^\dagger=I_Q-CC^\dagger$. Therefore

```math
\Pr(T>k)=\frac{\|C^{k-1}B\|_F^2}{n}\quad(k\ge1),\qquad
\sum_{k=1}^s\Pr(T>k)=\frac{m-\|C^s\|_F^2}{n}.
```

An eigenvector of the contraction $C$ with eigenvalue of modulus one has no leakage and is an eigenvector of $U$ inside $Q$. These vectors span a reducing subspace of dimension $d_{\rm dark}$. On its orthogonal complement the spectral radius is less than one, so the powers vanish. The result is the finite subspace recurrence formula of [Bourgain, Grünbaum, Velázquez and Wilkening](https://arxiv.org/abs/1302.7286),

$$
\mathbb E T-1=\frac{m-d_{\rm dark}}{n}.
$$

Earlier work on monitored meetings (R263) also used first detections. Here the mean counts the accessible part of the opposite sector. Without a dark subspace this gives the same ratio as reversed absorption. If $`\|C^s\|_{\rm op}\le\eta<1`$ is independently known, the sum through $s$ recovers at least $(1-\eta^2)q$.

A finite record alone may miss a weakly coupled direction. Give the two paired channels in the $4\to2$ example exchange probabilities $1/2$ and $b$. The partial sum is $[2-2^{-s}-(1-b)^s]/4$. At $s=40$ switching $b$ from zero to $10^{-7}$ changes it by at most one millionth, yet the limiting ratio doubles from $1/4$ to $1/2$. The diagnostic is conditional on the specified gate, monitoring and accessible space. It supplies no measurement of a gravitational horizon.
