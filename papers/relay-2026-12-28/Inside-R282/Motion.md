# One interaction makes the pair and its record

[Guide](README.md) · [Marker theorem](Records.md) · [Readout](Test.md) · [Full derivation and simulation](dynamics.py)

A record need not be a second measurement added after emission. In this model one conserved quantity couples to both processes. The Hamiltonian, spectrum, preparation and read time are supplied, so this is a construction that can be tested for consistency. It does not select the dynamics of nature.

## 1 · A simultaneous finite source

Use fermion modes $P_1,P_2,P_3,A_0,A_1$ at energy 1 and $H,B_0,B_1$ at energy 3. For $j=0,1,2$ write $s_j=P_{j+1}H$ for an input ket with the low creation operator first. At unit time prescribe the three orthonormal outputs

```math
 \begin{aligned}
 y_0&=s_0/2+A_0B_0/2+A_0H/\sqrt2,\\
 y_1&=s_1/2+(A_0B_1+A_1B_0)/2+A_1H/2,\\
 y_2&=A_1B_1/2+\sqrt3\,P_3B_0/2.
 \end{aligned}
```

Put $`\theta_j=(\pi/3,\pi/3,\pi/2)_j`$ and $`v_j=(y_j-\cos\theta_j\,s_j)/\sin\theta_j`$. In units $\hbar=1$ let $G_0=i\sum_j\theta_j(|v_j\rangle\langle s_j|-|s_j\rangle\langle v_j|)$. Replace the pair matrix units by the corresponding quartic creation and annihilation operators. This is the source constructed in R281. Now inspect its additive charge

$$
 J=n_{P_2}+2n_{P_3}+n_{A_1}+n_{B_1}.
$$

Every term of $s_j$ and $y_j$ has charge $j$. Thus $[J,G_0]=0$ including in the lifted expression. Add one or more record registers, each with one fermion in three degenerate modes of energy 2. Set $K_\ell=(2\pi/3)(n_{\ell,2}-n_{\ell,1})$. In the free interaction frame evolve with the fixed operator

$$
 H_{\rm int}=G_0+J\sum_\ell K_\ell .
$$

All terms preserve particle number and the additive free energy. Only two-body couplings occur. There is no switch between emission and recording. On register $\ell$ start with amplitudes

$$
 (\sqrt{(1+2g_\ell)/3},\sqrt{(1-g_\ell)/3},\sqrt{(1-g_\ell)/3}),
 \qquad 0\le g_\ell\le1 .
$$

Mode $k$ acquires phase $\exp(2\pi i k j/3)$. The three possible marker columns have common pair overlap $g_\ell$. At unit time the output on each basis input is exactly $y_j$ tensored with its marker columns. Different charges remain coherent globally. After tracing the records, each off-diagonal AB input element is multiplied by $g=\prod_\ell g_\ell$. This is why the [triangle](Records.md) changes while the basis probabilities stay the same.

[The independent Fock calculation](dynamics.txt) treats all 165 three-particle configurations of the eleven modes with one register. It checks the signs, charges, energies and all three complex columns for five marker preparations. The source does not require an energy filter to make its own pair. The rival in [the construction](Instrument.md) is allowed one.

## 2 · Read the records, then try to restore the coherent channel

Use equal path probabilities **conditional on AB**. The basis launch probabilities are $(2,1,2)/5$ because the three AB efficiencies are $1/4,1/2,1/4$. A coherent launch with the square roots of those weights and orthogonal reference labels gives a maximally entangled reference and path, conditional on AB. The AB rate is $3/10$. This is a separate calibration from the equal-sum input in the four-preparation test.

Let $f$ be the product of accessible marker overlaps and $h$ the product of hidden overlaps. Empty products are one. A reader guesses the basis path with success probability $P$. Let $F$ be the fidelity after correction with the unmarked maximally entangled reference and path. Count all outcomes of the correction. For $1/3\le P\le1$ put

$$
 D(P)=\sqrt{2P(1-P)}+(1-P)/2,\qquad
 P_{\max}(f)=\frac{(\sqrt{1+2f}+2\sqrt{1-f})^2}{9}.
$$

**Sharp tradeoff.** A guess from the accessible markers alone satisfies $P\le P_{\max}(f)$. Even joint use of the accessible records and path, without the reference, obeys

$$
 F\le (1+2hD(P))/3 .
$$

The latter is attained for every $P$ from $1/3$ to $P_{\max}(f)$ by a marker measurement and conditional path correction. The attaining channel has equal residual overlaps $hD(P)$.

**Proof.** Write $p(k|i)$ for the classical guess distribution and let $B$ be the sum over $k$ and unordered pairs $`i<j`$ of $\sqrt{p(k|i)p(k|j)}$, divided by three. For a row with correct entry $c$ and wrong entries summing to $w$, the three terms are at most $\sqrt{2cw}+w/2$. Sum and apply Cauchy–Schwarz to obtain $B\le D(P)$. Inserting a marker-only measurement into the inner product between each pair of columns gives $f\le B$. Inverting the decreasing branch yields $P_{\max}$.

Absorb the accessible marker and correction into Kraus maps $M_{kr}$ on the path, with $k$ the guess and $r$ a refined record. The hidden dephasing acts first. In $9F$ the three diagonal contributions sum to at most three, since $\sum_r|\langle i|M_{kr}|i\rangle|^2\le p(k|i)$. The cross contributions are at most $6hB$ by Cauchy–Schwarz. This proves the bound.

For equality form a matrix with diagonal $\sqrt P$ and all other entries $\sqrt{(1-P)/2}$. Its column overlaps are $D(P)$. Tensor each column with the corresponding marker of overlap $f/D(P)$, using one when both vanish. The resulting columns have the same Gram as the accessible markers. Map between them isometrically. Measure the two indices, keep the guess and use the other index to undo its phase by a rotation generated by $J$. The [construction](dynamics.py) includes coherent compression of multiple accessible registers using equal-Gram isometries lifted to energy-preserving pair interactions. It assumes collective access.

## 3 · What restoring coherence costs

* With every register accessible, a phase reading plus feedback restores the ideal channel if the retained guess is at chance. Erasing a pointer alone leaves the reduced state unchanged.
* With equal overlap $1/2$ the best path guess is $8/9$. Keeping that optimal result allows exact heralded reversal on just $1/6$ of all attempts in the attaining instrument. Each guess branch is diagonal, and an exact succeeding inverse is limited by its smallest squared diagonal entry. Summing gives $3(1-P)/2$. The retained guess becomes independent of the input on successful reversals.
* Six identical records at overlap 0.8 give initial visibility 0.262144. Access to two leaves at best 0.4096. Access to three permits 0.512, enough to cross the uniform threshold. This statement concerns restoring the specified channel with feedback. An arbitrary correction is not classified by a single fidelity.
* One orthogonal inaccessible copy gives $h=0$. Then no operation here can restore reference fidelity above $1/3$.

The [action bound](Capacity.md) asks a different question. It optimizes the interaction needed to create an informative marker. This simultaneous construction demonstrates feasibility with specified couplings and is not claimed to minimize that cost.
