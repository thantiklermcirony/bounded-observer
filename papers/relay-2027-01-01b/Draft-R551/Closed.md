# A laboratory whose record counts the laps

**Daniel John Murray · Bounded Observer R551 · Written mathematics for review**

[Reversible circuit](closed.py) · [Transcript](closed.txt)

A 45-position controller performs the two-station sign comparison of R550, writes the answer to several notebooks and runs the comparison backwards. At the end of the first lap the controller is home. Each reader has the same answer. The laboratory has generally **not** returned to its preparation.

Two facts separate the costs. Keeping one binary answer readable for $H$ laps requires exactly $2H+1$ states per independently updated notebook in the model below. And two laboratories can agree on every route and raw sign probability while having different best chances of returning to the prepared state. The difference comes from correlations with the partners that made the targets maximally mixed.

The construction uses the internal controller of R537. It exhibits a finite reversible whole. It makes no claim about dynamics with unbounded available space.

## 1. Every register in the room

Use two stations, each with controls $A_j,B_j$ on $d$ levels. Products act right to left. The relative operation is
$$
Q_j=(B_jA_j)^\dagger A_jB_j .
$$
We take the calibrated case $Q_1=iI$ throughout the return calculation. The four-level example in section 6 supplies it by changing the order of two given operations. The source of those operations and the reliability of the routing are assumptions.

| Register | Preparation | Dimension |
|---|---|---:|
| Four targets $L_1,R_1,L_2,R_2$ | Each paired with its own sealed partner | $d^4$ |
| Four sealed partners | Each pair in $d^{-1/2}\sum_a \lvert a,a\rangle$ | $d^4$ |
| Two spares $P_1,P_2$ | Both at zero | $d^2$ |
| Branch, two route choices, final flip, travelling control, pointer | Six zero bits | $2^6$ |
| Internal controller | Position zero | $45$ |
| $b\ge1$ independently updated notebooks | All blank | $(2H+1)^b$ |

The full dimension is $45\cdot64\cdot d^{10}(2H+1)^b$. A blank notebook is distinguishable from either answer. The targets are independent and maximally mixed when the partners are ignored. The partners remain inside the closed laboratory and no gate touches them. Call the targets, spares and six bits the **work registers**.

The preparation supplies four entangled pairs, blank registers and a known controller position. The controller specifies a fixed ordered gate list. Ticks count ideal unitary operations, allowing simultaneous and multi-register couplings as specified below. No spatial locality, minimum gate time or thermal preparation cost is asserted.

## 2. The forward calculation takes 22 ticks

1. Apply real Hadamards simultaneously to the first five bits. Denote the resulting branch bit by $h$ with one meaning active, the two route bits by $u_j$ with $s_j=(-1)^{u_j}$, the final flip bit by $v$, and the travelling control by $c$. The pointer stays blank.
2. Use nine ticks at each station in succession. First swap $L,R$ if $c=1$, apply $B$ to $R$, and undo the swap. Then exchange $L$ with the selected wire, apply $A$ at $L$, and undo that exchange. Select $P$ on bypass, $L$ on active $u_j=0$ and $R$ on active $u_j=1$. Finally swap $L,R$ if $c=1$, apply $B$ to $L$, and undo that swap.
3. Apply the real sign change $Z$ on the travelling control if $v=1$, then a Hadamard on the control. These are two ticks. Its computational bit now carries the raw readout $y$.
4. In one reversible Boolean gate add
$$
y\oplus v\oplus\big[h(1\oplus u_1\oplus u_2)\big]
$$
modulo two to the pointer. Zero means success.

Write $F$ for this unitary. All choice bits remain available. The station gates are controlled by their computational values and never mix them during the comparison. A joint read of the choices and the pointer therefore gives the R550 ideal distribution, with fair independent choices. The closed state is still a superposition. This does not demonstrate secrecy against a different circuit allowed to read the choice registers and substitute its own answer.

The operator form of that distribution will matter. Put $n=d^4$, let $J$ embed the $n$-dimensional target space into the work registers by adding blank spares and bits, and write $\tau=\mathrm{Tr}/n$ on the targets. If $\Pi_0,\Pi_1$ project onto the two pointer values, define
$$
E=J^\dagger F^\dagger\Pi_0 FJ,\qquad p=\tau(E).
$$
The probability of success on an arbitrary target state $\rho$ is $\mathrm{Tr}(\rho E)$. The actual preparation gives $p$.

