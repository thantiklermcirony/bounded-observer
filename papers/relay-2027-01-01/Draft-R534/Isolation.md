# A fixed coherence test that also renews the question

**Bounded Observer R534 · Mathematical draft for review**  
[Deterministic checks](isolation.py)

A machine can print every question at the advertised frequency while a reader already knows every answer. Can we bound that prior knowledge and still issue a useful question on the **same trial**, with no independent choice between auditing and using the machine?

Yes, if the question register can be controlled coherently before its contents are distributed. A single fixed Fourier operation gives a diagnostic of the incoming state. A reversible exchange issues an independent question and puts the old information in a visible log. Both reader memory and the log can be available to an observer trying to anticipate the new question.

There is a price. The construction uses a known pure register, or an explicitly modelled sharp measurement and a classical register for its outcome. A completely occupied closed reversible machine with unrestricted prior correlations cannot perform a universal reset. The test does not establish that a laboratory supplies coherent control or protects its question register.

## 1. The boundary and a passive obstruction

Let $M\ge2$ be the number of possible questions. At commitment write the normalized incoming history as

```math
\Psi=\sum_{x=0}^{M-1}|x\rangle y_x,\qquad
\sum_x\|y_x\|^2=1 .
```

The first register is a controlled list of orthogonal labels in the basis that would ordinarily issue the question. The remaining vectors include **every system available for an advance prediction**, including joint observer and reader memory, clocks, controller records, flags, earlier questions, retained environments and any purification. Permit any measurement there. A shared seed need not factor from the source. A classical public history can be included as a further orthogonal label.

The history norm can be obtained from the positive part of the One Law by $`\langle f,g\rangle=W(f^*g)`$ modulo null histories. The list of paths has the direct-sum norm. The argument needs a controlled matrix of coherent path combinations acting identically on the other histories. This interface and its isolation are physical assumptions. Positivity alone does not identify the paths or implement that matrix. There is no required division of the other histories into independent observers.

If read directly, the incoming label is $X=x$ with probability $`\|y_x\|^2`$. For any prescribed diagonal question law, a memory can contain an orthogonal copy of $X$ and simply ignore it when replying. Every test using only those classical questions and replies can then have the same law as an apparatus without this copy. In particular, a perfectly uniform transcript can coexist with guessing probability one.

Define $|+\rangle=M^{-1/2}\sum_x|x\rangle$ and the **return probability**

```math
c=\|(\langle+|\otimes I)\Psi\|^2
=\frac1M\left\|\sum_x y_x\right\|^2 .
```

It is the probability of outcome zero under the unitary Fourier transform, with flat positive first row. In the perfectly copied uniform example $c=1/M$. For an isolated coherent uniform label $c=1$. The phase convention must be fixed in advance. A phase error can depress $c$ without giving anyone information. The guarantees below are one-sided bounds on what could have been known.

## 2. Audit and issue without choosing a branch

Use a register $L$ with $M$ distinguishable levels initially in a specified pure blank state $|0\rangle$. Let $F$ be the discrete Fourier matrix with $F_{\ell x}=M^{-1/2}\exp(2\pi i\ell x/M)$. In a power-of-two implementation the binary Walsh matrix works too. Apply $F$ to the old question register, exchange it with $L$, then apply $F$ to the register now holding the blank. The resulting state is

$$
|+\rangle_{\rm new}\otimes \sum_\ell |\ell\rangle_L z_\ell,
\qquad z_\ell=\sum_x F_{\ell x}y_x .
$$

Read the log in its specified basis. Its zero frequency measures $c$ on the very launches used to issue questions. Retain every result. Reading the new question in its specified basis gives a uniform label independent of **all** the remaining systems, even conditional on the log. This holds even if the log remains coherent and becomes available to the observers. The old memory with the log ignored has exactly its original marginal since $\sum_\ell |z_\ell\rangle\langle z_\ell|=\sum_x|y_x\rangle\langle y_x|$.

There is no input random setting, independent replica or assumed statistical independence among the incoming systems. The blank is a purity resource. The old register's information goes into the log. If a classical sharp register read with the prescribed projection update is available instead, read the incoming label in the Fourier basis and then read it in the question basis. Conditional on the classical Fourier result the second answer is uniform and independent of all other memory. This version relies on a classical mark or an equivalent phase correction. Retaining the first outcome coherently without correction can fail. For example, a label initially $|0\rangle$ and a coherent copy of its Fourier-basis result form a maximally entangled pair. The copy can predict the subsequent question-basis result by a conjugate measurement.

