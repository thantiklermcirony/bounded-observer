# When can an observer stop learning a finite device?

**Daniel John Murray · Bounded Observer · R347 · Research draft · 28 December 2026**

## 1. A stopping rule without a size estimate

A physicist repeatedly sends signals through a sealed device. The signals come back. Whatever coordinates their behaviour stays inside. When has the physicist learned every prediction available through that port? Long agreement with a fitted model can be misleading. There is a stronger test if the device is finite, the same joint unitary acts at each use, and every hidden direction has positive initial weight.

**Theorem 1.** Let $r_n$ be the rank of the complete coherent record after $n$ uses, with $r_0=1$. Find the first $m$ with $r_m=r_{m+1}$. The rank stays there. Exact records through $2m+1$ uses determine all subsequent probabilities, even for adaptive experiments. No upper bound on the hidden dimension is needed in advance. If that dimension is $d$, then $m\le d^2-1$.

The qualification about positive weight applies to rival devices too. The test requires experiments on repeated preparations of the same initial state. The number of uses is a bound on the depth of each experiment. Estimating exact ranks from finitely many trials is a different problem.

**Theorem 2.** The same data identify a finite matrix algebra with simple block sizes $q_\lambda$. The least total persistent dimension is $\sum_\lambda q_\lambda$. With free classical memory the least quantum dimension is $\max_\lambda q_\lambda$. A purely classical memory suffices precisely when every block is scalar. For the whole normalized trace we give a third, arithmetic minimum.

**What this settles.** Under these hypotheses one can distinguish a hidden influence that must carry quantum information from one that can be replaced by a list of ordinary choices drawn at the start. Even complete agreement about future observations can leave the size and mechanism of the actual device undetermined. That distinction is central to a theory built from what an observer inside a system can recover.

**Evidence.** Sections 2 to 6 give the argument. Section 7 tests its limits. Section 8 connects it to a four-probe design and prior work. The accompanying Lean files check selected lemmas. The complete theorems are paper proofs for review. The calculations are simulations.

## 2. What a complete record contains

Let $U$ act on a signal of dimension $s$ and a hidden system of dimension $d$. The initial hidden density matrix $\rho$ is independent of the tester. No fresh environment enters and no extra channel crosses between uses. Write $a=(y,x)$ for a signal output and input. For a chronological string $w=a_1\cdots a_n$ put

$$
A_a=\langle y|U|x\rangle,\qquad K_w=A_{a_n}\cdots A_{a_1},\qquad K_{\emptyset}=I.
$$

At each use send in half of a fresh maximally entangled pair and keep both the output and the untouched partner. In a purification the vector associated with label $w$ is $s^{-n/2}K_w\sqrt{\rho}$ in Hilbert-Schmidt space. Define the unscaled Gram table by

$$
G_n(v,w)=\mathrm{tr}(\rho K_v^\dagger K_w),\qquad |v|=|w|=n.
$$

The density matrix of the stored records has entry $s^{-n}G_n(v,w)$ in row $w$, column $v$. Knowing that matrix requires coherent tomography, including off-diagonal entries. A list of terminal outcome counts will in general lose information.

**Why this covers interventions.** Expand each use of $U$ in signal matrix units. Conditional on a fixed sequence of tester outcomes, purify the tester's operations and keep its private memory. Its final joint vector is a sum over $w$ of known tester vectors tensored with $K_w\sqrt{\rho}$. Tracing the hidden factors contracts the tester vectors against $G_n$. Summing branches or applying a final effect preserves this description. This is the operational content of predicting the future here.

**The two ranks.** Set $`S_n=\mathrm{span}\{K_w:|w|=n\}`$ and $h_n=\dim S_n$. Then $r_n=\dim S_n\sqrt{\rho}$. Positive definite $\rho$ gives $r_n=h_n$. A singular initial state may hide growth. We first prove a statement about $h_n$ alone.

Each space consists of products of exactly one length. There may be no idle input and no invertible combination of single-use blocks. In particular a proof by nesting $S_n$ inside $S_{n+1}$ would add a premise.

## 3. Why a single equality lasts

Let $P_n$ project orthogonally onto $S_n$ in the space of hidden matrices. Use normalized multiplication operators $L_a X=A_aX/\sqrt{s}$ and $R_a X=XA_a/\sqrt{s}$. Unitarity of $U$ gives

$$
\sum_a A_a^\dagger A_a=\sum_a A_a A_a^\dagger=sI.
$$

