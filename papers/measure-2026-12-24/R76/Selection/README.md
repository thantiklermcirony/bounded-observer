# What fixes the strength of the phase response?

**R76 · Daniel John Murray · Bounded Observer programme**  
[Guide](../README.md) · [R75 setting](../../R75/Orientation/README.md) · [Calculation](check.py) · [Results](results.txt) · [Lean](Selection.lean) · [Compiler](Lean-log.txt)

Suppose a change of direction is applied twice to a detector. Could a previously possible yes-or-no test become impossible to perform? In the R75 response family, **keeping the full range of physical tests available selects unit phase gain in magnitude**. This uses probabilities in an interval. It requires no assumption about the length of an operator.

The selection needs two extra conditions. Repeating the response must act as a reversible change of description on unsigned tests, and the same scalar rule must apply at both stages without a hidden memory. A single shared random bit can defeat the second condition. We give an experimental control for that possibility.

## 1. Which tests remain possible?

Let $Z$ be a Hermitian involution with both signs present. A normalized positive price is an effect $0\le P\le I$. It can stand for a two-outcome test with yes probability $\langle P\rangle$. Take the [R75 form](../../R75/Orientation/README.md)
$$
J_Z^\lambda(P)=\frac{ZP+PZ}{2}-\frac{i\lambda}{2}(ZP-PZ),
\qquad \lambda\in\mathbb R.
$$
A single response is signed. To use a signed output again we extend the same linear map to differences of positive operators. Operationally this requires consistent subtraction across matched preparations. A pair of projective measurements generally implements a different operation.

For the same fixed gain at both stages, use $Z^2=I$ to get
$$
M_Z(P)=J_Z^\lambda(J_Z^\lambda(P))
=\frac{1-\lambda^2}{2}P+\frac{1+\lambda^2}{2}ZPZ. \tag{1}
$$
The action leaves each diagonal sector unchanged and multiplies every cross-sector entry by $-\lambda^2$.

**Selection theorem.** For this family the following are equivalent.

1. $M_Z$ sends effects to effects and every effect can occur as an output.
2. $|\lambda|=1$.
3. $M_Z(P)=ZPZ$ for all $P$.

Choose unit vectors $u,v$ of opposite signs. Put $w_\pm=(u\pm v)/\sqrt2$ and define the contrast

```math
x(P)=\langle w_+,Pw_+\rangle-\langle w_-,Pw_-\rangle=2\mathrm{Re}\,\langle u,Pv\rangle .
```

For every effect $-1\le x(P)\le1$, since this is the difference of two probabilities. The projector $E=|w_+\rangle\langle w_+|$ attains $1$. By (1), $x(M_Z(P))=-\lambda^2 x(P)$. Testing the output of $E$ gives $\lambda^2\le1$. Requiring just **one admissible input whose output is $E$** gives $\lambda^2\ge1$. Conversely conjugation by $Z$ is its own inverse on effects. This proves the equivalence in any finite dimension with a coherent pair. With only a single direction, or only commuting tests, the gain is invisible.

The same argument gives a measurable tolerance. If $x(M_Z(E))\ge-1-\epsilon$ and a permitted input attains output contrast at least $1-\epsilon$, then
$$
1-\epsilon\le\lambda^2\le1+\epsilon .
$$
The error budget must include uncertainties in preparation, the reference and both responses. This argument does not require the detector to return each test unchanged. Requiring $M_Z(E)=E$ would force $-\lambda^2=1$, impossible for real gain.

**What this replaces.** The [R75 calibration](../../R75/Orientation/README.md) matched Hilbert–Schmidt norms. Here only a sharp binary test and its availability under an unsigned change of convention matter. Their physical availability is a separate premise. R75's recovery of a price by an algebraic inverse at any nonzero gain does not imply it.

## 2. A rival that keeps the entire apparatus reversible

