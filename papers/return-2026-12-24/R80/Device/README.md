# Choose the test after both answers are written

**Daniel John Murray · Bounded Observer programme · R80 · Local research**

[Overview](../README.md) · [Replay](check.py) · [Results](results.txt) · [Scalar proofs](Device.lean) · [Lean report](Lean-log.txt)

A sender with advance knowledge of the test might tip off the meter. Can we wait until the notebook is sealed to choose the question? Here the answer is yes. One also gets a quantitative test of the resource that kept the two readings aligned.

## 1. Replace the labelled source

Use the [two readings](../../R79/Echo.md) with the [R80 correction](../Blind/README.md). The energy gap is the unit. The first meter takes signal $S_1$ and reference $R$. Only its two-level reference output goes on to the next meter with independent signal $S_2$. Each meter reports two signs $(s,r)$. Keep every report. Take fresh stationary ancillary inputs, fixed devices, energy-conserving interactions and invariant readouts. No side information goes to the second meter.

Prepare three independent copies of
$$
|\psi\rangle=(|01\rangle+|10\rangle)/\sqrt2
$$
on $S_1A_1,RB,S_2A_2$. Each takes one rotation in the one-excitation subspace starting from $|01\rangle$. Keep $A_1,B,A_2$ isolated. The input to the meters before processing is $I/8$. All six modes together have exactly three excitations. Preparation purity, addressing the modes and the relative phases of the within-sector gates are physical inputs.

Write $y$ for the ordered transcript and $E_y$ for its effect on $S_1,R,S_2$. Reconstruction only uses $[E_y,N]=0$ with $N$ total excitation. It works even for a joint measurement with a different causal structure. The unnormalized state on the retained partners is
$$
\sigma_y=\tfrac18 W E_y^{\mathsf T}W,\qquad W=X^{\otimes3}.
$$
Indeed the input is $\sum_x |x\rangle|{\bar x}\rangle/\sqrt8$ with the bitwise complement on the right. Contracting its outer product with the effect gives the formula. The trace is the frequency of $y$. Transpose in the energy basis throughout.

