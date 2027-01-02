# How much of a prediction fits inside a closed reader?

**Written argument and finite checks** · [Python](budget.py) · [Results](budget.txt)

An observer can keep one answer while letting go of the evidence behind it. Those choices have different exact costs. For the three-copy test of R562 there is even a reversible way to approach the best possible binary prediction using one partly polarized bit, a fixed mixed workspace and many operations. It requires much stronger access to the experiment than the original home measurement.

## 1. The budget for a record

Let H be a classical fact which will still be there to check later. Keep its label and each old classical record A unchanged. Require this on every input in each label sector. Take all remaining degrees of freedom, including clocks, targets and auxiliaries, as a D-dimensional workspace. Conditional on A, it initially has the same state $\sigma$ for every H. The label can affect the dynamics. Only the workspace and A may be used to read the new prediction. Without some access to information about H, storage capacity alone gives no predictive power.

Assume unital trace-preserving quantum dynamics on the joint system. No fresh inputs or resets. Restricting to one sector gives unital dynamics on the workspace. Indeed the images of the sector identities have disjoint supports within their own sectors and sum to the identity. Thus each is its own sector identity. This protection condition matters. Purity in an old register that is allowed to change would have to be counted.

Fix A, with conditional probabilities $p_h$ for H. Write the eigenvalues of $\sigma$ in decreasing order as $\lambda_j$. **The highest probability of correctly reading H, allowing arbitrary controlled reversible encodings, is the sum of the D largest numbers in the list**

```math
       \{p_h\lambda_j : h=1,\ldots,m,\ j=1,\ldots,D\}.
```

For any allowed unital encoding $\Phi_h$ and readout effects $M_h$ summing to the identity, put $`e_{hj}=\langle j|\Phi_h^*(M_h)|j\rangle`$ in the eigenbasis of $\sigma$. Each number lies in $[0,1]$, and their sum is $\sum_h\mathrm{tr}(M_h)=D$. Success is $\sum_{hj}p_h\lambda_j e_{hj}$. Allocating this weight to the largest terms proves the bound. To attain it, take as many orthogonal output positions for each label as its number of selected terms. For each h, permute the chosen eigenvectors into its positions and extend to a unitary. Read the positions with a fixed projective measurement. All output states can be diagonal in that basis. Average over A when the old record is available to encoder and reader. Restricted physical couplings may do worse.

For m equally likely labels and $D=mb+\ell$ with $`0\le\ell<m`$, the sum is $\sum_{j\le b}\lambda_j+(\ell/m)\lambda_{b+1}$, taking missing entries as zero. Zero error with all labels possible needs and suffices that $`m\,\mathrm{rank}(\sigma)\le D`$. The weaker entropy condition for error e and $m\ge2$, with logs in bits, is

$$
 \log D-S(\sigma)\ \ge\ \log m-h_2(e)-e\log(m-1).
$$

To see this, compare the distributions $\lambda_j/m$ and $1/(mD)$ on pairs $(h,j)$. Their relative entropy is the left side. The binary test with acceptance probabilities $e_{hj}$ has acceptance $1-e$ versus $1/m$. The log-sum inequality gives the result. A maximally mixed workspace cannot improve on the prior, whatever its size. Individually mixed registers with correlations need a joint budget.

**Where the resource goes.** Let $J(\rho)=\log D-S(\rho)$, $\tau_h=\Phi_h(\sigma)$ and $\bar\tau=\sum_h p_h\tau_h$. Even for unequal priors the new mutual information with the workspace W satisfies

$$
   I(H:W)+J(\bar\tau)=\sum_h p_h J(\tau_h)\le J(\sigma).
$$

The identity follows by expanding the entropy of a classical label with quantum conditional states. For the inequality, the output eigenvalues in each sector are a doubly stochastic mixture of the input eigenvalues. The matrix entries are overlaps of the output eigenprojectors of rank one with the images of input eigenprojectors of rank one. Unitality and trace preservation give the two unit sums. Concavity of entropy finishes the proof. Reversible sectors attain equality. Restoring the entire workspace marginal exactly to its starting state leaves no information in it about H. Reversing a computation can reclaim the bias, at the price of losing the answer unless another system carries it.

## 2. Three tasks that are easy to confuse

* **Keep the transcript.** To copy N independent qubit departure outcomes of R562 while their original labels survive, the probabilities per letter are $1/2,1/4,1/4$ by the three cycle eigenspace dimensions $4,2,2$. With k pure bits and the rest maximally mixed the optimum is the mass of the $2^k$ likeliest strings, capped at one. Four trits fit with success $119/128$ in six clean bits. Certainty needs seven. In general certainty needs $\lceil N\log_2 3\rceil$. This prices a second, independently readable archive of retained source labels. It does not price every possible detector.
* **Keep one answer.** For a fair binary H, a pointer $(I+rZ)/2$, $0\le r\le1$, and otherwise maximally mixed workspace, success is at most $(1+r)/2$. A label-controlled flip reaches it. Adding an arbitrarily long mixed tape never improves the bound.
* **Keep many copies.** Require K designated binary slots all to show the same correct H. The successful subspace for either label has rank $D/2^K$. The same weight argument bounds success by the sum of that many largest eigenvalues, attained by permutations. With one pure bit and everything else mixed this is $2^{1-K}$. Reading one slot repeatedly and producing K independent physical copies are different tasks.

