# What two copies of a record can force

**Daniel John Murray · Bounded Observer R510 · 31 December 2026 · Research draft for review**

[Guide](README.md) · [Formal proof](Inside.lean) · [Proof ledger](Kernels.md) · [Competing models](Rivals.md) · [Number of levels](Levels.md)

## Question

Can an observer infer any of the algebra of physical measurements from the way records survive being compared? In R509 we checked a Jordan identity separately. Here we derive it. We also derive a common reference that can be recognized without assigning coordinates to the records.

Suppose two independently prepared records enter a comparator. It returns a sign and a record to use again. The signed difference of the two unnormalized outputs contains information about the future. The sign probabilities alone do not determine that difference. An observer can study it by feeding the returned record to a second comparison and multiplying the reported signs.

## 1. What is supplied

Work in a finite-dimensional real vector space $V$ of observable distinctions. A record includes the probability of reaching it. The closed convex cone $C$ of possible unnormalized records generates $V=C-C$. A linear weight $t$ is nonnegative on $C$. There is a record of weight one. Independent preparations, stable apparatus and affine mixing justify bilinear branches in this model. Average over the ordering of inputs to make the product commutative.

Write $xy=J(x,y)$ for a symmetric bilinear map $V\times V\to V$. In the operational application $J=F_+-F_-$ for the positive branches $F_+,F_-$. Ideal weights obey $t(F_+(x,y)+F_-(x,y))=t(x)t(y)$. Thus for normalized inputs
$$
G(x,y)=t(xy)=2\Pr(+\mid x,y)-1.
$$
The formal theorem needs just three structural conditions in addition to the space, cone, weight and product.

1. **Positive comparison form.** $G(v,v)>0$ for every nonzero real direction $v$, including signed differences of records. This can be checked from the Gram matrix on a spanning set. It is stronger than a nonnegative self-comparison for every physically supplied record.
2. **Agreement on triples.** $G(xy,z)=G(x,yz)$. The expected product of two signs agrees when either adjacent pair is compared first. This concerns a weighted average. It does not assume that all conditional output states agree.
3. **Identical inputs respect the available face.** For each $x\in C$ there is a real $r$ such that
$$
r x+x^2\in C,\qquad r x-x^2\in C.
$$

For the third condition, imagine a mixture that rules out some alternatives. A face of the cone is a subcone such that if a sum of two possible records belongs to it, both terms belong to it. The displayed condition puts the signed return from two copies in the linear span of the smallest face containing the input. One sufficient physical rule is that ignoring the sign returns the original normalized record on identical inputs. Then $r=t(x)$ works because the two displayed expressions are twice the branch outputs. It is enough that the ignored output be dominated by a multiple of $x$. The abstract bound on the difference can also hold if individual outputs introduce the same extra component, which cancels. We do not assume a particular average on unequal inputs.

The norm and topology used for closedness are ordinary finite-dimensional mathematical tools. The positive comparison form is substantive geometry on record differences. No physical length, clock, spacetime dimension, matrix representation, nonnegative pairwise sign bias or symmetry group acting on the states is supplied. Finite real dimension is an assumption about independent distinctions. A finite observer alone does not establish it for every system it can investigate.

## 2. The result

**Theorem.** Under the conditions above the product has a unit $e$, makes $V$ a formally real Jordan algebra and obeys
$$
x^2(xy)=x(x^2y).
$$
For all $x,y\in C$, $G(x,y)\ge0$. Moreover $e\in C$. The normalized record $w=e/t(e)$ is the unique record with a constant mean comparison against every normalized record. It uniquely minimizes self-comparison. For all normalized $x$,
$$
G(w,x)=G(w,w)=1/t(e),\qquad
G(x,x)-G(w,w)=G(x-w,x-w).
$$

The first testable inequality for an operational implementation is therefore $\Pr(+\mid x,y)\ge 1/2$ on independent preparations with the specified sign convention. A stable violation after accounting for uncertainty rejects at least one premise of that model. Agreement alone leaves many possibilities, including classical ones.

The [Lean file](Inside.lean) proves the Jordan identity, nonnegative overlap, existence and uniqueness of the neutral record and strict minimality. The discussion of physical implementation and the [two-copy application](Levels.md) use further arguments.

## 3. Proof of the algebra

**A unit exists in every nonzero subspace closed under the product.** Restrict $G,t$ to such a subspace $U$. Its positive definite form represents $t$ by a unique element $e_U$. Invariance gives
$$
G(e_U x,y)=G(e_U,xy)=t(xy)=G(x,y).
$$
Hence $e_U x=x$ for $x\in U$ and $t(e_U)=G(e_U,e_U)>0$.

**The smaller spaces are supplied by the records.** For $x\in C$ define

```math
U_x=\{v:\ \exists a,b>0,\ ax-v\in C,\ bx+v\in C\}.
```

