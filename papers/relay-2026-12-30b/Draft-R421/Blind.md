# How much dependence can a pointer miss?

**Daniel John Murray · Bounded Observer R421 · 30 December 2026 · Written result for review**

[Guide](README.md) · [Pointer](../Draft-R420/Pointer.md) · [Recovering the joint law](../Draft-R420/Dependent.md) · [Synthetic checks](blind.py) · [Output](blind.txt)

Fix any finite list of detunings **in advance**. At each one allow every positive drive and exact tomography of the entire averaged pointer channel. There are finite independent and dependent laws giving identical answers throughout. They can share both marginals, have actual independent three-copy energy draws, and be arbitrarily close to total variation distance one in their joint laws of difference and rate.

There is a way out. With the law fixed first, one continuously randomized detuning almost surely works if we allow enough different drive strengths, exact means and all three output components. A uniform cap on deterministic queries changes the answer again.

## 1. What a setting measures

Use the [R420 model](../Draft-R420/Dependent.md). Each fresh launch draws $(D,R)$ from a fixed finite law. The waiting time $T$ conditional on this pair is exponential at rate $R>0$. Only the pointer is returned. No times, hidden systems or intermediate readings are supplied. The conditional evolution acts on any independently supplied pointer input. The stopping mechanism has no other action on that input.

Put $d=D-u$, $h=(l,0,d)$ at detuning $u$ and drive $l>0$, and $Q_u=d^2+R^2$. Exponentially average the Bloch rotation about $h$ with angular speed $`\|h\|`$. The cosine and sine average to $`R^2/(R^2+\|h\|^2)`$ and $`R\|h\|/(R^2+\|h\|^2)`$. Thus the conditional channel is unital with Bloch matrix

```math
 M=\frac{R^2 I+hh^\mathsf T+R[h]_\times}{l^2+Q_u},
 \qquad [h]_\times v=h\times v.
```

At one setting its average uses at most five linear statistics, namely the means of

$$
 \frac{1,\ d,\ R,\ d^2,\ dR}{l^2+Q_u}
$$

where the division applies to each entry. Indeed $R^2/(l^2+Q_u)=1-(l^2+d^2)/(l^2+Q_u)$. At a fixed detuning, preserving the five numerator sums weighted by mass **within each radius class** preserves the channel for every drive. The numerators can equally be $1,D,R,D^2,DR$. Channel equality covers an untouched reference entangled with the pointer. It assumes fresh hidden draws between uses.

## 2. An exact test for a proposed design

Suppose both marginals are known on $a$ and $b$ occupied sites. Their product $P$ is positive on the rectangle. A fixed list of readings decides independence exactly if its linear measurement map has trivial kernel on the matrices with all row and column sums zero. A nonzero kernel element can be scaled small enough and added to $P$. Conversely the difference of any rival and $P$ lies in that subspace and must vanish if they fit the same data. The upper left $(a-1)\times(b-1)$ entries are free coordinates. Thus even full tomography at $K$ settings requires

$$
 5K\ \ge\ (a-1)(b-1).
$$

This is a necessary count. Actual rank decides sufficiency.

A useful quantitative refinement holds for any such list of $s$ scalar constraints besides the marginals. There is a fitting probability table $P'$ supported on at most $a+b-1+s$ cells. Start at $P$. If more cells are occupied than this bound, the corresponding columns of the constraint matrix are dependent, since the marginal sums include one redundant total. Move in a nonzero null direction on these cells until the first mass becomes zero. Both signs occur because the total is fixed. Repeat. With $S$ the final support,

```math
 \|P'-P\|_{\rm TV}\ge 1-P(S)
 \ge 1-(a+b-1+s)\max_{ij}P_{ij}.
```

Every resulting table can be realized by drawing the three energies independently as before and drawing the rate from the resulting row conditional on $D$. The rate marginal also fixes the entire marginal law of the stop time. With finitely many distinct rates, dependence of $D,R$ implies dependence of $D,T$. Indeed the conditional survival functions are mixtures of $e^{-rt}$. These functions are linearly independent by multiplying by $e^{r_{\min}t}$, taking the large time limit and repeating.

## 3. Even complete drive sweeps can miss almost all the dependence

Let $u_1,\ldots,u_k$ be the preselected detunings, arbitrary real numbers. Take independent energies uniform on $0,h_0,\ldots,(n-1)h_0$ and $D=E_1+E_2-2E_3$. Then $D=jh_0$ for $-q\le j\le q$, $q=2(n-1)$ and $a=2q+1$. Every such integer occurs. Each probability is at most $1/n$ by conditioning on the last two energies.

Choose the squared rates to be the **distinct values** in

```math
 B=\left\{2+h_0^2 c_0+\sum_{i=1}^k 2u_i h_0 c_i:
 0\le c_0\le q^2,\quad 0\le c_i\le 2q,\quad c_i\ \text{integers}\right\}.
```

