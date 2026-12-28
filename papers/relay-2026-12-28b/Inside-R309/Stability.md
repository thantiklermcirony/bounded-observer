# How a small error in the turn tests limits the rotation

Daniel John Murray · R309 · Local working argument · [Exact result](Corners.md) · [Checks](stability.py) · [Results](stability.txt)

The exact turn test has a useful finite-error version. Use the same calibrated four-state **unitary** model and normalized Hilbert–Schmidt norm as in the exact result. This bound uses population correlations and known error intervals for them. Unknown disturbances of the measuring device would change the premise.

Choose $`-1<a<1`$, $a\ne0$. Assume that $|a_i-a|\le\epsilon$ and that every turn has deficit $0\le1-a_i^2+C_{ij}\le\delta$. Define

$$
 e=2\sqrt\delta+2\epsilon,\quad r=2\sqrt{2\delta}+2\epsilon,\quad
 z=2e/|a|+r,\quad d=3(z+r),\qquad
 l=\sqrt{\max(0,(1-a-\epsilon)/2)}-d.
$$

For $l>0$ the distance from $V$ to the family of rotations with one common anticommuting generator, allowing arbitrary phase and angle, is at most

```math
 d+\sqrt{2}\min\!\left(1,\frac{2\sqrt\delta+4d}{4l}\right).
```

The bound is conservative. It vanishes at exact agreement, is useful only if the errors are small and loses control close to a zero straight correlation or a vanishing change of direction. The simple two-model classification in Corners answers an easier question.

## From the correlations to pair products

Put $f_i=F_i-a A_i$ in this note, so $a$ is the **common target**, and let $T_i=a A_i-f_i$. The projection identity and stability inequality in Corners give

```math
 \|T_i-B_i\|_2\le e,\qquad \|[f_i,A_j]\|_2\le r\quad(i\ne j).
```

Indeed subtracting the actual straight correlation first gives $2\sqrt\delta$ for the first bound and $2\sqrt{2\delta}$ for the second, since the commutator has twice the norm of the removed part. Shifting to the common target adds at most $2\epsilon$ to each.

We have $`\|T_i\|_{\rm op}\le3`$ and $`\|B_i\|_{\rm op}=1`$. Replacing the two factors successively in the anticommutator gives $`\|\{T_i,T_j\}\|_2\le8e`$ for distinct axes. Subtract $`\{F_i,F_j\}=0`$. The difference up to sign is $`2a(\{A_i,f_j\}+\{A_j,f_i\})`$. Reorder the two terms involving the opposite axes, at total cost at most $2r$ inside the parentheses. Then

```math
 \|f_i A_j+f_j A_i\|_2\le z,\qquad
 \|H_i-H_j\|_2\le z,\qquad H_i=f_i A_i .
```

The second bound follows by multiplying on the right by $A_j A_i$. For a third axis $k$, $H_k$ anticommutes with either $A_i$ or $A_j$ up to norm error $r$ for each. It therefore commutes with their product up to $2r$. Using $F_i=(aI+H_i)A_i$ gives

```math
 \|V A_i A_j V^\dagger-A_i A_j\|_2
 =\|F_i-A_i A_j F_j\|_2
 =\|H_i-A_i A_j H_j A_j A_i\|_2
 \le 2z+2r .
```

## From pair products to a common rotation

Average $V$ over conjugations by $I,A_1A_2,A_2A_3,A_3A_1$. Their products close up to signs, so this average $W$ commutes with all pair products. The last bound gives $`\|V-W\|_2\le 3(2z+2r)/4`$. The commutant is a two-by-two matrix algebra acting twice. A polar unitary $U$ of $W$ can be chosen there, extending over a kernel if necessary. It minimizes distance to $W$ among all unitaries, since maximizing the real trace pairing in singular coordinates sets every contributing diagonal entry to one. Thus $`\|U-V\|_2\le d`$.

For clarity, the three Hermitian matrices $\Omega,G,iG\Omega$ commute with the pair products and obey the Pauli relations up to orientation. The pair products themselves generate a two-dimensional irreducible matrix action with multiplicity two. Thus, up to a scalar phase, we can write

```math
 U=uI+i(c\Omega+M),\qquad M=xG+y\,iG\Omega,\qquad
 u^2+c^2+x^2+y^2=1
```

with real coefficients. Write $m=\sqrt{x^2+y^2}$. The part of $U$ anticommuting with $A_i$ has norm $m$. For $V$ its norm is $\sqrt{(1-a_i)/2}$, so contraction of the projection gives $m\ge l$.

Let $P_i$ remove the component parallel to $A_i$ in the real Hilbert space of Hermitian matrices. Direct expansion gives

```math
 \|P_i(U A_i U^\dagger+U^\dagger A_i U)\|_2=4|c|m.
```

The mixed term is $4c M\Omega A_i$, orthogonal to $A_i$. For $V$ the projected norm is at most $2\sqrt\delta$. Each conjugation changes by at most $2d$. This proves $4|c|l\le2\sqrt\delta+4d$. Remove $ic\Omega$ from the phase-adjusted $U$ and normalize the rest by $\sqrt{1-c^2}$. This gives a unitary of the claimed form because $M^2=m^2I$ and $M$ anticommutes with each reader. The squared change is $2-2\sqrt{1-c^2}\le 2c^2$, proving the bound.

## How to use intervals

If the separate population means are known only through intervals $a_i\in I_i$, $C_{ij}\in J_{ij}$, take the largest possible $|a_i-a|$ over the straight intervals and the largest $1-\min_{x\in I_i} x^2+\sup J_{ij}$ over the turn intervals. A negative upper bound for any deficit contradicts the calibrated model or the intervals. Confidence statements need joint coverage. The theorem does not supply independence, compensate for unmodelled drift or give a useful number when $l\le0$.