**Resource boundary.** An unrestricted unitary on a completely occupied space takes the set of all possible inputs onto the set of all outputs. Choosing the inverse image of a definite question defeats uniform issue. More generally, for an unknown input of dimension $d$, a reversible isometry $\sum_x |x\rangle A_x$ giving independent uniform basis answers for every input requires $`A_x^*A_x=I_d/M`$ for each $x$, by testing all launch vectors. Every branch needs rank $d$, so total output dimension is at least $Md$. The exchange attains this basis-interface cost. R533 Capacity gives the stronger cost for emitting an already dephased classical register under arbitrary joint measurements.

A scratch register of unknown quality can be projected onto the designated blank **on each trial**. A pass supplies the product blank by rank one. Count a failure as an abort. The zero-log rate on passing trials then describes the corresponding conditional incoming ensemble. An unconditional claim about the old question has to allow perfect advance guessing on every rejected trial. The sharp filter, its implementation and keeping the outcome are themselves resources. A reversible operation alone has not manufactured a blank.

## 3. The exact prior guessing curve

For any incoming state and any measurement of the remaining memory, the probability $g$ of guessing the entire old question before it is issued satisfies

$$
\boxed{\displaystyle g\le G_M(c)=
\frac{\big(\sqrt c+\sqrt{(M-1)(1-c)}\big)^2}{M}.}
$$

This is attainable at **every** $c\in[0,1]$, even with an exactly uniform incoming question law. At $M=2$ the curve is $1/2+\sqrt{c(1-c)}$. At $c=1/M$ it allows perfect knowledge. At $c=1$ only the uniform guess remains.

**Proof.** Represent a guessing POVM by an isometry to a private answer register and projectors $P_x$ with sum identity. This extension of the remaining memory preserves $c$. On the path space set

$$
D=\sum_x|x\rangle\langle x|\otimes P_x,\qquad
C=|+\rangle\langle+|\otimes I .
$$

Then $DCD=D/M$ and $CDC=C/M$. Thus $`\|DC\Psi\|=\sqrt{c/M}`$ and $`\|D(I-C)\|_{\rm op}=\sqrt{1-1/M}`$. Add the two contributions to $D\Psi$ and square.

For equality use an $M$-dimensional memory. Choose a real orthonormal basis $e_0=|+\rangle,e_1,\ldots,e_{M-1}$ and take

```math
\Psi_c=\sqrt c\,|+\rangle|+\rangle
+\sqrt{\frac{1-c}{M-1}}\sum_{j=1}^{M-1}|e_j\rangle|e_j\rangle .
```

Its coefficient matrix is $`\sqrt c\,|+\rangle\langle+|+\sqrt{(1-c)/(M-1)}(I-|+\rangle\langle+|)`$. All row squared norms equal $1/M$. Reading the memory in the ordinary label basis reaches the displayed probability.

This certifies the predictability of the old question by any available record at the commitment boundary. It cannot detect a guess someone made and completely erased earlier.

## 4. Exact transfer for an arbitrary downstream test

The probability of guessing one complete question may be a poor description of a particular experiment. A reader might know a single consequential bit. Let $0\le H_x\le I$ be any fixed failure effect on the old memory for question $x$, including all downstream actions. Compare the original failure with the failure for a fresh uniform question against that **same memory marginal**,

```math
p=\sum_x\langle y_x,H_x y_x\rangle,\qquad
p_*=\frac1M\sum_{x,d}\langle y_d,H_x y_d\rangle .
```

These are alternative tests. The second is the issued-question experiment if the response maps ignore the new audit log and the control procedure does not otherwise change the old memory. If the observer may adapt to the log, the new question is still independent, but that changes the response channel used for this comparison.

Put

```math
A=\frac{|Mc-1|}{\sqrt{M(M-1)}},\qquad
B=\sqrt{\frac{Mc(1-c)}{M-1}},\qquad
L_c(s)=s/M+\left[A\sqrt s-B\sqrt{1-s}\right]_+^2.
```

**Sharp transfer theorem.** For every $M,c,p$ the complete possible interval is

```math
\boxed{\quad L_c(p)\ \le\ p_*\ \le\ 1-L_c(1-p).\quad}
```

The endpoints can be attained even with uniform incoming labels. At zero observed failure this gives

```math
p_*\le 1-c^2-\frac{(1-c)^2}{M-1}.
```

R533 Choice bounded the fresh loss by $(\sqrt p+\sqrt{2(1-c)})^2$ on normalized branches with the same phase convention. Here a single return measurement controls the full interval, including the exact zero-loss endpoint.

**Symmetrize without assuming independent copies.** In the proof only, take the coherent direct sum over all permutations $\sigma$ of the labels, with branches $`y'_{x}=\bigoplus_\sigma y_{\sigma(x)}/\sqrt{M!}`$ and block effects $`H'_x=\bigoplus_\sigma H_{\sigma(x)}`$. This preserves $`c,p,p_*`$. The new Gram matrix has diagonal $1/M$ and off-diagonal $(Mc-1)/[M(M-1)]$, since the sum of all entries is $Mc$. This is exactly the Gram matrix of the branch vectors of $\Psi_c$. Families with identical Gram matrices are isometric on their spans. Hence by compressing the effects we can work with $\Psi_c$ without changing the three numbers. The permutations are a mathematical argument. No physical random permutation is needed.