Use the uniform law over these $b=|B|\ge q^2+1$ values, independent of $D$ at first. A sufficiently small positive $h_0$ ensures $|D|\le1$ and $1\le R\le2$. No independence among the numerical generators of this set is required.

At $u_i$, forming $Q_{u_i}$ adds $u_i^2$, replaces $c_0$ by $c_0+j^2$ and $c_i$ by $c_i-j$. The enlarged integer ranges $[0,2q^2]$ and $[-q,3q]$ each fit in two translates of their original range. Hence all radii squared at that detuning lie in at most four translates of $B$. This includes accidental equalities among real values.

Use at most $s=20kb$ scalar constraints for the five weighted sums at every occupied radius and detuning. The sparse table above satisfies **all** the drive sweeps and

```math
 \|P'-P\|_{\rm TV}\ \ge\
 1-\frac{1+20k+(a-1)/b}{n}\ \longrightarrow\ 1 .
```

Both laws remain finite at each $n$. The distance statement here concerns the latent rate and difference. Mixing nearby exponential rates can reduce the observable dependence on the waiting time itself.

## 4. A fixed budget, adaptive queries and the actual waiting time

Suppose a deterministic procedure can request at most $K$ exact setting responses, choosing each from previous answers. Use the same energy family with $n$ distinct equiprobable rates and run the procedure on the product. Now fit that **realized list** by the sparse argument with $s=5K$. The alternative reproduces the whole transcript by induction, even if both marginals were supplied. It is a single fixed law throughout the second run. The distance obeys

```math
 \|P'-P\|_{\rm TV}\ge 1-\frac{5n-4+5K}{n^2}.
```

Here even the joint laws of $(D,T)$ can approach distance one. For any small $\epsilon>0$ choose $`0<A<B_0`$ with $e^{-A}-e^{-B_0}>1-\epsilon$. Use rates in a geometric progression with ratio greater than $B_0/A$. The intervals $[A/r,B_0/r]$ are disjoint, so decoding the rate from a stop time errs with probability at most $\epsilon$ under either law. Total variation cannot increase under this decoding, and coupling the decoded and true rates costs at most $\epsilon$ per law. The distance for $(D,T)$ is therefore at least the displayed bound minus $2\epsilon$. This construction allows widely separated rates. The device still receives no time record.

A finite tree of possible settings can also be matched by targeting its entire list. The deterministic transcript proof alone gives no such conclusion for a continuously randomized design.

## 5. Why exact adaptive recovery still works

[R420](../Draft-R420/Dependent.md) allows a number of drive settings that grows with the unknown support, and places a later detuning after earlier scans. Neither obstruction excludes that method.

There is also a shorter randomized route for a fixed finite law. Two distinct sites can have equal $Q_u$ at at most one detuning, since their squared-radius difference is affine in $u$ and positive rates make identical lines impossible. An independently sampled detuning with a density therefore separates every site almost surely.

Use R420's positive moment stopping rule there to recover the finite radius law and the conditional means of $D,R$ within each class from the three axes. At each recovered radius $s$ check

$$
 s-(\mathbb E[D\mid Q_u=s]-u)^2-
      \mathbb E[R\mid Q_u=s]^2=0 .
$$

The left side is a sum of two conditional variances. When all vanish the recovered means give the unique joint law, even against rivals with unresolved collisions. A positive value calls for another scan. This is an exact-means certificate. No uniform finite precision guarantee follows. If both marginals are already known, one continuously sampled detuning at one fixed drive even suffices almost surely to compare a fixed law with the predicted product population. The difference as a function of $u$ is rational with distinct upper half-plane poles $D+\mathrm i\sqrt{R^2+l^2}$ for distinct sites. Any nonzero mass discrepancy leaves a pole, so its real zeros are finite.

## 6. Small independent checks

The [script](blind.py) first solves directly for a perturbation conserving all nine channel entries at three settings using rational arithmetic. The hidden distance exceeds 0.09 and the three discrepancies are exactly zero.

For two entire sweeps take $u=\pm1/2$ and energies uniform on $0,0.1,\ldots,0.6$. For ordered distinct $i,j$ from 0 through 12 set $D=(i-j)/10$ and $R^2=1/4+(i+j)/10-D^2>0$. The two squared radii are $1/2+i/5$ and $1/2+j/5$. Use opposite perturbations at transposed pairs. This conserves the rate marginal. The 12 positive difference classes require 12 more sums to vanish, with negative differences following by sign. Five sums at each of 13 first-scan radii suffice for both scans by reflection. There are 77 homogeneous equations in 78 variables, so a nonzero perturbation exists exactly. Scale it inside the full product with rates uniform on the distinct values.

The [decimal replay](blind.txt) checks this second construction numerically at 110-digit working precision, including the radius constraints and eight channel evaluations. The proof is the dimension count. Both examples are synthetic. No laboratory or formal verification is claimed.
