[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Reuse/Travel.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# The time a shared rule takes

**Daniel John Murray · The Bounded Observer · Mathematical research in progress**

[Guide](README.md) · [Interactive line](../../collection/00-REUSE.html) · [Joint theorem](../../collection/Inside-Reuse/OnePair.lean#L50) · [Circuit](../../collection/Inside-Reuse/route.py) · [Trial calculations](../../collection/Inside-Reuse/bounds.txt) · [Longer waits](Wait.md)

Two laboratories can agree on the first return of every accessible state. They can even agree on every reading when each works alone. A choice remains about what is shared when they run together. In this model the choice has a measurable cost in time.

**Result.** If both laboratories have a mode that partly escapes and the pair obeys the same saturated return law, then a sender can affect a receiver at pulse one or pulse two. When one pulse is too short for the sender to reach the receiver, the average decoding probability after the second pulse is fixed exactly, including all hidden outcomes. No hidden dimensions, Euclidean distances or guesses about where the lost amplitude went enter that probability.

## 1. The experiment

A port is a space of clean preparations embedded by an isometry $J$. Let $W$ be a single fixed unitary pulse. Set $A=J^\dagger WJ=A^\dagger$. Saturation means

$$
(W+W^\dagger)J=2JA .
$$

This is the [testable equality on two return readings](../Inside-Returns/TwoTimes.md). It gives $J^\dagger W^tJ=T_t(A)$ with $T_t(\cos\theta)=\cos(t\theta)$. It is a hypothesis about the joint device. It can be checked or falsified separately. A finite observer can operate [without it](Apparatus.md).

Use an orthonormal four-column code $M=JD$ with $`AD=D\,\mathrm{diag}(1,b,a,ab)`$ in order 00, 01, 10, 11. **Invariance of the four columns matters.** Four diagonal expectations alone are insufficient. The [sign model](Mirror.md) supplies this band for any two chosen finite, nonempty graphs, including unequal graphs. The explicit line below uses only the four logical inputs.

* Alice chooses a fresh fair bit $i$. Bob independently chooses a fair sign $s$. Prepare $|i,s\rangle=(|i0\rangle+s|i1\rangle)/\sqrt2$ in the code, using $s=\pm1$.
* Apply the same pulse $t$ times, without resetting, monitoring or replacing anything in between. Test $t=1$ and $t=2$ on separate fresh runs.
* Bob measures one fixed yes/no projector $P$ which accepts the two clean plus states and rejects both clean minus states. In the product case it can act on his lab alone. The rule imposes no additional restriction on its action outside the code. Keep every result.
* Interpret yes as plus. Guess 1 when the result agrees with Bob's initial sign and 0 otherwise.

Write $p_{is}(t)$ for the yes probability. Define $q_i(t)=p_{i+}(t)-p_{i-}(t)$ and $D_t=q_1(t)-q_0(t)$. The score for this decoder is $S_t=1/2+D_t/4$. An opposite sign of $D_t$ favours reversing the guess. Here $D_t$ is an observed contrast and $D$ without a time subscript denotes the code.

## 2. Eliminate the unknown part

The [exact identity](../../collection/Inside-Reuse/PhaseTest.lean#L141) is

$$
\boxed{D_2-4a^2 bD_1=2(1-a^2)(1-b^2).}
$$

Here is a short proof. Fix Alice's input. Let $e=|i0\rangle$, $f=|i1\rangle$, $x=1$ or $a$ according to $i$, and $y=xb$. The observable $G=2P-I$ swaps $e,f$. Polarization gives $q_i(t)=\Re\langle W^t e,GW^t f\rangle$. Saturation gives $W^2 e=2xWe-e$ and $W^2 f=2yWf-f$. Substitution, using the first return of each vector, gives

$$
q_i(2)=4xyq_i(1)-2x^2-2y^2+1.
$$

The 00 vector has unit overlap with its unitary image and therefore stays fixed. Thus $q_0(1)=b$. Subtracting the two rows proves the identity. [Lean connects the cross terms to probabilities](../../collection/Inside-Reuse/SignedRead.lean#L32).

For $|a|,|b|<1$ the right side is positive. Both contrasts cannot vanish. Even without a timing assumption, the larger absolute contrast is at least $2(1-a^2)(1-b^2)/(1+4a^2|b|)$. The equality also fixes the receiver's score when $D_1=0$,

$$
\boxed{S_2=\frac{1+(1-a^2)(1-b^2)}2.}
$$

This compares different physical operations. The independent pulse has $S_t=1/2$ at every time for a local receiver. Its joint first return agrees with the joint pulse but it fails saturation by [exactly the product of the two leakage operators times two](Composite.md). The same product appears here in observed probabilities. Equality of first returns does not imply equality of the full first states.

## 3. Count the layers

Let a distance $d$ mean that every operator supported fewer than $d$ steps from the sender commutes with the receiver's projector. Specify nested sets of operators closed under product and adjoint. In [PathTime](../../collection/Inside-Reuse/PathTime.lean) each layer factors, for each radius $k$, into a unitary on the next region and a remaining unitary commuting with all operators in the old region. Disjoint one-site and nearest-neighbour gates on a graph satisfy this condition by grouping the gates that touch the old region. Conjugation then enlarges support by at most one layer.

Assume one local unitary can switch Alice's choice for **both** signs at the initial time. After $n$ layers its conjugate still has support within radius $n$. If $`n<d`$ it commutes with the meter. The two choices have equal outcome probabilities, even with shared initial resources satisfying this preparation assumption. Applying the same argument to two repeated pulses and using the identity gives

$$
d\le 2n .
$$

[Lean proves the lower bound](../../collection/Inside-Reuse/SignedRead.lean#L94) and [exact score](../../collection/Inside-Reuse/SignedRead.lean#L84). The lower bound assumes no embedding in ordinary space. It uses the specified locality of the gates, flip and meter. A long-distance gate, global decoder or prearranged input-dependent preparation changes the hypothesis. It is consistent with the operational meaning of [signalling in quantum operations](https://arxiv.org/abs/quant-ph/0102043). The exact support statement here applies to circuit layers. Continuous finite-range Hamiltonians have a different [propagation bound](https://arxiv.org/abs/quant-ph/0603121).

## 4. A circuit attaining the bound

Place the data qubits at 0 and $d=4r+3$ with $r\ge0$. Put two initially empty tag qubits at $L=2r+1$ and $L+1$. All intervening wires start at zero. For a parameter $x$ define a gate on a data qubit and its tag. It fixes 00, negates 11 and acts on the ordered pair 10, 01 as

```math
U_x=\begin{pmatrix}x&\sqrt{1-x^2}\\ \sqrt{1-x^2}&-x\end{pmatrix}.
```

Each period uses these layers.

1. For $k=0,\ldots,r-1$ simultaneously swap the edges $(k,k+1)$ and $(L-k,L-k-1)$ and their reflections about the middle. This brings each data qubit next to its tag.
2. Apply $U_a$ and $U_b$ to the left and right pairs in parallel.
3. Undo the swaps in reverse layer order.
4. On the centre tags apply diagonal signs $(+,-,-,-)$ for joint operation or $(+,-,-,+)$ for independent operation. The latter factors into separate sign flips.

Swaps conjugate the two gates onto their original data and tag locations. Every other wire is restored after each pulse. The tags **remain live** into the next pulse. The count is $r+1+r+1=2r+2=\lceil d/2\rceil$ layers per pulse. The circuit gates conserve total excitation. Preparing and reading a coherent sign uses a phase reference. Its cost and any encoding into a larger graph are outside this count.

On the four active wires the joint pulse is $W=(2JJ^\dagger-I)(U_a\otimes U_b)$, with $J$ adjoining the blank tags. Both factors are involutions and the restriction of $W+W^\dagger$ to the inputs is $2JA$ as above. The first matrix is the stated diagonal. Bob measures plus **only at the last site**, so arbitrary tag states are included. The score follows immediately from section 2 since $`n<d`$. More explicitly, for a plus input the two yes probabilities are $b^2$ and $1-a^2(1-b^2)$. To see this, in each Alice row the second state of a clean column $j$ is $2A_{jj}W|j\rangle-|j\rangle$. The coherence between Bob's two occupations comes from terms with empty Bob tag. Summing over the Alice data and tag gives $2b^2-1$ in row 0 and $1-2a^2(1-b^2)$ in row 1. Diagonal contributions to the plus probability are one half. A minus input reverses the coherence. Under independent operation both rows give $b^2$ for a plus input.

The [simulation](../../collection/Inside-Reuse/route.py) evolves computational basis amplitudes gate by gate. It checks six unreset uses, the unused wires, occupation, first and later matrices, and the two-pulse endpoint test. The [transcript](../../collection/Inside-Reuse/route.txt) includes distances through 127 and 240 additional cases. The circuit construction is an analytic upper bound with numerical checks. Lean checks the lower bound and [integer count](../../collection/Inside-Reuse/PathTime.lean#L81), without formalizing the entire routed circuit.

## 5. A second test with fewer controls

With only the plus preparation, the amplitudes from row 0 to clean minus and row 1 to clean plus at pulse two are $1-b^2$ and $a^2(1+b^2)-1$. Each target lies entirely in the correct outcome subspace. Squaring and averaging gives the universal lower bound

$$
L(a,b)=\tfrac12\left((1-b^2)^2+(a^2(1+b^2)-1)^2\right).
$$

[Lean proof](../../collection/Inside-Reuse/TwoLabs.lean#L70) · [receiver locality](../../collection/Inside-Reuse/RemoteRead.lean#L76) · [independent control](../../collection/Inside-Reuse/PaidStep.lean#L54)

Here a local input flip need only work on plus. No assumption about first-pulse silence enters this bound. It can fall below chance. With $k$ simultaneous replicas per lab, compare the tensor powers of the two extreme modes. The parameter becomes $a=\lambda^k$. This is a chosen joint operation on the replicas. It requires coherent preparation of the encoded superposition. For the [redraw model](Mirror.md), $0\le\lambda\le 7/8$, so $L(a,a)\ge1-2(7/8)^{2k}$. [Eight suffice for more than 75%](../../collection/Inside-Reuse/Copies.lean#L30). With too few layers for any signal, the two **real** candidate amplitudes have squares summing to at most one. The target vector has squared length greater than $3/2$. Consequently the sum of squared errors exceeds $1/20$ by the triangle inequality. [Lean proof](../../collection/Inside-Reuse/EndToEnd.lean#L40)

[Testing, stability and longer waits](Wait.md) · [What the sign parameter measures](Mirror.md)
