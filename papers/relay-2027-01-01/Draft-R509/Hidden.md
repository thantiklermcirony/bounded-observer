# What the whole comparison tree can establish without a size bound

Fix a finite list of labels and a proposed complex $m$-level model, $m\ge2$, with densities $\rho_a$ and subnormalized branches

```math
\Phi_\pm(A,B)=\tfrac14(A\mathrm{Tr}\,B+B\mathrm{Tr}\,A\pm AB\pm BA).
```

Assume its signed trees span $\mathcal H_m$, the real space of Hermitian matrices. Equivalently the preparations generate that space under Jordan products and real linear combinations, with no identity adjoined. The difference of the branches gives the Jordan product and their sum is in the span of the inputs.

A rival has an arbitrary finite carrier, unknown preparations and two fixed positive branches $F_\pm$ with trace-preserving sum. Each fork acts bilinearly on its two independent inputs, returning one carrier and the sign. We compare **all joint distributions of signs** on finite trees. A signed tree here specifies the individual signs at its forks. Its state includes the probability of that history. The argument uses individual branch probabilities beyond the mean product of all signs on each tree.

Three conclusions hold together.

* Equality of all histories gives a unique positive trace-preserving linear map from the reachable physical span onto the logical matrix space. For $m\ge3$ it takes the physical state set in that span onto **all** logical states. In fact conditional trees and classical mixtures approach every logical state.
* Even a completely positive rival with full-rank preparations can have no affine map from logical states back to physical states that undoes this decoding. A three-level realization suffices for a logical qubit.
* Every fixed finite set of tree experiments admits an exact finite classical imitation. For strictly positive histories the imitation can use full-support preparations, strictly positive transitions and both signs possible on every input. No single finite classical model works for all trees.

## The quotient and its order

Let $X_t$ and $A_t$ denote the physical and logical subnormalized states of a tree $t$, including single leaves. Write $`V=\mathrm{span}_{\mathbb R}\{X_t\}`$. Comparing two such trees and differencing the root sign probabilities gives
$$
\mathrm{Tr}(F_+-F_-)(X_s,X_t)=\mathrm{Tr}(A_s A_t).
$$
Thus any linear relation on the $X_s$ is a relation on the $A_s$ by nondegeneracy and full span. The unique map $q(X_t)=A_t$ is well-defined, onto and trace preserving. By grafting trees and extending bilinearly,
$$
q F_\pm(X,Y)=\Phi_\pm(qX,qY),\qquad X,Y\in V.
$$
Its kernel is exactly the radical of the displayed pairing on $V$. It is also the set of differences invisible in every larger tree, by the intertwining identity in one direction and root comparisons in the other. This gives a directly specified quotient. The signed branch difference on the quotient is the logical Jordan product. In particular a complex $D$-level physical carrier has $D\ge m$.

**Positivity needs an argument.** A positive element $X$ of $V$ of trace one can be a signed linear combination of trees. Put $A=qX$. The probability of minus on two copies is $`(1-\mathrm{Tr}\, A^2)/2`$, so $`\mathrm{Tr}\, A^2\le1`$. If equality holds the positive physical minus output vanishes, hence $A-A^2=0$. Otherwise the conditional minus output is a physical density in $V$ with image

```math
A'=\frac{A-A^2}{1-\mathrm{Tr}\, A^2}.
```

Any negative eigenvalue $-b$ would give a negative eigenvalue of magnitude at least $b+b^2$ on the next iteration. Repeating would violate the bound on the sum of squares in finitely many steps. Thus $q$ is positive on $V\cap\mathcal H_D^+$. This proof needs only positivity on independent positive inputs. It asserts no positive extension from $V$ to the entire carrier.

## Which logical states can be reached?

Let $C$ be the closed convex hull of the normalized logical tree outputs of nonzero probability. This set is contained in the image of the physical densities in $V$ by compactness. By full span, $C$ has nonempty interior in the trace-one hyperplane. It is closed under both conditional operations wherever the success probability is nonzero. For mixtures this follows by reweighting the component outputs by their success probabilities, and for limits it follows by continuity.

The plus operation on two copies acts by

```math
A\longmapsto\frac{A+A^2}{1+\mathrm{Tr}\, A^2}.
```

At a simple largest eigenvalue it converges to the top ray projector. Each ratio of a smaller eigenvalue to the largest decreases by a factor $(1+\lambda_i)/(1+\lambda_{\max})$ bounded away from one since the initial ratio is strictly below one and $\lambda_{\max}\ge1/m$. Choose an interior density with simple spectrum. Small unitary conjugations stay in $C$. Thus $C$ contains an open patch of pure rays.

