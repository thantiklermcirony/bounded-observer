# Reconstructing a quantum state space from comparisons

**Daniel John Murray · Bounded Observer R509 · 31 December 2026 · Research draft**

[Guide](README.md) · [Measurement table](readings.csv) · [Exact calculation](signals.py) · [Replay](signals.txt) · [Formal scope](Kernels.md)

## Abstract

Two preparations enter a device. A sign and one retained system come out. The observer can put that system into another comparison. We ask when the recorded probabilities determine the state space available to this observer. We give finite conditions on sign moments that recover the full complex matrix state space, up to closure, starting from a bounded real dimension of observable records. A two-source example attains the conditions with nine independent directions. Dimension two has a precisely described exception. No known input states or calibrated quantum readouts are required in the main theorem. The stable device, independent preparations, dimension bound and algebraic identities are substantive assumptions or tests. Finite noisy samples cannot establish the exact identities.

## 1. The physical and statistical starting point

The input and retained output have the same type. Repetitions give independent copies. The device has fixed branches $F_+,F_-$ and no route for preparation labels or previous outcomes to enter except through its inputs. Unnormalized records include their probability. They can be mixed and have a linear weight $t$, equal to one on normalized records. The positive records form a cone with no nonzero positive record of zero weight. A successful outcome can be retained and reused. The branches are real bilinear on independent inputs, positive on pairs of positive records and their weights sum to the product of input weights. Randomize the input order to get symmetric branches.

One can take these as operational premises. Equivalently start with probabilities for every labeled comparison tree with specified signs. A context is a tree with one open slot, completed by other independent labeled trees. Represent a preparation history by its list of probabilities against all contexts, including the empty continuation. Identify histories and signed mixtures when all these probabilities agree. Grafting is bilinear on their real span. Indeed any linear relation invisible in every context remains invisible after grafting a fixed second tree, since that graft followed by a context is another context. This argument requires compositional consistency and independent inputs. A tree history of zero probability never contributes to a later probability. The dimension bound is on this space of observable distinctions.

Assume an upper bound $n$ on the real dimension of this operational span. No spatial dimension, external clock, matrix order, Hilbert-space state cone or tensor rule for entangled systems is assumed here. The size bound does real work. [Hidden alternatives](Hidden.md) explains why no fixed finite experiment alone justifies it.

## 2. The data an observer can get

Put $N=F_++F_-$ and $J=F_+-F_-$. In a tree, ignoring a sign implements $N$ in the expectation. Multiplying by a reported sign implements $J$. At the end take the expectation of the product of all the signs selected in that trial. This computes the weight of a formal tree with $J$ and $N$ forks by multilinearity. It does not physically prepare a difference of states.

Choose $n$ such formal trees $v_i$ including the source letters. Record
$$
t_i=t(v_i),\quad G_{ij}=tJ(v_i,v_j),\quad
C_{ijk}=tJ(J(v_i,v_j),v_k),\quad D_{ijk}=tJ(N(v_i,v_j),v_k).
$$
Write $tJ(x,y)=t(J(x,y))$. The two triple tables use the same trials, including or ignoring the sign at the inner join. The single and pair moments are marginals. Test $G$ positive definite. It follows that the $v_i$ are independent and, by the upper bound, a basis.

The coefficients of $J(v_i,v_j)$ in that basis are $G^{-1}C_{ij\cdot}$. The same formula uses $D$ for $N$. Each statement follows by pairing the candidate vector with every $v_k$. Thus the finite data fix both branches and every larger tree probability, including probabilities for particular sequences of results. A failed prediction on a new tree falsifies some part of the premises, data fit or error model. It cannot be repaired by changing an unmeasured basis convention.

## 3. A test for complex matrix structure

The strongest state-space conclusion below uses the following exact tests. All concern the measured real space and its calculated tables.

