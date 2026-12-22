[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Returns/Challenge.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# What can a population experiment certify?

A binary contact has a surprisingly strong property. Measuring its two classical inputs determines its coherent return block if the gate is an involution and fixes the coherent stationary state. Pool the contacts and the conclusion can fail on just three wall bits. Two gates then agree on **every classical input, every real superposition and every bias** while predicting **0.2402 versus 0.0001** for the same event with a quarter-turn phase.

The distinction matters when inferring a spectrum from measured transitions. The examples below conserve the number of defects, use the same bath and have different return spectra. Their difference is accessible with one system measurement setting. These are conditional model predictions. The algebra below is a paper proof with [numerical checks](../../collection/Inside-Returns/challenge.txt). [QuietLift.lean](../../collection/Inside-Returns/QuietLift.lean) covers the stronger calibration hypothesis.

## 1. The missing measurement

Use the column convention $K_{ij}=\Pr(i\mid j)$ of QuietLift. Assume a finite reversible kernel with stationary probabilities $\pi_i>0$. Write $\psi_i=\sqrt{\pi_i}$, $`D=\mathrm{diag}\,\psi`$. Let $Jx=x\otimes |B\rangle$ append the same fresh pure bath each time, $U=U^\dagger=U^{-1}$, $V=UJ$, and **quiet** mean $V\psi=J\psi$, including the phase. Classical stationarity alone does not certify this.

Ignore the bath when reading site $i$. Define

```math
\Pi_i=|i\rangle\langle i|\otimes I,\qquad
M_i=V^\dagger\Pi_iV,\qquad
H=J^\dagger V,\qquad H_*=D^{-1}KD.
```

The effects $M_i$ are positive semidefinite and sum to the identity. A basis experiment measures $`(M_i)_{jj}=K_{ij}`$. The stronger test asks whether $M_i=\mathrm{diag}(K_{i\cdot})$ for every $i$, so phases of the input never affect the probabilities. Quietness gives

```math
\psi_i H_{ij}=(\psi^\dagger M_i)_j.
```

Hence the stronger test fixes $`H=H_*`$. This is the familiar reversible discriminant of [quantum walks](https://arxiv.org/abs/quant-ph/0401053), since $`(H_*)_{ij}=\sqrt{K_{ij}K_{ji}}`$. The exact weakest extra requirement here is that every error $M_i-\mathrm{diag}(K_{i\cdot})$ annihilate $\psi$. Other matrix elements can matter for other questions.

**Realizability lemma.** To construct an alternative, it suffices to give positive effects summing to $I$, with the calibrated diagonals, $\psi^\dagger M_i\psi=\pi_i$, and Hermitian $H$ from the displayed identity. The bath dimension need only be at least $`\max_i\mathrm{rank}\,M_i`$.

Factor $M_i=C_i^\dagger C_i$ in the bath, as in a [measurement dilation](https://homepages.cwi.nl/~fehr/QC2023/Ch2.pdf). Rotate each output bath so $C_i\psi=\psi_i |B\rangle$, possible by the norm condition. Stacking the $C_i$ gives an isometry $V$ with the required effects and quiet state. Now

$$
(J-V)^\dagger(J+V)=H-H^\dagger=0.
$$

The reflection $`U=I-2\mathrm{proj}_{\mathrm{ran}(J-V)}`$ therefore swaps $J$ and $V$. This extra step supplies the involution. All factors can be real for real effects and a real bath.

## 2. A sharp boundary for basis calibration

**Two states.** Write $`(M_0)_{01}=z`$, so $`(M_1)_{01}=-z`$. Stationarity and quietness force $\Re z=0$. Reality of $H_{00}$ forces $\Im z=0$. Even a complex involution is rigid here. If the involution is dropped, any $z=i\eta$ with

$$
|\eta|\leq\min_i\sqrt{K_{i0}K_{i1}}
$$

is possible in a large enough bath. These are exactly the two positivity inequalities. The isometry above extends to a unitary without the reflection step.

**Resolved contacts.** A gate block diagonal in an orthogonal edge label, with each edge allowing only its own flip or a hold, decomposes into two-state problems. Global quietness implies quietness in every populated label. When the conditional kernels are calibrated and stationary, each block is rigid. Known label weights and a unique label for each possible flip also suffice to recover those kernels from pooled probabilities by division, with holds fixed by normalization. Any further unresolved coin can stay in the bath of that block. Independently, a permutation in the measured basis gives diagonal effects by disjoint output supports for distinct inputs.

**Pooled contacts.** Delete self-loops in the support graph of $K$. If there is no triangle or four-cycle, basis calibration and quietness force the strong test. Conversely, with positive self-loops and sufficient bath dimension, *any* triangle or four-cycle admits a different $H$, even using real gates. Thus the graph criterion is exact under these hypotheses.

To prove this, set

```math
A_i=D\big(M_i-\mathrm{diag}(K_{i\cdot})\big)D,\qquad
R=D(H-H_*)D,\qquad R_{ij}=\sum_l A_i(l,j).
```

Each $A_i$ is Hermitian with zero diagonal and $\sum_i A_i=0$. A zero diagonal entry of a positive effect forces a zero row and column, so $A_i$ is supported on the closed neighborhood of $i$. Also $R=R^\dagger$ and $R\mathbf 1=0$. For distinct neighbors $j,l$ of $i$, the only shared possible output is $i$ if triangles and squares are absent. Completeness gives $A_i(l,j)=0$. For adjacent $i,j$, their shared outputs can only be $i,j$. Thus $z=A_i(i,j)$ gives $R_{ij}=z$ and $R_{ji}=-\bar z$. Hermiticity kills $z$. This direction needs no self-loops.

For the converse start from zero perturbations. On a triangle, put $\epsilon$ on each off-diagonal pair involving $i$ in $A_i$, and $-2\epsilon$ on the other pair, symmetrically within the triangle. Completeness holds. The resulting $R$ has diagonal $2\epsilon$ and off-diagonals $-\epsilon$ there.

On a four-cycle index the vertices cyclically modulo four. Choose $w_{i+2}=-\bar w_i$, set $z_i=(w_{i+1}-w_i)/2$, and add the following entries and their conjugate transposes.

$$
A_i(i-1,i+1)=w_i,\qquad
A_i(i,i+1)=z_i,\qquad A_{i+1}(i,i+1)=-z_i.
$$

The effects still sum to the identity. Direct summation gives

$$
R_{ii}=-\Re w_i,\qquad R_{i,i+1}=(w_i+w_{i+1})/2
$$

with Hermitian transposes and zero row sums. The latter ensure $\psi^\dagger M_i\psi=\pi_i$. For a real example choose $w=\epsilon(1,1,-1,-1)$. On either cycle, small nonzero real $\epsilon$ preserves positivity because every touched diagonal of the unperturbed effect is strictly positive. The lemma now supplies a different return.

There is a second, specifically complex failure. Take $`w_i=\sqrt{-1}\,\eta`$ constant for real $\eta$. Then $z_i=0$ and **every real-amplitude input passes**. In this family the sharp allowed interval, even without self-loops, follows from each affected two-by-two principal block. With $c_i=\pi_i K_{i+1,i}$ it is

$$
|\eta|\leq \min_i\sqrt{c_{i-1}c_i}.
$$

## 3. Two gates with the same supply and different spectra

Take $k$ wall bits, $a=(1+v)/2$, $b=(1-v)/2$, $s=a^2+b^2$. Each fresh bath bit and stationary wall bit is in $\sqrt a|0\rangle+\sqrt b|1\rangle$. The bath comprises two bits and a uniform coherent label of size $c=2(k-1)$ for edge and coin. The [base collision](../../collection/Inside-Collisions/BathMove.lean) holds for odd bath parity. An even bath swaps with an even target pair, or flips an odd target pair on one of the two coin values. This permutation preserves target parity, total ones and label.

Alter only the sector with **two total ones and even target parity**. The target word is zero with bath 11 or has weight two with bath 00. The remaining register is the label. Every joint stationary amplitude in this sector is $a^{k/2}b/\sqrt c$. The conditional stationary vector is therefore uniform for all interior biases. Counting labels produces a symmetric sector kernel. Its effects are diagonal because the base operation is a permutation.

Apply the square construction **directly to the sector effects**. For a uniform stationary vector this merely rescales all $A_i$ by the common sector probability per target. Each effect has support on at most $k$ words, one hold and $k-1$ flips, so the $c$ label dimensions are enough for the reflection lemma. Keep the original gate everywhere else. The resulting involution preserves total ones and target parity and uses **no bias parameter**. It may mix edge labels and requires coherent control within the sector. It is a counterexample to inference from pooled data, outside the resolved-contact hypothesis.

Different sectors give orthogonal contributions at any fixed measured word because the total ones and target parity are then fixed by that word and the bath word. The altered sector contributes its effect perturbation multiplied on both sides by the diagonal bath amplitudes $b$ for the zero word and $a$ for weight two. All basis probabilities remain exactly unchanged for all $v$.

* For $k=3$ take the cycle $(000,110,101,011)$. Successive sector transition probabilities are $1/2,1/4,1/4,1/2$. Use constant imaginary $w_i=\sqrt{-1}/4$ on the effects, saturating the positivity bound. The hold probability at 000 may be zero.
* For $k=4$ take $(0101,1001,1010,0110)$ and real $w=(1,1,-1,-1)/8$. Each cycle transition has probability $1/6$, each hold at least $1/3$. The nontrivial block has two couplings of magnitude $1/8$ joining one neighbor to the center and the other neighbor. Its Schur complement is positive since $(6+3)/8^2<1/6$.

Both inputs below superpose states with the same defect count. Here $i=\sqrt{-1}$.

| Input | Read event | Base | Alternative | Base vs alternative at $v=24/25$ |
|---|---|---|---|---|
| $(\vert110\rangle+i\vert011\rangle)/\sqrt2$ | 101 | $s/4$ | $b^2/4$ | 0.2402 vs 0.0001 |
| $(\vert1001\rangle+\vert0110\rangle)/\sqrt2$ | 1010 | $s/6$ | $s/6-a^2/8$ | 0.160133 vs 0.040083 |

For the first pair, 20 independent fresh trials and a rule of choosing the base gate if 101 ever appears have error probabilities $0.7598^{20}<0.0042$ and $1-0.9999^{20}<0.0021$ under the respective ideal hypotheses. Reversing the phase reverses the displacement from $s/4$. Preparation error, correlated trials and detector noise require separate calibration.

The smallest even-sector eigenvalue at $k=3$ changes from $0.0392$ to approximately $-0.09547738$. Even the sign of a return eigenvalue can therefore be lost in a basis-only experiment. No comparison here determines which implementation nature uses.

## 4. How many settings recover the stronger conclusion?

**All modes on a cube.** In each fixed parity sector, adjacent pair flips give $m=k-1$ independent binary coordinates. Each flip toggles one logical bit, and allowed outputs are holds and nearest neighbors on that cube. Assume the basis law, its structural zeros, quietness and the involution are exact. There are no triangles. The only terms still needed are coherences between distinct neighbors of the same output. Once these vanish the adjacent-pair argument in section 2 removes the rest.

For each $`j<l`$, each $h=0,1$ and each $\xi=1,i$, prepare

```math
\phi_x=L^{-1/2}\xi^{x_j}\mathbf 1_{\{x_j\oplus x_l=h\}},\qquad L=2^{m-1}.
```

At an output $y$ on the opposite side only $u=y\oplus e_j$ and $t=y\oplus e_l$ can contribute. The deviation from the predicted population is $`2\Re(\bar\phi_u(M_y)_{ut}\phi_t)`$. The two phases read the real and imaginary parts up to known signs and factor $2/L$. Thus **$4\binom m2$ additional histograms per sector** suffice. The number of output bins and the shots needed for rare bins still grow rapidly. Preparing these logical superpositions may require a reference that exchanges defects.

If each tested bin deviates by at most $e$, the distinct-neighbor elements are bounded by $\delta=Le/\sqrt2$. For adjacent $i,j$, put $b_{ij}=\sum_{l\sim i,\ l\ne j}A_i(l,j)$. By completeness the two adjacent contributions have opposite signs, so Hermiticity gives $R_{ij}=(b_{ij}+\bar b_{ji})/2$. With $\kappa=\max_{i\sim j}\psi_j/\psi_i$ over oriented edges this bounds each off-diagonal of $`H-H_*`$ by $(m-1)\kappa\delta$. Using $R\mathbf1=0$ for the diagonal and the maximum absolute row sum for the norm gives

```math
\|H-H_*\|_2\leq m(m-1)(\kappa+\kappa^2)\delta.
```

This bound assumes the exact background conditions above. In particular it does not turn unobserved rare transitions into certified zeros.

**One chosen mode in four settings.** A complementary test needs no exact support graph. For a unit vector $x\perp\psi$ read the system histograms $p_\pm,q_\pm$ for $(\psi\pm x)/\sqrt2$ and $(\psi\pm i x)/\sqrt2$ respectively. Polarization gives

$$
g_j=\tfrac12\big[p_+(j)-p_-(j)-i(q_+(j)-q_-(j))\big]
=\langle\Pi_j V\psi,\Pi_j Vx\rangle .
$$

For the predicted histograms $`g_*=DH_*x`$. If $`\|V\psi-J\psi\|\leq\epsilon`$ and each histogram is within total variation $\eta$ of its prediction, then

```math
\|D(H-H_*)x\|_1\leq 4\eta+\epsilon,\qquad
|\langle y,(H-H_*)x\rangle|\leq (4\eta+\epsilon)\max_j |y_j|/\psi_j .
```

Indeed each histogram difference has one-norm at most $2\eta$, and summing the quiet-state errors costs at most $\epsilon$ by Cauchy-Schwarz over the orthogonal outcomes. Exact agreement certifies the action on $x$. A small error gives a useful bound for observables whose weights do not overwhelm rare states. A full unweighted vector bound costs a factor $1/\min_j\psi_j$.

These tests require controlled preparations and an independent guarantee on quietness. A stationary population histogram cannot certify return of a pure bath. With controlled access to the gate, prepare an equal superposition of applying $I$ and $U$ to $J\psi$ and read the control in the plus/minus basis. The minus probability is exactly $`\|V\psi-J\psi\|^2/4`$. This extra setting requires a coherent phase reference. If edge-label conservation and binary calibration can instead be checked directly, section 2 avoids the need for the system phase tests.

## Reproduction

Run `py -3.11 -B challenge.py` on Windows or `python3 -B challenge.py` with NumPy. The [script](../../collection/Inside-Returns/challenge.py) constructs the full 128- and 384-dimensional gates, checks involution, defect conservation, quietness, every basis probability and both probe schemes, and prints the [comparison](../../collection/Inside-Returns/challenge.txt). The gates are constructed once, then checked at five biases. The all-bias claim follows from the sector argument in section 3.
