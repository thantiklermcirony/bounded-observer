# The time needed to save even one bit

**Bounded Observer · 20 December 2026 · Finite-speed constraint on the least room**

[Signal and ranks](Square.md) · [Unrestricted minimum](Room.md) · [Calculation](locality.py) · [Record](locality.json) · [Formal implications](Locality.lean)

In the square family **a sufficiently short circuit cannot improve at all on the best assignment of whole sites**, even with general quantum gates. A circuit of depth proportional to the signal radius attains the smaller unrestricted minimum.

## 1. Allowed operations

Use the state and strip $S=H\cup O$ in Square with $j\ge2$, $n=2^j$, $t=n-1$, $L=n/2$. Here $H$ are the holes and $O$ the rim. Let $k=4t-(j-1)$ and $m=j-1$. Append any finite number of local registers in a pure product state. Act **only on the strip** for $d$ layers of unitary gates, disjoint within a layer, each gate of diameter at most $R$ in the original lattice path metric. Retain every output and assign each output register to one of the two sides. The cost is the bipartite entropy of the resulting pure state. Pre-shared resources, instantaneous classical communication, discarding outputs or changing the two tested sides are outside this model.

Write $D=dR$ for the maximum propagation distance. Then

```math
              D<L/2\quad\Longrightarrow\quad E\ge k+m=4t .               \tag{1}
```

Assigning all holes to the inside attains $4t$ at zero depth. Thus saving any amount requires $dR\ge(t+1)/4$. We do not claim the first improvement occurs at equality. At range 4 a constructive circuit below attains $k$ in $O(t)$ depth.

## 2. Two separated copies of the same information

Use (2) of Room with $P=\Gamma_A,Q=\Gamma_B$. The map $s\mapsto(Ps,Qs)$ is injective. Local changes of labels on $A,B$ do not affect the cost. The common string $z$ in Room §2 gives the same $k$-bit direct sum in every allowed output. Thus the entropy is $k$ plus the mean entanglement in pure branches at fixed $z$.

Take the $m$ patterns $f_i$ from Square §3 for $0\le i\le j-2$. Let $h_i$ equal $f_i$ on the holes and zero on the rim. Then $P f_i=0$, $Q h_i=0$ and $f_i+h_i$ is supported on the rim. The $h_i$ are independent, as are the $f_i$, by evaluation at the holes $(0,2^i)$. Injectivity of the stack implies independence of the $P h_i$ and of the $Q f_i$. They are private changes of the two records. In a given branch locally project each private label onto a coset of its corresponding span, keeping the superposition inside each coset. Those local measurements cannot increase entanglement on average by concavity of entropy on the opposite side.

For each resulting pair of cosets the coherent ensemble is, up to local relabeling,

```math
        2^{-m}\sum_{a,b\in\mathbb F_2^m}
             |a\rangle_A |b\rangle_B\, |\phi_{ab}\rangle ,
 \qquad |\phi_{ab}\rangle=U|s_0+\textstyle\sum_i(a_i h_i+b_i f_i),0\rangle .
```

Indeed at fixed $z$ the private strings are independent and uniform. The inverse on the image of the stacked map is linear, giving exactly the displayed shifts. The strip unitary $U$ commutes with the reference measurements. We show the pure state in this display costs at least $m$ at every offset $s_0$.

Use **two sets of holes** at $u=\pm L/2$, each with $v=0$ and $v=2^i$ for $0\le i\le j-3$. At the first point the pattern change reads $c_{j-2}$ and at the others $c_{j-2}+c_i$, where $c=a+b$ in binary arithmetic. This follows from the powers of two in Square §3. Each point is a hole since the coordinate valuations differ. Each set therefore recovers all $m$ bits of $c$ given the fixed offset. The path length of a displacement is $2\max(|\Delta u|,|\Delta v|)$. Each set is distance $L$ from the rim. Their separation is $2L$. The torus size of Square prevents shorter paths here.

Take all outputs within distance $D$ of each set, split as $X_i$ on the inside and $Y_i$ on the outside, now using $i=1,2$ for the two sets. The output regions are disjoint.

