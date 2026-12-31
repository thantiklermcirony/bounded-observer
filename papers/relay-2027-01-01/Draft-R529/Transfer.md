# One shared word from separate questions

**Bounded Observer R529 · Stronger finite-error deduction for review**  
[Calculation](transfer.py) · [Transcript](transfer.txt)

If seven separated readers can each answer a question consistently by itself, could asking the questions in sequence erase most of that consistency? Separate locations with fixed local measurements suffice. In a fixed order, the probability that any two reported words differ is bounded by a constant times the **sum** of the single-question errors. The argument also permits an observable test of how much information is in the word.

## 1. Contract

Use one joint finite quantum state before independent questions, fixed local responses to local inputs, no communication during the attempt and no discarded trials. Probabilities below are population values. Include every local controller, accessible tag, old memory and correlated resource. All observations on the same question label at the same site must use the same effects across test contexts. An experiment assigning different additional labels must keep the relevant context hidden from that site. The isometric dilation of each binary effect to a projection can use a common enlarged local space with fixed pure ancilla. It preserves all single-round probabilities across sites. A purification of the original state is denoted by $\psi$.

For question $i$ use a binary projective readout at each laboratory. Estimate or bound the probability $\epsilon_i$ that these readouts would fail to agree on the original state if this question alone were asked everywhere. The reference measurement and six optimal predictors of the seven-laboratory argument supply such readouts even though the predictors need not be implemented to estimate the bound. The sequential readout constructed here uses the projection update on enlarged local spaces. It need not reproduce destructive implementations of the original instruments. It establishes existence, without guaranteeing that a user can construct the readout from measured frequencies alone.

## 2. Two elementary inequalities

For a finite sequence of projections $G_i$ on the whole space, put $\psi_0=\psi$, $\psi_i=G_i\psi_{i-1}$ and $u_i=\psi_{i-1}-\psi_i$. Write $`L=1-\|\psi_m\|^2`$. Orthogonality gives $`L=\sum_i\|u_i\|^2`$ and

```math
L\le 2\Re\langle\psi,\psi-\psi_m\rangle
=2\sum_i\Re\langle(I-G_i)\psi,u_i\rangle
\le2\sqrt{L\sum_i\|(I-G_i)\psi\|^2}.
```

