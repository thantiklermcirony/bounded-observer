# An internal clock without a gap in the total spectrum

**Daniel John Murray · The Bounded Observer · R209 · Research draft**

[Guide](README.md) · [Symmetry classes](Channels.md) · [Proof in Lean](Filter.lean) · [Failure of a shortcut](Tower.md) · [No internal label](Profile.md)

## 1 · From local records to a group

Assume a common set of displacement and region labels, a vacuum, positive-energy translations and bounded local operations. The inputs can be given as exact vacuum expectation values of every product of translated operations and their adjoints. The R208 probe argument derives such data only with additional preparation, coupling and stopping assumptions. From the moments form a vector for each word, give two words the inner product obtained by reversing and adjoining the first then multiplying by the second, remove the zero-norm space and complete. Left multiplication and shifts recover the accessible operations and translations. Assume the labelled operations generate the specified local algebras.

On **this representation**, define $K$ to consist of all unitaries which fix the vacuum, commute with translations and preserve every room algebra as a set. This is intrinsic up to conjugation by the unitary identifying equivalent record systems. There need be no preassigned list of charges. A smaller group can be specified instead, but then claims about all frame comparisons require the comparisons to normalize it.

Here is a sufficient compactness condition. For every bounded room and finite energy cutoff $L$ the vectors $E_L A\Omega$ with $A$ a local contraction form a precompact set. For fixed local $A$, the high-energy tail of $U A\Omega$ is uniform over $U\in K$ by energy commutation. The low-energy part is precompact by the room condition. Hence the orbit is precompact. On a separable space use a countable dense span and extract convergent subsequences for the unitaries and their inverses. The strong limits are inverse unitaries and preserve the algebras by strong closure. This proves compactness. This is a hypothesis on localized excitations, beyond a memory bound for a particular observer.

## 2 · How each class becomes a clock

In [Channels](Channels.md), write $Q$ for the recovered Lorentz quadratic form in any one normalization. For a future interior displacement $v$ the lowest energy in a nontrivial class is

$$
 D_\lambda(v)=\inf_{p\in\Sigma_\lambda}p(v)=m_\lambda\sqrt{Q(v)}.
$$

Indeed in a rest frame of $v$ its energy is $\sqrt{Q(v)}$ times the ordinary energy, whose infimum is $m_\lambda$. A positive value gives a clock even if the infimum over *all* nonvacuum states is zero. All the ratios between such clocks must be independent of direction.

To justify the Lorentz invariance used here, suppose each connected Lorentz map has some vacuum and net implementation and the group of implementing pairs projects onto it as a topological quotient. This follows from the dense-word setting with inner continuity and local compactness as in [Tower §1](Tower.md). Conjugation by such pairs acts on the equivalence classes of irreducible representations of the full $K$. This action is locally constant for each class. Indeed the representation composed with conjugation varies uniformly on the compact group. Its character inner product with the initial character is integer valued and continuous, and equals one initially. Implementations of the same map differ by an element of $K$ and induce the same action on classes. It therefore descends to the connected Lorentz group and is constant there. Thus **each isotypic subspace** is preserved. This is all that the support argument needs. A lift commuting with every internal operation, as constructed in R204 in four dimensions, is stronger. For a specified subgroup the same conclusion follows directly if a commuting Lorentz action is given.

The unit of time common to all these clocks is still conventional. A different issue is whether a comparison can *rescale* it while permuting labels. A similarity $g=cL$ sends spectral vectors to the inverse dual transformed momenta, dividing their masses by $c$. Its conjugation permutes the classes. If one positive class has finite orbit then iteration gives $c=1$. This always works for a finite group with some positive cost. With a compact group and a continuous family of implementations from identity the class cannot change along the path, with the same consequence.

## 3 · A group rule requiring no chosen class

