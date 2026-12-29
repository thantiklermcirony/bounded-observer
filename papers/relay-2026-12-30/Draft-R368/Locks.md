# R368 · When a hidden sign becomes a single sign

[Lean proof](Locks.lean) · [Axiom report](Locks-log.txt)

In a real algebra, a scalar means a real multiple of the identity. If an anticommutator is both scalar and equal to $2tK$, with $t\ne0$ and $K^2=1$, then $K=\pm1$. For a commuting pair $D,u$ with $u^2=sI$, the anticommutator of $u$ and $Du$ is $2sD$. Its scalarity forces $D$ to be scalar when $s\ne0$, and a scalar involution is a single overall sign.

The raw bracket $n=xy-yx$ has square $4(t^2-ab)I$ whenever $x^2=aI$, $y^2=bI$, and $xy+yx=2tK$ with $K^2=I$. This identity holds before choosing the sign of $K$. The theorem `third_row` fixes a commuting involution $C$ to $\pm I$ if $t^2\ne ab$ and the anticommutator of $n$ and $Cn$ is scalar. The theorem `third_row_at_site` supplies this scalarity by polarization when both operators belong to a real subspace in which every square is scalar.

These tests leave the overall sign undetermined. The proof uses the unnormalized commutator. It assumes the indicated operator identities and does not reconstruct the underlying sites.

Check with `lake env lean -j3 -DwarningAsError=true /absolute/path/to/Locks.lean` in the pinned environment.
