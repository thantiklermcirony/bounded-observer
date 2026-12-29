# What can a count predict?

**Daniel John Murray · Bounded Observer · R386 · 29 December 2026 · Written mathematical argument**

[Interactive distributions](Counts.html) · [The detector](Corner.md) · [Formal comparison steps](Count.lean) · [Operator identities](Growth.lean) · [Exact and numerical checks](count.py) · [Output](count.txt)

Suppose an observer can see how many cells have switched on but cannot distinguish which ones. Two identical instruments sit side by side. The observer can add their counts. What must be true if this single number suffices to predict how the **average** total will start to change?

For the reversible clocks below that requirement determines the permitted transition strengths up to one rate, whenever a solution exists. It recovers the square reader's timing pattern. Requiring the same number to predict the **distribution** is far more restrictive. This distinction gives an experiment with an appreciable discrepancy even when two means nearly coincide.

## 1. Premises without a metric

Take any nonempty finite set of $m$ events with a partial order of prerequisites. An admissible record $I$ is an order ideal, meaning every prerequisite of a recorded event is recorded. Let $`R|I\rangle=\#I\,|I\rangle`$ be the count operator. The model has an orthonormal basis labelled by these records and a time-independent Hamiltonian $K=X+Y$ with $Y=X^\dagger$. The operator $X$ adds one allowed event $a$ with matrix element $\sqrt{w_a}>0$. It is essential that the same event carries the same matrix element in every context. A constant phase per event can be removed by rephasing each record. There are no diagonal potentials. We have supplied the quantum evolution law, reversible one-step moves and the prerequisite order.

Define the two sums over legal moves

$$
 B(I)=\sum_{\rm addable} w_a,\qquad
 D(I)=\sum_{\rm removable} w_a,\qquad d(I)=B(I)-D(I).
$$

Starting in the definite record $I$, the probabilities of one extra or one fewer event at time $t$ are $t^2B(I)+O(t^4)$ and $t^2D(I)+O(t^4)$. The two directions have different final counts. The first derivative of the mean vanishes and the second derivative is $2d(I)$. Real matrix elements make these probabilities even in time.

In fact $[Y,X]$ is diagonal with entries $d(I)$. Off-diagonal paths exchange two distinct events. They must be incomparable for both endpoint records to be allowed. The two orders of the exchange are then legal and have equal amplitudes. They cancel in the commutator. Also $[R,X]=X$. Thus for **every** input state the Heisenberg second derivative of the count at the start is the expectation of $2[Y,X]$.

## 2. The sum rule and the rate it selects

The extra premise is a test, not an implication of being bounded. For any two independent copies in definite initial records, require

$$
 |I|+|J|=|I'|+|J'|\quad\Longrightarrow\quad
 d(I)+d(J)=d(I')+d(J').
 \tag{1}
$$

Hold the second record fixed to see that $d$ depends only on rank. Compare ranks $(k+1,0)$ and $(k,1)$ to see that each first difference is the same. Every rank exists by adding events in a legal order. The result is affine, decreasing from a positive to a negative value. Write $d(I)=g^2(\nu-2|I|)$ with $g>0$.

**Why the intercept must be the total capacity.** Divide $X,Y$ by $g$ temporarily and denote the scaled operators by $X',Y'$. On $v=|\emptyset\rangle$, the commutators and induction give