This is a linear subspace containing $x$. If $y$ is positive and in $U_x$, then $U_y\subseteq U_x$ by substituting the bounds. The third condition puts $y^2$ in $U_x$. Every $v\in U_x$ is a difference of two such positive vectors, for example $a x$ and $a x-v$. Expand the square of the difference using the squares of each vector and their sum. This gives $v^2\in U_x$. Polarization now gives closure under multiplication.

**Descent.** For nonzero $x$ take $f=e_{U_x}$ and let $s$ be the largest real number with $y=x-s f\in C$. This exists by closedness and $s\le t(x)/t(f)$. It is positive because $f\in U_x$ allows a sufficiently small subtraction. Then $y\in U_x$ and $U_y$ is a proper subspace of $U_x$. Otherwise $f\in U_y$ would permit a further positive subtraction.

Define the failure of fourth-power associativity by
$$
D(x)=(x^2)(x^2)-x(x(x^2)).
$$
Expanding both terms gives $D(x-s f)=D(x)$ because $f$ is the unit on $U_x$. Repeating the descent strictly reduces dimension until the record is zero. Thus $D$ vanishes throughout $C$. For $x,y\in C$ the exact finite-difference identity
$$
D(x-y)=4D(x)-6D(x+y)+4D(x+2y)-D(x+3y)+24D(y)
$$
gives zero on all of $V$.

**From fourth powers to the Jordan identity.** Write $L_x y=xy$. The term linear in $h$ in $D(x+h)=0$ gives
$$
4L_{x^2}L_x=L_{x(x^2)}+L_xL_{x^2}+2L_x^3.
$$
All $L_z$ are self-adjoint for $G$ by agreement on triples. Subtract the adjoint equation to get $5(L_{x^2}L_x-L_xL_{x^2})=0$. Formal reality follows since a sum of squares representing zero has weight $\sum_i G(x_i,x_i)=0$ and so every $x_i$ vanishes.

## 4. A reference within the model

Here is the part of the proof that makes the unit more than a formal vector.

For an idempotent $p$ with $p^2=p$, substitute $p+\epsilon z$ into the Jordan identity applied to $p$ and take the coefficient of $\epsilon$. This gives $2L_p^3-3L_p^2+L_p=0$. By self-adjointness,
$$
G(p,z^2)=G(L_p z,L_p z)+4G(L_p z-L_p^2 z,L_p z-L_p^2 z)\ge0.
$$
Every positive $x$ is a sum with nonnegative coefficients of algebraic idempotents, by reversing the descent in Section 3. The idempotents in that sum need not individually be physical. Any two idempotents pair nonnegatively by the displayed inequality. Thus every idempotent pairs nonnegatively with $C$, and so does every element of $C$.

Choose $v\in C$ maximizing the dimension of $U_v$. It spans all directions in the sense that $U_v=V$. Indeed $U_{v+z}$ contains $U_v$ and $z$ for every $z\in C$, so maximality and generation suffice. Suppose the global unit $e$ were outside $C$. Let $s$ minimize the real number for which $y=s v+e\in C$. The set is closed and nonempty because $e\in U_v$, and every feasible coefficient must be positive. Then $e\notin U_y$, since otherwise $v\in U_y$ and one could subtract a little more of $v$ from $y$.

Let $f$ be the unit on $U_y$, taking $f=0$ if that space is zero. Then $d=e-f$ is a nonzero idempotent and $d y=0$. But
$$
0=G(d,y)=sG(d,v)+G(d,d)>0.
$$
This contradiction proves $e\in C$. The reference $w=e/t(e)$ belongs to the normalized base. Its comparison with every normalized input is $1/t(e)$. The squared-distance formula in Section 2 gives strict minimality. If two records were constant against all inputs, their difference would have squared length zero by comparing them against themselves and each other. Hence the reference is unique.

**What existence buys.** If $C$ is the closure of records generated by the apparatus, the observer can in principle approximate this reference. Exact production in finitely many trials does not follow. If $C$ is a larger abstract physical cone, the theorem only puts $w$ in that cone. The reference can be on the boundary of the experimental set. It cannot silently be treated as an interior point.

## 5. Scope and relationship to earlier work

The standard name is a Euclidean Jordan algebra. Here “Euclidean” refers to a positive definite pairing in a space of possible record differences. The reasoning never treats physical space as Euclidean. The distinction matters whenever the programme asks which geometry is coming from an instrument.

Other routes to Jordan structure use [strong symmetry and spectrality](https://arxiv.org/abs/1904.03753) or [homogeneity and pure transitivity](https://arxiv.org/abs/2306.00362). The route here starts with a measured bilinear comparison and a condition on its return. Its conclusion concerns the **algebra**. We have not identified the whole operational cone with the algebra's cone of squares. We make no claim of priority for these implications. We provide the formal statement so the precise starting assumptions can be compared.

Only one dependency of the programme is settled here. A stable finite comparison model can be forced to have a Jordan product, a positive overlap on records and a neutral reference without first being given the Jordan identity. The choice of a simple sector, the behaviour of composites and the time evolution of the apparatus require further evidence or assumptions.