Consequently the maps $\mathcal{L}(Z)=\sum_a L_a ZL_a^\dagger$ and $\mathcal{R}(Z)=\sum_a R_a ZR_a^\dagger$ on operators on this space are unital and trace preserving. The left operators commute with the right operators and their adjoints.

**Growth.** Both $\mathcal{L}(P_n)$ and $\mathcal{R}(P_n)$ are positive contractions of trace $h_n$ with support exactly $P_{n+1}$. Indeed the range of a sum of these positive terms is the span of their image spaces. Prepending or appending one letter gives precisely the next set of words. Thus $h_{n+1}\ge h_n$.

**Equality.** When these ranks agree, both contractions equal $P_{n+1}$. Since $\mathcal{L}(I-P_n)=I-P_{n+1}$, each left operator also maps the orthogonal complement into the next complement. Hence $L_aP_n=P_{n+1}L_a$. Apply $\mathcal{R}$ to this equality and commute the left factors through its sum to obtain

$$
L_aP_{n+1}=\mathcal{R}(P_{n+1})L_a .
$$

In particular $\mathcal{R}(P_{n+1})$ acts as the identity on the span of $L_a S_{n+1}$, which is $S_{n+2}$. Its support is exactly that space, so it equals $P_{n+2}$. Comparing traces proves $h_{n+2}=h_{n+1}$. Induction proves persistence.

**Deadline.** The first dimension is one and the ambient dimension is $d^2$. Each increase before the first equality takes at least one dimension. Thus the first equality index $m$ is at most $d^2-1$. The projections may continue moving even when their ranks are constant.

Balance.lean checks growth, persistence and the deadline directly for the product spans of a finite matrix family satisfying both normalization identities after scaling. The passage from the scattering experiment to these hypotheses is given above.

## 4. Which hidden distinctions survive?

Define $\mathcal{N}$ to consist of hidden matrices $X=X_0$ for which there is an endless chain of identities

$$
U(I_s\otimes X_j)U^\dagger=I_s\otimes X_{j+1}.
$$

These matrices evolve without acquiring a signal component. The set is a unital star algebra by addition, multiplication and adjunction. The first step is injective into the same finite-dimensional algebra and therefore onto. It preserves the ordinary matrix trace.

**Transport.** A trace-preserving automorphism of this concrete finite algebra is implemented by a hidden unitary $B$. To see this, decompose the algebra into full matrix blocks with multiplicities. The automorphism permutes isomorphic blocks. Trace preservation fixes the ranks of minimal projections, hence their multiplicities. After the permutation, a change of matrix units in each block is implemented by a unitary.

Put $\mathcal{A}=\mathcal{N}'$, the algebra of matrices commuting with $\mathcal{N}$. The relation $A_a X=BXB^\dagger A_a$ gives $B^\dagger A_a\in\mathcal{A}$. Also $B$ normalizes $\mathcal{A}$, so $S_n\subseteq B^n\mathcal{A}$ for every $n$.

**The reverse inclusion after equality.** Vectorize hidden matrices as two factors, the first for left multiplication. For $n\ge m$, $U$ on the signal and first factor maps signal tensored with $S_n$ into signal tensored with $S_{n+1}$. Their dimensions coincide, giving equality. With the second factor a spectator this yields

$$
(U\otimes I)(I_s\otimes P_n)(U^\dagger\otimes I)=I_s\otimes P_{n+1}.
$$

Taking any fixed matrix entry on that spectator gives a chain as above for every later step. All first-factor coefficients of $P_n$ belong to $\mathcal{N}$. Hence $S_n$ is invariant under left multiplication by $\mathcal{A}$. For $X\in B^n\mathcal{A}$ each $XK_w^\dagger$ lies in $\mathcal{A}$. Iterating the normalization in Section 3 now gives

$$
X=s^{-n}\sum_{|w|=n}(XK_w^\dagger)K_w\in S_n.
$$

Thus $S_n=B^n\mathcal{A}$ for every $n\ge m$. In particular $m\le\dim\mathcal{A}-1$.

## 5. Predicting every later experiment

For words of length $m$ define effects $E_{vw}=K_v^\dagger K_w$ and a table $`\mathcal{O}(X)_{pq}=\mathrm{tr}(\rho K_p^\dagger X K_q)`$ for $|p|=|q|=m$. Since $S_m=B^m\mathcal{A}$, the effects span $\mathcal{A}$. They include the identity in their span by normalization.

**No invisible direction in this table.** If $X\in\mathcal{A}$ is nonzero, take linear combinations representing $K_p=XB^m$ and $K_q=B^m$. Both belong to $S_m$. The resulting scalar is $\mathrm{tr}(\rho B^{-m}X^\dagger X B^m)>0$ for faithful $\rho$. Thus $\mathcal{O}$ is injective on $\mathcal{A}$.

