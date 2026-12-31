# What one reversible record can supply

**Bounded Observer · R504 · 31 December 2026 · Local mathematical draft**

[Guide](README.md) · [Formal scope](Kernels.md) · [Lean](Keeper.lean) · [Synthetic checks](keeper.py) · [Results](keeper.txt)

A laboratory copies a bit perfectly. Can the resulting record help two observers compare a phase? An ordinary copying test cannot decide. A second test, asking what survives when the operation is undone, can decide in the ideal case and gives a sharp guarantee outside it. We then ask which subsequent operations keep the comparison usable.

**Central result.** In the finite real model below, a test on two independently prepared records identifies exactly the local operations that preserve a common complex description. For reversible evolution, the corresponding infinitesimal generator becomes a symmetric energy operator after multiplying by the recovered imaginary unit. The same experiment has a sharp timing guarantee under a stationarity condition. A model with equally accurate classical copying can fail before the comparison even starts.

## 1. Learn a local turn without specifying a spatial angle

Write $`*`$ for transpose in a real matrix model. A sharp sign is a symmetric matrix with square $I$. In a full-support state $S$, read $Z$, then $X$, then $Z$ again, with ideal projection updates and no intervening evolution. Disregard the middle answer. The mean product of the first and last answers is

```math
a=\tfrac14 S((Z+XZX)Z+Z(Z+XZX))
 =\tfrac14 S((XZ+ZX)^*(XZ+ZX)).
```

Indeed the middle nonselective measurement maps $Z$ to $(Z+XZX)/2$ in the Heisenberg description. Weighting the first projection by its sign takes the half anticommutator with $Z$. This proves the first equality. Expanding the square gives the second.

Consequently **$a=0$ exactly when $J=XZ$ satisfies $`J^*=-J`$ and $J^2=-I$**. This is an algebraic quarter turn. The zero requires full support for the forward inference. The statement concerns an exact expectation and specified updates. A box that simply reports a fresh fair coin could erase every trace of the first answer.

Do this in both laboratories. Write $u,v$ for their turns on a common space, with operations on opposite sides commuting. Their product $W=uv$ is a symmetric sign. On $W=+1$, $u=-v$. On $W=-1$, $u=v$. A choice of orientation fixes which sign is used.

## 2. Can the same copier make the record and read the comparison?

For the explicit implementation, take $Z=\mathrm{diag}(1,-1)$ and $X$ the bit flip in a real two-level system. A reversible copier is an orthogonal gate $U$ on a bit and blank with
$$
U|00\rangle=|00\rangle,\qquad U|10\rangle=\sigma|11\rangle,\quad \sigma=\pm1.
$$
An overall sign has no effect. No action on the two remaining basis vectors is specified. Feed it $(|0\rangle+|1\rangle)/\sqrt2$ and the blank. The two records are a definite eigenstate of $W=(XZ)\otimes(XZ)$ with value $\sigma$. The ordinary product $X\otimes X$ on separate trials reads the sign of this source because $Z\otimes Z=+1$ there. One may orient it by a local $Z$ correction.

Now take two halves in the **same** laboratory. To measure the local $R\otimes R$ comparison, $R=XZ$, apply $`U^*`$, test the blank with the ideal projection update, and reapply $U$. The blank result distinguishes the even span of $00,11$ from the odd span of $01,10$. The unspecified extension cancels within each projection. On the odd outcome apply $X$ on the first bit to enter the even span. Undo the copier and read $X$ on the original input. Multiply by $\sigma$ and reverse the sign on the odd branch. On the even span this measures the interchange of $00$ and $11$. On the odd span it measures minus the interchange of $01$ and $10$. These are exactly the two restrictions of $R\otimes R$. The extra parity read can disturb a later use of the system. Only the outcome law is claimed.

Thus one gate type, reversible access, a blank, local preparations and sharp binary controls suffice in the ideal apparatus. A source and two laboratories can implement the same gate type at different sites. The source must be able to distribute its two halves. Local messages alone cannot generate this resource from separated real product states.

**A rival.** Replace the copier by the same action followed by a perfect copy of the bit into an inaccessible memory. All input and output distributions of classical bit operations agree, including adaptive sequences of basis preparations, permutations, readouts, classical corrections and discarding. This follows by induction on their diagonal probabilities. On the superposition the reduced records are an equal mixture of $00$ and $11$ with zero $W$ expectation. A coherent undo test on those two records alone cannot distinguish the two input signs. Even a globally reversible apparatus can realize the rival when the third memory is out of reach. Both devices can be dilated with the same memory size and number of steps, using an idle memory in the first case. The model assigns no physical energy cost to the gates.

