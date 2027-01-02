# Three ticks for a hidden rule

**R577 · A finite internal observer for the R576 equal-spectrum pair**  
[Executable check](internal.py) · [Transcript](internal.txt)

Two walkers agree on all untwisted port histories. Give an observer two spins it can exchange according to a path label. It can now separate the models using a return count. Give the observer a coherent choice of which ticks carry the exchange. It can separate the two models with certainty in **three ticks**. Any finite predetermined sequence of the same settings has nonzero error, even with the best final measurement. At three ticks, the two classes of schedules that work together and their relative weights are forced.

All probabilities below refer to ideal finite matrices. The three ticks count calls to one walker. Preparation, memory, controls and the final detector have additional costs. The result does not identify a law of nature. General finite and sequential unitary discrimination has substantial precedent in [Acín](https://arxiv.org/abs/quant-ph/0102064) and [Duan, Feng and Ying](https://arxiv.org/abs/quant-ph/0601150). For background on relative reference frames see [Bartlett, Rudolph and Spekkens](https://arxiv.org/abs/quant-ph/0610030). Here we analyze the particular marked walk, restricted controls and detector. No priority claim is made.

## 1. What the observer has

Use three sites, a branch, a spin and a conserved record qubit. The launch at site zero is on the plus branch with a Bell pair on spin and record. The record is never accessed. The same readouts follow from a maximally mixed spin. The two specified hypotheses have the unknown matrix $D=zI$ with $z=1$ or $z=\omega=\exp(2\pi\mathrm i/3)$. Write $P_\pm=(I\pm X)/2$ on the branch, where $X,Y,Z$ denote Pauli matrices on the indicated factor. The hidden factor at the beginning of **each** tick is

$$
 C_D=P_+\otimes I+P_-\otimes D .
$$

The first application acts identically on both launches. For $r=(a,b,c)$ with signs $\pm1$, let $Q_s^J=(I+sJ)/2$, $A_r=Q_a^XQ_b^YQ_c^Z$ on spin, and

```math
 K_r=\begin{pmatrix}0&A_r\\A_r^\dagger&0\end{pmatrix},\qquad
 E_D=\sum_r S^a\otimes K_r C_D .
```

Here $S$ advances one site. Record identities are suppressed. This is the untwisted tick. The second setting couples the **same two additional registers** to negative second marks by a literal swap $T$,

$$
 \mathcal S_D=\sum_r S^a\otimes K_r C_D\otimes T^{(1-b)/2}.
$$

On the symmetric exchange space this equals $E_D$. On the antisymmetric space it yields the signed tick $B_D$ with coefficient $bK_r C_D$. In ring frequency $x=0,\pm2\pi/3$, put $R=e^{\mathrm i xX}$ on spin. Summing the projectors gives

```math
 E_D(x)=\begin{pmatrix}0&R\\R&0\end{pmatrix}C_D,\qquad
 B_D(x)=\begin{pmatrix}0&RY\\YR&0\end{pmatrix}C_D .
```

Both are unitary, which also proves unitarity of the coupled tick. Since $b=-\mathrm i\exp(\mathrm i b\pi/2)$, the signed tick is the quarter-turn experiment up to a fixed global phase. In a *coherent choice* of settings this factor must be kept. We always use the literal swap convention.

A pair of qubits in the singlet is returned unchanged as a ray and produces the signed walk. Its density matrix is invariant under every common basis change $G\otimes G$ since the vector transforms by $\det G$. No calibrated phase pulse, shared spin alignment with the pair or bypass copy of the dynamics is needed. Preparing the singlet and coupling the **coherent** marked components are resources. Reading a classical label after the transition is different. With just the untwisted walk and operations preserving the plus branch, the restricted step is always $R$ and contains no $D$. That obstruction survives arbitrary adaptive port observations.

## 2. Three levels of access

| Experiment | $z=1$ | $z=\omega$ | Event |
|---|---:|---:|---|
| Two signed ticks with the pair initially maximally mixed over all four states | 0 | 3/16 | Home |
| Two signed ticks with singlet | 0 | 3/4 | Home |
| Three signed ticks with singlet | 1 | 1/16 | Home |
| Coherent programme below | 1 | 0 | Home and initial programme |

The mixed row uses the same pair for both ticks. Tracing it out mixes the two fixed settings with antisymmetric weight $1/4$. In general the weight is $\mathrm{tr}(\rho(I-T)/2)$ and the untwisted return at two ticks vanishes. No conditioning or discards are needed.

For the scalar family write $c_x=\cos x$, $s_x=\sin x$. In the plus/minus branch basis the signed tick is

```math
 B_z(x)=\begin{pmatrix}c_xY&s_xZ\\-s_xZ&-c_xY\end{pmatrix}
 \begin{pmatrix}I&0\\0&zI\end{pmatrix}.
```

After two signed ticks the plus block on the launch is $c_x^2 I-s_x^2 zI$ and the minus block is $\mathrm i c_x s_x X(1+z)$. Ring averaging at the origin leaves just $(1-z)I/2$ on plus. After three signed ticks the plus block is $[c_x^3-c_x s_x^2(2z+z^2)]Y$ and the minus block is odd in $x$. The ring averages of $c_x^3,c_x s_x^2$ are $1/4,-1/4$. Hence the three-tick home map is $(1+z)^2Y/4$ into the plus branch. For $z=e^{\mathrm i\phi}$ the home probabilities are $\sin^2(\phi/2)$ and $\cos^4(\phi/2)$.

## 3. Why no fixed binary sequence is perfect

A word of length $n\ge1$ specifies a sequence of $E$ and $B$ only, starting from the prescribed launch. Permit any terminal measurement. The overlap between the two output states obeys

$$
 |\langle\psi(1),\psi(\omega)\rangle|\ \ge\ 2^{1-n}.
$$

**Proof.** In the computational branch basis the hidden scalar factor is $rI+tX$ where $r=(1+z)/2$, $t=(1-z)/2$. The first factor acts trivially on the launch. Expand the others as choices to retain or flip the branch. A history with $h$ flips has coefficient $r^{n-1-h}t^h$.

Fix a history and final computational branch $j$. Working backwards determines the branch at every tick. The initial two branch amplitudes are equal. Each untwisted tick contributes $R$ and each signed tick contributes $R^{\pm1}Y$, since $YR=R^{-1}Y$. Move every $Y$ to the right. The branch amplitude on spin is now

$$
 2^{-1/2} R^{u+(-1)^j v}Y^m .
$$

Here $m$ counts signed ticks. The integer $u$ comes from untwisted ticks and is independent of the history, since their signs depend only on the subsequent $Y$ count. The integer $v$ comes from signed ticks. Complementing the final branch complements every branch and reverses every signed contribution.

At $z=1$ only the history with no flips occurs. Call its integer $v_0$. The inner product of this final state with a given history, without its polynomial coefficient, is 1 if $v=v_0$ modulo 3 and zero otherwise. Indeed the average of $R^k$ over the three momenta is $I$ for multiples of three and zero otherwise. This holds for every input spin, including one entangled with a passive record.

Consequently the overlap $p(z)$ is a sum of selected history coefficients and $p(1)=1$. Its coefficients are integers divided by $2^{n-1}$. Combine powers by exponent modulo three. Then

$$
 2^{n-1}p(\omega)=a+b\omega+c\omega^2,\qquad
 a+b+c=2^{n-1},\qquad a,b,c\in\mathbb Z .
$$

A zero would require $a=b=c$, impossible since 3 does not divide a power of 2. Its squared modulus is the positive integer $(a-c)^2+(b-c)^2-(a-c)(b-c)$, proving the bound.

Nonorthogonal pure states cannot be perfectly distinguished. This proof also excludes classical random choice of a fixed word, even with a readable label. It does not include arbitrary intermediate instruments, extra gates or an unbounded stopping time. It gives no uniform positive error floor as $n$ increases.

## 4. The coherent programme and its exact cost

Let 0 denote untwisted and 1 signed. At three ticks the final letter cancels from the overlap since its known left factor is the same under each hypothesis. The preceding calculation gives the following table.

| First two settings | Overlap with the $z=1$ output |
|---|---:|
| 00 | $1$ |
| 01 | $(1+z)/2$ |
| 10 | $(1+z^2)/2$ |
| 11 | $(1+z)^2/4$ |

For 00 the branch stays plus. For 01 the second tick populates minus with weight one half. For 10 this same weight passes through two consecutive hidden factors, with intervening untwisted motion preserving the sectors. For 11 use 111, whose reference state is entirely at home by section 2.

Take an orthogonal programme register whose labels select words and stay unchanged until the final measurement. Its overlap is the weighted average in the table. To vanish at $\omega$, the three real polynomial coefficients must each be $1/3$. The constant coefficient exceeds the quadratic by the weight on 00 plus half the weight on 01, so both must vanish. The linear coefficient then forces weight $2/3$ on 11 and the remaining $1/3$ on 10. These weights are necessary and sufficient for orthogonality within this class.

**A detector realizing the bound.** Prepare a three-value register in the uniform vector $q=(1,1,1)/\sqrt3$. Label zero selects 100. The other labels select 111. Keep the register coherent. On label zero only, undo one $X$-conditioned displacement on the lower computational branch. In frequency this correction is $\mathrm{diag}(I,R^{-1})$. In position it shifts by $-s$ given the spin projector $Q_s^X$ on that branch. It uses no value of the unknown delay.

Before this correction the 100 output in computational branch order is

```math
 \frac1{\sqrt2}
 \begin{pmatrix}
 r_2 R^3+t_2 R\\
 t_2 R^3+r_2 R
 \end{pmatrix}Y,\qquad
 r_2=(1+z^2)/2,\quad t_2=(1-z^2)/2.
```

This follows by squaring the untwisted tick and using $YR=R^{-1}Y$. Since $R^3=I$, averaging the corrected output at home leaves exactly $r_2Y$ on plus. The 111 home map is already on plus. Test coincidence with the launch site and return of the programme to $q$. The result on spin is

$$
 \frac13\left(\frac{1+z^2}{2}+2\frac{(1+z)^2}{4}\right)Y
   =\frac{1+z+z^2}{3}Y .
$$

Thus the joint event occurs with probability one at $z=1$ and zero at both nontrivial cube roots. No branch, spin or conserved record measurement is needed. A qubit programme with unequal amplitudes also works. Three equal labels avoid tuning their ratio. A fully dephased programme instead gives joint probabilities $1/3$ and $1/24$.

**Optimal number of calls.** From the plus launch the first hidden factor supplies no information. In a two-call experiment only one hidden factor remains. Even with arbitrary hypothesis-independent coherent processing between calls, the two purifications have overlap $(1-w)+w\omega$ where $w$ is the weight on the minus input of that factor. Its squared modulus is $1-3w(1-w)\ge1/4$. Deferring intermediate measurements gives the same obstruction. Perfect separation requires at least three calls, attained above. The bound assumes one walker, the prescribed first launch and no other access to $D$. It counts neither parallel black boxes nor freely prepared inputs to the hidden branch.

## 5. Where the reference lives

Only coincidence with the launch site matters. Keep an origin register $o$ and use a uniform classical mixture of matched pairs $|o\rangle_{\rm origin}|o\rangle_{\rm site}$. All operations commute with common translations and the detector uses the coincidence projector. The programme readout is the zero-momentum projector of a three-cycle. It needs coherent recombination. Each alternative uses exactly three calls, so any common unknown phase per call cancels. An uncalibrated **relative** phase between the schedules can spoil the answer. The signed and unsigned operations above are two settings of one marked gate. Two black boxes with separately unspecified global phases would not suffice for this implementation.

An explicit clock can cycle through five slots. Use the first three to drive the walk, the fourth for the correction, and the fifth to flip a pointer conditional on the joint projector. For $L$ extra idle slots the update

$$
 \sum_{s=0}^{4+L}|s+1\bmod(5+L)\rangle\langle s|\otimes G_s
$$

is a single unitary because every scheduled operation $G_s$ is unitary. The state space has dimension $24\cdot3\cdot4\cdot3\cdot2\cdot(5+L)$, counting walker, origin, exchange pair, programme, pointer and clock. Initialization at slot zero and a finite read window are supplied. No indefinite irreversible record follows. Coherent label coupling, the conditional displacement and the coincidence readout are actual interactions assumed available inside the model.

If every implemented slot before readout differs by at most $\eta_s$ in operator norm, a telescoping sum bounds the output vector error by $\sum_s\eta_s$. With ideal preparation and the ideal joint projector including the pointer, the probability of a wrong answer is at most $(\sum_s\eta_s)^2$, since each ideal output lies wholly in its correct subspace. Calibration and other errors require separate bounds.

## 6. Reconstructing a general hidden matrix without a bypass arm

A stronger detector can infer the whole $D\in U(2)$ with repeated trials. Keep the same singlet and use two signed ticks. Put $M=ZDZ$. On the plus input, ring averaging leaves $(I-M)/2$ in the plus branch at the origin and zero in minus. At either other site the plus block is $(I+M)/4$, seen from the second harmonics in $c_x^2 I-s_x^2 M$. Trace out branch and conserved record. With the spin initially maximally mixed, the spin blocks of the final site density matrix are

```math
 \rho_{00}=(I-\mathrm{Re}\,M)/4,\qquad
 \rho_{01}=(M^\dagger-M)/16=-\mathrm i\,\mathrm{Im}\,M/8 .
```

Real and imaginary parts here are the Hermitian components. On the sites let $Y_{01}=-\mathrm i|0\rangle\langle1|+\mathrm i|1\rangle\langle0|$. For $P=I,X,Y,Z$ measure the eight expectations

$$
 a_P=\langle |0\rangle\langle0|\otimes P\rangle,\qquad
 b_P=\langle Y_{01}\otimes P\rangle .
$$

Direct substitution and Pauli expansion give

$$
 D=Z\left[I-2\sum_P(a_P-\mathrm i b_P)P\right]Z .
$$

If each expectation has absolute error at most $\epsilon$, the reconstructed matrix differs by at most $8\epsilon$ in Frobenius norm by Pauli orthogonality. These expectations require ensembles, not eight individual shots.

An internal calibration for the current is possible if the apparatus can trigger the same swap on the negative eigenspace of a chosen spin projector. On the singlet this realizes that Pauli reflection. Apply $X,Y,Z$ in that time order at site 1 only. Their product $ZYX=-\mathrm i I$ changes the real site comparison $X_{01}$ into a measurement of $Y_{01}$ by conjugation. This needs the ordered spin axes and a coherent two-site comparison. Under a common change of spin basis the product is unchanged. Reversing the order reverses its sign.

This extra access matters. For scalar $z$ the complete output of the two signed ticks has a factor $1-z$ at home and a factor $1+z$ at each other site, including the minus block there. Site-diagonal measurements on this output cannot distinguish $z$ from $\bar z$, even if all the remaining degrees of freedom are read. The current supplies the missing relative phase.

## Checks and limits

The [script](internal.py) checks the three-tick polynomial coefficients using integer-scaled matrices at all three origins. It checks all 2,046 fixed words through length ten, 65 scalar phase points, the coupled swap and programme matrices, dephasing and 96 reconstructions of arbitrary unitary completions. The all-length obstruction and clock construction are written arguments. There is no device measurement. In particular, having a finite observer alone does not grant coherent access to a mark or prove that this class of walks describes physical space.