1. **Forgetting the sign.** Check $D_{ijk}=(t_iG_{jk}+t_jG_{ik})/2$. Then $N(x,y)=(t(y)x+t(x)y)/2$ on the full span.
2. **Products.** Write $x\circ y=J(x,y)$. Check commutativity, the Jordan identity $x^2\circ(x\circ y)=x\circ(x^2\circ y)$, and invariance $G(x\circ y,z)=G(x,y\circ z)$. Check for a unit $e$ with $e\circ x=x$. These are finite coefficient identities. For the cubic in $x$ compare all coefficients or its full polarization, not just its values on basis elements.
3. **One component.** The only real linear operators commuting with every left multiplication are scalar. Compute the null space of these linear equations. This suffices for simplicity because left multiplication is self-adjoint for $G$. The orthogonal complement of an ideal is invariant, so an ideal would give a commuting orthogonal projection.
4. **Size and trace.** Let $m$ be the greatest dimension of the span of $e,x,x^2,\ldots$ for a single $x$. This can be tested exactly by polynomial minors for a generic $x$, using powers through $n-1$. Require $m\ge3$, $n=m^2$ and $t(e)=m$.

Alternatively, one can exhibit a real linear bijection to $m$ by $m$ Hermitian matrices that matches the weight to trace, $N$ to the stated arithmetic rule and $J$ to $(XY+YX)/2$. Checking this witness on all basis pairs suffices. It identifies the algebra before identifying which matrices are physical. The exact numerical example below uses this route.