**The operator seen by the targets.** Set $Y=(Q_2-Q_2^\dagger)/(2i)$ and let $Y_L,Y_R$ act on the two targets of the second station. Then
$$
\boxed{\quad E=\tfrac34 I+\tfrac18(Y_L+Y_R),\qquad \tfrac12 I\le E\le I .\quad}
\tag{1}
$$
For an active station the overlap of the two arms, meaning the adjoint of the zero arm times the one arm, is $Q_j$ on $L$ for $s_j=1$ and $Q_j^\dagger$ on $R$ for $s_j=-1$. On bypass both arms agree. The final flip is undone in the score. In the active branch the first station contributes $is_1$, and the sign correction multiplies the overlap by $-s_1s_2$. Taking the Hermitian part gives $Y_L$ or $Y_R$ for the corrected mean sign. Averaging those two equally, converting sign to success probability and mixing equally with certain success on bypass proves (1).

Consequently every active choice of the route and flip bits has success probability $t=(1+\mathrm{Tr}(Y)/d)/2$ on this preparation. The total is $p=(1+t)/2$. This identifies the entire joint distribution of the four choice bits and raw output because the correction is deterministic when those bits are known.

## 3. The same step writes and withdraws the record

For each notebook use a blank $\bot$ and labels $(a,k)$ for answer $a=0,1$ and $1\le k\le H$. For fixed $a$ let $C_a$ cycle
$$
\bot\ \longrightarrow\ (a,1)\ \longrightarrow\ \cdots\
\longrightarrow\ (a,H)\ \longrightarrow\ \bot
$$
and fix the other answer's labels. In a single tick apply $C=\sum_a\Pi_a\otimes C_a^{\otimes b}$. This fans out an orthogonal pointer value. An input superposition produces correlated records.

The 45 gates $G_j$ are the 22 gates of $F$, the copy tick and the 22 inverse gates in reverse order. The fixed step is
$$
T=\sum_{j=0}^{44}|j+1\bmod45\rangle\langle j|\otimes G_j .
$$
Identities on the partners are implicit. At position zero one full lap acts by $F^\dagger C F$, so $l$ laps give $F^\dagger C^l F$. At another clock position the lap operator is a unitary conjugate. Hence
$$
T^{45(H+1)}=I
$$
on the whole space. At returns $1,\ldots,H$ the notebooks all report the same answer with the corresponding lap number. At the next return everything, including the partners and all notebooks, is exactly as prepared. These laps carry **one trial**. Reusing their reports as independent samples would be wrong.

There is also a stationary description. The $45(H+1)$ successive states from launch are orthogonal. Different clock positions are distinguished by the controller. At a fixed position, the blank or lap index of any notebook distinguishes each traversal. Before the copy it reads the preceding count, after the copy the next count modulo $H+1$. The normalized uniform superposition of these snapshots is fixed by $T$. Conditioning on position and count, without resolving the answer, recovers the corresponding snapshot. The controller alone cannot distinguish the laps.

As in R537, a time-independent generator exists. On each spectral subspace of $T$ with eigenvalue $e^{i\theta}$ choose the energy $-\theta$ modulo $2\pi$ in unit tick time. The specified bare register levels may all be degenerate. This Hamiltonian can be nonlocal. The matrix journeys with adjoint and ordinary trace obey the One Law. In the same matrix algebra a prepared reading is $\mathrm{Tr}(P T^j P_{\rm launch} T^{-j})$ for a rank-one launch projector and a reading projector $P$. The prepared state is extra data. The law alone does not choose it or the gate list.

## 4. Why the notebook dimensions are sharp

Suppose each reader starts with a pure blank, distinguishes blank and both answers perfectly, and receives the same local unitary $C_a$ at every visit for answer $a$. No other changing register counts visits for that reader. The requirement is that either answer, when supplied, be readable at the next $H$ returns. For $`0\le i<j\le H`$,
$$
\langle C_a^i\bot,C_a^j\bot\rangle
=\langle\bot,C_a^{j-i}\bot\rangle=0.
$$
The $H$ occupied vectors for each answer are orthogonal to those for the other answer. Hence each reader needs at least $1+2H$ states even if nobody asks for the age of the record. The cycle above attains equality. The age becomes distinguishable because the same reversible operation keeps a valid answer away from the blank.

