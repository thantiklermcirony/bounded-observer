# An entire family hidden from one question

**Daniel John Murray · R397 · An explicit indistinguishability theorem**

[Main result](Pair.md) · [All compatible generators](Classes.md) · [Simulation and exact polynomial calculation](family.py) · [Output](family.txt)

A common objection to an example with identical timing curves is that a different drive, a more careful spectral measurement or a longer history could tell the mechanisms apart. Here is a family for which a whole class of such attempts necessarily fails.

Take three qubits. Products omit identity factors. Write $p\in[0,1]$, $c=\sqrt{1-p}$ and $s=\sqrt p$. Install
$$
 Q_1=Z_1,\quad Q_2=Z_2,\qquad
 A_1=X_1+Z_2 X_3,\quad
 A_2=c(X_2+Z_1 X_3)+s(Z_1Y_2 Z_3+Z_2Y_3).
$$
The free generator of [Pair](Pair.md) is $H=A_1+A_2$. Here we additionally allow independent drives $uA_1+vA_2$ with arbitrary real coefficients, even varying in time. This is an explicit construction. The free timing conditions alone do not entitle the observer to either drive.

## 1. Exact agreement under every drive

For any two values of $p$ there is a unitary identifying **the entire triple** $(A_1,A_2,Q_1)$ in the two realizations. There is also such a unitary for $(A_1,A_2,Q_2)$, generally a different one. There is no unitary identifying all four operators if $p$ differs.

To prove this, put
$$
 B=X_1,\quad M=Z_1 S,\quad S=c X_3+sY_2 Z_3,\quad
 K=Z_2 X_3,\quad N=cX_2+sZ_2Y_3.
$$
Then $A_1=B+K$, $A_2=M+N$. These are two commuting pairs of Pauli degrees of freedom. More precisely $B,M$ are anticommuting Hermitian signs, $K,N$ are another anticommuting pair, and every member of one pair commutes with both members of the other. The only cancellation needing attention is $[S,N]$. The terms $[cX_3,s Z_2Y_3]$ and $[s Y_2Z_3,cX_2]$ cancel. Also $S$ commutes with all four signs. Its trace is zero and $Q_1=MS$.

Extract the two pairs by their sign eigenspaces as in [R396](../Draft-R396/Controls.md). The remaining multiplicity is two, on which the traceless sign $S$ has eigenvalues $+1,-1$. In these coordinates all three operators have a common representation independent of $p$. For the second question conjugate by the inverse of the rotation $R$ in [Classes](Classes.md), then exchange sites 1 and 2 and interchange the names of the drives. This gives the first construction with $s$ replaced by $-s$. The argument is unchanged.

Finally $P$ from Pair is computed by addition, multiplication and adjoints from the four installed operators, and equals $pI$. A common unitary preserves this scalar. Thus the two separate identifications cannot be chosen consistently when the parameters differ.

The following consequences hold.

* Every static generator $uA_1+vA_2$ has eigenvalues $0$ four times and $\pm2\sqrt{u^2+v^2}$ twice each, counting multiplicities even when all vanish. The same unitary for the drive pair intertwines every pulse sequence.
* If the source starts tracial, any apparatus can use both drives and **one** of the two question operators. All outcome probabilities agree across the family. This includes histories of arbitrary length, choices conditioned on previous answers, coherent couplings to the available operators and reference systems initially independent of the source. The identifying unitary on the source intertwines each step and preserves the tracial state. An independent preparation axis could break this premise.
* Even choosing a different sign for the second read of an uninterrupted tracial pair reveals nothing. The cross correlation is zero. In the coordinates of the first proof, conjugating $Q_1$ under any time-dependent drive keeps it in the span of $Q_1,i B Q_1,B S$. Each is trace-orthogonal to $Q_2$ in the original display. Interchange questions for the reverse order. This statement concerns one sign read at each end. Reading **both** signs at both ends gives the joint change statistic of Pair.

Thus access to how two questions relate is a separate resource from knowledge of the spectrum and the history of either question. The conclusion concerns specific interfaces. It makes no claim that all measurements of a quantum system reduce to these operations.

## 2. Opening the second interface

At $u=v=1$, a phase reversal of the second sign halfway through the first sign's return gives disagreement effect $pI$. Recording the middle answer instead gives $pI/2$. These follow from Pair and hold even with unknown input. At $p=0$ the device is a direct sum of two endpoint sign orientations. At $p=1$ the free evolution has a hidden spectator in addition to the four-dimensional linked motion. For $`0<p<1`$ the free generator and both questions already generate the full eight-dimensional matrix algebra.

Another test adds the fixed field $Q_1+Q_2$. Define
$$
 C_{1j}(t)=\tfrac18\mathrm{Tr}
 \big(e^{itH'}Q_1 e^{-itH'} Q_j\big),
 \qquad H'=A_1+A_2+Q_1+Q_2 .
$$
The exact integer Pauli calculation in [family.py](family.py) gives
$$
 C_{11}^{(6)}(0)=-832-64p,\qquad C_{12}^{(6)}(0)=320p .
$$
For each derivative through order 13 the dependence is affine in $p$. A fixed mixture of endpoints with mean $p$ has those same derivatives. At order 14 the interior value minus the mixture becomes $-7012352p(1-p)$ for $C_{11}$ and $5963776p(1-p)$ for $C_{12}$. To reproduce, start at $Q_1$ and apply $`i[H',\,\cdot\,]`$ successively. In the Pauli word basis each nonzero bracket carries a real integer factor $+2$ or $-2$ times its generator coefficient. Keep powers of $c,s$ formally and replace their squares by $1-p,p$ after extracting the requested coordinate. The code checks that no odd powers remain there.

High derivatives are unnecessary in the proposed numerical comparison. At time $\pi$, the tracial $C_{11}$ for $p=1/2$ is about 0.174838. The equal mixture gives about 0.676236, a gap of 0.501399 **in correlation**. The corresponding agreement-probability gap is half as large. This is a prediction for the specific family above with the added field and tracial preparation. A bias field probes details outside the free record table. The values are synthetic, with no claim that a physical system realizes them.

For context see [Burgarth and Yuasa on quantum system identification](https://arxiv.org/abs/1104.0583). The operations available to the observer are part of the identification problem. The examples here specify those operations in each comparison.
