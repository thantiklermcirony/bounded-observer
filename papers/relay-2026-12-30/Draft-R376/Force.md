# One correlation can force a two-dimensional rotation

**R376 · Lean companion · [Source](Force.lean) · [Axiom report](Force-log.txt)**

## Precise conclusion

On any finite-dimensional real inner product space, let $U,V$ be linear contractions and let $u$ be a unit vector with $Vu=u$. Put
$$
 H=(I+U)/2,\qquad a=\langle u,Hu\rangle,\qquad c=\langle u,H V H V H u\rangle.
$$

Then **$c\ge-1/4$**. Equality holds exactly when $U^2 u=-u$ and $V Uu=Uu$. In particular the endpoint gives a quarter-turn on the plane spanned by $u$ and $Uu$, and $V$ acts identically there. If $c$ represents the mean product of two signs separated by three rings, the endpoint corresponds to a probability of agreement of $3/8$. No separate calibration of $a$ is used in the test.

## Key identity

Write $x=VHu$ and $`y=V^*H^*u`$. Then $\langle u,x\rangle=\langle u,y\rangle=a$ and $`\|x\|^2,\|y\|^2\le a`$. The theorem `squares` proves the identity

```math
\begin{aligned}
 1+4c={}&\|x+y-u\|^2+\|y+Ux\|^2\\
       &+2(a-\|x\|^2)+2(a-\|y\|^2)+\|x\|^2-\|Ux\|^2 .
\end{aligned}
```

All five contributions are nonnegative. At equality the first two give $x+y=u$ and $Ux=-y$. Set $v=Uu$. Eliminating $y$ gives $UVv=Vv-v-u$. Since $`V^*u=u`$, the vector $Vv-v$ is perpendicular to $u$. Thus

```math
 1+\|Vv-v\|^2=\|UVv\|^2\le1 ,
```

so $Vv=v$ and $Uv=-u$. Conversely these relations force $\langle u,v\rangle=0$ by applying contraction to $u+v$ and $u-v$. Substituting into the three-step product gives $c=-1/4$.

## Quantitative version

The two final theorems use $\epsilon=1+4c$ and the same assumptions, without requiring exact equality. They give

```math
 \|UVv-(Vv-v-u)\|^2\le 8\epsilon,\qquad
 \|Vv-v\|^2\le 8\epsilon+2\sqrt{8\epsilon}.
```

These are deterministic operator estimates. Using finite records requires a justified uncertainty interval for $c$.

## Verification scope

The 21 theorems include the exact lower bound, both directions of the characterization, the orthogonality argument, and the two estimates. The hypotheses are exactly the real finite-dimensional contraction model above. The reduction of a physical clock, a detector or a quantum generator to this model is a separate written argument.

The file imports Mathlib. Use a prepared Lake project with Lean 4.37.0-rc2 and Mathlib revision `6ab08a033f29692d52a38863426c26b85ddbd89e`. Run `lake env lean -j3 -DwarningAsError=true` followed by the absolute path to `Force.lean`. The checked axiom list for every statement consists of `propext`, `Classical.choice` and `Quot.sound`.