Let $K_s$ be the group fixing all states of invariant mass strictly below $s>0$. It is closed, normal, decreasing and has trivial intersection over $s$. By compact decomposition it is the intersection of the kernels of all classes with $`m_\lambda<s`$. A class reaching that open range contributes at least one full copy because the spectral projection commutes with $K$. This rule uses all spectral weights, however small.

For any implemented similarity of scale $c$ conjugation takes $K_s$ onto $K_{s/c}$. If this decreasing family changes even once but becomes constant at large $s$, no such $c$ except one is possible. Use the inverse to take the scale action on $s$ to be expanding. Iterate any two arguments until both enter the constant tail. Pull equality back through the automorphism. The family would be constant everywhere.

An eventual constant tail follows if $K$ is compact and has a neighborhood of the identity containing no nontrivial subgroup. The complements of $K_s$ cover the compact exterior of the neighborhood. Take a finite subcover and then the largest of those cutoffs. This places the entire remaining subgroup inside the neighborhood, where it must be trivial. Every compact Lie group has this property. In a faithful finite-dimensional unitary representation use the operator-norm ball of radius one about the identity. A nonidentity unitary has an eigenphase whose integer multiples eventually leave the corresponding open arc. The [formal proof](Filter.lean) takes the neighborhood condition as input. It also covers a descending chain condition or eventual stabilization along an expanding geometric sequence.

With a nontrivial change and a trivial tail, the last scale $`s_*=\inf\{s>0:K_s=\{1\}\}`$ is positive and finite. Replace invariant mass in the definition by energy along $v$ to read this scale in displacement coordinates. Section 2 shows the new cutoff is $`s_*\sqrt{Q(v)}`$. The equality holds as an infimum even if the endpoint is excluded. The definition is independent of any naming of the classes. [Tower](Tower.md) explains why compactness alone cannot guarantee the argument.

## 4 · What an observer could read

For any bounded local $A$ put $\xi=P_\lambda A\Omega$ using the character projection of [Channels](Channels.md). The following number can be inferred from mixed, real-time correlations if the symmetry operations and their action on the records have been established,

```math
 L_{A,\lambda}(s,v)=\int_{\mathbb R}\frac{s}{\pi(s^2+t^2)}
  \mathrm{Re}\,\langle\xi,T(tv)\xi\rangle\,dt
 =\int e^{-sE}\,d\mu_{\xi,v}(E).
```

Use the Fourier transform of the Cauchy density and nonnegative energy. Only one group integral is necessary since $P_\lambda$ is a projection commuting with translations. An exact supremum $L_\lambda(s,v)$ over contractions in all bounded rooms is at most $\exp(-sD_\lambda(v))$. For every $\epsilon>0$ some contraction has weight $b_\epsilon>0$ below the edge plus $\epsilon$ by density, giving a lower bound $b_\epsilon\exp(-s(D_\lambda(v)+\epsilon))$. Consequently

$$
 D_\lambda(v)=-\lim_{s\to\infty}s^{-1}\log L_\lambda(s,v).
$$

Alternatively a countable dense family and a fixed positive weighted sum with weights adding to one gives the same exponent. There is no need for a maximizing operator.

**Finite data.** Cutting the time average at $|t|\le T$ for a contraction costs at most $1-2\arctan(T/s)/\pi$. If a particular response has certified lower bound $l>0$, the edge is at most $-\log(l)/s$. A lower edge bound needs more input. For example, if weight at least $b>0$ is guaranteed within $\epsilon$ of the true edge for that response and its value is at most $u$, then $D_\lambda(v)\ge\log(b/u)/s-\epsilon$. A finite measurement may be insensitive to small weights. Adding a component of weight $\delta$ strictly below an edge moves the asymptotic exponent even though every normalized real-time correlation changes by at most $2\delta$.

The [numerical example](clock.py) and [saved results](clock.txt) include a continuous threshold with no particle pole, an unresolved low-energy component and a label which the instrument fails to separate. [Whole-room responses](Profile.md) give a different solution when no internal label is available.
