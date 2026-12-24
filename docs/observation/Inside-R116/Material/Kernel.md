[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R116/Material/Kernel.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# Why order five stops the expansion

[Classification](README.md) · [Lean](../../../../papers/observation-2026-12-24/Inside-R116/Bridge.lean) · [Dependency report](../../../../papers/observation-2026-12-24/Inside-R116/Bridge-log.txt) · [Reproduction](../Checks.md)

What stops a smooth correction from hiding in ever higher powers of the gradients? After the cone equations have been differentiated three times, the part acting on fifth derivatives has zero kernel. Here is a second proof of that fact. It avoids any rotations once the two bilinear forms have been normalized.

## The exact object checked

Use $D_{ia}$ as a formal derivative in column $i$ and field $a$. A real symmetric fifth derivative assigns a number $T$ to each multiset of five such labels. The type of fields may have any number of elements above one. There are exactly four columns. After passing to identity forms over the complex numbers as in [the written argument](README.md), the real and imaginary parts satisfy the same real equations. In the formalization the slot function has arbitrary values on other sizes. They are never queried.

Equation (6) implies the following relations for any three remaining slots $R$. Write $i\ne j$, $a\ne b$ in the first line. For the others require the inequalities indicated.

```math
\begin{aligned}
 T(D_{ia}D_{jb}R)+T(D_{ib}D_{ja}R)&=0,\\
 T(D_{ia}D_{ja}R)&=T(D_{ib}D_{jb}R) &&(i\ne j),\\
 T(D_{ia}D_{ib}R)&=T(D_{ja}D_{jb}R) &&(a\ne b),\\
 T((D_{ia}^2-D_{ib}^2)R)&=T((D_{ja}^2-D_{jb}^2)R).
\end{aligned}
```

The differences in the last line abbreviate subtraction after evaluation. These are the fields of the Lean structure **Tangent**. Each is read directly from the two delta symbols in (6). The file proves that **every such $T$ vanishes on all five-slot inputs**.

## Proof in the order Lean checks it

1. A pair $D_{ia}D_{ja}$ gives zero if another slot is in a third column. Change $a$ to a label different from the label on the third slot, then apply mixed antisymmetry around the three possible locations for the odd label. The three pair sums vanish, so each term vanishes.
2. Keep that pair. Two other slots in column $i$ with distinct labels can be moved to an unused third column by the third equation. Step 1 kills this term. If their labels agree they can be changed together by the fourth equation, since both terms in the third column vanish. Change them and the original pair to one label different from the remaining fifth label. If that last slot belongs to $i$, use the distinct-label step. If it belongs to $j$, interchange its field label with one of the repeated $i$ slots using the first equation, giving the same vanishing case.
3. Either the three remaining slots include a third column, or two are in $i$ or two in $j$. Hence the mixed pair $D_{ia}D_{ja}$ always gives zero. Mixed antisymmetry now holds for all labels, even repeated ones.
4. Two slots in $i$ and one in $j$ vanish by the three antisymmetries. If all three are in $i$, move a distinct-label pair into $j$ and apply the preceding case. For a repeated label change a diagonal pair by the fourth equation, choosing a label different from the third. No three-slot configuration with a repeated column survives.
5. Five slots in four columns must repeat a column. The theorem **fifth_zero** applies the previous result to every placement of this repeat.

The real-to-complex normalization, identification of the jet equations, determination through order four, ordinary differential uniqueness and continuation remain written arguments. Formalizing the kernel removes a specific possible error in that chain. It does not turn the chain into a machine-checked classification of nature.