[Undo](Undo.md) handles general imperfect real channels and proves a sharp two-input bound. If $e$ is the average chance of failing to produce the **correct pair** on basis inputs and $d$ is an achieved equal-prior decision bias for recovering the two superposition signs from the pair alone, a specified corrected mixture has
$$
|t|=|\langle W\rangle|\ \ge\
\sqrt{\max(0,d^2-1+\max(0,1-2e)^2)}.
$$
When positive, the sign can be oriented with an $X\otimes X$ test. This certifies a source under the stated model. It does not certify a trusted implementation of every gate in the readout procedure. Use independent calibration or an independently validated parity measurement for an imperfect device.

## 3. Read the effect of an operation using two fresh copies

Averaging conjugation by $I$ or $R$ independently at both ends of each real two-level pair leaves the density $(I+tW)/4$. The reason is that $X,Z$ change sign under the turn, whereas $I,R$ do not, and a real density is symmetric. The twirl discards the calibration evidence in the other moments. Those tests must be done on separate copies. The strength $t$ need not be known.

For a larger local system append a maximally mixed data register at each end and extend each turn by the identity. Use normalized trace $\tau$ on the whole finite system. Assume the input preparations give the expectations $S_{\pm}(a)=\tau((I\pm tW)a)$ with $\tau(W)=0$. This specifies what is reset, including any active spectators. A sign reversal can be made by conjugating one reference half by $Z$. The data registers are optional.

Let $K_i$ be the real Kraus matrices of the operation under test, with $`\sum_iK_i^*K_i=I`$. Include all outcomes, even discarded failures. In a trial:

1. Prepare a fresh pair at strength $t$. On a second independent pair choose the sign $\pm t$ fairly and apply the operation there.
2. Compare each laboratory's two local halves through the symmetric product of their turns. Multiply the two replies. The joint observable, after regrouping the factors, is $W\otimes W$.
3. Multiply by the chosen preparation sign. Average over trials. Repeat the procedure with the operation omitted.

Writing $`\Phi(a)=\sum_i K_i^*aK_i`$, the expected scores are

```math
M=\tfrac t2\,[S_+(\Phi(W))-S_-(\Phi(W))]=t^2\,\tau(W\Phi(W)),\qquad M_0=t^2.
```

The subtraction cancels an offset even if the operation disturbs the maximally mixed state. One must first establish $M_0>0$ and the specified independence. For example, if the two references share an unreported fair orientation, their individual means are zero while their product can be certain. The [test script](keeper.py) includes this failure.

## 4. What passing the comparison forces

For $t\ne0$ write $C=M/M_0$. The exact deficit is

```math
\boxed{\quad 2(1-C)=\sum_i\tau([W,K_i]^*[W,K_i]).\quad}
```

Expand each square, cycle the trace, use $W^2=I$ and sum the completeness relation. Thus **$C=1$ if and only if each history commutes with $W$**. This is an algebraic statement for a trace with no nonzero null directions. The device can randomize with positive weights over a menu of operations. A perfect score then tests every member of that menu.

**Test each laboratory alone.** For a left operation, $v$ commutes with every $K_i$ and is invertible, so commutation with $W$ is exactly commutation with $u$. The analogous statement holds on the right. Two simultaneous reversals such as $Z\otimes Z$ can give a perfect joint score while each unilateral score is $-1$. The distinction prevents a false inference about the individual laboratories.

The operations commuting with a local turn form a real algebra closed under transpose. On a local carrier of real dimension $2n$, choose orthonormal pairs $e_j,u e_j$ successively in the orthogonal complement of the earlier pairs. In the resulting basis $u$ acts as multiplication by $i$ and the full commuting algebra consists precisely of

```math
\begin{pmatrix}A&-B\\B&A\end{pmatrix}\quad\longleftrightarrow\quad A+iB.
```

Transpose becomes complex adjoint. Every passing local operation thus has a complex-linear description. Conversely any complex Kraus family realifies to a passing one. The actual apparatus may offer only part of that algebra.

**What can be recovered inside a sector?** Take the left and right algebras of operations preserving the respective turns. In the positive sector write $P=(I+W)/2$. For skew members $a,b$ on the two sides,
$$
Pab=P(ua)(vb),
$$
where both new local factors are symmetric. Indeed their product is $Wab$. The symmetric part of an arbitrary local product splits into symmetric-symmetric and skew-skew terms. Thus on this sector the symmetric local products determine every symmetric reading in the algebra the passing operations generate. On the negative sector reverse one turn. [The formal theorem](Keeper.lean) proves the corresponding equality of real linear expectations using a sector support condition.

When full local matrix algebras commuting with the turns are available, the positive sector has real dimension $2n_A n_B$. With $i$ acting as $u=-v$, the local algebras generate all complex matrix units there. For example, project each local pair onto a single complex coordinate. Each product projection leaves one complex line in the sector. The local matrix units connect any two such lines. This gives the ordinary complex tensor description in that sector. The two sides use opposite orientations in this convention.

