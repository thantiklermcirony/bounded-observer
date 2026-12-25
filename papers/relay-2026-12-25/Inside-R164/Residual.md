# How large can an oriented signal be with four or more directions?

[Overview](README.md) · [Response](Response.md)

**R164 · A quantitative test of the plane condition**

An exact plane law with four independent controls rules out a nonzero oriented trace on any three of them. What if the measured law is only approximate? The result below bounds the possible signal in terms of a measured double-commutator error. The estimate does not grow with the number of internal levels.

## 1. Assumptions and bound

Let $S$ be a real linear space of Hermitian matrices, of real dimension at least four. Write $\tau=\mathrm{Tr}/D$ for the normalized trace in matrix dimension $D$, $h(U,V)=\tau(UV)$ on Hermitian matrices, and $`\|T\|_2^2=\tau(T^\dagger T)`$ on all matrices. All orthogonality and unit lengths in this note refer to $h$. Use the ordinary commutator $[U,V]=UV-VU$.

Fix one coefficient $k>0$. Assume the error bound

```math
E(U,V)=[U,[U,V]]-kV,\qquad \|E(U,V)\|_2\le\delta
```

for every ordered orthonormal pair in $S$. This concerns the full response. A bound on just its projection onto the chosen control space is insufficient for the following proof. No bound on the operator norms of the generators is assumed.

Define the real alternating form

$$
f(X,Y,Z)=\frac{\tau(Z[X,Y])}{2i}.
$$

Reality follows from Hermiticity and alternation from trace cyclicity. For orthonormal $X,Y,Z$ put $a=k+\delta$. Then

```math
\boxed{\displaystyle
4|f(X,Y,Z)|^2\le
\min\left\{a,\ \frac{49\delta^2 a}{9k^2},\
2\delta+\frac{16\delta^2}{9a}\right\}.}
```

In particular,

$$
|f|\le\frac{7\delta\sqrt{k+\delta}}{6k},
\qquad |f|^2\le\frac{2\delta}{3}.
$$

The first estimate is linear to leading order for small error at fixed $k$. The second remains useful without a lower bound on the common coefficient. For a general triple multiply the bound on $|f|$ by the square root of its $h$-Gram determinant. This follows by orthonormalizing its span and using alternation. A dependent triple has zero signal.

Thus a lower confidence limit $b$ on the absolute oriented signal of an orthonormal triple forces a defect of at least $3b^2/2$ in four or more directions on the same confidence event. A large signal could exclude an extra independent direction obeying the same response law. It cannot count physical spatial dimensions without an independent identification of the controls and their normalization.

## 2. Six residuals suffice for a given triple

Take a unit $W$ perpendicular to $X,Y,Z$ in $S$. For this triple the only error estimates required are those on

$$
(X,Y),\quad(W,Z),\quad
\left(\frac{X\pm W}{\sqrt2},Y\right),\quad
\left(\frac{W\pm Y}{\sqrt2},X\right).
$$

Each sign is a separate pair. These are requirements on mean operators and their norms. Converting readings to such bounds, including uncertainty in the frame, is a separate measurement problem. If the triple or the fourth direction is selected from data, the reported uncertainty must cover that selection.

**Mixed commutator.** Put

$$
P=[[X,Y],W],\quad Q=[[Y,W],X],\quad R=[[W,X],Y].
$$

Jacobi gives $P+Q+R=0$. Subtracting the two errors for $(X\pm W)/\sqrt2$ against $Y$ gives $Q-P$. The other two signed errors give $P-R$. Their norms are each at most $2\delta$. Since $3P=(P-Q)+(P-R)$,

```math
\|P\|_2\le4\delta/3 .
```

**Two trace comparisons.** Let $A=-i[X,Y]$ and $\mathcal D V=[W,[W,V]]$. Cyclicity gives $`h(V,[U,[U,V]])=\|[U,V]\|_2^2`$. In particular,

```math
\|A\|_2^2\le a,\qquad
t=h(Z,\mathcal D Z)=\|[W,Z]\|_2^2\le a.
```

Since $|h(Z,A)|=2|f|$, Cauchy immediately gives $4|f|^2\le a$. Next,

```math
|h(\mathcal D Z,A)|
=|\tau([W,Z]^\dagger[W,A])|
\le \sqrt t\,\frac{4\delta}{3}.
```

This step uses the mixed bound just proved, since $[W,A]=iP$. Comparing $\mathcal D Z$ with $kZ$ yields