**A recurrence using only measured entries.** For concatenated words in chronological order we have

```math
\mathcal{O}(E_{vw})_{pq}=G_{2m}(pv,qw),\qquad
\mathcal{O}(A_a^\dagger E_{vw} A_b)_{pq}=G_{2m+1}(pav,qbw).
```

Each map $X\mapsto A_a^\dagger X A_b$ preserves $\mathcal{A}$ by Section 4. Choose independent first tables as a basis. The second tables determine the transitions on that basis. Injectivity ensures that every linear dependency is respected. Start at $\mathcal{O}(I)=G_m$, process the two desired strings from last letter to first, then apply the linear functional whose values on $\mathcal{O}(E_{vw})$ are $G_m(v,w)$. This computes the requested Gram entry. It also works when $m=0$. This proves Theorem 1.

**Recovering multiplication.** Give the formal span of length-$`m`$ words the inner product $G_m$ and divide by its null space. This realizes $S_m\sqrt{\rho}$. The form $\mathcal{O}(X)$ on it is the matrix of inner products against left multiplication by $X$, since the space is invariant under that action. In an orthonormal basis these are ordinary operator matrices. Adjoints and products are therefore recoverable. This is a faithful star representation by injectivity. Its center, simple matrix sizes and the weights of the central projections under $X\mapsto\mathrm{tr}(\rho X)$ are data.

A rival obeying the hypotheses and giving the same records must have the same stopping index, tables and probabilities. No hidden coordinate system has been chosen by the observer.

## 6. How much memory must cross the cut?

Charge every persistent link, including shared randomness and any accessible clock, to the memory. Only the quantum cost allows free classical information. This comparison concerns exact simulation of the whole process.

Write $\mathcal{A}=\bigoplus_\lambda M_{q_\lambda}\otimes I_{c_\lambda}$. The unitary $B$ permutes compatible sectors and acts inside each by an active unitary and a multiplicity unitary. Each $B^\dagger A_a$ ignores multiplicities. All word effects lie in $\mathcal{A}$, so discard off-diagonal sector coherences and trace out the multiplicities. This simulates the process in dimension $`D_*=\sum q_\lambda`$, or in quantum dimension $`Q_*=\max q_\lambda`$ with a classical sector label. Unused dimensions can be padded. Scalar sectors give a periodic list of signal unitaries selected by a random starting label.

**A matching lower bound.** Use two successive blocks of $m$ fresh probes each, with no shared input, bypass or initial entanglement across the cut. On each retained block a local filter can select any finite list of linear combinations of word amplitudes. Scale its rows together until the matrix is a contraction, including the known normalization. In sector $\lambda$ take matrix units $E^\lambda_{ai}$ with a fixed column $i$ of positive weight, and fix a row $j$. Choose first and second block rows

$$
X_{\lambda a}=B^m E^\lambda_{ai},\qquad
Y_{\mu b}=B^m(B^m E^\mu_{jb}B^{-m}).
$$

Both lie in $S_m$. Their product is $\delta_{\lambda\mu}\delta_{ab} B^{2m} E^\lambda_{ji}$. Different sectors have orthogonal hidden outputs. Conditional on both successes the records are a mixture of matching local sector flags and maximally entangled pairs of size $q_\lambda$, each sector having positive weight. Selection is local, with no dependence of the second filter on the first outcome.

A memory of quantum dimension $Q$ with arbitrary classical history can pass only states of Schmidt number at most $Q$ across this cut. Refine classical branches and local operations into pure branches. In each the connecting index has at most $Q$ values. Local filters preserve that bound. Selecting a largest sector forces $`Q\ge Q_*`$.

For total dimension $D$, measure both local labels. Their joint probabilities have form $p_{xy}=\mathrm{tr}(\tau_x F_y)$. On the support of $F=\sum_y F_y$, normalize the effects by $F^{-1/2}$ on both sides and normalize $F^{1/2}\tau_x F^{1/2}$ to trace one. Each normalized state is bounded by $I$, so $`\sum_x p_{xx}/p_{x\bullet}\le\mathrm{rank}\,F\le D`$. Perfect agreement on $`D_*`$ occupied labels forces $`D\ge D_*`$. This gives the second lower bound.

## 7. Which qualifications matter?

**A separate minimum for a trace preparation.** Assume at least one realization with hidden state $I/d$. Its sector weights obey $p_\lambda=q_\lambda c_\lambda/d$. Hence the least dimension in this class is

