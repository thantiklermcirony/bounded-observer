[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R136/Shared/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# How far does a minimum at rest take us?

**Daniel John Murray · Bounded Observer R136 · Conditional mechanics in one direction**

[Lean](../../../../papers/signal-2026-12-25/Inside-R136/Shared/Shared.lean) · [Dependencies](../../../../papers/signal-2026-12-25/Inside-R136/Shared/Shared-log.txt) · [Three alternatives](../../../../papers/signal-2026-12-25/Inside-R136/Shared/check.py) · [Transcript](../../../../papers/signal-2026-12-25/Inside-R136/Shared/check.txt) · [Two different launches](../Rest/README.md) · [How to test the calibration](../Packets/README.md)

One body starts at rest. Apply a repeatable change of motion. Then apply the same change to the moving body. If the kinetic cost is $K$ on the first occasion, the final energy above the original rest level can be less than, equal to or more than $4K$. **The minimum at rest admits all three.** We show how to tell them apart before adopting a metric for motion.

## 1. The physical price of the calculation

A label $z=(E,p)$ describes two additive differences from the original resting preparation. Its first entry is energy above rest. The second is signed momentum in fixed units. Reflection acts by $J(E,p)=(E,-p)$. Do not compute the entries from a velocity or from a dispersion relation under test. Equal measured entries need to support the same tested next operations. A third hidden record can spoil that.

For one change $A$ and a separately realized reflection $B=JAJ$, use the same response on the states actually tested,

```math
A z=Fz+(K,P),\qquad F=\begin{pmatrix}T&X\\Y&D\end{pmatrix}.
```

Take $T>0$, $K>0$, $P\ne0$. The [transfer argument](../Packets/README.md) gives this affine law if matched differences of complete reactions transform by the same calibrated matrix on a connected set. This is demanding. A fixed applied force or a fixed energy pulse need not implement this law. Energy spent by the apparatus can depend on the input. The theorem uses affine extensions in the algebra. Only transitions and preimages visited in the tests need agree with those extensions. Do not assume $B=A^{-1}$.

A sequence is read from right to left. Define $W=AB$, $V=AABB$. For each require a forward output from rest of nonnegative energy, and a physically available input of nonnegative energy that it sends to rest. One way to produce the latter input is to run the true inverse sequence **from rest**. Simply undoing a forward experiment at its endpoint supplies no such observation. All preimages and endpoints must belong to the same body and internal branch. The lower bound is for that body. It is stronger than conservation of total energy including an apparatus that could always pay the difference.

Make one additional energy comparison on three-step sequences, with a positive response,

$$
E(ABA0)=E(ABB0)>E(AB0).
$$

This equality is a measurement of how the composite handles opposite signed inputs. Parity of the underlying preparations by itself does not guarantee it.

## 2. What follows before introducing any beam

Write $s=T^2-XY$ and $L=(1+T)K-XP$. Direct multiplication gives

$$
E(Wz)=sE+X(D-T)p+L.
$$

The two three-step readings cancel the momentum coefficient since $P\ne0$, and their rise over $E(W0)$ gives $s>0$. Forward application at rest gives $L\ge0$. A preimage $z$ of rest gives $L=-sE(z)\le0$. Hence $L=0$. In particular $X\ne0$, so $D=T$. Only now is $s$ the determinant. Multiplication once more gives

$$
E(Vz)=s^2 E+(s+2T-1)L+2(1-s)K.
$$

The same argument in both directions forces the constant term to vanish. Since $K>0$ we have $s=1$. Thus $F$ has determinant one and equal diagonal entries. The translation also cancels for $AB$ since $YK=(T-1)P$, by multiplying through by $X$. Reflection has become the inverse as an affine law.

Put $m=P/X>0$ and $\kappa=Y/X$. The conclusions of **Shared.unit** and **Shared.conic** include

$$
T^2-\kappa X^2=1,\qquad P^2=2mK+\kappa K^2,\qquad
\frac{E(AA0)}{K}=2(1+T).
$$

The signs of $\kappa$, $T-1$ and $E(AA0)-4K$ coincide. With the model checked, the last comparison selects a branch using just energies. An independent extraction is $\kappa=(T-1)m/K$. This is a single-setting result. For a common law, further settings must share coefficients. The [second test](../Rest/README.md) handles the branch with a common directional channel.

| Synthetic response with $m=8$ | $K$ | $P$ | Final energy divided by $K$ |
|---|---:|---:|---:|
| Ellipse, $\kappa=-1$ | 3.2 | 6.4 | 3.2 |
| Parabola, $\kappa=0$ | 4 | 8 | 4 |
| Hyperbola, $\kappa=1$ | 2 | 6 | 4.5 |

Each passes every one of the 340 nonempty sequences of up to four operations from $A,B,A^{-1},B^{-1}$. An elliptic patch makes no claim about the time orientation of arbitrarily long sequences. Constant additive Newtonian velocity changes give the middle row in suitable units. The three alternatives concern a response in energy and momentum. No coordinate transformation of spacetime has yet been deduced.

## 3. The one extra signal

Find an independent transfer with nonzero energy and nonzero signed momentum per energy $j$. Require its **increment** to retain this ratio after the same transformation. Equivalently $F(1,j)$ is proportional to $(1,j)$. This is an invariant direction, not a requirement that the energy stay fixed. Verify it outside the data used to determine $F$, including supports and recoil.

Then $Y=Xj^2$, so $\kappa=j^2>0$. Reflection supplies the other invariant direction algebraically. Their gains are $T+Xj$ and $T-Xj$, both positive with product one. Choose units where $j=1$. The main **Shared.oneSignal** implication returns

$$
D=T,\quad Y=X,\quad (T+X)(T-X)=1,\quad T>1,\quad E(AA0)>4K,
$$

$$
\exists M>0:\quad P=MX,\qquad K=M(T-1),\qquad (M+K)^2-P^2=M^2 .
$$

The sign selection uses the ray. The normalization uses the rest tests. In optical units $P$ would be $cp_{\rm physical}$ after independent calibration. This argument by itself does not identify $M$ with the absolute resting energy, or any measured frequency with the transported energy. The operational consequences of those distinctions appear in [the apparatus](../Apparatus/README.md) and [the measurements](../Data/README.md).

## 4. Two ways to break the inference

* Keep the positive ray, the mirrors and every four-step lower bound. Set $(T,X,Y,D)=(9,3,5,7)/4$ and $(K,P)=(1,41/10)$. The determinant is 3. The energies for $AB,ABA,ABB$ are $7/40,221/80,467/80$. The three-step comparison catches this error.
* Keep all tested data. On the integer ladder $n$ let $A$ add one and $B$ subtract one. Put $p_n=4(2^n-2^{-n})$ and $E_n=4(2^n+2^{-n}-2)+\max(0,|n|-4)^2$. Everything through four steps agrees with the hyperbolic example. On step five the extra unit of energy appears. Reversible labels with a lower bound do not ensure a global affine action.

The familiar alternatives in relativity derivations have a long history. For related assumptions see [a derivation from the relativity principle and extra electromagnetic inputs](https://arxiv.org/abs/1810.09844) and [generalized Lorentz transformations](https://arxiv.org/abs/2504.04617). Here the question is which short experiments on *transfers* can replace an assumed gain normalization. This is a proposed finite criterion. Its originality and physical feasibility need independent assessment.
