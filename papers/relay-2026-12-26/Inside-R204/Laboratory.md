# How a laboratory can recognize the same dynamics

**Daniel John Murray · The Bounded Observer · R204 · 26 December 2026**

[Guide](README.md) · [Scores](Scores.lean) · [Order](Order.lean) · [Preparing the records](Prepare.md) · [Recovering geometry](Gap.md)

Two laboratories have labels for ways to prepare a system. They can move the preparation slightly relative to the measuring room. Their detectors need not have the same names, settings or construction. Ask a binary question. A coin chooses one of two recipes for randomizing those preparations. What is the best probability of guessing which recipe was used from one observation?

**Result.** In the local quantum setting below, exact agreement on the optima of these games forces a single dictionary of observables. For changes preserving the direction of stable time, that dictionary preserves products in their physical order and is implemented by a vacuum-preserving unitary intertwining **all four translation generators**. The full local dynamics then agree at all separations. The theorem applies to two descriptions of one world or to two candidate worlds. It does not say an arbitrary pair of laboratories will pass the test.

In R203, complex ordered correlations near zero were given for the comparisons. Here the inputs are real optimal success probabilities. We require all bounded effects as the optimization domain and a sufficiently rich family of preparations. This is a different trade of assumptions. [A finite pure-state result](Three.md) uses only pairs and mixtures of two. It applies to matrix laboratories.

## 1 · The physical inputs

In each description take a real four-dimensional vector space of displacements with no preferred metric. Use a strongly continuous translation representation $U(x)$ on a complex Hilbert space, invariant vacuum vector $\Omega$, and translation-covariant isotone algebras $\mathcal A(O)$ of bounded local observables on bounded open sets. Write $`\alpha_x A=U(x)AU(x)^*`$. Each algebra is a unital von Neumann algebra. Assume the following.

1. The joint translation spectrum spans the dual. The cone $`P=\{v:H_v\ge0\}`$ of nonnegative generators, $U(tv)=\exp(itH_v)$, has interior. Thus $P$ contains no line. This allows repeated comparisons in several stable clock directions.
2. Local observables commute when their supports are separated outside some closed pointed convex future propagation cone $C$ and its negative. The global net acts irreducibly. It is additive under open covers. An arbitrary upper bound $C$ need not be the sharp front.
3. The vacuum is cyclic for each nonempty open room. This follows here from the preceding conditions, as explained in §6. The other description, indicated by primes, has the same properties.

These are physical assumptions on a continuum quantum system. They incorporate much more than finiteness of records. Irreducibility is for the global net. There is **no factor assumption for an individual room**.

### The observer's inputs

Choose bounded open rooms $`O_n,O'_n`$ about zero, with closures shrinking to zero and each compactly inside its predecessor, starting at $n=0$. They need not have matching shapes. A larger bounded buffer about $O_0$ contains its sufficiently small translates and likewise in the second description.

Name preparations by a common index $i$. Their states $`\rho_i,\rho'_i`$ are normal on the local algebras. Include the vacuum as a paired label. The unshifted probabilities separate the self-adjoint operators in each buffer, meaning that agreement of all those numbers identifies an operator there. [Prepare](Prepare.md) gives a sufficient family made with arbitrarily small perturbations. The names are fixed throughout a comparison. The comparison does not have to identify all states of the world.

Take a continuous, locally one-to-one correspondence $f$ of small displacements, with $f(0)=0$. It can be nonlinear initially. It will be enough to assume continuity at zero. The input trial has a label $(i,x)$ and probability

```math
 p_A(i,x)=\rho_i(\alpha_x A),\qquad
 p'_{A'}(i,x)=\rho'_i(\alpha'_{f(x)}A') .
```

This can be implemented as a displacement of the preparation by the opposite amount while the apparatus stays in its room. No change of any particle energy law has been specified.

## 2 · What scores have to match

