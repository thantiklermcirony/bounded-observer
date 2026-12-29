# R375 · When can a rotation hide inside an affine sequence?

[Lean proof](Rigid.lean) · [Axiom report](Rigid-log.txt)

Let $T$ be a real linear isometry of an inner product space into itself. Let $y_k=T^k(u+kv)$ for natural counts $k$. The space can be infinite-dimensional and $T$ need not be onto.

**Four consecutive values of $y$ fit an affine sequence if and only if $Tu=u$ and $Tv=v$.** The starting count is arbitrary. Thus a successful fit on four counts guarantees $y_k=u+kv$ for every count, even those before the tested window.

## Proof

A triple starting at $k$ is affine precisely when $y_{k+2}+y_k=2y_{k+1}$. Cancel the common injective factor $T^k$ and rearrange. The condition becomes $Td_k=d_k$ for

$$
d_k=T(u+(k+2)v)-(u+kv).
$$

Two successive triples therefore fix $d_{k+1}-d_k=Tv-v$. Any fixed displacement $w=Tx-x$ of a linear isometry vanishes, since

$$
\langle Tx,w\rangle=\langle Tx,Tw\rangle=\langle x,w\rangle
\quad\Longrightarrow\quad \langle w,w\rangle=0.
$$

This gives $Tv=v$. Subtracting the fixed vector $2v$ from $d_k$ now shows that $Tu-u$ is fixed, giving $Tu=u$.

## Shorter tests and limitations

* A constant orbit requires only two equal consecutive values. Injectivity of $T^k$ then gives $Tu=u$.
* If $T$ negates both $u$ and $v$, four affine values force both vectors to vanish.
* Three values can mislead. For $T=-1$, $u=1$, $v=-1$, the values are $1,0,-1,2$. The first three fit a line, whose next value would be $-2$.

The theorem requires one common isometry for successive counts and actual vector agreement with an affine list in one space. Equal inner products measured separately within each count cannot certify this condition. The result fixes $T$ on the span of $u,v$ and leaves its action on the orthogonal complement undetermined. It gives an exact test without a noise threshold.

## Verification

All nine theorems in `Rigid375` were checked from the pinned formal project with `lake env lean -j3 -DwarningAsError=true` followed by the absolute path to `Rigid.lean`. Every theorem uses only `propext`, `Classical.choice` and `Quot.sound`.
