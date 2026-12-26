# Can the front be derived instead of assumed?

[Guide](README.md) · [Comparison proof](Matter.md) · [Signal lemma](Signal.md) · [Spectral visibility](Visibility.md)

**Yes, with an operational price.** Imagine a laboratory able to relabel collisions and to reproduce the *separations* at which influence is possible under the same changes of description. We leave the direction of sending unsigned. This version uses one laboratory's finite bound on travel, with no prescribed shape for the true front.

## 1 · Replace the physical inputs

Keep A from [Matter](Matter.md). In particular the elastic records give affine comparisons $y'=Ly+b$ on the graph. Use the same displacement pairing. Adopt these conditions.

1. **Bounded packet speed.** All $\nabla E(p)$ are bounded in one laboratory. An arbitrarily loose finite bound suffices. A laboratory norm just bounds components.
2. **Ground state for the probe.** A positive tempered measure $\mu$ obeys $y\cdot n_p\ge0$ for its frequencies in all packet motions. No separate sign condition on the entire graph is required.
3. **Transportable influence.** Form $`F=W-W(-\,\cdot\,)`$ as in Matter. For any $x$ in its support and every word of comparisons and inverses with linear part $L$, $L^{-T}x$ satisfies a finite laboratory bound $|r'|\le c |t'|$. Here $x'=(-r',t')$. One common bound suffices. The ability to turn an actual direction of response into another physically possible one under these transformations is enough. The other experiment may use a different probe. No preservation of the exact magnitude, sign or field species is required.
4. **Visible band.** $`\mu(S\setminus\{0\})>0`$. An open patch on a timelike spectral boundary also works, with timelike defined only after the cone is found.

Why the inverse transpose? On a pair of interfering states the common offset cancels. If a transferred apparatus preserves the relative phase for every pair, then $(L(y_1-y_2))\cdot x'=(y_1-y_2)\cdot x$ forces $x'=L^{-T}x$, since the differences span. Equality modulo complete turns also works for continuous pairs by going to a coincident pair. This motivates the choice. **A relabelling of collisions alone does not transfer an apparatus.** Condition 3 is the extra physical premise. The transformed separation need only be achievable up to a nonzero rescaling for the bound to apply.

## 2 · Recover the two cones

Set $h(k)=\sup_p\nabla E(p)\cdot k$, $`K=\{(k,e):e\ge h(k)\}`$ and $D=K^\vee$. Without a sign assumption on the band these are the recession cone of the epigraph and its dual. We have not identified $K$ with the rays of the graph. Bounded derivatives and the open velocity image make $K$ proper with vertical vector $\tau=(0,1)$ interior. Each $n_p$ is interior to $D$. Conversely, if $(-v,1)$ is interior to $D$, $h(k)-v\cdot k\ge\delta|k|$ for some $\delta>0$. Finitely many supporting slopes suffice for $E(k)-v\cdot k\ge\delta|k|/2-C_0$ by compactness of the direction sphere. Minimization gives $v=\nabla E(p)$. Thus every interior dual ray occurs.

Section 4 of [Matter](Matter.md) applies unchanged, using only this recession cone and the interior conormals. The identity component of the closed affine group already acts transitively on the graph. The orbit has full dimension at each point, and the identity component has the same Lie algebra, so its orbits are open and there is only one. The negative-gradient argument in that section now gives transitivity on interior rays of $K$ by the linear parts of this **connected** group.

Consider any nonzero $`x\in\mathrm{supp}\,F`$. Condition 3 passes to the closure. The continuous number

$$
 t'(L)=\tau\cdot L^{-T}x=(L^{-1}\tau)\cdot x
$$

cannot be zero. At zero laboratory time the bound forces every component to vanish, contradicting invertibility. So its sign is constant on the identity component. The vectors $L^{-1}\tau$ visit **every interior ray** of $K$. Hence $x\in D$ or $x\in-D$. This derives the required commutator support. Ground-state positivity independently gives $`\mathrm{supp}\,\mu\subset K`$.

In fact the reasoning only used that a nonzero transformed separation never becomes simultaneous in the connected closure. A single finite speed bound is a sufficient way to ensure this. It need not equal any packet speed. No equality between the particle and signal cones was stipulated.

## 3 · Even a boundary signal suffices to rule out faces

Here $F\ne0$ by condition 4 and pointedness of $K$. Suppose there is a flat proper face. Apply [Signal](Signal.md) as in Matter section 5. Now $\widehat F$ is supported in $v^\perp$ for a nonzero supporting $v\in D$. It is a measure, so $F$ is invariant along $v$.

Any support point $x$ would put the whole line $x+\mathbb Rv$ in $D\cup(-D)$. Such a line must pass through zero. Indeed a strictly positive linear functional on $`D\setminus\{0\}`$ crosses zero on the line and can vanish in that union only at zero. Therefore $`\mathrm{supp}\,F\subset\mathbb Rv`$. Pick any interior $w\in D$. In ambient dimension at least three an open ball away from $\mathrm{span}(v,w)$ stays disjoint from the support under every translation along $w$. Apply the signal lemma again. Now $w^\perp$ meets the two frequency cones only at zero, so $F$ is constant, hence zero. This contradiction proves strict convexity even for a purely boundary spectrum.

## 4 · Recover the band

Use [Ito and Lourenço, Theorem 7](https://arxiv.org/abs/1701.05801) as in Matter. The same [boost differential equation](Visibility.md) holds. On the nonzero null boundary as well as in the timelike interior each axial boost is nonzero and the boosts have rank $d$ since $y_0>0$. The flow-box proof of zero weight on transverse graphs works in an ambient neighbourhood, including either side of the boundary. The analytic critical-set argument of Matter therefore makes $Q$ constant on $S$. The constant cannot be negative by spectral overlap. It cannot be zero because the whole graph would have to lie on the null cone. The vertical line intersects that cone only at zero, and no differentiable graph through zero can lie there with a $d$-dimensional tangent plane for $d\ge2$. Indeed every tangent vector would be null by homogeneity and a Lorentz form has totally null subspaces of dimension at most one. A positive constant gives the future sheet by connectedness and spectral overlap.

Hence the full conclusion of [Matter](Matter.md), including the absence of affine offsets, survives. This route **derives** phase ordering of the response from transportability and a finite laboratory bound. It still needs a common ground state for the probe, linear phase duality for transferred separations, sharp visibility, and the comparison hypothesis. Which parts can be obtained from physical construction of an apparatus remains open.