For $|\lambda|<1$, equation (1) is a noisy quantum channel on effects. It passes the upper bound and misses the sharp output. At $\lambda=1/2$ the largest possible absolute output contrast is $1/4$. The mathematical inverse, where defined, would turn an allowed sharp effect into an operator with a negative eigenvalue.

Yet an enlarged device can be reversible. Set $t=(1-\lambda^2)/2$ and store one bit coherently via the isometry

```math
V\psi=\sqrt t\,|0\rangle\psi+\sqrt{1-t}\,|1\rangle Z\psi .
```

Then $V^\dagger(I\otimes P)V=M_Z(P)$. A controlled $Z$ recovers the input if the flag remains accessible. The missing contrast concerns the system observed without that flag. Thus reversibility of the whole universe would still leave open what a bounded subsystem sees. Gains above unit magnitude already fail positivity on $E$.

## 3. A comparison with two independently controlled arms

Take commuting directions $A,B$, both Hermitian involutions. Select a price $P$ that preserves their joint sign, $[AB,P]=0$. For the two incident signs of a clock hop this works for the isolated exchange and a constant base. An entire edge price can also contain a neighboring hop that changes just one sign.

Set $P_0=(P+APA)/2$ and $P_2=(P-APA)/2$. Conjugating by $B$ gives the same split as by $A$. The first term preserves each sign, and the second flips both. Applying the two responses gives
$$
J_A^\lambda(J_B^\lambda(P))=AB(P_0-\lambda^2 P_2).
$$

For an independent comparison send the input through a balanced interferometer with controlled operations $A$ and $B$. Measure the same ordinary price in each output port and subtract. The two output amplitudes are $(A+B)\psi/2$ and $(A-B)\psi/2$. Keep the weights of the ports. The resulting observable is
$$
\frac{(A+B)P(A+B)-(A-B)P(A-B)}4
=\frac{APB+BPA}{2}=AB(P_0-P_2).
$$
No gain enters that last construction. Equality of the staged measurement and this direct comparison for one nonzero double flip forces $\lambda^2=1$. This equality can serve as an alternative experimental premise. The direct apparatus alone cannot establish the equality.

**A different comparator gives a different answer.** Measuring the joint parity times the price gives $ABP=AB(P_0+P_2)$. Agreement with that observable would require $\lambda^2=-1$ on a double flip. Interference between two alternatives and attaching their parity to the price are physically different prescriptions. R75 does not force a choice.

### A clock example

On a two-state active block take $A=Z=\sigma_z$, $B=-Z$, $E=(I+\sigma_x)/2$. A phase convention for the exchange is fixed by its Hermitian hopping amplitude. Compare the two eigenstates of $\sigma_x$ and subtract their expectations in the order plus then minus.

| Observable | Contrast |
|---|---:|
| Two staged responses | $\lambda^2$ |
| Direct arms | $+1$ |
| Joint parity times the price | $-1$ |
| Staged responses on an idle block with opposite constant signs | $-1$ |

For the active block $A=-B$, the interferometer reduces to a single occupied port with known sign. It still gives a reference based on an ordinary price. A single response using $A=Z$ has contrast $\lambda$ between the positive and negative $\sigma_y$ eigenstates. This last read needs a separately oriented phase reference.

In the [R75 clock](../../R75/Geometry/README.md), one can choose $P=(I+Y_i/g_i)/2$ on a gate of nonzero strength $g_i$. Its exchange has norm at most $g_i$ and preserves the product of the two incident signs. For the active example assume a full exchange block of that strength, including the corresponding data states. The [calculation](check.py) constructs a 70-configuration operator, verifies the selected gate, and exhibits leakage of the comparison when an adjacent gate is included. A separate prefix count covers the active and idle blocks of the 36-slope clock. These checks do not supply a physical meter for a signed response or a method of isolating a gate inside the running apparatus.

## 4. What associativity can select