Measure occupations, then on other runs the projections on $(|x\rangle\pm z |x'\rangle)/\sqrt2$ for each distinct equal-weight pair and $z=1,i$. Differences give twice the real part and minus twice the imaginary part. There are $1^2+3^2+3^2+1^2=20$ real coordinates per effect before normalization across outcomes. Thus $E_y=8W\sigma_y^{\mathsf T}W$. Compute $\mathrm{Tr}(E_y\rho)$ for any proposed input, including every labelled R79 preparation with a common phase. This fixes the probabilities of reports. Different state changes inside the apparatus can have identical effects.

## 2. Six simple choices in place of reconstruction

After both meters report, independently choose one signal $i$ and one axis. Put $D=|01\rangle\langle10|$ on $A_i,B$. Use the binary partner measurement $(I\pm M)/2$ with
$$
 M_Z=-Z_{A_i},\qquad M_X=D+D^\dagger,\qquad M_Y=-iD+iD^\dagger .
$$
On the unused partner apply identity. The transverse readings return fair signs on the singleton sectors. Throwing these events away would change the bound. Call the reported partner sign $f$. Place tensor factors in their physical slots. For any transcript and either sign,

```math
\Pr(y,f\mid i,L)=\tfrac12\mathrm{Tr}\left[E_y
  \left(\left(\tfrac{I+fL}{2}\right)_{S_i}
  \otimes (|+\rangle\langle+|)_R
  \otimes (I/2)_{S_{3-i}}\right)\right],
```

where $|+\rangle$ is the $+X$ state. Transpose and complement the partner effect. Project the product on the right onto equal total energies. Its only transverse terms exchange a signal excitation with the reference. Both sides give precisely the same exchange entries. Summing over $f$ gives the original transcript law for all choices.

Estimate $a_i,b_i,v_i$ as means of $fs_i,fs_ir_i,fr_i$ on the $Z,Y,X$ batches respectively. On the first $Z$ batch also estimate $H$ as the mean of $fs_2$. This equals the difference of conditional positive-sign probabilities because $f$ is fair. Thus five batches suffice for the [trace implication](../Blind/README.md) and the sixth measures the predicted trace. No record changes when the later choice is made. The equalities concern separate ensembles.

## 3. Leave the reference pair unknown

Keep the two independent, calibrated pure signal pairs. Allow any stationary $RB$ state $\omega$ independent of them and of the devices. Write $`\omega_{ij}=\langle i|_R\omega|j\rangle_R`$. Replace $D$ by $`|0\rangle\langle1|_{A_i}\otimes T_B`$ with the **same** raising contraction $T$ for both signals and the same quarter-turn for $Y$. This removes any diagonal signal response from the two transverse tests. A randomized $Z$ conjugation on the partner with compensating outcome flip can project a transverse observable onto its off-diagonal part.

The tag formula still holds on replacing the reference projector by

```math
 \rho_{\rm eff}=\begin{pmatrix}p&\bar c\\ c&1-p\end{pmatrix},
 \qquad p=\mathrm{Tr}\,\omega_{00},\quad c=\mathrm{Tr}(T\omega_{10}).
```

For instance contraction with the first term of $M_X$ retains the $S_i$ entry $|0\rangle\langle1|/2$ and the $R$ entry $c|1\rangle\langle0|$. The other term is its adjoint. Stationarity eliminates unmatched energy differences. For $Z$ only diagonal populations enter. If a purification has components $|0\rangle u+|1\rangle v$, then $c=\langle u|(T\otimes I)v\rangle$, so $|c|^2\le p(1-p)$. The effective matrix is a valid common reference. Full tomography in §1 still requires the calibrated third pair.

Here is a useful bound on that hidden matrix. For $q\ge0$ require $b_1,v_1,b_2,v_2\ge q$. Then
$$
 \boxed{8q^2\le3|c|^2.}
$$
Use the [two-bin proof](../../R79/Second/README.md) with the actual magnitude $|c|$ retained instead of the pure-state upper bound. Use **unweighted** unit bin vectors $(x,y)$ and $(z,w)$ at inputs $01,10$. The first transverse length is bounded by $|c|(xz+yw)$, the second by $|c|(x+w)/2$ because the two end amplitudes are at most one. Set $S=xz+yw$, $V=(x+w)/2$, $L=xw-yz$. Then $S^2+L^2=1$ and $L-(2V^2-1)=(y-z)^2/2$. If $V^2>3/4$, then $L>1/2$ and $S^2<3/4$. Both transverse lengths must be at least $\sqrt2 q$. This proves the displayed inequality. The [balanced device](../../R79/bridge.py) with the ideal third pair attains it.

### What the score tells us

For a qubit $B$, write $u,v$ for the two populations of $01,10$ and $d$ for their coherence in $\omega$. Then $|c|\le |d|\le\sqrt{uv}$. Maximizing over the relative phase of the Bell state gives squared overlap $F=(u+v)/2+|d|\ge2|c|$. At $q=0.30$, $F\ge\sqrt{24/25}=0.979795897\ldots$. This is conditional on the trusted signal pairs, access rules and measurements.

Suppose instead $\omega$ is separable, and $B$ is a simple ladder with $D$ consecutive levels. For a product component the qubit coherence is at most $1/2$. The modulus of the partner expectation of $T$ is at most $\sum_j |a_j a_{j+1}|$ for a pure component with amplitudes $a_j$. The real path matrix with off-diagonal $1/2$ has largest eigenvalue $\cos(\pi/(D+1))$ and a positive sine eigenvector, by substitution. The triangle inequality and convexity give
$$
 q_{\rm sep}(D)\le\sqrt{3/32}\cos(\pi/(D+1)).
$$
Equality holds. Prepare the common phase average of a balanced qubit and the normalized sine vector, choose $T$ the unit shift and use the balanced meters. This mixture of product states is stationary and saturates the coherence bound. The transverse responses scale by the cosine, while the two energy responses remain at the original optimum. Thus this is the exact best minimum over all six contrasts.

| Partner levels | Best minimum with separable $RB$ |
|---:|---:|
| 2 | 0.153093109 |
| 13 | 0.298509490 |
| 14 | 0.299495314 |
| 15 | 0.300302936 |

A score of 0.30 can be reproduced by a separable reference pair starting at **15 partner levels**. The travelling reference is still a qubit. The distinction between the size of the reference and the size of the testing equipment matters. The two signal pairs remain entangled. The bound does not certify a source without apparatus assumptions.

The [replay](results.txt) reconstructs the calibrated device and 24 random invariant measurements from allowed projections, compares 36 product-input transcript laws per device, and checks the signed tag identities for 216 stationary mixed reference pairs. Lean verifies the scalar coherence and overlap implications. The Hilbert-space reductions are given above.