Use **one** yes-or-no effect $0\le A\le I$ in the tested room for the entire randomization. Choose two finite distributions on trial labels and arbitrary prior probabilities. The observer knows the two distributions and the priors. The hidden label is not handed to the detector. Compare the maximum fraction of correct choices, allowing every effect of that room, between descriptions.

Require equality in just the following families of tasks.

* In the largest room, for each sufficiently small $x$, mix trials at relative positions $0$ and $x$ in the same task. No task needs three distinct positions.
* In each smaller room, use only the unshifted preparations.

This is exact agreement over families of tasks, including arbitrary prior odds. It is not a finite sample guarantee. Positions have to be mixed **inside** a task. Running unrelated separate optimizations at two positions can lose their alignment.

Let $K$ be the set of vectors of probabilities over the chosen labels as the effect varies. Such sets are known as testing regions. See [Dall'Arno, Buscemi and Scarani](https://arxiv.org/abs/1910.04294) and [work on testing regions for models and measurements](https://arxiv.org/abs/2309.16153). We include the inference so its infinite-dimensional scope is clear.

Subtracting the prior of the second recipe from a success probability gives a linear payoff $\sum_j w_j p_A(j)$. Conversely any finitely supported weights with both signs give such a task after dividing by $\sum_j |w_j|$ and using the two signs to specify the recipes. Weights of one sign have known optima by the zero and identity effects. Thus the two sets $K,K'$ have equal support in every finite direction.

The effect interval is ultraweakly compact. Normality makes its image compact in the product of real coordinate lines. The set is convex by randomization. If a point of one set lay outside the other, a continuous linear functional would strictly separate it from the closed convex set. Any continuous linear functional on a product of real lines uses only finitely many entries. Indeed it is bounded on a neighborhood restricting only finitely many coordinates, so vanishes by scaling on vectors zero there. This proves $K=K'$, including for infinitely many preparation labels. [Scores.columns](Scores.lean) formalizes this argument.

### A single map emerges

At position zero each effect therefore has a **unique** partner with the same probabilities, by separation. Its partner in a task mixing positions zero and $x$ must be that same effect, since the unshifted entries are present. This is why no prior assignment of counterpart detectors is required.

The pairing extends to a unital real-linear bijection on self-adjoint operators in the large room. Indeed the readout maps into probability coordinates extend linearly and are injective, and the effect intervals span the self-adjoint parts by adding and scaling multiples of identity. Their image spans coincide. Each positive element is a positive multiple of an effect. Both the bijection and its inverse are positive. Normality follows from preservation of suprema of bounded increasing families by an order isomorphism. [Scores.recover](Scores.lean) proves the underlying unique linear identification. Equality of smaller effect images shows that the same map pairs every indicated smaller algebra onto its counterpart by restriction.

Complexify the map and denote it by $F$. It preserves adjoints and the vacuum functional $\omega$. It also preserves the symmetrized product. One direct proof is that it preserves the extreme points of the effect interval, exactly the projections. A nonprojective effect can be perturbed in both directions on a nonzero spectral interval strictly between zero and one. A projection cannot be so perturbed, by positivity on its kernel and the kernel of its complement. Projections are orthogonal exactly when their sum is a projection. Finite spectral sums therefore retain squares. Approximation in norm extends this to self-adjoint operators since the order interval around zero determines their norm. Polarize and complexify. This is the Jordan structure familiar from [Kadison's order argument](https://nsoum.github.io/misc/collected-works-of-kadison/1950s/1952_AGeneralizedSchwarzInequalityAndAlgebraic%20InvariantsForOperatorAlgebras.pdf#page=4).

## 3 · Why displacements become linear

If $A$ is sufficiently far inside $O_0$ and $x$ small, $\alpha_x A$ still belongs to the large room. Reading it at zero gives the same probabilities as reading $A$ with shift $x$. The paired probabilities give

```math
 F(\alpha_x A)=\alpha'_{f(x)}F(A).
```

Indeed both sides lie in the target buffer and give the same unshifted numbers on all its separating preparations. This inference first applies to effects and extends linearly. See [OrderCheck.move](Order.lean).

For $A\in\mathcal A(O_1)$ take $x,y,x+y$ sufficiently small that the intermediate operations stay inside the large room. Apply the identity twice and once. The translation by $f(x+y)-f(x)-f(y)$ fixes the entire algebra $`\mathcal A'(O'_1)`$ pointwise. It fixes the target vacuum, so cyclicity makes the translation unitary the identity on the whole Hilbert space. There are no nonzero periods sufficiently near zero. Otherwise take periods tending to zero, pass to a convergent subsequence of their normalized directions and approximate any multiple of the limiting direction by integer multiples of the periods. Strong continuity makes that whole line invisible, contradicting the spanning spectrum. An auxiliary norm here only expresses convergence in finite dimension.

Thus $f$ is locally additive. Extend by $g x=n f(x/n)$ for sufficiently large integers $n$. Common subdivisions give independence of $n$, then additivity. Continuity gives real linearity. Local injectivity and equal finite dimensions give invertibility. No global transformation of translations was supplied in this argument.

## 4 · Why two possible orders reduce to one

A Jordan map can preserve ordinary multiplication on one central part and reverse it on another. Use the Kadison–Størmer decomposition for an onto Jordan star-isomorphism of von Neumann algebras, stated in [Brešar, §5](https://users.fmf.uni-lj.si/bresar/documents/Jordanhomrev.pdf#page=9). There is a central projection $Z$ of the target room for which

$$
 Z F(AB)=Z F(A)F(B),\qquad
 (I-Z)F(AB)=(I-Z)F(B)F(A).
$$

The following argument excludes a mixed answer **without** assuming that every central projection in a local algebra is trivial. It is important here that the same comparison works when the preparation moves.

Choose $A,B$ in a smaller room such that $a=\omega([A,B])\ne0$. Section 6 proves existence. Put $D=F([A,B])$, $L=[F(A),F(B)]$ and $b=\omega'(L)$. Apply the decomposition to the two displaced operators, using §3 also on their commutator. For every small $y=gx$ we obtain

$$
 Z U'(y)(D-L)\Omega'=0,\qquad
 (I-Z) U'(y)(D+L)\Omega'=0 .
$$

The projection is on the **left**. There is no assumption that translations preserve $Z$. The continuation argument in §6 extends these two vector equalities to every displacement in the target space. Take expectations on a ray going to spacelike infinity for the target's original commutation bound. The cluster property there gives

$$
 \omega'(Z)(a-b)=0,\qquad (1-\omega'(Z))(a+b)=0 .
$$

Both weights cannot be nonzero, since that would imply $a=0$. The target vacuum is separating for the large room by the cyclicity of a spacelike separated open room. Thus $Z=0$ or $Z=I$. [OrderCheck.orientation](Order.lean) proves the final dichotomy given the split, faithfulness implication and weak limits. The continuation and field-theoretic inputs are on paper.

## 5 · From one room to the full dynamics

In the product-preserving case set $W A\Omega=F(A)\Omega'$ for all $A$ in the large room. The squared norms agree by applying vacuum preservation to $`A^*A`$. Cyclicity in both rooms gives a unitary, fixing the vacuum in the sense $W\Omega=\Omega'$. Multiplication on the dense local vectors gives $`W A W^*=F(A)`$. In the reversing case use $`W A\Omega=F(A)^*\Omega'`$ instead. It gives an antiunitary implementing $`A\mapsto F(A)^*`$, with the same conclusions for local algebras as sets.

For small $x$, §3 gives $W U(x)=U'(gx) W$ on the dense smaller room vectors. Subdivision proves this for every $x$. Thus in the unitary case $gP=P'$. In the antiunitary case $-gP=P'$ by the sign change of $i$. If even one nonzero stable clock is sent to a stable clock, pointedness excludes the antiunitary case. Without a choice of time orientation, reversal is a genuine ambiguity.

The same $W$ maps each translated smaller room to the corresponding translated room. For a bounded open $O$ and each point $x$ of $O$, take $n$ so large that $x+O_n\subset O$ and $`gx+O'_n\subset gO`$. These rooms cover both opens. Additivity yields

```math
 W\mathcal A(O)W^*=\mathcal A'(gO),\qquad
 W U(x) W^*= U'(gx).
```

In the unitary case every ordered vacuum correlation of the matched observables therefore agrees, at all orders and separations. Time evolution is identified with the generator along the corresponding clock. The result controls the vacuum observable theory. It does not choose superselection sectors or explain why this particular dynamics was present at the start.

**What if the apparatus cannot shrink?** The large room and one interior paired room already suffice for the linear map, order, and translation dynamics (use any smaller unpaired room to construct $a$). Translates of the matched rooms then agree. The argument identifying arbitrary tiny regions uses the shrinking family. It should not be inferred from a single minimum resolution.

## 6 · The three vacuum facts used in the proof

**Continuation and cyclicity.** For any fixed vectors the matrix coefficient of $U(x)$ is separately the continuous real boundary value of a function holomorphic in the upper half-plane in each coordinate of a basis drawn from $`\mathrm{int}\,P`$. This follows from spectral calculus for each nonnegative generator. Vanishing on a real open box implies vanishing everywhere by Schwarz reflection, the identity theorem and successive extension in individual real coordinates. A bounded operator on the left can be absorbed in the test vector. To prove cyclicity in a room, take an interior open subroom with closure inside and a vector orthogonal to the room orbit of the vacuum. Products of any finite number of sufficiently small translates of subroom operators acting on the vacuum still have zero pairing with that vector. Express the translates by increments between successive positions. The product has the form $U(x_1)A_1 U(x_2) A_2\cdots U(x_n) A_n\Omega$, with each increment appearing once. Apply the box argument to every slot. Thus all products of translates annihilate that pairing. Additivity and irreducibility imply the vector is zero.

**Clustering.** Translate any bounded local observable out along a ray outside the original closed double cone $C\cup(-C)$. Weak operator cluster points commute with all bounded local observables by eventual separation. Irreducibility makes them scalar, and vacuum invariance fixes the scalar to the vacuum expectation. Weak compactness of the bounded operator ball gives convergence. This is all the independence at large separation required in §4.

**Existence of a nonzero vacuum commutator.** Choose an interior clock $e$ and a subroom strictly inside $O_1$. Some Hermitian $A$ there has $A\Omega$ with positive spectral weight above zero for $H_e$. Otherwise cyclicity puts the whole Hilbert space in the kernel, contrary to the spanning spectrum. Put $B=\alpha_{te}(A)$, still in $O_1$ for sufficiently small $t$. If $\mu$ is the spectral measure of $A\Omega$ for $H_e$, then

```math
 \frac{\omega([A,B])}{2i}=\int_0^\infty \sin(tE)\,d\mu(E).
```

This expression cannot vanish for every $t$ in a positive interval starting at zero. Integrate in $t$ from zero to $T$ and average over $`0<T<T_0`$ inside the interval. At every $E>0$ the integral $(1-\cos(TE))/E$ has strictly positive average. Interchange is justified by bounded sine and finite $\mu$. This argument needs no finite mean energy of $A\Omega$.

## 7 · What the result decides

Within the stated setting, the optimal-score comparisons are a way to infer equivalence of dynamics from operational data. They are **not** a reason that such comparisons must succeed in the first place. Within a single net, two sufficiently independent exact matches can do more. [Lift](Lift.md) gives a coordinate-free rank test for the displacement changes. [Gap](Gap.md) gives a three-motion alternative tolerating displacement errors. [Axes](Axes.md) explains why velocity coverage alone can leave an undetected preferred direction.

The order inference uses quantum probability, the positive generator cone and locality. No specific Hamiltonian, representation of boosts, field transformation or Lorentz metric was used to obtain the unitary equivalence. Recovering equivalence of two dynamics is a distinct question from selecting one dynamics among inequivalent candidates. The [controlled failure](Limits.md) makes that distinction explicit.