Extend the displayed bilinear formula for $J$ to Hermitian operands, writing $A\diamond P=J_A^\lambda(P)$. For arbitrary Hermitian $A,B,P$ expansion gives
$$
\frac{A\diamond(B\diamond P)+(P\diamond B)\diamond A}{2}
-\frac{APB+BPA}{2}
=\frac{1-\lambda^2}{4}[A,[B,P]]. \tag{2}
$$
This compares both operand orders. A single order can retain other terms when joint parity changes. The signed product $\diamond$ itself is generally nonassociative even at unit gain.

Combine its order-even and order-odd parts as two components of an ordered quantity

```math
A\star P=\frac{A\diamond P+P\diamond A}{2}
+i\,\frac{A\diamond P-P\diamond A}{2}
=\frac{1+\lambda}{2}AP+\frac{1-\lambda}{2}PA .
```

Extend $\star$ complex bilinearly. Its associator is
$$
(A\star B)\star P-A\star(B\star P)
=\frac{1-\lambda^2}{4}[B,[A,P]].
$$
The triple $A=B=\sigma_z$, $P=E$ already has a nonzero double commutator. Thus associativity on this algebra selects ordinary or reversed multiplication. The derivation assumes that the odd channel enters with coefficient $i$ in the chosen units. If its conversion is $i c$ instead, only $|c\lambda|=1$ follows. The interval argument in section 1 avoids that conversion. These are conditional characterizations within complex quantum mechanics.

## 5. A single hidden bit can fool the two-stage experiment

Let each gain be $r=\pm1$ with probability $p$ of the positive sign. A one-stage average looks exactly like a fixed gain $m=2p-1$. Two stages on the active block read $\mathbb E[rs]$, where $s$ is the second sign. If the reference bit is retained then $s=r$. If refreshed independently with the same distribution the mean product is $m^2$.

| Positive sign probability | One-stage contrast with oriented reference | Shared bit, two stages | Refreshed bits, two stages |
|---:|---:|---:|---:|
| 1 | 1 | 1 | 1 |
| 3/4 | 1/2 | 1 | 1/4 |
| 1/2 | 0 | 1 | 0 |

In the last row **the average one-stage read is exactly the symmetric rule, yet every even sequence with the same bit on a pure flipping component gives the unit-gain result**. The averaged one-stage map fails to compose as a memoryless rule. On that component the coefficient contains $r^n$ for $n$ steps, which is precisely one for even $n$.

There is a robust statement for arbitrary real gains $r,s$ satisfying the separate order bounds $|r|,|s|\le1$. The pointwise identity
$$
(1-r^2)+(1-s^2)+(r-s)^2=2(1-rs)
$$
shows that an active contrast of at least $1-\epsilon$ bounds the expectation of each nonnegative term by $2\epsilon$. A perfect contrast forces matched unit signs almost surely. It still leaves their common mean undetermined. Without the separate bounds, reciprocal gains such as $2$ and $1/2$ could also pass the product test.

**Proposed control.** Randomly pair separately prepared references between stages. Match the one-stage statistics and check the commuting and idle controls first. Compare retained and refreshed contrasts on the same active input family. A difference of $4p(1-p)$ is predicted for the shared-bit example. Other memory or drift could also produce a difference. Even a null difference requires evidence for independence, signed readout access and the stated phase preparation. There are no laboratory results here.

## Scope and replay

Run **python -B check.py** and **lean -DwarningAsError=true Selection.lean** using the [shared environment](../Checks.md). The [22 Lean statements](Selection.lean) cover the spectral entry factors, interval and tolerance implications, the abstract sharp test theorem, associative and insertion identities in a ring, polarization and the algebra of the hidden reference. The Hilbert-space construction, physical interpretation, spectral compression and experimental protocol are written arguments. The [numerical replay](results.txt) checks finite operators, exact combinatorial counts and sign mixtures. This work identifies conditions on a response. It does not derive its existence or its coupling to gravity.
