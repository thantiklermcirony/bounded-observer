# What can three measured histories force?

**Daniel John Murray · Bounded Observer R535 · Theorem and converse for a particular intervention**  
[Formal proof](Join.lean) · [Circuit and tightness](Rotations.md) · [Record cost](Tags.md)

The question is whether a laboratory must reverse its dynamics to test a return. In the eight-question example it can instead perform a specific comparison **before** surrendering control of the apparatus. Whatever it does afterward may suppress the signal, but cannot enlarge it past the derived bound. This result requires a change of experiment.

## 1. A statement in the language of the One Law

Write $`[u,v]=\mathrm{Re}\,W(vu^*)`$ for the overlap of two histories. The [One Law](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean) gives a finite matrix representation of this pairing. Take three histories $x,t,p$ with

$$
[x,x]=1,\qquad [x,t]=[t,t],\qquad [x,p]=[p,p].
$$

The first fixes the absolute scale. The others express the projection identities on this particular launch. Suppose additionally

$$
[t,p]^2\le a[t,t][p,p],\qquad 0\le a\le1 .
$$

No global tensor decomposition, ambient distance, physical dimension or universal clock occurs here. The star operation, complex weights and their positivity law do occur here. In fact only positivity on these histories is needed once their real Gram matrix is given.

The measured quantity is the squared weight of the formal combination $y=(3x+4t+p)/8$. This is a weighted sum of **amplitudes**. Its squared weight uses the six ordinary real overlaps,

$$
64[y,y]=9[x,x]+16[t,t]+[p,p]+24[x,t]+6[x,p]+8[t,p].
$$

Realizing the three paths, adding them coherently with these weights, and ensuring a subsequent accepted operation is contractive are physical premises. An ordinary table of frequencies cannot be substituted. If the operations are represented by linear combinations instead of individual journeys, extend the pairing by linearity and use the vector result.

**Theorem.** The absolute subsequent acceptance probability obeys

$$
p_+\le[y,y]\le \left(\frac{11+\sqrt{9+16a}}{16}\right)^2.
$$

**Proof.** In the real inner product representation set $z=t+p/4$ and $\lambda=(5+\sqrt{9+16a})/8$. Then $(\lambda-1)(\lambda-1/4)=a/4$. The overlap bound gives

```math
\begin{aligned}
\lambda\langle x,z\rangle-\|z\|^2
&=(\lambda-1)\|t\|^2+\tfrac14(\lambda-1/4)\|p\|^2-\tfrac12\langle t,p\rangle\\
&\ge0 .
\end{aligned}
```

Use the arithmetic and geometric mean inequality on the two nonnegative terms. Since $x$ has unit length, $`\|z\|\le\lambda`$. Finally $2y=3x/4+z$ gives the result. Equality can be attained using two projection lines of squared overlap $a$ in a real plane, with $x$ a top unit eigenvector of the sum of the first projection and one quarter of the second. Take the accepted map to be identity. In particular the second line can have coordinates $(\sqrt a,\sqrt{1-a})$ relative to the first. The characteristic polynomial is $(s-1)(s-1/4)-a/4$.

For $a=3/4$, **Inside535.Loops.fromLaw** in [Join.lean](Join.lean) checks the overlap polynomial bound directly from the law with those additional hypotheses. **Join.single** allows an arbitrary downstream weight below the norm bound. **Join.separation** checks the strict numerical gap. The general parameter and the implementation below are paper proofs.

## 2. Read the implication backwards

If the identities hold and $p_+>(7/8)^2$, both returned vectors must be nonzero. Rearranging bounds their actual squared real overlap after normalization,

$$
\frac{[t,p]^2}{[t,t][p,p]}\ \ge\
\frac{(16\sqrt{p_+}-11)^2-9}{16}.
$$

In particular the ideal signal $(281/288)^2$ forces at least $3973/5184\approx0.766397$ on **this launch**. This inference refers to the calibrated three histories. It cannot name which physical mechanism created their overlap. For a real experiment substitute an appropriate lower confidence bound for the probability and include the errors in the identities and implementation.

## 3. What makes the number three quarters legitimate?

For a labelled launch let $t=Tx$ be the equally aligned projection across eight arms and $p=Px$ the projection onto correct replies. In the classical comparison the same orthogonal programme, on an aligned launch, can hit at most six questions. Hence $`\|Pt\|^2\le3\|t\|^2/4`$. As $\langle t,p\rangle=\langle Pt,p\rangle$, Cauchy–Schwarz gives the required overlap. The finite interface entails the overlap restriction. The One Law alone allows $x=t=p$, which has return one. Claiming the interface follows from positivity would be circular.

Operationally average the label on one path, score the other with hit amplitude one and miss amplitude $3/4$, then combine the histories. The reference intervention must act on the register that actually controls the question. Under the classical interface, both branches can be carried by a common isometry. For the clean two-level design use the actual hit projection in forward space, with $x$ the unscored forward vector and $t=x$ on its aligned launch. Its hit mass is $29/36$. Projecting the joined history back along the clean state gives amplitude $(3+4+29/36)/8=281/288$. The two implementations are specified separately. The higher weight is conditional on that clean operation.

The full [comparison note](Rotations.md) constructs a saturation and a false shortcut. Where direct access to the aligned register and correct answers is available, a simpler control is to project onto $T$ before the score and count every rejection. It has the larger direct hit gap $29/36-3/4=1/18$. This is a useful baseline for anyone deciding whether to build a coherent return test. The contribution here is an inference from a restricted observed return with untrusted later operations.
