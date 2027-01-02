# Locality when several bits change together

**Bounded Observer R588 · Written proof**  
[Reconstruction](Law.md) · [Calculations](maps.py) · [Results](maps.txt) · [Supporting Lean](Radius.lean)

There is no universal constant for how closely a single compatible map must fit all the descriptions of an arbitrary connected finite register. There is, however, a scale we can read directly from the motion. The optimal worst-case dependence on it is linear. This result permits simultaneous changes, missing transitions, complex amplitudes, arbitrary diagonal energies and interactions involving arbitrarily many bits.

## 1. Two graphs and a number

Assume the complete rank-one binary register of [Law](Law.md), with $n$ bits, a connected configuration graph and a sufficient set of binary readers as in [Readers](Readers.md). Neither graph below uses positions.

* In the configuration graph $\mathcal C$, vertices are the $2^n$ records. Each nonzero off-diagonal element of $H$ joins two records. Edges can toggle any subset of the labels. Write $s^i$ for flipping bit $i$.
* In a compatible product description, the support graph $K$ has just $n$ vertices. Two bits are adjacent if a nonzero Pauli word acts on both. Changing the phase of each eigenline can change this graph. Given the labelled Z readings every compatible choice of transverse axes arises in this way. The overall scalar and the transformation $H\mapsto-\overline H$ leave Pauli supports unchanged.

Define

$$
 L=\max_{s,i}d_{\mathcal C}(s,s^i).
$$

Thus $L$ counts the greatest number of elementary transitions required to change one specified bit and restore all others. It is known from the nonzero second-order transition coefficients. This is a distance in possible changes, with no assumption about the time a controlled system would need to execute a path. The shortest sequence might have very small amplitude.

**Theorem.** For any fixed bit order there is a compatible description $`K_*`$ determined by the data with

```math
 K_* \subseteq K^{4L+1}\quad\text{for every compatible }K.
```

Here $K^m$ joins distinct sites at graph distance at most $m$. If no transition changes more than one bit the same argument gives 4. A pair adjacent in the selected description must be close in **every** compatible support graph. The reverse inclusion does not hold for arbitrary controls. Any two descriptions selected by the rule from different orders obey both distance bounds with factor $4L+1$. All selected descriptions have the same components because the bound applies in either direction. Each contains the minimal independent partition of [R587](../Draft-R587/Split.md) in the sense made precise in section 4.

The coefficient $4L+1$ is sharp for this particular selection rule. For any rule returning a compatible description the uniform exponent must reach at least $L$ on some systems. The optimum between the two bounds remains open. These are comparisons against actual compatible support graphs. The [R587 four-step bound](../Draft-R587/Four.md) compares against a different graph inferred from two low orders alone.

## 2. Select a phase convention from the motion

