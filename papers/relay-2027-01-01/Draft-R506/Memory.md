# How well must a physical memory survive?

[Guide](README.md) · [Numerical checks](memory.py) · [Output](memory.txt)

Suppose an observer can keep a record beside an active system during a single operation. We usually represent an untouched record by an identity map on that part of the apparatus. Can an observer earn that assumption by checking the record itself?

**Yes in the exact case, in any finite dimension with a memory as large as the active system.** If a finite set of survival tests passes perfectly, the entire joint operation must act as a real quantum channel on the active system and the identity on the memory. For noisy survival we bound the distance from the visible active motion to a channel. The exact conclusion is stronger than the noisy conclusion.

## 1. A finite test

Both systems are real and have dimension $d\ge2$. Assume a positive, trace-preserving linear map $F$ on real symmetric matrices of the joint system. The same map applies in every setting. Its domain includes the entangled states of that system. We assume no operator-sum representation and no behavior in the presence of a third system. Define the visible motion

```math
E(X)=\mathrm{Tr}_M F(X\otimes I/d),
```

with $M$ the memory. In the survival test, prepare the active system in $I/d$ and the memory in $P=pp^T$. Measure whether the memory is still in that state after the operation. Let
$$
\epsilon=1-\mathbb E_p\mathrm{Tr}[(I\otimes P)F(I/d\otimes P)].
$$

Use the following distribution for the unit vector $p$.

* With probability $2/(d+2)$ pick a coordinate basis vector uniformly.
* With probability $d/(d+2)$ use independent fair signs for each coordinate, divided by $\sqrt d$.

This gives the same answer as a uniform real unit vector. The expression has degree four in the coordinates of $p$. Moments with any odd multiplicity vanish. Each fourth moment is $3/[d(d+2)]$ and the product of two distinct squared coordinates averages $1/[d(d+2)]$. These are the spherical moments, as follows from rotating two coordinates by 45 degrees and expanding $(\sum_i p_i^2)^2=1$. The second moments also agree. No continuously variable control is required for the test.

## 2. Perfect survival forces the product law

Suppose $\epsilon=0$. Continuity and the equality to a spherical average force perfect survival for every real unit vector. Positivity and $0\le\rho\le I$ force survival for every active density $\rho$ too. A positive matrix with zero weight on a subspace has no cross terms there. Thus
$$
F(\rho\otimes P)=E_P(\rho)\otimes P.
$$
Summing over any orthonormal memory basis gives $F(\rho\otimes I)$, block diagonal in **every** memory basis. Its off-diagonal blocks vanish and rotations mixing pairs of axes equate the diagonal blocks. Hence $E_P=E$ for all $P$.

There is one more step. Product inputs span only the symmetric-times-symmetric part of the real joint symmetric space. The other part consists of products of two skew matrices. We must check it too.

Take the trace adjoint $`F^*`$ on symmetric matrices. It is positive and unital. The effect $`F^*(I\otimes P)`$ lies between zero and identity. It has expectation one on every product vector with memory in $P$ and zero on those with memory perpendicular to $P$. Positivity of the effect and its complement give $`F^*(I\otimes P)=I\otimes P`$. The same equality holds for memory projections of any rank by adding orthogonal lines. For $0\le H\le I$, the image $`F^*(H\otimes P)`$ lies between zero and $I\otimes P$. Its sole memory block equals $`E^*(H)`$ by testing product states. Since effects and line projections span their symmetric spaces, $`F^*`$ acts as $`E^*\otimes\mathrm{id}`$ on the symmetric product span.

For an active skew matrix $V$ and orthonormal memory vectors $i,j$, put $K_{ij}=ij^T-ji^T$ and let $Q$ project onto their plane. The symmetric observable $V\otimes K_{ij}$ is bounded above and below by $`\pm\|V\| I\otimes Q`$ in operator order. Its adjoint image is therefore supported on that plane. It is orthogonal to all symmetric product inputs by the product formula just proved. The skew space on the plane has dimension one, so

```math
F^*(V\otimes K_{ij})=G_{ij}(V)\otimes K_{ij}
```

for an active skew matrix $G_{ij}(V)$. For three orthogonal vectors compare the result for $i,(j+k)/\sqrt2$ with the sum given by linearity. This equates $G_{ij}$ and $G_{ik}$. Every coordinate pair therefore gives the same map $G$. For $d=2$ there is just one pair.