**Do not discard the other sector by assumption.** For $0<|t|<1$ the source occupies both signs. Passing certifies the local operations, with a complex description in each sector. The weighted mixture need not be described by just one common orientation. A perfect source can occupy one known sector. The experiment cannot distinguish a genuinely complex representation from a real implementation with the corresponding protected reference.

### Approximate passage

For a unilateral operation use the local normalized trace, write its turn as $J$, and separate
$$
K_i^+=(K_i-JK_iJ)/2,\qquad K_i^-=(K_i+JK_iJ)/2.
$$
The first part commutes with $J$ and the second anticommutes. With $`Q=\sum_i (K_i^-)^*K_i^-`$, the commuting part of completeness gives $`\sum_i(K_i^+)^* K_i^+ + Q=I`$. The measured deficit gives $\tau(Q)=(1-C)/2$. In real dimension $d$ every eigenvalue of $Q$ occurs at least twice because $Q$ commutes with $J$. It follows that

```math
\|Q\|\le \min(1,d(1-C)/4).
```

Conjugating just one complex coordinate inside a large system attains the rank-two limit. That coordinate reverses completely even though the averaged deficit is $4/d$. The two parts of an arbitrary Kraus matrix need not be separate physical outcomes.

One explicit nearby passing channel uses the commuting Kraus parts and one extra Kraus matrix $\sqrt Q$. Append a zero Kraus matrix to the original channel. On any vector the squared difference of the two isometries obtained by stacking those families is twice the expectation of $Q$. This remains true with an untouched ancilla, since the difference squared is $2Q\otimes I$. Hence half trace distance of any two corresponding outputs is at most $`\min(1,\sqrt{2\|Q\|})`$ by purification and discarding the environment. This is an upper estimate. Without a dimension or support assumption an excellent average may miss a complete reversal on a hidden input.

## 5. From the protected reference to a law of motion

Assume local reversible evolution is a differentiable orthogonal one-parameter group $O_s$ and passes for all durations. The generator $`G=O'_0`$ is skew by differentiating $`O_s^*O_s=I`$. Differentiating $O_sJ=JO_s$ gives $GJ=JG$. Define $H=JG$. Then

```math
H^*=H,\qquad G=-JH,\qquad J\,\frac{d\psi}{ds}=H\psi.
```

Thus the same retained comparison turns a generator of reversible motion into a symmetric observable and gives Schrödinger form in the chosen time units. The choice of $H$, the physical time parameter, energy calibration and universal availability of the comparison remain open. A preserved frame permits many inequivalent generators, including zero. It does not force reversibility. A dissipative complex channel can also preserve the reference.

For example, take a real Heisenberg generator of the stated finite Markov form

```math
L(a)=aG-Ga+\sum_i(2D_i^*aD_i-D_i^*D_i a-aD_i^*D_i),\qquad G^*=-G.
```

For $C(s)=\tau(W e^{sL}(W))$, direct calculation gives

```math
-C'(0)=\sum_i\tau([W,D_i]^*[W,D_i]).
```

If this vanishes then all jumps commute with $W$ and $L(W)=[W,G]$. The latter anticommutes with $W$. The noise terms preserve this odd subspace, which pairs to zero with $W$ under the trace. Cycling the remaining terms gives

```math
-C''(0)=\tau([W,G]^*[W,G]).
```

Both derivatives vanish exactly when all jumps and the generator's skew part preserve the comparison, equivalently $C(s)=1$ at every duration. The algebraic identities appear in [Keeper.lean](Keeper.lean) with no need for the reset to be stationary. Differentiability and the choice of generator are inputs. [Motion](Motion.md) replaces the infinitesimal test with a random-time measurement and identifies a necessary precaution for finite errors.

## 6. Scope and earlier work

The starting point includes real linear composition and sharp measurement updates. This is an alternative route to the complex structure and a physical criterion for which transformations respect it. The proof does not derive the whole real measurement model from the bare existence of observers. It also leaves the strength of the chosen clock, the cost of fresh blanks and the microscopic generator unspecified.

Compare [Blume-Kohout et al. on information preserved by a quantum process](https://arxiv.org/abs/0705.4282), [Baez on generators and observables](https://arxiv.org/abs/2006.14741) and [Niestegge on dynamical correspondence](https://arxiv.org/abs/1402.0158). The sector alignment and real simulation issue have close precedents in [Douglas, section 3](https://finite.works/papers/complexness/complexness-v1.0.4.pdf#page=4). [Weilenmann, Gisin and Sekatski](https://arxiv.org/abs/2502.20102) study the role of source independence in tests of real quantum theory. The generator is a real-matrix instance of the familiar [quantum Markov form](https://arxiv.org/abs/2406.03775) with a conventional rescaling of the jumps. The comparison here tests a specified instrument and allowed access. It is not an experimental exclusion of real quantum theory or a claim to priority.
