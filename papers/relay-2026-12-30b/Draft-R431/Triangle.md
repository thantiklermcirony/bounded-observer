# The largest entry can give the wrong certificate

**Daniel John Murray · Bounded Observer R431 · 30 December 2026 · Written counterexample for review**

[Guide](README.md) · [Direction test](Directions.md) · [Exact calculation](triangle.py) · [Output](triangle.txt)

On a forest, checking any one nonzero signed coefficient per edge can complete the test of a proposed pair law. On a triangle, **even the unique largest entry in absolute value on every edge can agree with a false law**. The following example needs just three qubits. One additional spectator bit makes the agreement persist through a further derivative.

## 1. Two different motions

Use the signed responses, calibrated spin axes and normalized trace of [the direction test](Directions.md). For three active qubits set

```math
\begin{aligned}
D(a,b)&=\sum_{1\le i<j\le3}\big[aX_iX_j+b(Y_iY_j+Z_iZ_j)\big],\\
T(s,t)&=sXXX+t(XYY+YXY+YYX+XZZ+ZXZ+ZZX).
\end{aligned}
```

Juxtaposition in a three-letter string denotes the tensor product in site order. Take the proposed and actual generators to be

$$
H_0=D(29,-25),\qquad H_1=D(20,-24)+T(28,-7).
$$

All three edges of $H_0$ have the same invertible coupling $J=\mathrm{diag}(29,-25,-25)$. The visible pair coupling of $H_1$ is $M=\mathrm{diag}(20,-24,-24)$. The three-body term is orthogonal to every pair in the trace inner product.

Both models have zero fields. All first derivatives between single-site Pauli probes therefore vanish. For the second derivatives use the local Gram matrix $G_i$ and the sum of pair cofactors $C_{ij}$ in [Directions](Directions.md). The same quantities apply at every vertex and edge by permutation symmetry.

| Contribution | Diagonal of $G_i$ | Diagonal of $C_{ij}$ |
|---|---|---|
| Proposed pair terms | $(1682,1250,1250)$ | $(625,-725,-725)$ |
| Actual pair terms | $(800,1152,1152)$ | $(576,-480,-480)$ |
| Actual three-body term | $(882,98,98)$ | $(49,-245,-245)$ |

All off-diagonal entries vanish. For $D(a,b)$ the two incident edges give $G_i=2\mathrm{diag}(a^2,b^2,b^2)$, and $C_{ij}=\mathrm{diag}(b^2,ab,ab)$. For $T(s,t)$ the three slices at the remaining site are

```math
\begin{pmatrix}s&0&0\\0&t&0\\0&0&t\end{pmatrix},
\qquad
\begin{pmatrix}0&t&0\\t&0&0\\0&0&0\end{pmatrix},
\qquad
\begin{pmatrix}0&0&t\\0&0&0\\t&0&0\end{pmatrix}.
```

They give $G_i=\mathrm{diag}(s^2+2t^2,2t^2,2t^2)$ and $C_{ij}=\mathrm{diag}(t^2,st-t^2,st-t^2)$. The pair terms have identity on the third site, so the two contributions add without interference. The last two rows sum to the first. Thus **all** second derivatives agree, including the cross-site ones. These equalities hold in any common choice of axes.

## 2. A laboratory in which the largest entry agrees

Choose identical right-handed laboratory frames at all three sites so that the original $X$ direction has laboratory coordinates

$$
w=(\sqrt2,\sqrt{15},\sqrt3)^\top/\sqrt{20}.
$$

Such a rotation exists since $w$ is a unit vector. Use that same rotation for both laws and every measurement. Equal transverse coefficients give

$$
J_{\rm lab}=54ww^\top-25I,\qquad
M_{\rm lab}=44ww^\top-24I .
$$

Both have entry $(1,1)$ equal to $-98/5$. The proposed diagonal is $(-19.6,15.5,-16.9)$, and the largest off-diagonal magnitude is $54\sqrt{45}/20<19.6$. The actual diagonal is $(-19.6,9,-17.4)$ and the largest off-diagonal magnitude is $44\sqrt{45}/20<19.6$. Thus the selected entry is strictly the largest in magnitude for both matrices. The signed first derivative with one-site input and pair output that reads this entry agrees on every edge.

