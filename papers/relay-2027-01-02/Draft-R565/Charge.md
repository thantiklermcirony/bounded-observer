# What survives losing a doublet?

**R565 · Conditional finite coding results · Written proofs for review**  
[Independent checks](charge.py) · [Transcript](charge.txt)

The distinction between a choice of places and a collection of independently occupied places changes an erasure bound. A partition of a $q=2n$ dimensional carrier into doublets as in the [block construction](../Draft-R563/Phase.md) gives $\bigoplus_{i=1}^n\mathbb C^2$ of dimension $2n$. Giving each place its own qubit requires $(\mathbb C^2)^{\otimes n}$ of dimension $2^n$ and a choice of local actions. Below are sharp comparisons for specified channels. The phase calculation alone supplies neither channel.

Encode one logical qubit isometrically. The decoder knows the erased location and may use any quantum channel. For each pure logical input with a reference, score the recovered state's probability of passing the projection onto the original joint state. Write $J$ for the minimum over decoders of the worst input's failure probability. Thus $J=1-f_{\rm worst}^2$ with root fidelity $f$. The distance error $\epsilon=\sqrt J$ is the convention of [Faist et al., §III and Theorem 1](https://arxiv.org/pdf/1902.07714#page=6). In each optimal construction below, worst erased position and uniform flagged erasure give the same answer.

## 1. One carrier, direct-sum erasure

Let $P_i$ project onto block $i$. Erasing that block retains $(I-P_i)\rho(I-P_i)$ and replaces the lost part by a fixed orthogonal flag of weight $\mathrm{tr}(P_i\rho)$. This destroys coherence with the missing block. For $n\ge4$ the minimum error over all encoders is

```math
J_{\oplus}^*=\frac{1-\sqrt{1-2/n}}2\sim\frac1{2n}.
```

**Proof.** For encoder $V$, let $a_i\ge b_i$ be the eigenvalues of $A_i=V^\dagger P_i V$. They lie in $[0,1]$ and $\sum_i(a_i+b_i)=2$. On the maximally entangled input, the surviving branch has Schmidt amplitudes $\sqrt{(1-a_i)/2},\sqrt{(1-b_i)/2}$. Even after decoding its contribution to the score is at most $(\sqrt{1-a_i}+\sqrt{1-b_i})^2/4$. Indeed dilate the decoder to an isometry and project onto the Bell state. Each of the two terms leaves an auxiliary vector of norm at most its amplitude divided by $\sqrt2$. On the flag branch the reference has unnormalized state $A_i^T/2$ independent of the decoder's replacement state, giving score at most $a_i/4$.

Put $u=\sqrt{1-2/n}$. Four times the total score is bounded by

$$
2-b_i+2\sqrt{(1-a_i)(1-b_i)}
\le 2+u+1/u-(a_i+b_i)/u+(1/u-1-u)b_i.
$$

Use $2\sqrt{xy}\le x/u+uy$. The last coefficient is nonpositive for $n\ge4$. Averaging gives at most $2+2u$, also bounding the worst position.

For equality choose unit qubit vectors $v_j=(1,e^{2\pi i j/n})/\sqrt2$ at evenly spaced phases, so $\sum_j |v_j\rangle\langle v_j|=nI/2$. Place the amplitude $\sqrt{2/n}\langle v_i|\psi\rangle$ on one fixed basis vector of block $i$. This is an isometry. Undo the isometric factor of $(I-P_i)V$ on survival and prepare $v_i$ on loss. In the basis starting with $v_i$ the recovered channel has Kraus matrices $\mathrm{diag}(u,1)$ and $\mathrm{diag}(\sqrt{2/n},0)$. It keeps populations and multiplies coherence by $u$. For a pure input with any reference and first population $p$, the score is $1-2(1-u)p(1-p)$, minimized at $p=1/2$. This proves attainment at every position without an assumed symmetry or tensor decomposition.

## 2. A leaked bit and an unknown qubit

For two orthogonal codewords let $D$ be the trace distance between their states on the erased subsystem. Then

$$
J\ge \frac{1-\sqrt{1-D^2}}2,\qquad \epsilon\ge D/2.
$$

For a fixed loss, dilate recovery on the survivors to an isometry. Project the recovered logical output of word $b$ onto $|b\rangle$, leaving a vector $w_b$ on the erased system and decoder auxiliary space. Its norm is at most one. The Bell score is $`\|w_0+w_1\|^2/4`$. For any projective measurement on the erased system with outcome distributions $p_b(r)$, projection and Cauchy–Schwarz give

$$
|\langle w_0,w_1\rangle|\le \Gamma=\sum_r\sqrt{p_0(r)p_1(r)}.
$$

Measure the positive and complementary spectral subspaces of the difference of the erased states. The total variation distance equals $D$. Factoring each probability difference into the sum and difference of square roots and using Cauchy–Schwarz gives $D^2\le1-\Gamma^2$, proving the bound. Leakage of these two words alone need not detect leaked relative phase.

## 3. Tensor qubits with fixed charges

Use occupation charge $`\sum_i |1\rangle\langle1|_i`$. Require the codewords to have charges $`k_0<k_1`$. Erase any known $t$ qubits with $`t<k_1-k_0`$. Among all such encodings the minimum error is

```math
J_{\otimes}^*=\frac{1-\sum_{r=0}^t\sqrt{h_0(r)h_1(r)}}2,
\qquad
h_b(r)=\frac{\binom{k_b}{r}\binom{n-k_b}{t-r}}{\binom nt}.
```

Impossible counts have zero probability. For any words of those charges, measuring the number of erased ones has distribution averaging to $h_b$ over uniform erased subsets, by counting subsets of each basis string. Cauchy–Schwarz bounds the average $\Gamma$ by the displayed affinity. The Bell score therefore gives the lower bound even allowing different decoders for each location.

For equality use the symmetric Dicke states, uniform sums over strings with the specified number of ones. Splitting into erased and surviving qubits gives

```math
|D^n_{k_b}\rangle=\sum_r\sqrt{h_b(r)}
|D^t_r\rangle |D^{n-t}_{k_b-r}\rangle.
```

All occupied survivor weights are distinct across pairs $(b,r)$ by the gap. Decode isometrically on this span by $`|D^{n-t}_{k_b-r}\rangle\mapsto|b\rangle|r\rangle`$, then discard the auxiliary. The result is dephasing with coherence factor $\sum_r\sqrt{h_0(r)h_1(r)}$. Section 1's score formula proves optimality. For related thermodynamic codes see [Faist et al., §VI.C](https://arxiv.org/pdf/1902.07714#page=13) and [Lin et al., supplement](https://arxiv.org/pdf/2409.20561#page=16).

In particular take even $n$, $t=1$ and $k_b=n/2\pm1$. Then $D=2/n$ on every site and

```math
J_{\otimes}^*=\frac{1-\sqrt{1-4/n^2}}2\sim n^{-2},
\qquad \epsilon\sim n^{-1}.
```

At $n=10$ these are $0.010102\ldots$ and $0.100509\ldots$. The linear lower bound applies to $\epsilon$. The external calculation used $D/2$ as a derived column and fit its slope. It did not decode an unknown state.

## 4. Same basis leakage, different protection

For odd $n=2k+1\ge5$, take charges $k,k+1$ and one erasure. Both encodings below have $D=1/n$ on every site for the two basis words.

**Plain Dicke words.** Write $a=\sqrt{(k+1)/n}$ and $b=\sqrt{k/n}$. Conditional on the erased bit $0,1$, word zero leaves survivor weights $k,k-1$ with amplitudes $a,b$, and word one leaves $k+1,k$ with amplitudes $b,a$. The shared survivor of weight $k$ prevents the preceding isometry. If a decoder isometry maps this survivor to $|0\rangle u+|1\rangle v$, the Bell score is at most

```math
\frac{(a\|u\|+b)^2+(a\|v\|+b)^2}{4}
\le \frac{(a+\sqrt2 b)^2}{4}
```

by $`\|u\|^2+\|v\|^2=1`$. Equality uses $u=|0\rangle/\sqrt2$, $v=|1\rangle/\sqrt2$ and maps survivors of weights $k-1,k+1$ to $|0,1\rangle,|1,0\rangle$. With logical reduced input $\rho$ and $p=\rho_{00}$ the score is

$$
(ap/\sqrt2+b(1-p))^2+(bp+a(1-p)/\sqrt2)^2+a^2|\rho_{01}|^2.
$$

This is minimized at the Bell input. The optimal error tends to $(5-2\sqrt2)/8$, strictly positive.

**Change only phases.** Keep word zero. Partition the weight-$`k+1`$ strings into cyclic rotation orbits. Each orbit has length $n$ since $\gcd(n,k+1)=1$. There are $m=\binom n{k+1}/n\ge2$ orbits. Give each orbit a different $`m`$th root of unity multiplying every amplitude on that orbit in word one. Each site has a one in exactly $k+1$ strings per orbit. The inner product of the two conflicting survivor vectors at that site is therefore proportional to the sum of all roots, zero. Every nonzero conditional survivor can now be sent isometrically to its own $|b,r\rangle$. The leakage bound is attained,

$$
J=\frac{1-\sqrt{1-1/n^2}}2\sim\frac1{4n^2}.
$$

**A direct check at five sites.** Multiply the five cyclic rotations of $11100$ by $+1$ and the other five strings of weight three by $-1$. The basis words give local trace distance $1/5$ in either encoding. Now prepare the two superpositions $(|0_L\rangle\pm|1_L\rangle)/\sqrt2$ instead. Their local trace distance falls from $a^2=3/5$ to zero, because the erased off-diagonal term is exactly the conflicting survivor overlap. The optimal failure probability falls from $0.303590$ to $0.010102$. No priority claim is made for the construction.

## 5. What follows about symmetry

Exact correction of all known one-site erasures forces scalar compression of every single-site operator by [Knill and Laflamme](https://arxiv.org/abs/quant-ph/9604034). Hence a sum of such generators that preserves the code has only a scalar logical action. Random local generators test compression, and generally fail the separate invariance condition. The [Eastin–Knill restriction](https://arxiv.org/abs/0811.4262) concerns the code and the allowed implementation.

A collective spin singlet sector on tensor qubits does correct one known erasure. A collective half-turn about a perpendicular axis flips each single-site Pauli matrix while fixing the singlets, so its compression is zero. Joint operators can remain nontrivial. This imposes a collective constraint. Independent local gauge transformations, redundant classical copies and an actual erasure noise model all need separate constructions. Testing a singlet and a different classical repetition state does not derive their coexistence in the phase model. These results imply no universal ban on global symmetry and no conclusion about proton decay.
