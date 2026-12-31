# From two signs to a repeating motion

**Daniel John Murray · Bounded Observer R517 · 31 December 2026 · Research draft for review**

[Guide](README.md) · [Clock theorem](Return.lean) · [Between steps](Between.md) · [Finite precision](Errors.md) · [Prospective trials](Trials.md) · [Proof ledger](Kernels.md)

## 1. Can we remove the setting choice?

R516 found a precise way for an experiment to mislead its observer. When the observer switches between pairs of preparations, a small change in the sampled circumstances can let a classical device reproduce the whole table. Here we remove the choice between pairs from the main measurement. Every run uses the same three input slots and the same two comparisons.

Compare records $x,y$. Keep the sign $a$ and the surviving record. Compare that survivor with $z$ and keep sign $b$. The whole statistic is the mean of $ab$. Opposite signs count as $-1$. One run gives two bits. The theorem concerns the underlying probability law, which takes repeated runs to estimate.

**Result.** In the finite comparison models specified below, opposite signs can occur at most **9 times in 16** in probability. An associative product allows at most **one half**. At the upper limit the three preparations generate a disk of states with three equally spaced boundary points. If one positive physical step makes the second record from the first and the third from the second, that same step must return the third to the first. This last implication requires no hypothesis of reversibility, clock frequency, underlying positions or global symmetry.

The numerical endpoint in ordinary quantum theory has precedents. See [the comparison with earlier work and related optical data](Sources.md). The focus here is what forces the endpoint in a broader device model and what it implies about subsequent motion.

## 2. Assumptions

A record includes its weight, the probability of reaching it. In each context let $C$ be a closed generating convex cone in a finite real space $V$, with linear weight $t$ strictly positive on nonzero records. A normalized record has weight one. The symmetric bilinear positive comparison branches $F_+,F_-$ have sum $N$ and difference $J$. Total weight satisfies $tN(x,y)=t(x)t(y)$. The comparator receives only its input records. We use independently prepared inputs conditional on the context. There is no nonzero weight-zero subspace preserved against all inputs by both products. Such a subspace could carry no distinction in any continuation of this experiment.

Write $xy=J(x,y)$ and $G(x,y)=t(xy)$. Apply the four R514 tests to all normalized records, including mixtures and returns.

* Equal preparations give positive mean sign, $G(x,x)>0$.
* $G(x,x)+G(y,y)\ge2G(x,y)$.
* Grouping preserves the sign product mean, $G(xy,z)=G(x,yz)$.
* Repeating the first source after forgetting the sign gives $G(N(x,y),x)=(G(x,x)+G(y,x))/2$.

The [R514 development](Inside.lean), rebuilt with its [R510 dependency](Base510.lean), implies a positive definite $G$, nonnegative $G$ between physical records, arithmetic return $N(x,y)=(t(y)x+t(x)y)/2$, and an invariant Jordan product. In particular $x-x^2$ is physical for normalized $x$. For any physical $x$, the form
$$
B_x(u,v)=G(x,uv)
$$
is positive semidefinite on signed directions. The Lean proof of this last assertion applies R510's reduction to idempotents and its idempotent square estimate. These arguments establish geometry on **differences between records**. They provide no spatial metric.

The context can vary with previous trials. In a given trial the hypotheses must hold for the two comparisons together. A single setting removes one opportunity for selection. It cannot exclude a device that remembers the slot, a hidden communication path or a change in how the survivor is produced.

## 3. One identity gives both the limit and its equality case

The mean sign product is $P=G(xy,z)=B_x(y,z)$ by the branch formula and grouping. Define
$$
u_x=y+z-x/2,\quad Q_x=B_x(u_x,u_x),\quad d_x=1-B_x(x,x)
$$
and cycle the letters. Each $Q$ is nonnegative. Also $B_x(x,x)\le G(x,x)\le1$ since $x-x^2$ is physical and a sign cannot exceed one.

Expand the three squares. Every term with two identical arguments and one other cancels by symmetry of the triple form. What remains is the identity
$$
\boxed{\quad24(P+1/8)=\sum_{\rm cyclic}(4Q_x+d_x).\quad}
$$

This proves $P\ge-1/8$. The six terms are ordinary nonnegative numbers. Even if trial contexts have different dimensions, an ensemble mean at the endpoint forces every term to vanish almost surely. There is no claim that finite noisy frequencies prove equality.

When $d_x=0$, the minus return on two copies of $x$ has zero weight, hence vanishes and $x^2=x$. When $Q_x=0$, positivity gives $B_x(u_x,v)=0$ for every $v$. Thus $xu_x$ pairs to zero with every probe by grouping, and has zero weight since $G(x,u_x)=B_x(u_x,x)=0$. Operational minimality implies $xu_x=0$ by the R514 visibility lemma. Apply this cyclically. The three row sums give the entire table
$$
x^2=x,\quad y^2=y,\quad z^2=z,\qquad
xy=(x+y-z)/4,\quad yz=(y+z-x)/4,\quad zx=(z+x-y)/4 .
$$
Conversely this table gives $P=-1/8$. Both directions are in [Trine.singleTrial](Trine.lean). The off-diagonal means are all $1/4$, so the Gram matrix has eigenvalues $3/2,3/4,3/4$ and the three records are linearly independent. Their multiplication is genuinely nonassociative. For example $(xx)y-x(xy)=(y-z)/8$.