For every forward flip $s_i=0$ select a shortest path of records from $s$ to $s^i$. Break ties by lexicographic order of the sequence of **sets of toggled bits**, using a fixed order on these sets. Avoid a tie rule based on the whole configuration. Let $u_i(s)$ be the product of unit phases of $-iH_{v'u}$ along these oriented steps $u\to v'$. The name of this product is immaterial. It changes under rephasing exactly as a single matrix entry between the endpoints, since all intermediate phases cancel.

Take the ordered path building a string from zero by setting its one bits in the chosen bit order. Each such step uses the preceding value of $u_i$. Let $g(s)$ be their product, with $g(0)=1$. Use the new basis $g(s)|s\rangle$. Any initial basis phase $b(s)$ only changes the computed $g(s)$ by $b(0)/b(s)$. Thus the new basis is fixed up to a global phase. If the input generator has undergone negative conjugation, all these products are conjugated. It follows that the Pauli support graph is fixed by the data.

## 3. The locality bound

Work first in **any** compatible chart with graph $K$. A possible toggle set $S$ is a clique in $K$ because a Pauli word contributing to its matrix element contains every flipped bit. Its complex amplitude as a function of the starting string depends only on $S$ and neighbours of $S$, since every additional bit in such a word is adjacent to all of $S$.

**Shortest-path lemma.** In a shortest sequence of $m$ transitions with net change only at $i$, every toggled vertex lies within $m-1$ steps of $i$ in $K$.

First join the steps when their toggle sets meet or have a pair of adjacent vertices. If this step graph is disconnected, only one component can contain the toggles of $i$. All others change every one of their own bits an even number of times, since different components touch disjoint bits. Erasing them does not alter whether any retained transition is enabled, by the preceding locality observation. This contradicts minimality. Consequently the union of the toggled vertices is connected in $K$.

Let $r$ be its greatest distance from $i$. Every shell $0,\ldots,r$ occurs. Any positive shell requires at least two steps incident to it, because a toggled vertex there must be restored. Shell zero requires at least one. A step is a clique, so can visit at most two consecutive shells. Count just the shells of the same parity as $r$. For $r$ odd they cost at least $2((r+1)/2)$ steps. For $r$ even they cost at least $1+2(r/2)$. Thus $m\ge r+1$.

All shortest sequences have $m\le L$. Hence their toggles lie in the radius $L-1$ ball about $i$. Every step can be evaluated from the radius $L$ ball. Two starting strings agreeing on that larger ball have the same available shortest sequences and the same amplitudes along them. Indeed a shortest sequence for either one is available for the other. A shorter competitor would transfer back as well. The tie rule now gives the same $u_i$.

In the ordered prescription for $g(s)$, the factor for label $i$ equals one when its bit is zero. Otherwise it is the value of $u_i$ on a string with all later bits set to zero. The factor therefore uses at most the radius $L$ ball about $i$. In the amplitude of a transition toggling $S$, the ratio $g(s)/g(s^S)$ cancels every factor whose ball misses $S$. Any surviving factor can involve a variable at most **two** radii from a member of $S$. The centre of its ball need not itself lie in $S$. Including the original amplitude, every variable lies within $2L$ of $S$. Expanding the resulting function in diagonal signs can introduce no new variables. As $S$ is a clique, any two labels in a resulting Pauli word are at distance at most $4L+1$, or $4L$ for singleton $S$. The diagonal terms are unchanged. This proves the upper bound.

## 4. Components and exact finite alternatives

A split with no common Pauli word across groups means the generator is a sum of group generators. It permits no cross influence of the Z questions. Conversely [R587](../Draft-R587/Split.md) gives a compatible product structure separating all independent groups simultaneously when the configuration graph is connected. The upper bound applied to that structure keeps the groups separate in $`K_*`$. Thus its components are precisely the finest groups from the influence test.

A candidate support restriction can also be checked directly after reconstruction. Write $g(s)=x_s+i y_s$, impose $x_s^2+y_s^2=1$ and set each prohibited Pauli coefficient of $\mathrm{diag}(\bar g)H\mathrm{diag}(g)$ to zero. These are real polynomial conditions. To demand exactly a given graph require additionally a positive sum of squared coefficients containing each required edge. For algebraic inputs these are finite real feasibility questions. Enumerating graphs is a definition of an exact alternative, with no small computational cost implied.

## 5. Why some dependence on L is unavoidable

Make two arms with $L$ sites each, labelled $a_1,\ldots,a_L$ and $b_1,\ldots,b_L$. Include $XX$ on consecutive sites within each arm. Add

$$
 X_{a_1}\prod_j Z_{b_j},\qquad X_{b_1}.
$$

Conjugation by a minus sign when both arm parities are odd interchanges the role of the arms, leaving the internal terms unchanged. These are two compatible descriptions. The supported toggles are a binary basis on each arm. To change just site $i$ requires exactly the end flip and the first $i-1$ pair changes on that arm. The observed maximum is exactly $L$.

In any compatible chart form the ordered products of the normalized transition operators on each arm from its first site to its last. Each operator is extracted by keeping the matrix elements with that specific toggle set. In the original chart the products are $X_{a_L}\prod Z_{b_j}$ and $X_{b_L}$, up to real signs if the order within the arm changes. They anticommute, a property preserved by every diagonal rephasing. If no term of the first arm depends on $b_L$ and no term of the second depends on $a_L$, the two products would commute. Each would only toggle its own last bit and its amplitude would be unaffected by the other's change. Thus some cross edge touches $a_L$ or $b_L$.

In the first chart every cross edge touching $a_L$ spans at least $L$ steps. In the reflected chart the analogous statement holds for $b_L$. Therefore every selected compatible description incurs stretch at least $L$ against one of these two. Even full record information cannot support a dimension-independent constant unless some further restriction is imposed.

## 6. Why the stated selection rule can cost all four radii

Take two copies of a path with sites $0,1,\ldots,2L$. In each half write $j=0,\ i=L,\ k=2L$ and connect the halves by $X_k X_{k'}$. The original support graph will be the long path from $j$ to $j'$, of length $4L+1$.

For $L\ge2$ use $XX$ on every consecutive pair from 0 through $2L-1$. Also include

```math
 X_j,\quad X_k,\quad \frac{I+Z_j}{2}\,X_1,\quad X_{2L-1} Z_k
```

in each half. The bridge is the only cross term. To change one ordinary interior site, propagate from a terminal by consecutive pair changes. From site 1 one can always obtain a single change in at most two steps, using $X_j$ and $X_j X_1$ when necessary. From $2L-1$ it takes one. Hence every flip costs at most $L$, using the nearer end and always using the right end for $i$ when necessary.

To change just $i$, one must change an odd number of interior bits in that half. At least one terminal change is necessary, followed or preceded by all $L-1$ consecutive pair changes from that terminal to $i$. More explicitly, changes at the two terminals must have opposite parity and determine every internal pair parity successively along the path. A toggle across $0,1$ must also restore 0 and costs at least two steps when used an odd number of times, so cannot occur on a length $L$ path. A bridge step cannot help. Thus the minimum is $L$. The left route of that length is possible only at $s_j=0$. The right route is always possible. Choose the fixed toggle-set order preferring the left route whenever both are available, for instance by prioritizing the singleton at 1 in each half. The phase of $u_i$ is

$$
 (-i)^L(-1)^{s_j s_k}.
$$

Build $g$ in an order with both external controls $j,k$ before $i$ in each half. Its central factor contributes $(-1)^{s_i s_j s_k}$ besides a phase depending only on $s_i$. No other pivot in the half has both $j$ and $k$ in its radius $L$ ball. Furthermore the shortest single-bit routes never use the bridge. For an interior target removing all operations in the opposite half and on $k$ preserves enablement, since only $j$ controls availability. For $k$ itself the singleton is shorter. Thus $g$ factorizes across the halves.

For the bridge toggle the changed phase in the first half depends on $j$ through $(-1)^{s_i s_j}$, and similarly on $j'$ in the other half. Each half has a nonzero Walsh coefficient containing its external bit. Their product gives a nonzero bridge Pauli word containing both. This reaches distance $4L+1$.

For $L=1$ use $X_j,X_k$ and $X_i Z_j+Y_i Z_k$ in each half and the same bridge. The forward amplitude at $i$ is $(-1)^{s_j}+i(-1)^{s_k}$, always nonzero. Toggling $k$ changes its phase by a ratio whose sign depends on $j$. With $j,k$ earlier than $i$, the same factorization argument gives distance five. Merely counting one radius around a toggled bit would have missed this example.

The examples prove sharpness for the specified procedure and tie choices. They do not imply that a better basis choice would be equally costly on the same system.
