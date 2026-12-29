# R375 · When a finite stationary record fixes all future moments

[Lean proof](Orbit.lean) · [Axiom report](Orbit-log.txt)

Consider a finite family of probes $x_i$ in a real or complex inner product space. Suppose the measured records are the forward cross moments $\langle x_i,R^k x_j\rangle$ for every ordered pair and every $0\le k\le L$. Assume a linear map $D$ satisfies

$$
\langle Da,b\rangle+\langle a,Db\rangle=0,\qquad Rz-D(Rz)=z.
$$

Set $U=2R-I$. The **closure test** asks whether every $U^L x_j$ belongs to the span of all $U^a x_i$ with $`a<L`$.

If one model passes this test, any other model satisfying the same assumptions and matching the measured record passes it with the **same coefficients**. Their cross moments then agree for every future order, both for the transformed maps $U$ and for the measured maps $R$. There is no assumed upper bound on the competing dimension.

## How the proof works

1. The skew identity makes $(I+D)R$ preserve inner products. This is exactly $U$, since $(I-D)R=I$. In finite dimension the isometry is also onto. The moment argument itself allows infinite dimensions.
2. Matching through order $L$ survives every affine change of operator. Applying this to $U=2R-I$ and $R=(U+I)/2$ proves equivalence of the two finite records.
3. Isometry cancels the common power. For $a\le b$, the Gram entry $\langle U^a x_i,U^b x_j\rangle$ equals the forward moment $\langle x_i,U^{b-a}x_j\rangle$. The other order follows by conjugate symmetry. Hence the forward record determines the whole Gram matrix through $L$.
4. Every proposed linear combination of earlier vectors has the same squared residual against $U^Lx_j$ in both models. This transfers every exact relation, even when the coefficients are nonunique.
5. Writing $M_{ij}(k)=\langle x_i,U^k x_j\rangle$, a relation $U^Lx_j=\sum_h\sum_{a=0}^{L-1}c_{j,h,a}U^a x_h$ implies

```math
M_{ij}(m+L)=\sum_h\sum_{a=0}^{L-1}c_{j,h,a}\,M_{ih}(m+a).
```

Each term on the right has strictly smaller order. Strong induction gives the full future record.

## Scope

The result fixes observable cross moments of these probes. It leaves unobserved sectors free. The proof takes the resolvent identity as a premise. It does not derive it from an experimental waiting protocol, justify Markovian dynamics, or estimate the effect of noise on an apparent rank plateau.

All 14 theorems in `Orbit375` were checked from the pinned formal project using `lake env lean -j3 -DwarningAsError=true` followed by the absolute path to `Orbit.lean`. Their reported axioms are `propext`, `Classical.choice` and `Quot.sound`.
