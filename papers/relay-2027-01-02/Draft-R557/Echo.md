# When does a bit remember the journey?

**Daniel John Murray · Bounded Observer R557 · 1 January 2027**  
[Lean statements and proofs](Latch.lean) · [Proof dependencies](Latch-log.txt) · [Finite checks](echo.py) · [Results](echo.txt)

A bit that can always be reconstructed from the present location carries no additional information about the route. How can an observer tell whether an instrument has crossed that line? In the following finite model, return measurements at one prepared state suffice. We derive a sharp stopping point and apply it to the clocks in this study.

## 1. A finite stopping rule

Take a finite connected graph with real symmetric, nonnegative weights $H_{xy}$. Each positive edge updates a bit by a permutation $g_{xy}$, with reverse update the inverse. A move from $(x,i)$ to $(y,g_{xy}(i))$ has weight $H_{xy}$. Denote this enlarged matrix by $K$. Fix one initial site $s$ and a blank bit 0. Every vertex is reachable in at most $R$ positive steps. Use graph distance measured in moves, ignoring their amplitudes.

**Theorem.** The following three statements are equivalent.

1. For every $0\le n\le 2R+1$, the blank return $`(K^n)_{s0,s0}`$ equals $`(H^n)_{s,s}`$.
2. There exists a table $b(x)$ with $b(s)=0$ and $g_{xy}(b(x))=b(y)$ on each positive edge.
3. All journeys from $s$ to any one endpoint agree on the bit. The equality of blank returns holds at every order.

The [formal theorem](Latch.lean) is **Inside557.finite_record** for the equivalence of 1 and 2, together with **passive** for the all-orders consequence. The assumptions are even slightly weaker than symmetric weights. Positive edges must have positive reverse edges with inverse updates. The radius in Lean is a bound on lengths with positive bare moment, implied by the path condition.

**Proof.** Summing over both final bit values restores the bare weighted walk sum exactly. All weights are nonnegative. A missing contribution to the blank return is precisely the weight of walks that return to $s$ with the bit set. Choose a path of length at most $R$ from $s$ to every vertex and take its final bit as the table entry. For any edge $x\to y$, concatenate the chosen path to $x$, this edge and the reverse of the chosen path to $y$. Its length is at most $2R+1$. It must return blank, which by reversibility forces the table rule. Conversely follow the table along any route. This also proves that the whole measured subspace is a copy of the original graph whenever the table exists. The table does not entitle us to ignore a bit measurement that could disturb a superposition of distinct endpoints.

The bound is sharp. On an odd cycle of length $2R+1$, flip on just one edge in both directions. Backtracking cannot write a net bit. The first marked returns go around the cycle, in either direction, at exactly that length. Our [enumeration](echo.txt) covers 55,895 connected labelled simple graphs on one through five vertices, assigning a fixed positive weight to each included edge and testing every flip pattern. Of those, 11,971 admit a table and 13,956 first disagree exactly at the bound. We also tested single twisted odd cycles through radius 25.