For $m\ge3$ take any ray $r$ and choose rays $p,q$ in this patch with $r,p,q$ linearly independent. The plane spanned by $p,r$ contains another patch ray arbitrarily close to $p$. Conditional minus on these two distinct patch rays gives half the orthogonal projection onto their plane, since the normalized antisymmetric pair is the exterior product of an orthonormal basis of that plane. The same construction works for $q,r$. The equally weighted mixture of the two half-projections has $r$ as its unique top ray. Plus iteration therefore gives $r$ in the limit. Convexity gives the whole logical state space.

For a logical qubit $C$ is exactly the Bloch ball intersected with the closed convex cone generated by the preparation vectors. Indeed conditional minus gives the center whenever it occurs, and plus sends vectors $v,w$ to $2(v+w)/(3+v\cdot w)$. Hence no tree or mixture leaves that cone. Full span ensures distinct preparations, so minus can produce the center. Any nonzero direction in the generated cone is approached by directions of mixtures. Self-comparison with plus purifies each such mixture to the unit sphere in its own direction. Mixing with the center fills the radii. For example, three faithful preparations pointing along the three positive coordinate axes yield exactly the positive octant of the ball. This describes conditional preparation and limits. The image of all physical densities in the linear span $V$ can be larger.

At the minimum complex dimension $D=m$ the map $q$ is invertible. For $m\ge3$ the preceding result makes its inverse positive too. For $m=2$ a pure ray in the open patch must lift to a rank-one state. A full-rank lift would give zero minus probability on a faithful joint input, forcing the entire minus effect to vanish. The polynomial identity $q^{-1}(P)^2=q^{-1}(P)$ therefore holds on the open patch of the Bloch sphere and hence on the connected sphere by real analyticity. Trace one and convexity give positivity of the inverse here too.

## A fully occupied rival with no affine section

Use the physical carrier $K\otimes K$ with $K=\mathbb C^m$, and put

```math
q(X)=\tfrac12(\mathrm{Tr}_1 X+\mathrm{Tr}_2 X),\qquad
F_\pm(X,Y)=P_\pm(qX\otimes qY)P_\pm,\qquad
P_\pm=(I\pm S)/2 .
```

The physical output of a fork is the entire projected pair, counted as one physical carrier. These are completely positive operations on arbitrary joint inputs, by first applying $q\otimes q$. The two marginals of a projected block agree. Consequently $q F_\pm(X,Y)=\Phi_\pm(qX,qY)$ exactly. Supply $\rho_a\otimes\rho_a$ for label $a$. Every preparation is faithful if the target preparations are faithful. The induction works for every sign history. The physical reachable span is exactly the two diagonal swap blocks together. Indeed all outputs and preparations commute with swap, and surjectivity of $q$ on the reachable span makes the compressed products span both entire blocks.

Any physical density decoding to a pure $P$ has both marginals $P$ by extremality, hence is uniquely $P\otimes P$. No affine choice of physical representatives of all logical states is possible, even allowing representatives outside the reachable span for this $q$. Two decompositions of the maximally mixed state on a two-plane into orthogonal rays give different mixtures of their tensor squares. For instance the coordinate decomposition gives zero weight on $e_1\otimes e_2$, while the sum and difference rays give weight $1/4$. Thus even with every logical state available in the quotient, the reachable span admits no positive trace-preserving linear section. The physical channel deleting coherences between the swap blocks fixes every reachable state while changing physical superpositions.

On the two diagonal blocks either individual partial trace also agrees with $q$, so uniqueness of the decoder beyond $V$ needs separate care. One can make $V$ the whole physical space in this example by adding faithful input labels spanning it, with their logical predictions chosen as their $q$ images. Small traceless perturbations of $I/m^2$ in a basis of traceless directions, together with $I/m^2$, suffice. The same branches work for all these additional labels. Now no alternative linear decoder agreeing on the data can have an affine section even on the full physical carrier.

**A qubit on three occupied levels.** For $m=2$ keep just the symmetric subspace of $K\otimes K$, of dimension three. Use its one-body marginal for $q$. Keep the projected plus output as before. Replace the minus block by its trace times $I_{\rm sym}/3$. The antisymmetric qubit pair and this replacement both have marginal $I/2$. Prepare each label by applying the same projection and replacement, summing the outputs, on $\rho_a\otimes\rho_a$. Full-rank inputs give full-rank preparations. The plus outputs span the entire three-level Hermitian space by compression of all products, so the decoder is uniquely fixed there. The same pure-lift argument rules out an affine section. A global tensor factor of dimension two is also impossible in dimension three.