The source of the failure is explicit. The difference of the pair couplings is $10ww^\top-I$. Every common unit probe direction $u$ with $(u^\top w)^2=1/10$ satisfies $u^\top(J_{\rm lab}-M_{\rm lab})u=0$. This one coefficient can miss the difference in a whole row.

**The directional test rejects the rival.** Use the original $X,Y$ as $x,z$ in [Directions](Directions.md). On all edges $z^\top JJ^\top x=0$ and $`J^\top x/\|J^\top x\|=X`$. The aligned $XX$ coefficient is 29 in the proposal and 20 in the rival. In the laboratory this is the coefficient in directions $w,w$. Equivalently, the input $Y_i$ and output $Z_iX_j$ in the original axes give derivatives $-58$ and $-40$. The difference is between the largest **entry** in a specified table and the independently chosen directions of the test.

These examples form a family. For $\lambda>0$ use pair parameters $((\lambda+9)/2,-(\lambda+1)/2)$ for the target and $((\lambda-9)/2,-(\lambda-1)/2)$ for the rival, adding $T(4\sqrt\lambda,-\sqrt\lambda)$ to the latter. Substitution into the formulas above gives the same Gram and cofactor equalities. The pair difference remains $10ww^\top-I$. At $\lambda=49$ the displayed strict inequalities hold, so they persist on an open interval of this parameter.

## 3. An extra derivative with an unobserved sign

The first example can be distinguished by a third derivative. With $Y_1$ as input and $Z_1$ as output it gives zero for $H_0$ and $783328$ for $H_1$. Now add one unmeasured qubit and use

$$
H_2=D(20,-24)\otimes I+T(28,-7)\otimes Z .
$$

All preceding first- and second-order agreements still hold since $\tau(Z^2)=1$ and all pair coefficients are unchanged. The directional rejection still holds too.

In fact **every odd derivative** between singletons vanishes for both $H_0$ and $H_2$. In a nonzero Pauli commutator there are an odd number of sites with two distinct nonidentity axes. For a generator term on $k$ active sites, multiplication therefore changes active support size by $k-1$ modulo two. A return from a singleton to a singleton uses an even number of pair terms. At odd total order it would need an odd number of triple terms. For $H_0$ there are none. For $H_2$ the commuting spectator labels then leave a single $Z$ on that qubit, killed by the normalized trace.

Thus through order three all singleton data agree even with the extra largest-entry tests. The fourth derivative of the $X_1$ self-response is $225000000$ for $H_0$ and $290028096$ for $H_2$, as checked by the [direct Pauli calculation](triangle.py). The example concerns a finite list of tests.

## 4. A second example using a classical mixture

For an alternative failure at a nonzero entry, use the target $D(8,2)$. Take two independent fair signs $P,Q$ on a four-dimensional spectator, represented by commuting diagonal matrices with all four joint sign pairs once. Use the same pair coefficients on every link,

```math
A=2-\sqrt6\,P+\sqrt{35}\,Q,\qquad
B=(4-2\sqrt6\,P+\sqrt{35}\,Q)/5,
\qquad H_3=D(A,B)+T(6,1)\otimes I .
```

Here $D(A,B)$ tensors each indicated Pauli term with its spectator coefficient. The normalized averages of $A^2,AB,B^2$ are $45,11,3$. The pair terms therefore give Gram diagonal $(90,6,6)$ and cofactor diagonal $(3,11,11)$. The triple adds $(38,2,2)$ and $(1,5,5)$ respectively. Their sums agree with $D(8,2)$.

Choose transverse unit vectors $v_1,v_2,v_3$ separated by $120$ degrees in the original $YZ$ plane. For the first laboratory axis at site $i$ use $`(X+\sqrt{10}\,v_i)/\sqrt{11}`$, identifying $X$ with its unit direction. For any two sites the selected entry of the proposed law is $(8-5\cdot2)/11=-2/11$. The rival gives $\tau(A-5B)/11=-2/11$ as well. The aligned $XX$ test instead gives 8 and 2.

The [replay](triangle.txt) uses integers and rational numbers, with exact squared comparisons for the rotated entries. It tests synthetic Hamiltonians. The counterexamples leave the [forest result](../Draft-R430/Forest.md) and the direction-dependent certificate intact.