* Their respective states conditional on $a,b$ depend only on $c$. The backward support lies within $`2D<L`$ of the selected holes. Two inputs with equal $c$ differ only on the rim.
* Different $c$ give perfectly distinguishable states on each $X_iY_i$. Conjugating the commuting input bit projectors by the circuit gives projectors supported in that output region. They recover the corresponding input bits exactly.

## 3. The entanglement lower bound

For a system $X$ in the ensemble of conditional outputs write $\chi_X$ for the entropy of its average state minus the average entropy. This is the mutual information with the classical label. Unless indicated otherwise the label is $c$. Let $`J_i=\mathrm{average}_{a,b} I(X_i:Y_i)_{\phi_{ab}}`$. The block entropy for perfectly distinguishable $c$ gives $\chi_{X_iY_i}=m$. Expanding the three Holevo quantities shows

```math
       \chi_{X_i}+\chi_{Y_i}+J_i=m+I(X_i:Y_i)_{\rm average}\ge m.          \tag{2}
```

Let $e$ be the entanglement of the coherent coset state, $e_b$ its conditional entanglement after measuring $b$ and $e_{ab}$ that after measuring both labels. Measuring $b$ decreases entanglement on average by exactly the Holevo information about $b$ on the full inside, which includes the still coherent $a$. By data processing, measure $a$ and retain just $X_i$ in addition. At fixed $a$, varying $b$ runs uniformly over $c$. Hence $`e-\mathrm{average}_b e_b\ge\chi_{X_i}`$ for each $i$. The second measurement, now of $a$ at fixed $b$, gives $`\mathrm{average}_b e_b-\mathrm{average}_{a,b} e_{ab}\ge\chi_{Y_i}`$ for each $i$. Each decrease therefore bounds the mean of its two lower bounds.

In the pure output for fixed $a,b$ let $X$ be the whole inside. By data processing and weak monotonicity on disjoint $X,Y_1,Y_2$,
$$
   \sum_{i=1}^2 I(X_i:Y_i)
       \le I(X:Y_1)+I(X:Y_2)\le 2S(X)=2 e_{ab}.
$$
The second inequality is $S(XY_1)+S(XY_2)\ge S(Y_1)+S(Y_2)$. There is no need to assume independence of the two outputs. Adding the two entanglement decreases and the residual bound gives
$$
                 e\ \ge\ \tfrac12\sum_{i=1}^2
                    (\chi_{X_i}+\chi_{Y_i}+J_i)\ \ge\ m.
$$
Averaging the cosets and restoring the $k$ common bits proves (1). These are finite-dimensional entropy arguments. The formal inequalities do not formalize quantum entropy itself.

## 4. How to achieve the global minimum

A binary addition circuit implements Room (3) without extra registers. To add $x_0$ into all later data along a line $x_0,\ldots,x_b$, first add $x_{i-1}$ into $x_i$ for $i=b,\ldots,2$. Then do so for $i=1,\ldots,b$. The intermediate data cancel, leaving exactly $x_0$ added to each target in $2b-1$ layers for $b\ge1$.

Distribute the corner bit $(L,L)$ to the interior labels $(u,L)$ on the upper side. Distribute these modified bits down the columns to the holes in parallel. Reverse the upper side computation while simultaneously distributing $(L,v)$ along each interior row to the holes. The last two tasks are disjoint. The rim data return to their original values, and every hole has received the three additions specified in Room. There are $n-1$ interior labels along the rim. Along any interior line at least one vertex is pinned, so at most $n-2$ holes are targets. The depth is at most $6n-11$ for $j\ge2$.

In a row or column missing vertices never occur consecutively. The pins are the equal-valuation pairs, including $(0,0)$, among the interior labels by Square §3. Consecutive integers have different valuations. Thus each transmission has path length at most four. The [numerical check](locality.py) verifies the geometric ingredients and binary construction. A physical theory must specify the available interaction time and whether information can leave the strip before inserting a minimum into a clock or gravity equation.