**Relation to earlier mathematics.** For a bit these labels are equivalent to signs on edges. The path-independence criterion is classical [signed-graph balance](https://doi.org/10.1307/mmj/1028989917). Signed walks have also been used to quantify imbalance through [spectral traces](https://doi.org/10.1103/PhysRevE.90.042802). A basis change on the bit separates the ordinary and signed matrices. We use a rooted comparison, the finite radius bound and a detector with a specific physical trigger. We make no priority claim over graph theory.

## 2. Exactly where the clock first changes a return

Let one set of moves change the physical system and another advance or reverse a clock. The contact predicate is $p(x)$, initially true. A clock has a left and right region. Its initial position is at unweighted distance $r>0$ from the right. Moving the clock across that cut in either direction flips the bit **if and only if** the system is in contact. Other moves preserve the bit. Both the clock and the system continue to move. All nonzero weights are positive. Assume a possible hop out of contact at the initial system site and a shortest clock path to the right available at both system positions.

**The first missing blank return is precisely order $2r+2$.** A marked closed route must visit the right and return, consuming at least $2r$ clock moves. If the contact status never changes, every crossing cancels with another crossing. The status must change at least twice, requiring at least two system moves. A shortest route to the right followed by one system hop out of contact, the reverse clock path, and the reverse system hop attains the bound. Its weight is positive.

The Lean proof **silent** uses an integer function $k$ equal to $r$ on the right and $\max(0,r-\mathrm{dist}(\text{clock},\text{right}))$ elsewhere. Each clock move changes it by at most one, and a move changing $p$ leaves $k$ fixed. The bit in the changed basis is $z=b\oplus(1_{k=r}p)$. The function

```math
a=k+1-p,\qquad \ell=\begin{cases}a&z=0,\\2r+2-a&z=1\end{cases}
```

increases by at most one per step. Its values on the prepared and marked returns differ by $2r+2$. The theorem **witnessed** verifies strict inequality using the two parallel paths just described. This argument permits finite clocks with highly irregular connectivity.

**Size of the first difference.** On a Cartesian product before adding the bit, let $C$ be the clock matrix, $c$ its start, $D$ the system matrix, $x$ its start. For $n=2r+2$ put

```math
W_n=(H^n)_{s,s}-(K^n)_{s0,s0}
=2r\left(\sum_{y:p(y)=0} D_{xy}^2\right)
\left(\sum_{j\ \mathrm{right}} ((C^r)_{cj})^2\right).
```

Every shortest marked walk makes exactly two system moves and visits the right once. One system move occurs at that visit. The other may occupy any of $r$ slots on the outward left portion or $r$ slots on the returning left portion. Summing outgoing and returning shortest clock paths independently gives the second squared factor. [The integer check](echo.py) verifies 120 weighted ladders. This coefficient is a paper result, outside the Lean comparison.

For an initially adjacent R556 pair at 35 or 36 the first factor inside parentheses is $a_{\rm hop}^2+m^2$. For an odd $N$ spin clock the distance is $(N+1)/2$, so the first affected order is $N+3$. At 511 spins that is 514. For the [same-motion reference rings](Reference.md) it is $2(38\cdot281740)+2=21412242$. High order does not imply invisibility at all later times.

## 3. What is physically observable?

For finite real symmetric matrices these moments are energy moments of a prepared state. They are also coefficients in its complex return amplitude. The comparison changes the generator by installing an instrument. It is a prediction comparing two experimental configurations, conditional on preparation and access to their signals.

For the clock just analysed, even ignoring the final bit can change the probability of returning to the same **system and clock** position. Let $B(t)$ be the complex amplitude without the recorder and $M(t)$ the amplitude with the recorder returning the bit set. Summing amplitudes over the final bit gives $B(t)$, by **erase** applied term by term. The blank amplitude is $B-M$. The probability change is therefore

```math
|B|^2-(|B-M|^2+|M|^2)=2\mathrm{Re}(\bar B M)-2|M|^2
=2(-1)^{r+1}W_n\,t^n/n!+O(t^{n+2}).
```

Here $M$ has no term below the even order $n$, and reality makes the probability even in time. This is a joint return of the apparatus position and the physical input. No conclusion follows for every reduced system measurement. The formula is a small-time asymptotic. It is numerically unsuitable for evaluating the detector near its trigger when $n$ is huge.

## 4. What breaks the inference?

The count of routes by itself is insufficient for signed or complex motion. Give a source two intermediate vertices. Both connect to a common destination, with one route having a negative last weight. Flip on either last edge. Add a direct positive edge to the destination with no flip. All absolute weights are one. Closed marked paths now exist. Yet in the sum and difference basis on the intermediate sites, the source couples only to the sum and the destination only to the difference. Starting at the source with bit zero, only the destination with bit zero and the difference with bit one can participate along with the source and sum at zero. The source with bit one is absent at every order. Changing the negative edge to positive immediately restores a deficit of four at order three. The [script](echo.py) checks the first twenty orders and this control.

A finite experimental precision is also different from exact equality of the moments. An arbitrarily weak positive edge can make the deficit arbitrarily small. This result describes the **structure** of reversible recording under specified assumptions. It gives no universal apparatus sensitivity, no irreversible arrow of time and no criterion for felt experience.