Define a real linear map $T$ by taking its Hilbert–Schmidt adjoint to be $`E^*`$ on symmetric matrices and $G$ on skew matrices. Then $F$ agrees with $T\otimes\mathrm{id}$ on every symmetric joint input by the two orthogonal decompositions. Write
$$
|\omega\rangle=d^{-1/2}\sum_i |ii\rangle,\qquad \Omega=|\omega\rangle\langle\omega|.
$$
The matrix $dF(\Omega)=\sum_{ij}T(|i\rangle\langle j|)\otimes |i\rangle\langle j|$ is positive. Factoring it as a sum of real outer products and reshaping each vector as a matrix gives $T(X)=\sum_\alpha K_\alpha X K_\alpha^T$. This is the real version of the [Choi matrix argument](https://www.sciencedirect.com/science/article/pii/0024379575900750). Trace preservation on symmetric inputs implies $\sum_\alpha K_\alpha^T K_\alpha=I$. The joint map fixes the full extension uniquely through $F(\Omega)$. The marginal $E$ alone need not do so.

## 3. Noisy survival gives an explicit channel

For the proof, average $F$ over a uniform orthogonal change of memory basis before the map and its inverse afterward. Denote the average by $F'$. It is positive, trace preserving and covariant under memory basis changes. Its active marginal $E$ and mean failure $\epsilon$ are unchanged. The orthogonal transformations preserving a line act transitively on unit vectors in its complement. Together with the reflection of the line, this forces
$$
F'(X\otimes P)=A(X)\otimes P+B(X)\otimes\frac{I-P}{d-1}.
$$
Both $A,B$ are positive on symmetric matrices and independent of the line. Averaging $P$ gives $E=A+B$. Moreover $D=B(I)$ has trace $b=d\epsilon$. The finite recipe of section 1 recovers $A(X)$ by contracting the memory output of $F(X\otimes P)$ with $P$ and averaging, then $B=E-A$.

Use the positive matrix $dF'(\Omega)$ as the Choi matrix of a completely positive map $C$, initially without imposing trace preservation. To evaluate $C(P)$, contract its memory leg with $P$. In a basis with $P$ the first coordinate projection, average over coordinate sign changes on the memory input alone. By covariance these leave the output contraction invariant. They kill the off-diagonal terms of $\Omega$ in the memory input. The surviving diagonal terms give

```math
C(P)=A(P)+\frac{B(I-P)}{d-1},\qquad
C(X)=A(X)+\frac{D\mathrm{Tr}\,X-B(X)}{d-1}
```

for symmetric $X$ by linearity. For any fixed density $\sigma$, set

```math
T_\sigma(X)=\frac{(d-1)C(X)+d\mathrm{Tr}(B(X))\,\sigma}{d-1+b}.
```

The positive functional $\mathrm{Tr}\circ B$ is represented by a positive symmetric matrix. Extend that functional by zero on skew matrices. Measuring it and preparing $\sigma$ gives a completely positive term. For symmetric $X$, $`(d-1)\mathrm{Tr}\,C(X)=(d-1+b)\mathrm{Tr}\,X-d\mathrm{Tr}\, B(X)`$. Skew inputs have zero output trace, so $T_\sigma$ preserves trace.

For any active density $\rho$, write $`x=\mathrm{Tr}\, B(\rho)\le\min(1,b)`$. The two outputs share the positive summand $(d-1)A(\rho)/(d-1+b)$. With trace distance $`\mathcal D(U,V)=\|U-V\|_1/2`$ this yields
$$
\mathcal D(E(\rho),T_\sigma(\rho))
\le\frac{b+(d-1)x}{d-1+b}
\le\min\left(1,\frac{db}{d-1+b}\right).
$$

## 4. A better bound and its exact scope

When $b>0$, choose $\sigma=D/b$. Set $Y=B(\rho)$ and $Z=D-Y\ge0$. Then
$$
(d-1+b)(T_\sigma(\rho)-E(\rho))
=(1+dx/b)Z+(1+dx/b-d-b)Y-bA(\rho).
$$
The trace of the positive part is at most the sum of the traces of the positive summands. The two possibilities for the middle coefficient give

```math
\mathcal D(E(\rho),T_\sigma(\rho))
\le\frac{\max\{(1+dx/b)(b-x),\ b(1-x)\}}{d-1+b}.
```

The first quadratic has maximum $b(d+1)^2/(4d)$ and the second term is at most $b$. In particular the uniform bound improves to
$$
\boxed{\sup_\rho\mathcal D(E(\rho),T_{D/b}(\rho))
\le\min\left(1,\frac{(d+1)^2 b}{4d(d-1+b)}\right).}
$$
At zero error use section 2. For large errors one can keep the exact maximum over $\max(0,b-d+1)\le x\le\min(1,b)$, since $`\mathrm{Tr}\,B(I-\rho)\le d-1`$. Take $x=b(d-1)/(2d)$ clamped to this interval. Indeed the quadratic is the larger branch up to $x=b(d-1+b)/d$, after its peak, and both branches decrease from there onward.

**Sharpness for this correction.** Measure the active coordinate $i$ and reprepare it. With probability $e_i$ apply the memory channel $M\mapsto(\mathrm{Tr}(M) I-M^T)/(d-1)$, otherwise leave the memory alone. The former has real Kraus matrices $K_{ij}/\sqrt{d-1}$ for $`i<j`$. Choose $e_1=x$ and $e_i=(b-x)/(d-1)$ for the rest. At input $|1\rangle\langle1|$, $Y$ and $A(\rho)$ lie on the first coordinate and $Z$ is orthogonal to it. For the maximizing $x$ specified above the middle coefficient is nonpositive, so the trace-distance bound is attained. In particular the boxed coefficient is attained for sufficiently small positive $b$. This example already has a completely positive marginal. It witnesses the error of this specific correction, leaving open the optimal worst-case distance to the nearest channel.

## 5. Can a marginal remain incompatible with every channel at small failure?

Yes. In dimension three even arbitrarily small nonzero failure can leave a visible marginal at positive distance from every channel. The error can be **linear** in the failure probability, so an upper estimate of smaller order is impossible in general.

Use cyclic indices $i=1,2,3$ and the positive trace-preserving map
$$
H(X)=\tfrac12\left[\mathrm{diag}(2X_{ii}+X_{i-1,i-1})-X\right]
$$
related to [Choi's biquadratic form](https://www.sciencedirect.com/science/article/pii/0024379575900580). To verify positivity test $X=vv^T$ and put $x_i=v_i^2>0$. The rank-one subtraction is allowed exactly when $\sum_i x_i/(2x_i+x_{i-1})\le1$. Set $r_i=x_{i-1}/x_i$. Clearing denominators leaves $`\sum_{i<j}r_ir_j\ge3`$, true by the arithmetic-geometric mean since $\prod_i r_i=1$. Continuity covers zeros.

Let $T_0$ preserve the diagonal and multiply each off-diagonal entry by $-1/2$. This channel has two diagonal Kraus matrices whose diagonals are the two rows of a matrix with three unit column vectors in the plane with mutual inner products $-1/2$. For $0\le\alpha\le1$ take

```math
F_\alpha(Y)=(1-\alpha)(T_0\otimes\mathrm{id})(Y)+
  \alpha H(\mathrm{Tr}_M Y)\otimes I/3 .
```

This joint law is positive and trace preserving. Its memory failure is $\epsilon=2\alpha/3$ and its visible marginal is $E_\alpha=(1-\alpha)T_0+\alpha H$.

Suppose a real channel with Kraus matrices $L_j$ approximates $E_\alpha$ within trace distance $\eta$ on every active input. Write $`v_{ki}=((L_j)_{ki})_j`$. Let $b_+$ and $b_-$ be the mean probabilities of moving forward and backward by one coordinate from a uniformly chosen coordinate input. Thus $`b_\pm=\sum_i\|v_{i\pm1,i}\|^2/3`$. Coordinate tests give $b_+\ge\alpha/2-\eta$ and $b_-\le\eta$.

For a uniform sign vector $s/\sqrt3$ the target $E_\alpha$ has zero probability of returning the input. The approximating channel's mean probability of returning it equals

```math
\frac{\|\sum_i v_{ii}\|^2+\sum_{i<j}\|v_{ij}+v_{ji}\|^2}{9}
\ge\frac{(\sqrt{b_+}-\sqrt{b_-})^2}{3}.
```

The equality follows by expanding the squares and averaging the signs. The inequality is the reverse triangle inequality on the two lists of forward and backward vectors. Since the probability is at most $\eta$, we get $b_+\le(1+\sqrt3)^2\eta$. Hence
$$
\boxed{\eta\ \ge\ \frac{\alpha}{10+4\sqrt3}
=\frac{3\epsilon}{20+8\sqrt3}.}
$$
Only the three coordinate rays and four sign rays are needed to witness the lower bound. This establishes the small-error order in dimension three. The optimal coefficient remains open.

## 6. Limits of the inference

If the active motion is a continuous time-homogeneous semigroup and $\epsilon(t)=o(t)$ for short exposures, these channels agree with its visible derivative to first order. For any fixed duration $s$, taking $n$ compositions of the corrected map at $s/n$ gives visible error at most $n$ times the one-step bound by trace-distance contraction. A subsequence of the full channels converges by compactness, giving a completely positive extension at that duration. This argument alone makes no choice of a unique skew generator.

Small memory failure controls the **visible active marginal**. It does not bound errors on arbitrary correlated inputs by the same formula. An ordinary coherent rotation of the memory by a small angle has survival loss quadratic in the angle and state displacement linear in it. Finite samples require an upper confidence bound on $\epsilon$ and allowances for preparation and readout error. For example, after $N$ independent trials with the same law and zero failures, a one-sided upper bound at confidence $1-\beta$ is $1-\beta^{1/N}$, by inverting the probability $(1-\epsilon)^N$ of that event. A failure to detect a change cannot establish exact survival.

The theorem assumes real matrix state spaces, their tensor composition, the full joint positive domain, linearity, and access to the stated preparations and checks. It explains how the requirement of an undisturbed physical memory constrains a law in this setting. It does not deduce those initial structures from bounded observation alone.