```math
d_{\rm tr}=\mathrm{lcm}_\lambda\mathrm{denominator}(p_\lambda/q_\lambda).
```

Necessity follows from Section 5 and integrality. For sufficiency give each block $d_{\rm tr}p_\lambda/q_\lambda$ identical copies. This number is constant along each transport cycle. Use the original active operations and transport copies in step. The initial normalized trace then gives exactly the same effects. For two scalar sectors of weights $1/3,2/3$ the three minima are $`Q_*=1`$, $`D_*=2`$, $d_{\rm tr}=3$. Duplicating everything hides arbitrarily many further dimensions. The companion note Stopping.md tests compatibility with such a trace preparation.

**A singular preparation.** A cyclic register of length $d$ starting at zero can apply the identity until the last position, then apply a phase flip and advance again. The early records have rank one and agree with perpetual idling. The $`d`$th call distinguishes them. If a common upper bound $d$ is supplied, equality through $2d^2-1$ uses suffices even for singular preparations. Represent each paired letter by the transition in Section 5 on all hidden matrices. On the direct sum of two candidates start at $(I,I)$ and take the difference of the two expectation functionals. Spans of words of length at most $k$ grow until invariant in dimension at most $2d^2$. Vanishing through that bound minus one implies vanishing forever.

For memory costs with singular input, retain precisely the cycles that meet the support in the center. Before the two blocks, discard a uniformly random number of ordinary calls from zero to $d-1$. Sector masses are permuted, so all retained sectors now have positive weight. Use fresh probes and pass no prefix label, external time or preparation record to the later block. Section 6 applies at the structural plateau of $h_n$. This does not license stopping at an early equality of $r_n$.

**Near equality.** In predict.py a three-position cycle applies the Hadamard gate $H$ twice and $XH$ once, where $X$ flips the bit. Compare constant $H$ on fresh inputs $|0\rangle, |0\rangle, |+\rangle$. Use weights $1-2\epsilon,\epsilon,\epsilon$ on the initial positions. With $\epsilon=10^{-6}$ the first two unscaled tables differ from a constant device by less than $3\epsilon$ entrywise. A rank tolerance of $10^{-4}$ suggests $1,1,1$ instead of $1,2,3$. The third-call probability is $0.999998$ instead of zero. Without additional restrictions, arbitrarily good early precision need not ensure good long-range forecasts.

## 8. What to test next

**A physical design.** Four probes meet one two-state memory in succession. A single occupation measurement after a fixed rotation has mean $u$. The same device predicts two three-probe correlations, each $(1-u)^3$. Across the split after probe two their sum has magnitude at most one for a purely classical link with trusted local readouts and no other connection. The design reaches two. Device.md gives the switching sequence, conservation check, local filters and timing controls. This is a prediction for a specified apparatus. Its observation would test the model and the classical alternative under the stated controls. Ordinary quantum mechanics predicts the same result.

**Reproducibility.** For nine generated devices, predict.py used the tables of Section 5 to reproduce 3,888 withheld entries and 36 tester states. The largest table side used in that calculation was 256. In general.py a nine-dimensional example has only singular one-letter combinations and ranks $1,10,65,81,81$. A separate family gives quadratic waiting times. The scripts use exact expectations evaluated numerically. No sampling noise or physical apparatus is represented. The files Checks.md and Stopping.md give the verification boundary and examples.

**Relation to the programme.** The founding law gives a finite matrix realization of its trace data. Replay.lean takes that law to a finite commutation test for two specified reversible operations. The general port model here additionally assumes a subsystem split, control of signals, repeatable preparation and access to coherent comparisons. The law alone has yet to select those operations or to finance a laboratory that can learn them from inside.

**Related work.** This argument draws on established questions about fixed-length Kraus products [1], reversible subalgebras [2] and the different meanings of classical memory in multi-time processes [3,4]. The stationary finite unitary and the independence of the tester are essential restrictions here. No priority claim is made.

[1] M. Sanz, D. Pérez-García, M. M. Wolf and J. I. Cirac, [A quantum version of Wielandt's inequality](https://arxiv.org/abs/0909.5347).

[2] M. Rahaman, [Multiplicative Properties of Quantum Channels](https://arxiv.org/abs/1701.06205).

[3] P. Taranto, M. Túlio Quintino, M. Murao and S. Milz, [Characterising the Hierarchy of Multi-time Quantum Processes with Classical Memory](https://arxiv.org/abs/2307.11905).

[4] K. Goswami et al., [Hamiltonian characterisation of multi-time processes with classical memory](https://arxiv.org/abs/2412.01998).