$$
2k|f|\le\delta\sqrt a+\tfrac43\delta\sqrt t
\le\tfrac73\delta\sqrt a .
$$

For the estimate uniform in $k$, compare $\mathcal D Z$ with $aZ$ instead. The same error ball gives

```math
\|aZ-\mathcal D Z\|_2^2
=\delta^2-2\delta(t-k)+\|\mathcal D Z-kZ\|_2^2
\le 2\delta(a-t).
```

Consequently

$$
2a|f|\le
\sqrt{2\delta a}\sqrt{a-t}+\tfrac43\delta\sqrt t
\le \sqrt{2\delta a+16\delta^2/9}\sqrt a .
$$

Combining $4|f|^2\le 2\delta+16\delta^2/(9a)$ with $4|f|^2\le a$ gives $|f|^2\le 2\delta/3$ by splitting at $a=8\delta/3$. At $\delta=0$ the signal vanishes exactly.

No extra direction can be omitted from the logic. Three Pauli matrices on their own obey the exact response with $k=4$ and have $|f|=1$. The fourth direction was needed to turn the ordinary commutator into a constrained mixed response.

## 3. How much can the rate improve?

The linear dependence at fixed $k$ is necessary. A four-dimensional matrix example also puts the optimal coefficient in the uniform squared bound between $3/5$ and $2/3$.

Let $\Gamma_1,\ldots,\Gamma_4$ be four pairwise anticommuting Hermitian involutions. A concrete choice, with the ordinary Pauli matrices, is

$$
\sigma_x\otimes I,\quad \sigma_y\otimes I,\quad
\sigma_z\otimes\sigma_x,\quad \sigma_z\otimes\sigma_y.
$$

Put $L=-i\Gamma_1\Gamma_2\Gamma_3$, $W=\Gamma_4$, and

$$
U_j=(cI+sL)\Gamma_j,\quad j=1,2,3,\qquad
c^2+s^2=1,\quad c\ge1/2,\quad s\ge0 .
$$

The matrix $L$ is a Hermitian involution commuting with the first three generators and anticommuting with $W$. Distinct ordered Clifford monomials are orthogonal in the normalized trace. Indeed any nonidentity monomial changes sign by conjugation by some generator. Hence $U_1,U_2,U_3,W$ form a traceless orthonormal frame. Direct multiplication gives

$$
f(U_1,U_2,U_3)=\tau\big(L(cI+sL)^3\big)=s(3-2s^2).
$$

**Exact maximum residual.** For $k=4$ the largest norm over all orthonormal pairs in this space is $\delta=8cs$. To check every pair, rotate the first three directions so that the first input is $H=uU_1+vW$, $u^2+v^2=1$. Such proper rotations preserve $L$ and $W$ and are implemented by conjugations generated by the products $\Gamma_i\Gamma_j$ among the first three axes. A basis of its perpendicular space is $U_2,U_3,V$ with $V=-vU_1+uW$.

For $j=2,3$, expanding the brackets gives

```math
E_4(H,U_j)=4s\left[
 (2c^2u^2-v^2)L\Gamma_j
 +2csu^2\Gamma_j-3cuv\,L W\Gamma_1\Gamma_j
\right],
```

$$
E_4(H,V)=4s\left[-usW+vL\Gamma_1\right].
$$

Here the subscript on $E$ denotes the chosen coefficient. These three error vectors are mutually orthogonal by their distinct monomials. Their squared norms for $j=2,3$ and for $V$ respectively are

$$
16s^2(4c^2u^4+5c^2u^2v^2+v^4),\qquad
16s^2(u^2s^2+v^2).
$$

The first parenthesis is at most $4c^2$ since the difference is $3c^2u^2v^2+(4c^2-1)v^4$. The second is at most one. This bounds every unit second input by linearity and orthogonality. Equality occurs at $u=1$ on $U_2$. As $s$ tends to zero from above, $|f|/\delta$ tends to $3/8$. No uniform estimate of smaller asymptotic order in $\delta$ can hold even at $k=4$.

**The coefficient independent of $k$.** Set $c=s=1/\sqrt2$ and now take $k=14/3$. Subtract $2/3$ times the second input from each of the three errors just computed. Orthogonality is preserved. The squared norms become

$$
100/9-4u^2(1-u^2),\qquad 100/9-4u^2
$$

for $U_2,U_3$ and $V$ respectively. Therefore $\delta=10/3$ and $|f|^2=2=3\delta/5$. This gives the stated lower limit on the optimal uniform coefficient. The examples are mathematical constructions. They contain no measurements of nature.

