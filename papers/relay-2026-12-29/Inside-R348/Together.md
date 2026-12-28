# Two observers can be right separately and wrong together

[Study guide](README.md) · [Try it](index.html) · [General proof](Returns.md) · [Exact replay](sparse.py) · [Output](sparse.txt)

Imagine two people each learning every operation on their own instrument. They can make as many private comparisons as they like. They can even pool both catalogues and compare every pair of single operations. Must they know whether they operate on different parts of the world?

**No.** In this example there is a whole continuous family of possible relationships. One comparison of two orders is sufficient to reveal the relevant difference. It requires access to a relative phase.

## Four operations and a parameter neither sees alone

Write $X,Z$ for the bit flip and sign flip on two states. On a four-dimensional space choose $U=I$. Use the normalized trace $\tau=\mathrm{tr}/4$ and axes

$$
A=X\otimes I,\qquad A'=Z\otimes I,
$$

$$
B=c I\otimes Z+s Z\otimes X,\qquad B'=c I\otimes X-s Z\otimes Z,
\qquad c=\cos\theta,\quad s=\sin\theta.
$$

The tensor notation here constructs candidate worlds for comparison. The observer receives only the labelled comparisons. Take $0\le\theta\le\pi/2$. Alice controls $A,A'$. Bob controls $B,B'$. Both can choose identity.

**What stays hidden.** In each private pair the two operations are self-adjoint involutions and anticommute. Every word reduces to a sign times identity, either generator or their product. Each nonidentity member of this reduced list has trace zero. Thus all private word comparisons are independent of $\theta$, including arbitrary lengths. In the joint five-letter alphabet, the Gram of the individual operations is identity for every $\theta$, by Pauli orthogonality. Even knowing the full overlap of the two private linear spans would not help. Their traceless parts are orthogonal.

**What changes.** Compare the history with Alice's first action followed by Bob's first action to the reversed history. The normalized return is

$$
g=\tau((BA)^\dagger AB)=\tau(ABAB)=c^2-s^2=\cos(2\theta).
$$

Conjugation by $A$ reverses the second term of $B$ and fixes the first. The mixed terms have zero trace. Equivalently,

$$
\tau([A,B]^\dagger[A,B])=2(1-g)=4s^2 .
$$

At one end of the family, $g=1$ and the two algebras commute. At the other, $g=-1$ and the two orders differ by a minus sign. The number $g$ resolves $\theta$ on the specified interval. A single comparison would not identify an arbitrary unknown family of devices.

**Why this matters for a subsystem.** In all cases the joint algebra is the full four-dimensional matrix algebra. Indeed $I\otimes Z=cB-sA'B'$ and $I\otimes X=sA'B+cB'$. These and Alice's pair generate every matrix. Each private algebra is a full two-by-two matrix algebra. Yet only at $\theta=0$ are they commuting algebras of independent factors of this joint space. A simultaneous change of coordinates cannot turn a nonzero commutator into zero.

The strictly necessary distinction here is between private tests and **joint ordered histories**. No table of individual one-step overlaps separates the family. A two-step coherent comparison does. Ordinary channel measurements on the two orders alone cannot observe a global minus sign. In the ideal model one may place the two ordered products on separate paths of a control, start the four-state target maximally mixed, then interfere the paths. A balanced sign measurement on the control has mean $`\mathrm{Re}\,g`$ when the implementations share a phase convention and preserve coherence. This requires controlled operations or an equivalent reference. Knowledge of separate black-box channels alone does not grant it.

## An exact computational check

The [rational test](sparse.py) uses $(c,s)=(1,0),(4/5,3/5),(3/5,4/5),(0,1)$. It finds $g=1,7/25,-7/25,-1$. All four joint algebras have dimension 16. At the two endpoints the complete depth-five table contains 9,765,625 complex positions. The breadth-first procedure recovers all forecasts with 1,072 queries, including repeated entries. This is a count of exact queries, with no sampling guarantee. The two-step order test alone is enough to separate these four cases.

The example identifies a precise form of relational information. It does not imply anything about awareness or a person's emotional state. It illustrates why combining complete individual models can still miss a physical relation.