For this symmetric family the normalized memory vectors at label $x$ and their average density are

```math
v_x=\sqrt c\,|+\rangle+\sqrt{1-c}\,u_x,\quad
u_x=\frac{|x\rangle-|+\rangle/\sqrt M}{\sqrt{1-1/M}},\qquad
\rho=c|+\rangle\langle+|+\lambda(I-|+\rangle\langle+|),\quad
\lambda=\frac{1-c}{M-1}.
```

Conjugating the effects by permutations and averaging, now on this same memory, makes each label have the same two probabilities $p=\langle v_x,H_xv_x\rangle$ and $`p_*=\mathrm{Tr}(\rho H_x)`$. Indeed use the effect $`\frac1{M!}\sum_\sigma U_\sigma^*H_{\sigma(x)}U_\sigma`$ where $U_\sigma v_x=v_{\sigma(x)}$ and $\rho$ is invariant.

**Optimize one effect.** Fix $v=v_x$. For $p>0$, any effect $H$ with $\langle v,Hv\rangle=p$ dominates $|g\rangle\langle g|$ for $g=Hv/\sqrt p$ by Cauchy–Schwarz in the form set by $H$. Also $`\|g\|\le1`$ since $H^2\le H$, and $\langle v,g\rangle=\sqrt p$. Thus the minimum fresh probability uses a rank-one effect. Conversely any such $g$ works. For $p=0$ the zero effect minimizes.

Discard components perpendicular to the plane of $|+\rangle,u_x$ as they can only add cost. Write $`g=\sqrt p\,v+t(\sqrt{1-c}\,|+\rangle-\sqrt c\,u_x)`$ with $|t|\le\sqrt{1-p}$. On this plane

$$
\langle g,\rho g\rangle
=\frac pM+\left(\frac{Mc-1}{\sqrt{M(M-1)}}\sqrt p+B t\right)^2
$$

for real $t$. An imaginary part cannot help. This identity follows by expanding the two orthogonal components, and holds also at $c=0,1$. Choose the allowed $t$ closest to cancelling the parenthesis. This proves the lower endpoint. Complement the minimizing effect for $1-p$ to attain the upper one. Mixing the effects fills the interval.

**Largest possible shift without fixing $p$.** In the same reduction the maximum absolute difference is the positive eigenvalue of $|v_x\rangle\langle v_x|-\rho$. Write $d=(M-2)(1-c)/(M-1)$. The plane block has diagonal $0,d$ and off-diagonal $\sqrt{c(1-c)}$, while the complement is $-\lambda I$. Thus the sharp bound is

```math
|p_*-p|\le\frac{d+\sqrt{d^2+4c(1-c)}}2 .
```

The positive spectral projection realizes it, with the zero case understood by continuity. These are sharp over unrestricted memory and effects. Particular laboratory tests can obey stronger bounds.

## 5. The two-probe, one-bit memory test of R533

Use the four target bit pairs $00,01,10,11$. The writer receives the pair, may decline before the probe, or sends one bit to a reader. The reader is asked for one of the two bits. Credit 1 for a hit, 0 for a miss and $1/2$ for a decline. For the following **classical** alternatives all information shared in advance, including any randomness, is part of the seed before the writer is told the pair. The seed may be correlated with the incoming controls. The only later channel from the writer is the permitted message and the decline flag. This calculation concerns the two-probe score, not all sixteen cell constraints of the earlier table.

Two different bounds apply depending on which controls might have leaked. In both cases $c$ is measured on their coherent paths before dispatch. If the intervention renews all three bits and keeps the probe hidden until commitment, the usual independent ceiling of $3/4$ applies to the issued controls without any correction.

**A useful inequality.** Suppose a class of strategies, represented by effects $H_x$ for their score, has mean score at most $a$ under uniform independent settings for every seed state. Put $H=\sum_x|x\rangle\langle x|\otimes H_x$. The normalized projection of the incoming vector onto the flat path has success $s_0\le a$ and overlap $\sqrt c$ with the original. If its original score is $s$, Cauchy–Schwarz after splitting by $\sqrt H,\sqrt{I-H}$ yields

$$
\sqrt c\le\sqrt{s s_0}+\sqrt{(1-s)(1-s_0)} .
$$

When $c\ge a$ this implies $s\le(\sqrt{ac}+\sqrt{(1-a)(1-c)})^2$. For example write the two success square roots as cosines of angles in $[0,\pi/2]$ and use the angle difference. At $c=0$ use the trivial upper bound. In a classical model a common seed readout followed by its per-seed strategy gives the required effects by grouping outcomes. All branches are compared using the same readout and response maps.

