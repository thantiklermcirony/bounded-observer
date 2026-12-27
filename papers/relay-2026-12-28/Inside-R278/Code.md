# One operation for the whole input space

[Guide](README.md) · [Single-setting recovery](Reader.md) · [Mathematical constructions](overlap.py) · [Reference test](fixed.py)

An early label must keep its probability even if the reader later changes plans. A further constraint appears when the same later operation must also work on superpositions of incoming records. This section treats a fixed source code, as distinct from optimizing over preparations.

## 1. The full table matters

Let $X$ be an isometry from the permitted source space into the physical system. The earlier reading uses orthogonal projectors $P_i$ summing to identity. It leaves the branch $P_i X$ in place and stores the label in a separate pointer. A later operation cannot act on that pointer, on the logical label or on an external reference. Define

$$
 F_i=X^\dagger P_iX,\qquad Y=[P_0 X,\ldots,P_3 X],\qquad
 K=Y^\dagger E Y ,
$$

where $E$ is its later pass effect. Then $Y^\dagger Y=\mathrm{diag}(F_i)$. A common effect with certain pass when the earlier reading is omitted has $EX=X$, and therefore $E\ge XX^\dagger$. This follows by writing $E-XX^\dagger=(I-XX^\dagger)E(I-XX^\dagger)$. Consequently

```math
 [F_i F_j]_{ij}\ \preceq\ K\ \preceq\mathrm{diag}(F_i).
```

This is an order on block matrices. The off-diagonal blocks need not be Hermitian separately. It controls a coherent reference and all superpositions of the branch columns. For an input maximally entangled with an inaccessible reference of dimension $d$, the unnormalized joint pointer and reference state on pass is $K^T/d$ in the displayed label order. With only one initial state $x$, the diagonal floor is $\langle x,F_i^2x\rangle$ when the full code must pass. It exceeds or equals the single-source floor $\langle x,F_i x\rangle^2$ by exactly the variance of $F_i$ in $x$.

If a specified accessible subsystem $L$ must suffice, use as $E$ the support projector of $`\mathrm{tr}_{\bar L}XX^\dagger`$ on $L$ tensored with identity elsewhere. This is the least allowed local effect, because its complement can have no weight on the reduced support. In full rank the only certain-pass test always passes. Tiny positive eigenvalues matter for exact support, so this inference requires separate analysis under noise.

## 2. A concrete inconsistent prescription

Suppose someone proposes later amplitudes $H_{ji}=\chi_{ji}U_j X/4$ for the four stored earlier labels $i$ and four later outcomes $j$, with fixed isometries $U_j$ and signs obeying $\sum_j\bar\chi_{ji}\chi_{jk}=4\delta_{ik}$. The proposal has full Gram $\mathrm{diag}(I/4)$ regardless of the source. The actual earlier columns have Gram $\mathrm{diag}(F_i)$.

A single global isometry on the system, leaving the pointer alone, produces these exact amplitudes if and only if $F_i=I/4$ for all $i$, allowing adequate spare output space. Necessity is inner-product preservation, and sufficiency follows by matching equal-Gram columns on their span and completing orthonormal bases. Summing the columns handles omission. This is precisely where a rule for relabeling histories can cease to be a physical operation. On a fixed code the operator discrepancy is $`\max_i\|F_i-I/4\|`$. For a single measured input with first probability 0.95 the discrepancy is at least 0.70.

The [test](fixed.txt) includes a compatible preparation, fifty generic alternatives and the coherent reference. Local implementation may require more than equality of the global Gram matrices. This issue also arises in discussions of [which input spaces admit common reconstruction](https://arxiv.org/abs/1807.06041) and [interior operators that depend on a physical intervention](https://arxiv.org/abs/1910.11346).

## 3. Can all intermediate pass tables be realized by a qubit?

For a designed encoding the answer is yes. Given positive $F_i$ with sum identity, choose $W_i$ onto $R_i$ with $W_i^\dagger W_i=F_i$. Stack these maps into an isometry $W$ and let $S$ be their block diagonal. Put $R=\bigoplus_i R_i$. The interval in section 1 is $S^\dagger WW^\dagger S\le K\le S^\dagger S$. The upper bound forces $K$ to vanish on the kernel of $S$. Using a right inverse on the range gives $K=S^\dagger M S$ for $WW^\dagger\le M\le I$.

Let $C$ apply Pauli $i$ on $D$ controlled by $R_i$. Prepare $X=C(\Phi_{BD}\otimes W)$ and retain $R$ in the accessible system. This $X$ is the same for every allowed $K$. For a chosen $M$ use the unitary

$$
 U=I_D\otimes\sqrt M+i Z_D\otimes\sqrt{I-M}
$$

and the Bell effect obtained by conjugating the original $BD$ projector with $CU$. The square roots commute. The compression of $U$ to $\Phi$ is $\sqrt M$ since the expectation of $Z_D$ vanishes. Thus the early columns are $C(\Phi\otimes S)$ and the later yes Gram is exactly $K$. This construction makes a real qubit algebra available on $DR$ without reading the protected pointer. It relies on the auxiliary label in the encoding.

For an allowed omission failure probability $\epsilon$, replace the lower endpoint by $K\succeq0$ and $J^\dagger KJ\succeq(1-\epsilon)I$, where $Jx=(x,x,x,x)$. The same construction with $0\le M\le I$ suffices. When only $D$ is available for a unitarily rotated mirror qubit, perfect omission forces a single rotated Bell vector tensored with a spectator isometry. Then $F_i=p_iI$ and $K_{ij}=p_ip_jI$. The larger interval requires the stated access.

## 4. The order of a measurement is itself a record

[The supporting proof](overlap.py) also bounds how accurately a late unitary on accessible wires can behave as if a mirror Pauli had acted **before** the protected reading. Let the early and mirror Bell probabilities on every input be at least $\cos^2 a,\cos^2 b$ with angles in $[0,\pi/2]$. Write $\delta=\max(0,\pi/2-2a-2b)$. In the coherent experiment allowing either skip or a stored Bell test the worst amplitude error of that reordering is at least $2\sin(\delta/2)$. Requiring exact action on skip strengthens the measured-branch lower bound to $\sqrt2\sin\delta$ for a unitary without pointer access. The source notes give the angle inequalities and examples attaining both. [The replay](overlap.txt) checks constructed tables and complex codes. A genuine later action can still take place. The bound tests whether the order can be exchanged consistently.