For an associative product the sign-product mean is nonnegative. One proof reduces the first two inputs to positive combinations of idempotents. Their product is then a combination of idempotents since commuting idempotents multiply to an idempotent under associativity. Pairing with the last input gives a nonnegative number by positivity against squares. [Return.associativeBound](Return.lean) proves this directly. In the extremal model the complete probabilities in the order $(++,+-,-+,--)$ are $(11,9,9,3)/32$.

## 4. Recovering a physical disk from three points

Put $c=(x+y+z)/3$ and $e=2c$. The multiplication table gives $e^2=e$ and $ex=x$, $ey=y$, $ez=z$. For each centered direction $v_i=2x_i-e$, with $(x_1,x_2,x_3)=(x,y,z)$, we have $v_i^2=e$, $v_1+v_2+v_3=0$, and $v_i v_j=-e/2$ for different indices. The centered two-dimensional plane has the usual angles of a trine. On that plane take lengths so the $v_i$ are unit vectors. Polarization gives
$$
(ae+v)(be+w)=(ab+v\cdot w)e+aw+bv,\qquad t(ae+v)=2a.
$$
This is the algebra of real symmetric two-by-two matrices with symmetrized product. It is also a planar section of an ordinary complex qubit.

The states $p=(e+v)/2$ satisfy $`G(p,p)=(1+\|v\|^2)/2`$. Hence all physical states in the span lie in the unit disk. Conversely, the triangle of original mixtures surrounds $c$. In each direction begin on a small radius $r>0$ in that triangle. Comparing independent copies and normalizing their plus return maps $r$ to $4r/(3+r^2)$. This converges increasingly to one. Closedness and convexity give the whole disk. This is an existence result in each context. It does not guarantee a finite preparation recipe for its boundary.

Both branches are now fixed on the span. This fixes every finite transcript probability made with these inputs, mixtures and repeated comparisons. The operation of substituting one equivalent record for another has a concrete domain. Other directions in the apparatus can exist. This result by itself does not recover a complex phase outside the disk.

## 5. The third step is forced

Let $T$ be linear, positive on physical records and weight preserving. It must act on the operational quotient itself. A process reading an otherwise invisible memory is an extra input. Suppose $Tx=y$ and $Ty=z$. In the experiment one can prepare independent copies of $x$ and apply zero, one or two steps. The same step must act each time.

The disk contains $c\pm(x-y)/\sqrt3$ and $c\pm(y-z)/\sqrt3$. Put $m=Tc$ and $d=(y-z)/\sqrt3$. Then $m\pm d$ are physical and $G(d,d)=G(c,c)=1/2$. The two self-comparison bounds summed give $G(m,m)\le1/2$. Compare each image with the opposite target $c\mp d$. Summing the two nonnegative overlaps gives $G(m,c)\ge1/2$. Consequently $G(m-c,m-c)\le0$ and $m=c$. Linearity now forces
$$
Tz=x,\qquad T^3x=x,\qquad Tx\ne x,\qquad T^2x\ne x .
$$

On the entire generated span the step is a rotation of order three. It can still be irreversible elsewhere. The proof in [Return.cycle](Return.lean) starts with the measured mean on $x,Tx,T^2x$ and the R514 device and step hypotheses. It calls [Clock.clock](Clock.lean), where the required diameter points are proved physical using closedness and the plus return. The finite-dimensional argument does not assume a matrix description.

**A direct consequence for dissipative proposals.** A map that takes every pair of states strictly closer in some distance cannot realize the extremal triple on its consecutive iterates. Following the three different pairs around the cycle would give a strict decrease back to the starting distance. Loss outside this span is unrestricted.

## 6. Why the hypotheses matter

A three-label classical apparatus can reproduce the **exact** two-sign distribution and then fail to return. Use probability vectors with pure labels $x,y,z$, the arithmetic return, $x_i^2=x_i$, and the symmetric products
$$
xy=-x/4+y/2,\qquad xz=(x+z)/4,\qquad yz=0 .
$$
All branches are positive on pure pairs, hence on mixtures. The comparison form is positive definite, with leading minors $1,15/16,11/16$. The same-source inequality, minimality and reuse hold. The positive weight-preserving step $x\mapsto y\mapsto z\mapsto z$ has no return. The missing condition is **grouping**. The first arrangement gives $G(xy,z)=-1/8$, whereas $G(x,yz)=0$. The [exact check](clock_test.txt) gives the two distributions. One additional arrangement distinguishes this rival, subject to common sampling across arrangements.

This example identifies a real logical boundary. The one fixed statistic gives the theorem **within** the stated laws. Separate evidence for those laws is required. Agreement of one histogram with a quantum calculation is insufficient.

## 7. What becomes of time?

The result starts with an order of operations and a repeatable transformation. A period is derived for a record that can be compared and returned. The duration of a step, the existence of a finer scale and any rule for filling it are separate questions. [Between the readings](Between.md) gives a sharp test for a particular interpolation and an example that passes every coarse reading while taking a different route.