**Justification of the first route.** Formal reality follows from $t(\sum x_i^2)=\sum G(x_i,x_i)$. The positive invariant form makes this a Euclidean Jordan algebra, where the adjective describes a pairing on comparisons. The spectral theorem identifies the maximum power-span dimension with rank, using distinct spectral values and interpolation. By the [Jordan–von Neumann–Wigner classification, reviewed by Barnum, Graydon and Wilce](https://arxiv.org/pdf/1606.09331#page=12), the simple possibilities of rank $m\ge3$ have real dimensions $m(m+1)/2,m^2,m(2m-1)$, or $27$ at rank three. The square selects the complex matrices. The trace functional agrees with ordinary matrix trace. Indeed in this representation $G$ differs from the trace pairing by a positive operator commuting with all left multiplications, hence by a scalar. Its value on $(e,e)$ fixes that scalar to one. This is a measured algebra criterion. Boundedness alone does not imply any of the four tests.

## 4. Which matrices can actually be prepared?

**Theorem.** Under these conditions the closed convex hull of normalized conditional tree outputs is the entire set of positive semidefinite matrices of trace one.

The subtle point is that merely writing records as matrices does not establish this conclusion. In the fitted coordinates one has

```math
F_\pm(X,Y)=\tfrac14\left[X\mathrm{Tr}\,Y+Y\mathrm{Tr}\,X\pm(XY+YX)\right].
```

Let $K$ be the closed convex hull in the theorem. Its elements have trace one and span the full real space, since the signed trees are linear combinations of branch outputs. It has interior relative to the trace-one hyperplane. Independent mixing followed by conditioning gives a mixture of the component outputs, reweighted by their success probabilities. Therefore $K$ is stable under either normalized branch with positive probability. For the closure, the probability and the unnormalized output are continuous. The minus probability on two copies gives $`\mathrm{Tr}\,X^2\le1`$. This also makes $K$ bounded and compact. At zero probability a branch has zero output, also on the closure by boundedness of normalized states.

**First inclusion.** At an extreme point $X$, $N(X,X)=X$ is a sum of the two subnormalized branches. Each is a nonnegative multiple of $X$. Their difference gives

```math
X^2=(\mathrm{Tr}\,X^2)X .
```

The scalar is positive. Thus $X$ is a normalized orthogonal projection. Compact convexity in finite dimension implies that every member of $K$ is positive semidefinite. There is also a direct proof. A negative eigenvalue $-b$ would become $`-b(1+b)/(1-\mathrm{Tr}\,X^2)`$ under a successful minus comparison with a copy. Its magnitude would increase by at least $b^2$ each round, contradicting the bound on the sum of squares. A zero minus probability already gives $X=X^2$.

**An open family of pure records.** On equal inputs, a plus report produces

```math
X'=(X+X^2)/(1+\mathrm{Tr}\,X^2).
```

With simple largest eigenvalue $L$, each other eigenvalue divided by $L$ evolves as $r'=r(1+Lr)/(1+L)$. With $L\ge1/m$ and initial ratio $r_0<1$, the multiplier is at most $(1+r_0/m)/(1+1/m)<1$. This converges to the top ray. The recursion is related to [streaming purification](https://arxiv.org/abs/2309.16387) and its [general mixed-state version](https://arxiv.org/pdf/2503.22644#page=5).

Choose an interior matrix with simple spectrum by a small perturbation. Nearby unitary conjugates stay inside its interior ball. Consequently $K$ contains the projectors of an open patch of rays. This step uses membership in an open set. It gives the observer no unitary control gate.

**Two planes give an arbitrary ray.** For any target ray $y$, choose $x_1,x_2$ in that patch with $x_1,x_2,y$ independent. An open patch cannot be confined to a projective line in $m\ge3$. For sufficiently small nonzero $\epsilon$, the rays of $x_i+\epsilon y$ are in the same patch. For two distinct pure projectors $P,Q$, conditional minus gives half the projection onto their plane. Indeed the numerator is $(P-Q)^2$, which equals $`(1-\mathrm{Tr}\,PQ)`$ times the plane projection. The probability is positive, even if small.

Mix the two resulting half-projections equally. The mixture has largest eigenvalue $1/2$ precisely on the intersection of the two planes, namely the ray $y$. This follows because each plane projector has expectation at most one, with equality exactly on its range. Repeated plus conditioning now gives $y$ in the limit. All densities follow by mixing. Only preparations in the closure are claimed. For a finite tolerance one can approximate the finite sequence of positive-probability steps, since each such update is continuous there.

**Sharp exception at two levels.** With the complex two-level product, normalized states have Bloch coordinates. Minus sends distinct directions to the center and plus takes $r,s$ to $2(r+s)/(3+r\cdot s)$. The reachable closure is the unit ball intersected with the closed convex cone of supplied directions. [Proof and an octant example](Hidden.md#which-logical-states-can-be-reached). Four independent table directions need not imply the whole ball. At any dimension pure boundary states need not be attained after finitely many comparisons of strictly mixed states.

## 5. An exact two-source test case

Use [the rational moments](readings.csv) and the [replay](signals.py). The two source letters are $a,b$. Parentheses denote a signed join. The retained basis is
$$
a,\quad b,\quad(aa),\quad(ab),\quad(bb),\quad
(a(aa)),\quad(a(ab)),\quad(a(bb)),\quad(a(a(bb))).
$$
The largest basis tree uses four leaves. For this fixed list the complete check uses $9\cdot10/2\times9=405$ ordered triple settings, with at most 12 leaves each. A separate greedy search considered 14 trees to find the list. Each reported mean would generally require many repetitions. The script independently enumerates the 2,048 individual histories of the largest tree and verifies both sign summaries.

The recovered unit is $e=11a-36(aa)+36(a(aa))$, with $t(e)=3$. The negative coefficient is used only in data reduction. A verified matrix witness is

```math
a=\mathrm{diag}(1,2,3)/6,\qquad
b=\frac1{12}\begin{pmatrix}4&1&-i\\1&4&1\\i&1&4\end{pmatrix}.
```

Both are strictly mixed. Changing the imaginary edge to a real unit edge drops the rank to six. All nine independent directions in the first example come from the same two source types and the comparison device.

**Limit of this test.** These are calculated model data. The inverse Gram trace is $760734419$, so the smallest eigenvalue is at most $9/760734419$. The exact basis is poorly conditioned. This is a reproducible existence proof, a poor design for direct finite-shot inversion. A tested experimental design should improve conditioning or use a smaller targeted prediction. [The two-sign experiment](Experiment.md) uses three supplied pairs to distinguish two named rivals. It does not verify all 405 settings.

## 6. Reach and limits

For the reconstructed record system, every affine two-outcome response extends to $\mathrm{Tr}(EX)$ for some $0\le E\le I$ by trace duality and positivity on every pure ray. This derives the form of allowed probabilities, without guaranteeing every effect can be built. The identification extends to [motion, joint records and the founding law](Motion.md) under additional explicit tests.

The reconstruction concerns the experimentally distinguishable part of the specified network. Arbitrarily many unobservable physical degrees of freedom may underlie it. A finite-dimensional classical memory large enough can imitate every fixed finite test. A single finite classical memory cannot reproduce the entire ideal full-rank tree family. [Hidden](Hidden.md) proves both claims, including a realization whose supplied physical preparations all commute.

No reason has been established for nature to prefer the tested algebra, supply the required stable apparatus or select a particular motion. The result is a way to ask when such structure is visible from within.