**If the notebooks can interact**, the cost changes. Suppose $b$ notebooks each have dimension $m\ge3$, each must still read blank and both answers locally, and the fixed update for an answer may now be any joint unitary on the notebooks. The sharp number of guaranteed occupied returns is
$$
\boxed{\quad
H_{\max}=\left\lfloor\frac{m-1}{2}\right\rfloor^{\lceil b/2\rceil}
\left\lceil\frac{m-1}{2}\right\rceil^{\lfloor b/2\rfloor}.
\quad}
$$
Indeed let $s_i,t_i$ be the local dimensions for the two answers, with $s_i+t_i\le m-1$. Perfect local readability puts the joint state for either answer in the tensor product of its local subspaces. The same orthogonality argument gives $H\le\min(\prod_i s_i,\prod_i t_i)$. Call the side with smaller total dimension the first side. Its total is at most $\lfloor b(m-1)/2\rfloor$. Its product is maximized by splitting that total as evenly as possible, since moving a unit from a larger entry to one smaller by at least two increases the product. This gives the displayed bound. Take those balanced dimensions and fill the remaining space on the other side. Its product is at least as large. For each answer cycle the joint blank through that many distinct joint basis states in the corresponding subspace. Every notebook can read the answer, although the age may now require the readers to compare notes.

For example, two five-state notebooks with separate updates guarantee two occupied laps. A joint update can guarantee four. These limits assume a fixed repeated update without a hidden changing counter. A device allowed to wait for a separate timer signal must count that timer as another resource.

## 5. What can return while the record remains?

At a valid return the controller is back at zero. The full state is orthogonal to launch because even one notebook distinguishes valid from blank. Ask instead for the probability of restoring the **work registers together with their original entanglement with the sealed partners**, excluding the retained records from the test. The partners cannot be used by the recovery.

