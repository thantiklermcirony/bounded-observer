# When a whole line cannot be silent

[Guide](README.md) · [Main theorem](Matter.md) · [A signal calculated explicitly](Leak.md)

Take a closed full-dimensional pointed convex cone $K$ in frequency space and dual $D=K^\vee$ in displacement space. Use the convention that a measure $\nu=\widehat F$ gives $F(x)=\int e^{iy\cdot x}d\nu(y)$. Assume its total variation is tempered.

**Lemma.** Let $`\mathrm{supp}\,\widehat F\subset K\cup(-K)`$. For $0\ne v\in D$ suppose $F$ vanishes on $O+\mathbb R v$ with $O$ nonempty and open. Then

```math
 \mathrm{supp}\,\widehat F\subset\{y:y\cdot v=0\}.
```

Neither a field algebra nor a power bound at short distances beyond temperance is needed.

## Proof

First take a tempered measure supported in $K$ alone. Its inverse transform vanishing on an open set implies it vanishes everywhere. To see this, convolve with arbitrarily small compact smooth approximate identities. The resulting functions still vanish on a smaller open set and their frequency measures are finite. For any $w$ in the interior of $D$ the function of $z$ obtained by replacing $x$ with $x+zw$ is holomorphic in the upper half-plane and continuous to the real line. This follows by exponential damping and dominated convergence. If it vanishes on a real interval, reflection through zero boundary values and analytic uniqueness make it vanish along that whole line. Starting in an open set, extend along a basis of such directions successively, retaining an open set at each step. This reaches all points. Pass to the approximate identity limit.

Now multiply $\widehat F$ by any smooth $\chi(y\cdot v)$ supported in a compact subinterval of the positive half-line. This removes all of $-K$. In displacement coordinates this is convolution along $v$ with a rapidly decreasing kernel. Against a compact test inside $O$ every translate pairs to zero. The convolution is legitimate by temperance, or by truncation with convergence of the convolved tests in Schwartz space. Thus the filtered transform vanishes globally by the first step. The negative half-line follows by reversal. All frequencies away from the stated plane are excluded.

## Geometric force of the lemma

If $F$ also has support in $D\cup(-D)$, a proper face of $K$ containing two independent directions $a,b$ makes the wedge $a\cdot x>0>b\cdot x$ silent. Every common supporting $v$ at that face lies along this wedge. Even **one** such face is incompatible with spectral weight in the interior. The same conclusion holds if the silence condition is imposed only outside a fixed bounded thickening of the two cones. Start with both signed margins larger than the maximal change due to the thickening. The later [visibility argument](Visibility.md) uses exact locality.

For the orthant in dimension at least three take any coordinate direction $v=e_j$. Choose two other coordinates with opposite signs. Doing this for each $j$ puts the entire frequency measure at the origin, so $F$ is constant and hence zero. This eliminates even a nonzero purely boundary response in this specific geometry. In two dimensions the two other coordinates do not exist. The positive quadrant there is a Lorentz cone.

A finite speed bound in just one laboratory need not give this wedge. A line parallel to an interior time direction of a wider signal cone will eventually leave the silent region. There is also a difference between a vanishing commutator and an unobservably weak one.

## A stronger test with a product mass gap

Suppose every frequency is in the two orthants with $`\prod_{i=1}^4|y_i|\ge m_*^4>0`$. For any compact smooth smearing $\phi$ and offset $x$, set $`g(t)=(F*\phi)(x+t e_j)`$. The pushforward measure for this trace has total variation on $[-s,s]$ smaller than any power of $s$ as $s\downarrow0$. Indeed one other component must be at least $`(m_*^4/s)^{1/3}`$. Schwartz decay of the multiplier beats every polynomial growth of the original total variation.

If $|g(t)|\le M e^{-a|t|}$ with $a>0$, its frequency measure has a density analytic in a strip. An analytic density with this integrated flatness at zero vanishes identically, by its first nonzero Taylor coefficient. Hence **any nonzero such trace fails every two-sided exponential bound**. Exact zero on a particular line is possible. The lemma guarantees some nonzero smeared trace in every open set of offsets if there is interior spectral weight. Taking smearing smaller than the margins preserves separation. Thus even an exponential tail bound in both directions on all those traces would be too strong for this gapped spectrum.

This last statement has no universal finite instrumental sensitivity threshold. A smaller coupling can shrink the whole response. The example in [Leak](Leak.md) fixes a normalization and gives a finite analytic bound.
