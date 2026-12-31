# From two-site preparations to the whole many-qubit state space

**Daniel John Murray · Bounded Observer R514 · Written theorem for review**

[Guide](README.md) · [Common controls](Controls.md) · [Calculation](frames.py) · [Output](frames.txt)

## Statement

Assume the [comparison theorem](Records.md) on the common record space, including comparison minimality. Assume also the pair calibration and reversible control hypotheses of [Controls §1](Controls.md) for $n\ge3$ sites. Use the spectral facts for finite Jordan algebras reviewed by [Barnum, Graydon and Wilce](https://arxiv.org/abs/1606.09331). Write $N=2^n$, $r=N/4$, and $w$ for the pair neutral with $b=G(w,w)$.

Then the control-generated span $W$ carries **precisely the ordinary $N$-level quantum states** as normalized positive records in that span. The closed action of the controls there is the full unitary conjugation group, in consistent site coordinates. The measured neutral mean satisfies $Nb\le1$. One need not supply a simultaneous pure preparation of all sites, a global tensor product as an axiom, an order-of-gates test, or the assumption that the signed comparison preserves $W$.

The hypotheses include two-qubit charts on every pair, matching local records across partners, global preservation of the comparison form by the controls, and commutation of disjoint gates. The result is conditional. It neither chooses qubits as nature's elementary systems nor compels the availability of such controls.

## 1. What the pair controls supply

The comparison theorem gives an ambient finite Euclidean Jordan algebra, with product written $xy$ and positive invariant comparison form $G=tJ$. Every operational record lies in its positive square cone. The converse is still to be shown on $W$. From [Controls §§2–3](Controls.md) there is a linear identification $F:H_N(\mathbb C)\to W$ with

```math
F(I/N)=w,\qquad t(FX)=\mathrm{Tr}\,X,\qquad
G(FX,FY)=Nb\mathrm{Tr}(XY).
```

Every rank-$`r`$ projector $Q$ has $F(Q/r)\in C$. A pure pair with unused slots neutral gives one such record, and the controls give the rest by conjugation and closure. These are the only positive images required at the start. A linear identification does not generally preserve positivity.

## 2. Orthogonality descends to individual axes

Choose an arbitrary rank-one frame $`(P_i)_{i=1}^N`$ and put $A_i=F(P_i)$ and $M=F(I)=\sum_i A_i$. For two disjoint $r$-sets $S,T$, both group sums are available and their pairing is zero. Positive Jordan elements with zero pairing have disjoint supports and zero product. To see this, diagonalize the first and write the second as $z^2$. Each primitive $p$ on the first support contributes a positive multiple of $G(L_p z,z)$, with $L_p$ positive semidefinite by its Peirce eigenvalues. Thus $L_pz=0$ there. Its zero space is a subalgebra, so it contains $z^2$ and its support. Consequently
$$
\sum_{i\in S,j\in T} A_i A_j=0 .
$$

For fixed $T$, apply the following elementary rule on its complement. If every sum of $r$ vectors from a list of more than $r$ entries vanishes, exchange one entry at a time to show all vectors equal, then use a single sum to show that value is zero. This gives $\sum_{j\in T}A_i A_j=0$ for every $i$ outside $T$. Fix $i$ and repeat over sets avoiding it. Since $N>2r$ this proves
$$
A_i A_j=0\quad (i\ne j),\qquad A_i^2=M A_i.
$$
The subset and rectangle steps are [machine-checked](Inside.lean) for arbitrary real vector values. For an error version, average all $r$-sets containing a target entry and subtract $(r-1)/r$ times the average over those omitting it. This isolates the entry exactly. If every rectangle sum has norm at most $\delta$, each off-diagonal product has norm at most $(2-1/r)^2\delta$ by two applications. This assumes bounds on the vector sums themselves.

Evaluate $A_i^2=M A_i$ against each primitive spectral idempotent $p$ of $A_i$. For the corresponding eigenvalue $\lambda$,

```math
\lambda^2=\lambda\,G(M,p)/G(p,p).
```

The coefficient is nonnegative since $M$ is positive. Hence $\lambda\ge0$, including the zero case. This proves algebraic positivity of every $A_i$. Their pairings are zero off the diagonal, so their supports $E_i$ are now disjoint.

## 3. Turning algebraic positivity into availability

We recall the R512 argument for the actual cone $C$. For $x\in C$ the unit $f$ on its smallest face span belongs to $C$. Otherwise minimize $s$ with $sx+f\in C$. The minimum would be positive. The new face span cannot contain $f$ or one could subtract a little more $x$. Its unit $g$ (zero on the zero face) therefore gives a nonzero idempotent $d=f-g$ killing $sx+f$. But $G(d,sx+f)=sG(d,x)+G(d,d)>0$. This uses nonnegativity against algebraic idempotents from R510. Thus $f\in C$. The relations $fx=x$ and $ax-f\in C$ for some $a$ make $f$ exactly the spectral support of $x$.

Subtract the largest multiple of this support that leaves a record in $C$. It removes precisely the lowest positive eigenvalue. Otherwise the support would be unchanged and another small subtraction would be possible. Iterating gives every upper spectral projection separated by a positive threshold, including the top projection.

For each $i$ choose two $r$-sets meeting only in $i$. Supports of the group sums belong to $C$. Their sum has top projection $E_i$ at eigenvalue two by disjointness of all the $E_j$. Thus $E_i\in C$. Now form
$$
M+s E_i,\qquad s>\lambda_{\max}(M).
$$
On $E_i$ its eigenvalues are those of $A_i$ on its support shifted by $s$. Elsewhere they are below $s$. Its upper spectral projections above $s$ therefore supply every positive upper spectral projection of $A_i$. Recombine with nonnegative eigenvalue differences. **This proves $A_i\in C$.** The argument concerns a closed cone of preparations. It gives no uniform bound on cost.

## 4. The converse and the count

Every rank-one frame was allowed. Mixtures now give $F(X)\in C$ for every $X\ge0$. Conversely, if $F(X)\in C$, nonnegative comparison against every $F(P)$ gives $\mathrm{Tr}(XP)\ge0$ for each rank-one $P$. Thus $X\ge0$. The same argument constrains the orthogonal projection of a record outside $W$, although preserving its normalization there requires a separate weight check.

Each $F(P)$ has weight one, so $Nb=G(FP,FP)\le1$. For example, five sites require $b\le1/32$. The competing controlled model in [Controls §4](Controls.md) has $b=1/16$ and fails exactly the required operational condition on the return. It is not a counterexample to this theorem.

Extra directions can still be revealed by comparing the prepared states. In particular, diagonalizing any $X$ in a frame gives $J(FX,FX)=M F(X^2)$, hence $J(FX,FY)=M F((XY+YX)/2)$ by polarization. The signed product preserves $W$ exactly when $t(w^3)=b^2$. If it preserves $W$, pair $w^2$ with $w$ using $`G(w,v)=b\,t(v)`$ on $W$. Conversely the difference $t(w^3)-b^2$ is the spectral variance with weights $t(p_j)\lambda_j$ for the eigenvalues $\lambda_j$ of $w$. Zero gives $w^2=bw$, hence $A_i^2=Nb A_i$ by disjoint supports. Polarization gives closure. This is the R512 triple criterion. The full argument keeps the distinction between the controlled state space, the comparison-generated space, and the physical carrier.