**Only the input pair at risk.** Keep the probe genuinely independent and uniform. For each seed the two possible messages specify at most two exact answer pairs. If the actual pair is outside this list, the best score is at most $1/2$ including a decline. For membership in the list take $a=1/2$ above, since no list covers more than half of the four inputs. This gives

```math
s\le
\begin{cases}
1 & c<1/2,\\
3/4+\tfrac12\sqrt{c(1-c)} & c\ge1/2 .
\end{cases}
```

To attain equality for $c\ge1/2$, use either list of pairs with a specified first digit, equally often. In each seed sector put a fraction $r=1/2+\sqrt{c(1-c)}$ of the path weight uniformly on the two listed inputs, and the rest uniformly on the other two. Use positive amplitudes. Their squared flat overlap is $(\sqrt{r/2}+\sqrt{(1-r)/2})^2=c$. The writer sends the second bit, so the reader knows the second and guesses the specified first digit. For $c\le1/2$ retain only the two listed inputs with equal weights and choose the relative phase to give the required overlap.

**Both input pair and probe at risk.** Apply the inequality directly to the eight labels (pair, probe) with $a=3/4$. Indeed at most two inputs can be exact at both probes, and the others each score at most half under independent settings. This gives the sharp ceiling

```math
s\le
\begin{cases}
1 & c<3/4,\\
(\sqrt{3c/4}+\sqrt{(1-c)/4})^2 & c\ge3/4 .
\end{cases}
```

To attain it, let the seed specify which one of the two digits the writer sends and a guessed value for the other, uniformly among these four strategies. Each wins on six of eight labels. Each label wins under three of the four strategies. In each seed sector place total weight $s$ uniformly over the winning labels, and $1-s$ over the others, with positive amplitudes. At $c\le3/4$ use only winning labels at equal weights, varying their phases in two equal groups to obtain any such $c$. Both constructions preserve the uniform incoming label marginal. Here the physical correlation is between the coherent setting register and a classical strategy label. The simulated response rule itself needs no quantum message.

The ideal two-probe average in R533 is $29/36$ at full retention. Achieving it by this one-bit mechanism on the incoming controls therefore requires

| Incoming information at risk | Necessary probability $1-c$ of a nonzero log | Attempts with no nonzero log for the 1% bound below |
| --- | ---: | ---: |
| Input pair only | $`(1-\sqrt{77}/9)/2\approx1.2502\%`$ | 367 |
| Input pair and probe | $`(\sqrt{29}-\sqrt{21})^2/144\approx0.4473\%`$ | 1,028 |

These are necessary tests of the proposed mechanism, conditional on the specified access and channel. They do not attribute any advance information to an existing dataset. For equal row retention $r$ and retained mean $29/36$ under uniform input rows the relevant credited score is $1/2+11r/36$, so at or below $9/11$ the mean alone requires no leakage.

## 6. A finite decision rule without independent trials

Fix one of the two designs before collecting data. In trial $i$, condition on the complete past. Let $c_i$ be the conditional probability of a zero log and $s_i$ the corresponding hypothetical credited mean on the incoming controls under the specified one-bit strategy. These refer to that trial's actual commitment boundary. The two score envelopes above are concave in $c$ and constant up to their respective transition, as direct differentiation on the curved portion shows. Thus if the average of the $s_i$ reaches $29/36$, the average of the $c_i$ cannot exceed the corresponding threshold $`c_*`$ in the table.

For the event of all zero logs the product of the indicators divided by their respective conditional probabilities has expectation at most one, defining a factor to be zero when $c_i=0$. On this event and the stated high-score condition, the arithmetic–geometric mean inequality lower bounds the product by $`c_*^{-N}`$ for $N$ trials. The probability of the joint event is at most $`c_*^N`$, giving the listed numbers. This allows dependence through past trials. It does not assert what would happen in a different run in which auditing never took place.

## 7. What has been added and what is assumed

R532 Protected used independent replicas and a protected choice of when to compare. R533 Switch obtained a secret sign by cancelling two histories. R533 Choice bounded the effect of imperfect cancellation from vector differences. The present construction uses one coherent register, a fixed operation on every launch and a declared resource for the reset. The exact guessing and transfer formulas refer to the state immediately before that operation. They leave historical causes and information erased earlier unresolved.

A conventional classical question tape may already have lost all the needed coherence. The test can then be inconclusive about the old question, even if it was completely independent. If the label can leak to a responder after the intervention and before the permitted delivery, a copy can again reveal it perfectly. A controller allowed to replace the agreed operation by a mode-dependent imitation is outside the contract. No score of a closed collection of untrusted devices verifies its own boundary conditions.