$$
 R(X')^jv=j(X')^jv,\quad
 Y'(X')^{j+1}v=(j+1)(\nu-j)(X')^jv .
$$

To see the second, commute $Y'$ past the first $X'$ and insert the grade of the remaining vector. The coefficient increases from $j(\nu-j+1)$ by $\nu-2j$. Since every legal step has positive amplitude, $(X')^m v\ne0$. But $(X')^{m+1}v=0$. Taking $j=m$ forces $\nu=m$.

Consequently the mean count $r$ satisfies

$$
 r''=2g^2(m-2r),\qquad
 r(t)=m/2+(r(0)-m/2)\cos(2gt)+r'(0)\sin(2gt)/(2g).
$$

For any definite record, or mixture of them, the count mean alone predicts its whole future mean. A coherent state may also require its initial current $r'(0)$. A claim using the count alone for all such states would already fail for a single two-level system. Conversely this mean law implies (1). This concerns the free clock. The field and memory contacts in the actual instrument perturb it.

The ladder norms follow by adjointness. Normalizing successive nonzero vectors gives transition $\sqrt{(j+1)(m-j)}$ in the scaled generator. This is the symmetric subspace of $m$ two-level systems with the sum of their flips. Thus an empty start has binomial count with success parameter $\sin^2(gt)$, and returns with amplitude $\cos(gt)^m$. [Growth.lean](Growth.lean) checks the raising, grading, lowering, norm and termination identities in a real inner product space once the normalized relations are supplied. The physical matrix is real before the unitary evolution.

## 3. Why there is at most one set of strengths

Fix the rate $g$. If two sets of weights yield the same $d$, write their differences as $z_a$ and set $f(I)=\sum_{a\in I}z_a$. At each record,

$$
 \sum_{J\text{ one move away from }I}(f(J)-f(I))=0 .
$$

At a maximum every neighbour must have the same value. The record graph is connected by deletions, hence $f$ is constant. Each event occurs on a legal addition, so every $z_a=0$. This proves uniqueness and gives an algorithm. Solve the finite linear system with right side $m-2|I|$, retain only strictly positive solutions and restore the overall rate. A failed positivity or consistency test rejects that order within the model.

For a rectangle with $a$ rows and $b$ columns the solution is exactly

$$
 w_{ij}=g^2(a+j-i)(b+i-j).
$$

Indeed row lengths $\lambda_i$ become particles at positions $x_i=\lambda_i+a+1-i$ in $1,\ldots,a+b$. A hop from $x$ to $x+1$ carries squared strength $g^2 x(a+b-x)$. In the sum of forward minus backward rates, blocked contributions on adjacent occupied positions cancel. The two outside endpoint weights are zero. The result divided by $g^2$ is $\sum_i (a+b+1-2x_i)=ab-2\sum_i\lambda_i$. This is (1). Uniqueness gives the reverse inference. The appearance of the engineered weights in [Corner](Corner.md) and [Fold](Fold.md) can therefore be traced to a specific demand on the observer's readout. The order and that demand remain premises.

## 4. Why the same rectangular rule cannot just fill a volume

In a box of three ordered coordinates, with at least two cells on each axis, call the first cell the root and its three immediate successors $x,y,z$. Use just the eight records containing the root and a subset $S$ of these successors. Their imbalances must have the form

```math
 d_S=c+\sum_{i\in S}a_i+\sum_{\{i,j\}\subseteq S}b_{ij}
       -w_0\,{\bf1}_{S=\emptyset}.
```

Here $w_0$ is the root weight. Each axis contributes by whether its first step is present, including a possible next step on that axis. A mixed successor is available if both of its single-axis predecessors are present. No cell requiring all three can yet be added. The root can be removed only at $S=\emptyset$.

Two matched-total differences are

$$
 A=d_\emptyset+d_{xy}-d_x-d_y,\qquad
 B=d_{xz}+d_{yz}-d_z-d_{xyz}.
$$

Direct cancellation gives $A+B=-w_0$. At least one pair comparison therefore has **mean acceleration discrepancy at least $w_0$**, half the acceleration of a single empty device. This requires only eight starting records and no fitted rate. The same argument works with higher axes held empty. It rules out this particular clock on a coordinate box with at least three nontrivial directions. It says nothing against three-dimensional space or other growth rules.

**A finite-time witness.** For the three-axis case bound every single-move amplitude by $J$. On the two copies let the common starting total be $k$ and read the total minus $k$, clipped to $[-1,1]$. Its initial second derivative is unchanged because only adjacent totals contribute. Both starting totals are at most six. After at most three moves the total is at most nine. For total $r$ there are at most $2+4r$ moves, since an addition is a root or immediately follows one of the recorded cells and there are at most $r$ removals. Thus $`\|K_{\rm pair}^j v\|\le(38J)^j`$ through $j=4$ for either starting basis vector, by the column sum bound on the vector one-norm at each step.

These Hilbert norms remain constant under time evolution. The fourth derivative of each clipped expectation has magnitude at most $16(38J)^4$ by the product rule. The difference of two expectations has twice that bound. Odd derivatives at zero vanish. Taylor's estimate and the norm-one bound on the clipped variable give, for the pair with the larger mismatch,

```math
 {\rm TV}(t)\ge w_0t^2/8,\qquad
 0<t^2\le3w_0/[16(38J)^4] .
```

Here TV is the total variation distance of the two total-count distributions. The estimate is conservative but it is uniform in the size of the box. There is no use of an exactly measured derivative.

## 5. Predicting the noise as well

Suppose instead that **the distribution** of the future total for two copies must agree for every pair of definite starting records of equal total count. Then both $B$ and $D$ separately satisfy (1) by the short-time probabilities. Since $D(\emptyset)=0$, write $D(I)=q|I|$ with $q>0$. Each minimal event forms a singleton, so every minimal event has weight $q$. If there are $k$ such events, $B(\emptyset)=kq$. The mean law forces $B(\emptyset)=D(\text{full})=mq$. Hence $k=m$. There can be no prerequisites, and all weights must coincide.

Conversely, for independent equally weighted flips and a definite initial record, each bit switches with probability $`\sin^2(\sqrt q\,t)`$. Conditional on the initial total, the next total is a sum of the survivors of the initially filled cells and the switched initially blank cells. Its law is independent of their arrangement. This also holds for diagonal mixtures conditioned on that total. It need not hold for phase-coherent inputs.

In the $2$ by $2$ rectangle with $g=1$, the weights are $4,3,3,4$. A pair with ranks $(0,2)$ has combined upward and downward coefficients $(7,3)$, whereas $(1,1)$ gives $(12,8)$. The entire predicted mean agrees. The fluctuations immediately differ. A map can be exact for one question and lose the information that answers the next.

## 6. Reproducible checks and prior work

[The verifier](count.py) uses rational elimination on all 407 partial orders of size one through five compatible with the fixed numerical labels. Isomorphic orders can appear more than once. It recovers the rectangular weights, checks the three-direction identity on 256 assignments and evolves a $2$ by $2$ by $2$ clock with unit transition amplitudes. There are 20 legal records in this cube.

For comparison A at $t=0.5$ the two total means differ by only about $0.00177$ cells, but the maximum difference in the probability of a count event is **0.11990**. A concrete event is a count outside $`\{4,5\}`$, up to displayed numerical precision. The [interactive comparison](Counts.html) uses the first 73 Taylor terms of the two small matrix evolutions. Its unit of time sets each cube amplitude to one. In the square it sets the common rate to one. These are calculated examples, not laboratory observations. [Count.lean](Count.lean) checks the affine comparison, minimal-count implication, a polynomial identity, the obstruction and the scalar step from a Taylor bound to finite-time separation.

The raising and lowering algebra and classification problem have a substantial history. See Proctor on [representations on ordered sets](https://epubs.siam.org/doi/abs/10.1137/0603026) and [the Dynkin diagram classification](https://doi.org/10.1016/0001-8708(86)90095-2), and Petrov on [operators on branching graphs](https://arxiv.org/abs/1111.3399). We do not claim a new classification of those objects. The point here is the observer's two-copy criterion, its quantitative failure test, and the distinction between predicting means and predicting records in the present instruments. Neither a universal geometry nor a particle spectrum follows from this algebra.