Thus $`L\le4\sum_i\|(I-G_i)\psi\|^2`$. This is [Gao's quantum union bound](https://arxiv.org/abs/1410.5688), also given in [a short proof](https://arxiv.org/abs/2103.07827).

Next let $K_{i,+},K_{i,-}$ be two orthogonal projections summing to identity at each step. Put $K_x=K_{m,x_m}\cdots K_{1,x_1}$ for a sign word $x$. Then $`\sum_x K_xK_x^*=I`$ by summing from the earliest index outwards. The block row with entries $K_x$ is a contraction, hence for arbitrary vectors $v_x$,

```math
\left\|\sum_x K_xv_x\right\|^2\le \sum_x\|v_x\|^2.
```

For example, take the inner product with a unit vector and use Cauchy–Schwarz together with $`\sum_x\|K_x^*v\|^2=\|v\|^2`$. No measurements at different steps need commute.

## 3. Agreement is stable in a common order

Suppose $k\ge3$ laboratories. Have every laboratory run its local sequence in order $1,\ldots,m$. Write $G_i$ for the projection onto equal signs across all $k$ sites at step $i$. Reserve one site $c$ and consider the marginal protocol in which the remaining $k-1$ sites run their sequences. Ignoring all outcomes at $c$ gives exactly this law. Let $K_{i,s}$ be the sign projections at $c$, and $L_{i,s}$ the product of the same-sign projections over the other sites. Define $L_x=L_{m,x_m}\cdots L_{1,x_1}$. The probability that all these $k-1$ words are equal is

```math
\sum_x\|L_x\psi\|^2
\ \ge\ \left\|\sum_x K_x L_x\psi\right\|^2
=\|G_m\cdots G_1\psi\|^2
\ \ge\ 1-4\sum_i\epsilon_i.
```

The equality expands $G_i=\sum_s K_{i,s}L_{i,s}$ using commutation only between different sites. This step keeps separate the actual probability of matching classical transcripts and the probability of surviving a sequence of coarse agreement projections. A direct identification of the two could give a false proof.

If the full $k$ words disagree, deleting one site can restore agreement for at most one choice of deleted site. Sum the disagreement bounds over choices of $c$ to obtain

$$
\boxed{\displaystyle
\Pr[\text{any words differ}]\le
\min\left(1,\frac{4k}{k-1}\sum_i\epsilon_i\right).}
$$

For $k=7$, if each individual prediction of the reference at question $i$ has error at most $E_i$, then $\epsilon_i\le6E_i$, giving $28\sum_i E_i$. One can do better with the six individual score bounds. If their errors are $e_{ji}$, the mean of their squares is at most $C_i^2\Delta_i$ by averaging over the three laboratories on each side. Thus $\epsilon_i\le\sum_j e_{ji}\le6 C_i\sqrt{\Delta_i}$. One can take $\epsilon_i\le6\min(b_i,1-b_i,C_i\sqrt{\Delta_i})$ for optimal predictors, where $b_i$ is the probability of answer one, $\Delta_i=4(1-b_i)+3\sqrt3 b_i-Y_i$ is the score deficit and $C_i^2=[b_i g/2+2\sqrt3(1-b_i)]/g^2$ for $g=2-\sqrt3$. Here $Y_i$ uses the original all-pairs versus matched-pairs scoring rule and the score bounds require that experiment's full access contract.

**Faithfulness to isolated questions.** In the same calculation with a reserve site, allow an arbitrary nonempty subset of the remaining sites to answer at each step, with at least one answering all steps. Replace $L_{i,s}$ by the product over just the selected sites. Each new failure probability is at most $\epsilon_i$. Therefore the law of the full word restricted to any selection of indices differs by at most $4\sum_i\epsilon_i$ in total variation from the distribution obtained by asking those indices once each at distinct other sites, provided one site remains in reserve. This follows by coupling under that schedule. For one marginal, include a reserve site, the full-word reader and a single isolated reader at index $i$. If the full word is read at the reference itself, comparing its marginal with its own isolated question costs at most the additional original mismatch of that isolated reader with the reference. This matters because agreement alone could otherwise be achieved by always printing the same answer.

**Why a third location matters.** A single Bell pair permits exact agreement on X or Z measured alone. Sequential X followed by Z gives disagreement on the second bit with probability one half. The deletion argument needs at least three sites. For small total error the dependence on the number of questions can genuinely be linear. Give each question its own independent fair classical bit shared across all sites and flip one site's copy with independent probability $\epsilon$. The full failure is $1-(1-\epsilon)^m$, asymptotic to $m\epsilon$ when $m\epsilon$ tends to zero.

## 4. How many different words? An observable parity test

The reference's ordered readout defines a distribution of a sign word $X$ of length $m$. It is the same readout for every test below. The other six readers can be assessed for agreement with this word as above. We now give a way to certify information in $X$ by extra correlations on the original, unmeasured state. The test involves the reference $A$ and two distinct partners $B,C$. They can be among the six. Their extra binary questions need not be the optimal prediction measurements. No factorization of the shared memory or prior independence of the bits is assumed.

Fix a binary mask $u$. The target sign is $\chi_u(x)=\prod_{i:u_i=1}x_i$. Build a sequence of signs $T_0,\dots,T_m$ at the partners with $T_m=I$ and $T_0$ the desired parity reply. Start with $T_0$ on $B$. For each selected position $u_i=1$ switch sites for $T_i$ relative to $T_{i-1}$, except that after the final selection use $T_i=I$. For an omitted position let $T_i=T_{i-1}$ and use a separate sign $H_i$ at the other partner, commuting with the retained sign. The all-zero mask uses $T_i=I$ throughout. The labels stand for assigned local questions. No intrinsic algebra of those signs is assumed beyond cross-site commutation. A repeated label, in particular a suffix reply used in adjacent tests, must be indistinguishable locally across its occurrences.

Set $D_i=T_{i-1}T_i$ for selected positions and $D_i=H_i$ otherwise. These are sign observables on the partners. On fresh copies estimate the failure probability $\delta_{ui}=\Pr[A_i\ne D_i]$ for each needed step, with the reference receiving only its original index $i$. Each check asks at most one question of each site. These are additional data, not consequences of the previous scores.

**Claim.** If the reference runs its entire local sequence while $B$ answers only $T_0$,

$$
\Pr[\chi_u(X)\ne T_0]\le 4\sum_i\delta_{ui}.
$$

**Proof.** Let $K_{i,s}=(I+sD_i)/2$ for signs $s$, and let $L_{i,s}$ be the reference projector for sign $s$. As before use ordered products $K_x,L_x$. The agreement projections $G_i=\sum_s K_{i,s} L_{i,s}$ fail with probabilities $\delta_{ui}$. Crucially,

$$
T_i K_{i,s}=s^{u_i} K_{i,s}T_{i-1}.
$$

For selected positions this uses commutation of the two adjacent signs, their squares being identity, and $D_iK_{i,s}=s K_{i,s}$. For omitted positions it uses the construction of $H_i$. Telescoping through the ordered product gives $K_x=\chi_u(x) K_x T_0$. Thus with $Q_s=(I+sT_0)/2$,

```math
1-4\sum_i\delta_{ui}
\ \le\ \left\|\sum_x K_x L_x\psi\right\|^2
=\left\|\sum_x K_x Q_{\chi_u(x)} L_x\psi\right\|^2
\le\sum_x\|Q_{\chi_u(x)} L_x\psi\|^2.
```

The last expression is exactly the probability of a correct parity prediction. Every mask uses the very same ordered reference word. No joint measurement of two parity labels at a single partner has been invoked. The test has related aims to [quantum linearity testing](https://arxiv.org/abs/1610.03574), but the construction here uses explicitly ordered suffix constraints and estimates a particular word distribution. No priority claim is made.

## 5. Certifying information and dimension

Let $p_x=\Pr[X=x]$, $M_u=\langle T_0\rangle$ for the mask, and $d_u=4\sum_i\delta_{ui}$. Put $\beta_u=\mathbb E\chi_u(X)$. Then $|\beta_u-M_u|\le2d_u$ by the preceding success estimate. For the all-zero mask set $M_0=1,d_0=0$ directly. Hence

$$
\mathcal P=\sum_x p_x^2
=2^{-m}\sum_u\beta_u^2
\le 2^{-m}\sum_u \min(1,|M_u|+2d_u)^2 .
$$

The equality follows by averaging $\chi_u(x)\chi_u(y)$ over uniform masks, which gives one for identical words and zero otherwise. In particular perfect consistency and balanced answers on every nontrivial mask force the uniform distribution on all $2^m$ words. Two or more individually fair bits copied from one common coin fail the balanced parity requirement on every two-bit mask with correct consistency. Combined with exact saturation of both six-site scores at each index, the exact uniform case now supplies the history law needed by the six-site archive theorem. Measuring the commuting reference questions on its support gives the joint classical word. Ignoring every reference outcome except $i$ preserves the six-site ensemble conditional on bit $i$.

For a version using randomly sampled masks, let $C=\mathbb E_u M_u^2$ and $\bar\delta=\mathbb E_{u,i}\delta_{ui}$ for independent uniform choices, counting zero mask errors as zero. Since $|\beta_u^2-M_u^2|\le4d_u$,

$$
\mathcal P\le \min(1,C+16m\bar\delta).
$$

The product of two answers to the same random mask on independently prepared copies estimates $C$. Using a second correlated device on the same trial does not estimate this quantity in general. Inference from samples needs either a stable independent-copy model and statistical tolerances or a separate analysis of drift. Small collision probabilities can be costly to resolve. These are population bounds, and the methods do not prove that all masks can be tested accurately at low cost.

Let $P$ be any upper bound on $\mathcal P$. Shannon entropy is at least $-\log_2 P$ by Jensen, and the most probable word has probability at most $\sqrt P$. Let $X'$ be the word decoded at another site, with disagreement probability at most $q\in[0,1]$. Then the local Hilbert dimensions before adding independent ancillary systems satisfy

$$
d_{\rm partner}\ge(1-q)^2/P,\qquad d_{\rm reference}\ge(1-q)^3/P.
$$

To prove this, put $r_x=\Pr[X=X'=x]$. If $N_x$ is the partner's induced measurement effect on its original input, $`r_x\le p_x\|N_x\|_\infty`$. By Cauchy–Schwarz, $`\sum_x r_x\le\sqrt{P\sum_x\|N_x\|_\infty^2}\le\sqrt{P d_{\rm partner}}`$. In the other direction, with law $`p'_x`$ and reference effect $F_x$, $`r_x\le p'_x\|F_x\|_\infty`$ gives $\sum_x\sqrt{r_x}\le\sqrt{d_{\rm reference}}$. Hölder gives $(\sum r_x)^3\le(\sum r_x^2)(\sum\sqrt{r_x})^2\le P d_{\rm reference}$. If the reference word is exactly uniform, $r_x\le2^{-m}$ instead gives $d_{\rm reference}\ge2^m(1-q)^2$.

These checks describe a shared set of records under a quantum model. They say nothing by themselves about which physical process wrote the records, which event each label denotes, or whether a reader has subjective experience.

## 6. How sharp is the sequential estimate?

Take one site initially in $|0\rangle$. For its $m$ successive questions let the positive lines be real qubit vectors tilted alternately by $\theta$ and $-\theta$ from $|0\rangle$. All other sites always answer positive. On the original state each question has all-site failure $\epsilon=\sin^2\theta$. In the sequence the probability of any mismatch is exactly

$$
1-\cos^2\theta\cos^{2(m-1)}(2\theta).
$$

Divide by $m\epsilon$ and send $\theta$ to zero at fixed $m$. The ratio tends to $4-3/m$. Thus no constant below four works uniformly for these prescribed readouts. For $k=7$ the estimate of section 3 gives $14/3$ times the sum of all-site failures. The residual gap is open. This example concerns fidelity of a prescribed sequence. It need not obstruct some other readout selected for a special source.

## 7. The same method tests a more general summary

The suffix construction works for a deterministic finite-state computation of a summary of the word, evaluated from right to left. Choose a fixed terminal state $t_m$ and transitions $t_{i-1}=f_{i,s}(t_i)$ on reading sign $s$ at position $i$. Require $f_{i,+}(y)\ne f_{i,-}(y)$ at every state $y$. The two partners alternate, answering a finite symbol $t_i$ on the appropriate question. Use projective symbol measurements, dilated locally if necessary. The terminal symbol is fixed by design. On each isolated step test that the three answers satisfy this transition. No extra degree of freedom is observed at a single site.

Write $Q_{i,y}$ for the partner's projection on reply $y$ at position $i$, with the terminal projections $I$ at the prescribed state and zero elsewhere. Define

$$
K_{i,s}=\sum_y Q_{i,y}Q_{i-1,f_{i,s}(y)} .
$$

Each pair of adjacent questions acts on different sites. The two $K_{i,s}$ are orthogonal projections with sum at most identity. The block-row contraction of section 2 still holds by the same induction with inequality in place of equality. For a fixed word $x$ use

$$
Q_{i,y}K_{i,x_i}=Q_{i,y}K_{i,x_i}Q_{i-1,f_{i,x_i}(y)}
$$

to propagate the terminal value through the ordered product, obtaining $K_x=K_xQ_{0,t_0(x)}$. Section 4 now proves that the reply to the initial question agrees with the deterministic summary of the reference's sequential word with probability at least one minus four times the sum of step failures. Injectivity of each transition in its state argument is unnecessary. If a transition ignores a bit, an additional site can provide a matching sign. Include that agreement in the tested event and multiply each $K_{i,s}$ at this step by the additional sign projector. The two products are then orthogonal and the propagation proof remains valid.

[Five Lean components](Transfer.lean) cover the scalar projection-loss estimate, the dual norm inequality in scalar form, deletion counting, a monoid telescope and squared bias. The operator constructions and their application to sequential probabilities remain paper proofs. The checks use synthetic data and provide no experimental confirmation.