**Even commuting preparations suffice.** For faithful targets in any dimension, add one orthogonal label level per preparation to the physical carrier $K\otimes K$ above. Denote the old carrier by $L$, its dimension by $d$, its decoder by $q_0$, and the number of labels by $k$. Extend the decoder by reading the blocks and sending a population on level $j$ to a density $\tau_j$,
$$
q(X)=q_0(X_{LL})+\sum_j X_{jj}\tau_j .
$$
Supply the diagonal states
$$
X_a=(1-\epsilon)|a\rangle\langle a|+\epsilon I_{d+k}/(d+k).
$$
Solve $q(X_a)=\rho_a$ for the $\tau_j$. At $\epsilon=0$ the coefficient matrix is the identity, and $\tau_a=\rho_a$. Hence for small positive $\epsilon$ the unique solutions remain positive definite by continuity. Their traces are one since the trace equations have that solution and the same invertible coefficient matrix. Decode both inputs and implement the old projected branches in $L$. The whole series still agrees. Every supplied preparation is faithful and all commute. Complete dephasing in the preparation basis fixes them. The comparison apparatus can generate the noncommuting states used later in the tree. This distinction matters for conclusions about protection based on returns of the original preparations alone.

## Why a finite classical memory fails, and why any finite test can pass

If all physical tree outputs commute, the trace-one positive slice of $V$ is a polytope, by simultaneous diagonalization and the finitely many coordinate inequalities. Its image under $q$ is a polytope of logical states containing the open patch of pure states. Each of these pure states would have to be a vertex. This is impossible. The argument applies in particular to every finite classical stochastic memory.

Conversely fix any leaf cutoff $n$. A classical carrier can store every signed labeled tree with at most $n$ leaves. At a fork read the two tree labels, sample the ideal conditional probability for the next sign, then store the grafted tree with that sign. Choose arbitrary behavior on zero-probability histories and overflow. This one stationary rule reproduces all tests through the cutoff. Since the logical branches are symmetric one may use unordered pairs of children and unordered trees. The resulting classical instrument extends to a completely positive quantum instrument by reading the physical basis and preparing diagonal outputs.

There is a stronger version when all target histories through $n$ have positive probability. This includes faithful logical leaves, since both projected branches of a product of faithful inputs have faithful one-body marginal for $m\ge2$. Give each admissible unordered pair $(s,t)$ a free parameter $z_{st}$ for the probability of plus when those labels are actually stored. After every preparation and every output, independently replace the stored label with a uniformly random label with probability $\epsilon$. Use a fair coin on overflow.

Let $g_{st}(z,\epsilon)$ be the actual conditional probability of plus given the **observed** child histories $s,t$. These are rational functions smooth near the ideal conditional table $`z^*`$ and $\epsilon=0$, since the conditioning probabilities are positive. At zero noise $g(z,0)=z$ throughout a neighborhood. The Jacobian with respect to $z$ is the identity. The implicit function theorem gives $z(\epsilon)$ strictly inside the probability cube with $`g(z(\epsilon),\epsilon)=z^*`$ for sufficiently small positive $\epsilon$. The chain rule and independence give every target history probability exactly. All stored labels now have positive weight after every preparation and conditional output, and all input pairs allow either sign.

**A depth bound if a cap is supplied.** Suppose the physical span has dimension at most $b$. Form the real span of paired states $(X_t,A_t)$ at heights at most $h$, counting a leaf at height zero. Each step adjoins the two componentwise bilinear products of the previous span with itself. One equality of successive spans implies closure forever. The initial dimension is at least one and the total dimension is at most $b+m^2$. Thus agreement of all probabilities through height $b+m^2-1$ implies agreement forever, since the linear functional $`\mathrm{Tr}\, X-\mathrm{Tr}\, A`$ vanishes on the stabilized span. For a classical carrier with $b$ labels that is impossible. Equivalently, agreement through height $h$ requires at least $h-m^2+2$ classical labels. This coarse bound counts all tree shapes through that height and may require exponentially many leaves.

The finite imitation uses a different memory as the cutoff grows. Exact finite records by themselves cannot certify noncommutativity against unbounded finite rivals. The full infinite series forces some noncommuting reachable states and a positive logical quotient under the stated assumptions. It leaves the physical encoding and the action on invisible degrees of freedom open.