## 3. Can the apparatus learn the answer without being handed the label?

Suppose H selects one of two known distinct third moments $p_0>p_1$ of the R562 test. Access is through a reversible interaction $W_h$ and its inverse. A single channel is
$`F_h(X)=\mathrm{tr}_R[W_h(X\otimes I_R/d_R)W_h^\dagger]`$.
This includes finite uniform random-unitary doors. A packet consists of three carriers and three independent route registers, dimension $d=(qd_R)^3$. Let C cycle the carriers only and $U_h=W_h^{\otimes3}$. Then

$$
 Q_h=U_h^\dagger C U_h C,\qquad
 \mathrm{tr}(Q_h)/d=q^{-3}\mathrm{tr}[C F_h^{\otimes3}(C)]=p_h .
$$

The first equality for the trace follows by cyclicity and tracing out the routes. The last is the real partial-transpose moment in R562. Both cycles have the same orientation.

With pointer first, set $D_Q=\mathrm{diag}(Q_h,I)$ and $G=D_Q(X\otimes I)D_Q^\dagger$ where X is Pauli X. A controlled C, unconditional U, controlled C, unconditional inverse U implement $D_Q$ in that time order. Thus $e^{i\delta G}$ uses two forward and two reverse triple calls and a pointer rotation. There is no direct gate conditioned on the unknown answer.

Choose a finite list of packet unitaries $V_j$ whose conjugation average sends every matrix B to $\mathrm{tr}(B)I/d$. The $d^2$ cyclic shifts times diagonal phase powers suffice, since phases kill off-diagonals and shifts average the diagonal. Put $G_j=(I\otimes V_j)G(I\otimes V_j^\dagger)$. Their mean is $p_h X\otimes I$ from the off-diagonal blocks of G. For list length L, use a maximally mixed L-position clock. At each tick apply

```math
    e^{-i\delta p_0 X}\, e^{i\delta G_j}
```

at clock position j, then advance j cyclically. This is one repeated unitary on a finite system. The packet is reused throughout. Every starting phase sees the same mean over a period.

Take $T=\pi/[2(p_0-p_1)]$, R whole periods and $\delta=T/(LR)$. For any starting phase the product differs in operator norm from $e^{iT(p_h-p_0)X}\otimes I$ by at most

$$
            \epsilon=(1+|p_0|)^2 T^2/R .
$$

Indeed in one period compare the product and the exponential of the summed generators as functions of the step angle. Both have the same value and derivative at zero. For each, the second derivative has norm bounded by the square of the sum of the generator norms by the product rule and unitarity. Taylor's integral remainder bounds the difference by $\delta^2 L^2(1+|p_0|)^2$. Telescope over R periods. The clock returns to its starting position.

The ideal rotation holds or flips the pointer. For a pure initial zero the wrong component has amplitude norm at most $\epsilon$ for every packet input, hence error at most $\min(1,\epsilon^2)$. With pointer bias r and all other systems mixed, the fully mixed component remains exactly invariant. Thus for **each** hypothesis, at the specified read time,

$$
 P_{\rm correct}\ \ge\ (1+r)/2-r\min(1,\epsilon^2).
$$

This approaches the optimal fair-prior bound at fixed dimension. The family uses more time and finer control as accuracy increases. The operation depends on R, the promised gap and calibration. It makes one answer available in a fixed pointer basis. It supplies neither a permanent latch nor a free second copy. A timed read is assumed. Counting the clock phase as mixed does not derive a time standard.

## 4. Test and limits

The script compares the exact spectral formula with all projective rank allocations in 288 small cases. For identity versus uniform Pauli it simulates the reversible product in route blocks. The packet has 512 dimensions. The 4096 controls combine 64 carrier Paulis with 64 shifts of the classical route labels. Route shifts suffice because Q is block diagonal in those labels. Each period uses 49,152 elementary forward or reverse interactions. At eight periods the lower of the two observed pure-pointer success rates over five starting phases exceeds 0.99997. The uniform proof bound at eight periods is still trivial. Rounded numerical values near one do not prove zero error.

The protocol can revisit the same packet because it can undo the microscopic interaction and manipulate **all** route registers. A one-way excursion channel, an inaccessible environment or a first return of unbounded duration does not grant this resource. With a single shared random Pauli the three-copy score still falsely reports $1/4$ instead of $1/16$. An exact score reader can faithfully read the wrong experiment. No uniform runtime follows when the promised gap tends to zero.

The result separates three issues for a bounded observer. Reversible control can convert existing bias into a prediction. It cannot generate that bias from a jointly uniform workspace under the stated protection rules. The origin of special initial states, stable recording dynamics, and physically accessible controls are additional questions.

### Precedents

The mixed workspace and one clean qubit have a long history in [Knill and Laflamme](https://arxiv.org/abs/quant-ph/9802037) and [Fujii et al.](https://arxiv.org/abs/1509.07276). Group averaging is standard in [dynamical decoupling](https://arxiv.org/abs/quant-ph/9809071). See also [Gour et al. on informational nonequilibrium](https://arxiv.org/abs/1309.6586) and [Guryanova, Friis and Huber on measurement costs](https://arxiv.org/abs/1805.11899). This argument counts initial state resources under ideal unitaries. It assigns no work or energy price to constructing the couplings. No priority claim is made.
