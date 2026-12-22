[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Atlas/Deadline.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A deadline for the reverse influence

**Daniel John Murray · The Bounded Observer · 22 December 2026 · Research in progress**

[Guide](README.md) · [Lean proof](../../collection/Inside-Atlas/RoundTrip.lean#L62) · [Observable version](../../collection/Inside-Atlas/Actual.lean#L62) · [Numerical check](../../collection/Inside-Atlas/deadline.py) · [Results](../../collection/Inside-Atlas/deadline.txt)

Imagine two switches on a device with no visible wiring. Flipping the first changes a reading at the second after two ticks. The device is finite and repeats the same reversible tick. A separate experiment on the first switch finds that its successive translates span only five independent directions. If the switches commute initially, can the second switch fail to affect the first for the first three ticks?

**No.** In this model the reverse test must respond by tick three. The same forward clock is used in both experiments. We never need to decide where the switches are in space.

## The measurement

Suppose the [exchange law](../../collection/One-Proof/InsideKernel/Law.lean#L107) holds. Its [representation theorem](../../collection/One-Proof/InsideKernel/Law.lean#L257) realizes the words by finite matrices with adjoints and trace. We take a nonzero representation of size $N$, write $\tau=\mathrm{Tr}/N$, and select one repeatable unitary tick $W$. Time translation of an action is $\alpha(X)=WXW^\dagger$. For two initially commuting operators $X,Y$, define the first contact times

```math
a=\min\{k\ge1:[\alpha^k(X),Y]\ne0\},\qquad
b=\min\{k\ge1:[\alpha^k(Y),X]\ne0\}.
```

A missing contact has time infinity. There are no changes between ticks. Both tests apply positive powers of the same $W$.

For unitary controls, $[\alpha^k(X),Y]\ne0$ precisely when applying or skipping $X$ can change the expectation of $Y$ after $k$ steps for some initial pure state. Indeed, write $A=\alpha^k(X)$. The difference at the output is the quadratic form of $A^\dagger Y A-Y$. If every quadratic form vanishes, complex polarization gives the zero matrix. Since $W$ is onto, the input can realize any output ray. [Lean](../../collection/Inside-Atlas/Actual.lean#L20) uses a nonzero vector, which one can normalize without changing whether the contrast vanishes. For a Hermitian unitary $Y$ the corresponding binary effect is $(I+Y)/2$. For a general $Y$ one can test a real or imaginary part. A reverse experiment interchanges the two controls. It can need a different preparation and readout. This is a prediction about possible influence. It guarantees neither reliable transmission of a bit nor an automatic echo on the same run.

## Recovering the order from one switch

Measure the complex closed-loop values $g_j=\tau(X^\dagger\alpha^j(X))$ and form $G_{ij}=g_{j-i}$, using $g_{-j}=\overline{g_j}$. Time translation preserves this inner product. Thus $G$ is the Gram matrix of $X,\alpha(X),\ldots$. If column $r$ of its leading $(r+1)$ square is a linear combination of the preceding columns, then
$$
\alpha^r(X)=\sum_{j=0}^{r-1} c_j\alpha^j(X).
$$
The vector left after subtracting the purported combination is in the span of the listed operators and orthogonal to all of them, hence zero. The converse follows by multiplying and tracing. [Lean checks the lag entries and both implications](../../collection/Inside-Atlas/FreeTick.lean#L48). The unnormalized traces used in Lean give the same test.

The smallest successful order is the dimension of the **operator** orbit span. Any successful order suffices. [An order exists by $`N^2`$&#8203;](../../collection/Inside-Atlas/RoundTrip.lean#L37), the dimension of the matrix space. The count differs from the number of states on one chosen input in the [previous result](../Inside-Local/Range.md). A special input may hide most of the action. Measuring these traces may itself require substantial resources, including access to the whole system.

## The result and proof

**Theorem.** If either direction ever makes contact, both do and
$$
\boxed{a+b\le r_X.}
$$
Here $r_X$ is any successful order for the first switch. One may also use the smaller of $r_X$ and $r_Y$ when both have been measured. There is no locality, reference-state, tensor-product or graph assumption in this implication.

First suppose the forward contact exists. The recurrence extends to all subsequent steps by applying $\alpha$ and reducing the last term. Thus some contact occurs before $r=r_X$, since otherwise all translates commute with $Y$. In particular $`a<r`$.

Put $m=r-a$. Translate both operators in the first nonzero commutator by $m$ steps. This preserves nonvanishing and gives

```math
0\ne[\alpha^r(X),\alpha^m(Y)]
=\sum_{j<r}c_j[\alpha^j(X),\alpha^m(Y)].
```

All terms $j\ge m$ vanish by the definition of $a$, since $`0\le j-m<a`$. Some term $`j<m`$ therefore survives. Translating it back by $j$ gives contact in the reverse direction at $m-j\le r-a$. This proves the bound. If only the reverse contact is given initially, apply existence of a finite order to $Y$, obtain a forward contact by the same argument, and use the bound for $X$.

[Formal deadline](../../collection/Inside-Atlas/RoundTrip.lean#L62) · [Change in a reading](../../collection/Inside-Atlas/Actual.lean#L62) · [Two directed routes](../../collection/Inside-Atlas/ReturnRoute.lean#L36). Lean gives positive witness times whose sum fits the order, which also bounds the sum of first times.

**Sharpness.** Shift $r$ qubits clockwise by one site. Take $X$ to flip the bit at zero and $Y$ to read the sign at position $a$ by Pauli $Z$. The successive translates of $X$ are mutually trace-orthogonal until the cycle closes. The two contact times are $a$ and $r-a$. Every positive integer split of $r$ is attained. Changing $W$ between uses, doing a reset, treating the environment as discarded or restricting input preparation can invalidate the proposed experiment.

## How strong must the reverse contact be?

Here and below the results are written proofs. Let $`D_+(k)=\|[\alpha^k X,Y]\|_2`$ and $`D_-(k)=\|[\alpha^k Y,X]\|_2`$, with $`\|Z\|_2^2=\tau(Z^\dagger Z)`$. Take $X,Y$ unitary. If $a+b$ equals the **minimal** order $r$, only the $j=0$ term can survive in the previous sum. Its coefficient has modulus one. Indeed the cyclic span is invariant under $\alpha$, the restriction is unitary, and in the successive-orbit basis its companion matrix has determinant of modulus $|c_0|$. Consequently
$$
D_+(a)=D_-(b).
$$
Equality is for the trace-averaged commutator strengths. Individual state contrasts can differ.

### Finite precision with a withheld reverse reading

Choose any trial order $r>a>0$ and coefficients $c$. Put $v=(-c_0,\ldots,-c_{r-1},1)$ and $\epsilon=\sqrt{v^\dagger Gv}$. This is exactly the normalized residual norm. The commutator of that residual with a unitary has norm at most $2\epsilon$. Using the same translation trick and the triangle inequality gives, with $m=r-a$,

```math
\boxed{\max_{1\le t\le m}D_-(t)\ \ge\
\frac{\left[D_+(a)-2\epsilon-\sum_{j=m}^{r-1}|c_j|D_+(j-m)\right]_+}
{\sum_{j=0}^{m-1}|c_j|}.}
```

Require a positive denominator. The test needs no exact zero and $a$ can be any selected forward time. A zero lower bound is inconclusive. For noisy data, use a simultaneous lower limit on $D_+(a)$ and upper limits on the subtracted terms. For example, if every estimated Gram entry is within $\eta$ in complex modulus, use $`\epsilon^2\le\Re(v^\dagger\widehat Gv)+\eta\|v\|_1^2`$. If this upper limit is negative the claimed error region is inconsistent. Keep the confidence statement simultaneous if fitting $c$ from the same data.

In a five-register example we add a coherent perturbation of strength $0.2$ radians. The [script](../../collection/Inside-Atlas/deadline.py) uses only forward trace lags to fit the coefficients, then forward contrasts through tick two. It predicts a reverse commutator norm of at least **1.325822** by tick three, rounded to six decimals. Full simulation gives **1.980395**. The ideal unitary maximum is two. This is a synthetic withheld calculation, with the device known to the experiment designer.

The [transcript](../../collection/Inside-Atlas/deadline.txt) also records 2,080 cyclic placements, twelve dense pulses and an enumeration of all 40,320 permutation matrices of size eight. The same end probes, $X$ on the first qubit and $Z$ on the third, made contact in 38,912 cases. We counted commutators on integer-valued arrays and cross-checked orbit ranks numerically. The theorem covers arbitrary qualifying finite unitaries.

## What this changes

In the [reconstructed graph](Reconstruction.md), any nontrivial arrow has a return path. If the initiating control has order $r$, that path takes at most $r-1$ ticks. Equivalently a closed finite unitary model cannot have a one-way connection between separate strongly connected components under the calibrated menu. An observed one-way link over a finite time could still indicate a long hidden cycle. The inequality gives a way of limiting that explanation.

[Montanaro](https://arxiv.org/abs/quant-ph/0504116) established a reversibility criterion for discrete quantum walks on directed graphs. Here the objects tested are conjugated actions on the full operator space, and the deadline uses the measured orbit of one action. The argument uses finite-dimensional linear algebra. No claim of priority is needed for this test.