Let $|\Phi\rangle=n^{-1/2}\sum_j |j,j\rangle$ be the target-partner preparation. Write
$$
V_a=F^\dagger\Pi_a FJ,\qquad E_0=E,\quad E_1=I-E .
$$
The state at any occupied return, suppressing the fixed clock label, is
$$
\sum_{a=0}^1 (V_a\otimes I)|\Phi\rangle\otimes|(a,k)\rangle^{\otimes b}.
$$
Here $V_a^\dagger V_c=\mathbf1_{a=c} E_a$ and $J^\dagger V_a=E_a$. Allow a unitary $U$ on work alone. Test the projector onto $(J\otimes I)|\Phi\rangle$ on work and partners. Its success probability is
$$
R(U)=\sum_a|\tau(J^\dagger U V_a)|^2 .
$$
This follows by expanding the maximally entangled vector, the same trace identity used for [entanglement fidelity](https://arxiv.org/abs/quant-ph/9604023). Ordinary reversal already included in the lap gives $R(I)=p^2+(1-p)^2$.

**Sharp recovery with the partners sealed.**

```math
\boxed{\quad R_*=\max_U R(U)=\big(\tau\sqrt E\big)^2\le p.\quad}
\tag{2}
```

For a complex unit vector $c$ of length two, put $W=\sum_a c_a V_a$. Maximizing $|\tau(J^\dagger U W)|$ over $U$ gives $\tau\sqrt{W^\dagger W}$. Indeed the trace norm bounds the expression, and a unitary sending the left singular vectors of $W$ to the images under $J$ of its right singular vectors attains it. Maximizing also over $c$ gives $\max_U\sqrt{R(U)}$ by Euclidean duality. Orthogonality gives $W^\dagger W=\sum_a|c_a|^2 E_a$. Since $E\ge I-E$, each eigenvalue is largest at $c=(1,0)$. This proves (2). Cauchy–Schwarz gives equality with $p$ exactly when $E=pI$.

If the partners may be used in the redesign, the two orthogonal branch vectors of squared lengths $p,1-p$ give best pure return $p$ as in R537. Equation (2) shows precisely what sealing the partners can cost. A fixed optimizing $U$ and its inverse can also be inserted as two extra ticks following the original inverse sequence. The return test in that 47-position version is at the intervening position, on work and partners only. The lap operator is unchanged. This variant assumes the additional recovery gate is available.

## 6. The same sign data can hide different recovery costs

Let $Y_1,Y_2$ now denote independent uniform draws from the eigenvalues of $Y$ in (1), including multiplicities. Then

```math
\sqrt{R_*}=\mathbb E\sqrt{\tfrac34+(Y_1+Y_2)/8},\qquad
\mathbb E Y_i=2t-1,\qquad t=2p-1 .
```

For fixed mean, a concave function on $[-1,1]$ is bounded below in expectation by the chord joining its two endpoints. Apply this to the first variable and then the second, using independence. Together with (2) this gives the sharp bounds

```math
\boxed{\quad
\left(\frac{(1-t)^2}{\sqrt2}
+\sqrt3\,t(1-t)+t^2\right)^2
\le R_*\le p .
\quad}
\tag{3}
```

The lower value uses only eigenvalues $-1,+1$ of $Y$, with proportion $t$ positive. The upper uses $Y=(2t-1)I$. Both can occur at a common dimension for every rational $t$. Take $d$ four times its denominator. For the lower example give $Q_2$ eigenvalues $i,-i$ in the desired proportions. For the upper take repeated pairs $e^{i\theta},e^{i(\pi-\theta)}$ with $\sin\theta=2t-1$. Both diagonal lists have determinant one. To realize any such list $q_j$, let $B$ be the cyclic shift and $A$ diagonal with $A_0=1$, $A_{j+1}=q_j A_j$ cyclically. Then $(BA)^\dagger AB$ has diagonal $q_j$. The first station can likewise realize $iI$ at this dimension.

**A four-level example.** Use the forward cyclic shift at both stations and $A_1=\mathrm{diag}(1,i,-1,-i)$. The following second stations agree on the complete distribution of the routing choices, flip and raw sign in this experiment.

| Second $A$ | Second $Q$ | Success | Plain return | Best sealed return |
|---|---|---:|---:|---:|
| $I$ | $I$ | $3/4$ | $5/8$ | $0.7500000000$ |
| $\mathrm{diag}(1,i,-1,i)$ | $\mathrm{diag}(i,i,-i,-i)$ | $3/4$ | $5/8$ | $0.7392378075$ |

In the first case $E$ is constant. In the second its values $1/2,3/4,1$ have proportions $1/4,1/2,1/4$. The score determines the mean of this operator. Recovery also depends on its spread.

**Keeping the whole audit trail.** Instead of copying just the corrected answer, copy all four choice bits and the raw sign into orthogonal records. Each of the resulting effects on the targets is at most $I/16$, since every choice string has probability $1/16$ on every target input. A bypass choice with its certain raw sign attains $I/16$. The same trace-norm argument now maximizes over all record labels and gives exactly $`R_*=1/16`$. The local notebook must have room for those labels. One simple construction reserves $1+32H$ states per reader. Multiple exact copies of an already recorded label do not change the return formula. Keeping more information in the label does.

## 7. What the checks cover

The [Python replay](closed.py) uses sparse amplitudes in each of the 256 sealed input sectors for each four-level example and for an aligned control. It implements all 45 ticks per lap, with two seven-state notebooks retaining three occupied returns. It checks equality of the readers, exact withdrawal after 180 ticks, the full route distributions, the effect spectra and an explicit reflection attaining (2). The nominal dimension is 147,975,045,120, so the program does not build the dense matrix. The branch calculations exploit the fact that these particular forward circuits permute the target labels independently of the control path, multiplying by phases. It also checks the joint capacity formula on 30 small sets of dimensions.

The calculation assumes no uncontrolled observation during a cycle. An outside copy of the record, a retained random seed or an extra timing wire changes the system to be returned. The simultaneous read probabilities describe possible readings at the stated positions. An intervention that actually leaves an additional trace must include its reader in the dynamics.

The reversible sequence follows [Bennett's computation, copying and reversal](https://doi.org/10.1147/rd.176.0525). For the conditional history viewpoint see [Giovannetti, Lloyd and Maccone](https://arxiv.org/abs/1504.04215). R537 gives the earlier eight-position source and reader. R550 supplies the two-station protocol. The present example asks what can remain readable when the controller, preparation and observers are counted in the same finite dynamics.

*AI-assisted written mathematics and synthetic calculations. Independent review and physical validation remain open.*
