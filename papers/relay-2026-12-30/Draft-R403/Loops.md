# Can the cheapest clocks form a network?

**Daniel John Murray · Bounded Observer R403 · 30 December 2026 · Working proof**

[Two-station theorem](../Draft-R402/Route.md) · [Finite test](Tests.md) · [Numerical checks](loops.py) · [Results](loops.txt) · [Lean identities](Loops.lean)

When two stations can fully affect each other, give the responding sign the fewest frequencies its initial delay permits. Can this rule build a web with many distinct delays? When such links carry us from every station to every other, **there are at most two different motions of the measured signs, up to multiplication by stationary operators**. We can realize the entire allowed family.

## 1. A rule for choosing links

Let $S_i$ be pairwise commuting Hermitian signs in one finite quantum system. Use the same evolution $A(t)=e^{itH}Ae^{-itH}$ and time unit throughout. Write $\tau$ for normalized trace and $`\|A\|_2^2=\tau(A^\dagger A)`$. Put

```math
 C_i(t)=\tau(S_i S_i(t)),\qquad q_{ij}(t)=\tfrac14\|[S_i,S_j(t)]\|_2^2,\qquad
 \mathcal D A=i[H,A].
```

Count all distinct frequencies $N_i$ in $C_i$, including both signs and any zero. Define $d_{ij}$ as the first order $r$ with $[S_i,\mathcal D^r S_j]\ne0$, or infinity if absent. Since $q_{ij}(t)=q_{ji}(-t)$, $d_{ij}=d_{ji}$. This is an order of vanishing, with no assumed physical separation.

Choose a directed link $i\to j$ between distinct vertices if $q_{ij}(T_{ij})=1$ at some positive time and $N_j=d_{ij}+1$. Take a set of at least two stations connected by directed paths in both directions using these links inside the set.

**Theorem.** All these stations have one return $C$, one count $N$ and a common time $T$ of full influence for **every pair** in the set. Write $d=N-1$.

- For $d\ge2$ the graph of all qualifying links on the set is complete bipartite, with both directions on each edge. There are two nonempty groups. Across groups $q_{ij}(t)=C(t-T)^2$ and $d_{ij}=d$. Within a group $q_{ij}(t)=1-C(t)^2$ and $d_{ij}=1$. Within each group every $S_i S_j$ is conserved.
- For $d=1$ every pair qualifies in both directions. All products $S_i S_j$ are conserved, $C(t)=\cos(\omega t)$ and $q_{ij}(t)=\sin^2(\omega t)$ for some $\omega>0$.
- For disjoint single-qubit stations, with each term of $H$ touching at most $b$ tensor factors, including hidden ones, the sharp caps on their number are $b$ for $d=1$, $2b-1$ for $d=2$ and $2b$ for $d\ge3$ when $b\ge2$. For $d\ge2$ at least $\lfloor(d-2)/2\rfloor$ additional qubits worth of dimension are required. If $b$ counts observed stations alone, the $d=2$ cap becomes $2b$ when hidden factors can be shared.

This graph describes response and frequency economy. Its edges need not correspond to Hamiltonian interaction terms. Even within one group, where edges can be absent, the influence reaches one at $T$.

## 2. Going around a loop

By the two-station theorem each edge has $C_i=C_j C_Y$ for $`Y=\sqrt{-1}\, S_i S_j(T_{ij})`$. Positivity of spectral weights gives $N_i\ge N_j+N_Y-1$. A closed walk cannot strictly decrease the count anywhere. Every edge in this set lies on such a walk. Thus $N_i=N_j$, $Y$ is stationary, $C_i=C_j$, and
$$
 S_i(t)=S_i S_j(T_{ij}) S_j(t+T_{ij}). \tag{1}
$$
Every station is a receiver, so all satisfy $`\{S_j(s),S_j(t)\}=2 C(t-s)I`$ by the same theorem.

Every edge time is a zero of order $d$ of $C$. For any station $k$, at every such time $a$, $S_k(a)$ is perpendicular to $S_k,\mathcal D S_k,\ldots,\mathcal D^{d-1}S_k$ in the real trace inner product. These $d$ vectors are independent in an orbit span of dimension $d+1$ by the distinct-frequency Vandermonde argument of R402. Thus all $S_k(a)$ agree up to a sign. Translating both sides to any later time preserves this sign. In (1) it cancels, so any edge time $T$ serves for all edges. Evenness of $C$ makes $-T$ another such zero. Thus

```math
 S_k(t+2T)=\sigma S_k(t),\qquad \sigma=C(2T)\in\{1,-1\}.
```

More precisely, times of these zeros are one coset of the closed subgroup $`\{s:|C(s)|=1\}`$. Differences give signed returns, and signed returns preserve the zero with multiplicity. This subgroup contains $2T$ and excludes $T$. It is discrete since $C''(0)<0$. Thus we can take $T$ to be the least positive zero of order $d$, with all the others its odd multiples.

Iterate (1) down a walk of length $\ell$ from $i$ to $j$. Intermediate identical signs cancel in pairs. The result is
$$
 S_i(t)=S_i S_j(\ell T) S_j(t+\ell T). \tag{2}
$$
The signed return reduces the shift to zero for even walks and $T$ for odd walks.

For even walks $S_i(t)S_j(t)=S_i S_j$. Thus $[S_j,S_i(t)]=S_i S_j [S_j,S_j(t)]$. Its squared norm divided by four is $1-C(t)^2$ by the anticommutator identity. For odd walks $S_i S_j(T)$ anticommutes with $S_j$ since $C(T)=0$. Thus

```math
 [S_j,S_i(t)]=-S_i S_j(T)\{S_j,S_j(t+T)\}.
```

The corresponding influence is $C(t+T)^2=C(t-T)^2$. Both answers are even in $t$, so reversal gives the same influence.

The two orders of vanishing are $2$ and $2d$, respectively. For $d\ge2$ a given pair therefore admits just one parity of walk, including for a return to the same vertex. Choose a root. The parities of paths from the root define two groups. Appending any walk shows that it is odd exactly when its endpoints have opposite colors. Every opposite pair now qualifies both ways. Every same-color pair fails the minimum count for its order.

For $d=1$, symmetry of the two frequencies forces $C(t)=\cos(\omega t)$. The orbit is $S_j(t)=A\cos(\omega t)+B\sin(\omega t)$ with $A=S_j$, $B$ an anticommuting sign. At the first quarter period,
$$
 S_j(T)S_j(t+T)=I\cos(\omega t)-BA\sin(\omega t)=S_j S_j(t).
$$
Hence even the odd paths conserve pair products. Every pair qualifies.

## 3. How many stations can fit?

For $d\ge2$ write the groups as $L,R$. For any station set
$$
 F_i=(H-S_i H S_i)/2=(\sqrt{-1}/2)S_i\mathcal D S_i .
$$
It is nonzero because $C$ is nonconstant. Conservation of a pair product implies equal $F_i$ for both members. As every $F_i$ changes sign under its own $S_i$, the common $F_L$ changes sign under all of $L$. For any cross pair the vanishing first commutator $[S_j,[H,S_i]]=0$ gives $[F_i,S_j]=0$. Thus
$$
 H=F_L+F_R+H_0,\qquad [H_0,S_i]=0 \text{ for every } i.
$$
For $d=1$ the same argument gives just one nonzero common odd part and a commuting remainder.

The conjugations by the signs commute. Applying all the corresponding odd projections for one group to $H$ leaves its common $F$ intact and kills every term missing even one station of that group. Therefore a term touching the entire group is necessary. This gives the $b$ and $2b$ bounds.

At $d=2$ the two odd parts anticommute. Indeed with the derivative frame $P_0,P_1,P_2$ on a left representative from R402, $P_2=\pm S_L(T)$ and (1) gives $S_R S_R(t)=S_L(T) S_L(t+T)$ for representatives. Differentiating at zero gives $F_L$ proportional to $iP_0P_1$ and $F_R$ proportional to $iP_1P_2$, two nonzero anticommuting operators. If each group had size $b$ and each term touched at most $b$ factors **in total**, the projected operators would live on disjoint factors and commute. Both are invertible by the displayed forms. Thus at most $2b-1$ stations fit.

**Important distinction.** Counting only observed stations would invalidate that last step. Two terms, each touching all $b$ members of its own group, can act on the same hidden qubit by $X$ and $Z$. They then anticommute. The construction below makes this exception explicit.

## 4. The cost in invisible degrees of freedom

Take $m$ disjoint observed qubits and a remaining factor of dimension $D$. Each sign is nonconstant. For $d\ge2$, take one representative per group. Each other sign times its representative is a conserved relative label. These $m-2$ independent binary labels give equal joint sectors of dimension $4D$, since each assignment leaves both representatives freely specifiable. Every sector reduces $H$ and every sign orbit.

The left orbit gives $d+1$ anticommuting signs on each sector. The conserved $Y$ from the right control and left receiver anticommutes with every one of them by R402. Pairing these $d+2$ signs produces $\lfloor(d+2)/2\rfloor$ commuting signs by taking $i$ times the product in each pair. Conjugating by one member of a pair toggles its sign and no other. All their joint sectors have equal dimension. Therefore
$$
 2^{\lfloor(d+2)/2\rfloor}\mid 4D,\qquad
 2^{\lfloor(d-2)/2\rfloor}\mid D .
$$
Without hidden degrees of freedom $d\le3$, regardless of the number of stations.

## 5. Realizations attaining the bounds

Use observed signs $Z_i$ and Pauli operators. We give a list $K_1,\ldots,K_d$ of signs. Consecutive terms anticommute and all other pairs commute. At $d\ge2$ the first flips all left signs and only those, and the last flips all right signs and only those. All internal terms commute with the observations. Write $X_L,X_R$ for products of $X$ over each group, and $Z_l,Z_r$ for one representative on each side.

- For $d=1$ use one product of $X$ on all stations.
- For $d=2$ use $X_L,Z_l X_R$. Allow up to $b$ members on the left and $b-1$ on the right, exchanging sides if necessary. When only observed factors count, $`X_L X_*,Z_* X_R`$ on a shared hidden qubit $`*`$ lets both groups have size $b$.
- For $d=3$ use $X_L,Z_l Z_r,X_R$.
- For $d\ge4$ start with $X_L,Z_l X_1$, using $h=\lfloor(d-2)/2\rfloor$ hidden qubits numbered $1,\ldots,h$. For $k=1,\ldots,h-1$ append $Z_k,X_k X_{k+1}$. If $d$ is odd append $Z_h,X_h Z_r$. If even append $Z_h Z_r$. Finish with $X_R$.

Choose
$$
 H=\tfrac12\sum_{j=1}^d b_j K_j,\qquad b_j=\sqrt{j(d+1-j)} .
$$
Start with $P_0=Z_l$ and take $P_j=-i P_{j-1}K_j$. Each new $K_j$ anticommutes with $P_{j-1}$ and commutes with all earlier $P_k$, so induction gives anticommuting Hermitian signs. Since $K_j=i P_{j-1}P_j$, the R402 derivative recurrence applies and gives $C(t)=\cos^d t$. Each right sign flips the final direction and fixes all previous ones. Thus $q_{lr}(t)=\sin^{2d}t$. Starting at the other end gives the same recurrence in reverse order of coefficients. The other members of each group differ by conserved relative labels. For $d=1$ the single flip gives the asserted cosine and sine directly. These constructions attain the station and dimension bounds simultaneously for total locality $b\ge2$.

More generally, substitute the positive coefficients of any admissible R402 return with $d+1$ frequencies and a zero of order $d$. The same recurrence puts $P_0(T)=\pm P_d$. The reversed recurrence has the same return since it starts at the translated endpoint, up to alternating basis signs. Consequently every such return is available with the same bounds.

## 6. What this resolves

Demanding the same minimum on every link cannot generate an arbitrary large, locally interacting connected geometry of distinct qubit stations. For example, with at most two factors per Hamiltonian term, a bidirectionally connected network of five such clocks fails for every $d$. This includes cases with arbitrarily many hidden qubits. A larger physical universe could use more frequencies, lack full influence, change the question used for different partners, or lack the common, time-independent finite dynamics assumed here. Assumptions outside this test include the physical origin of clocks and initial states.

The algebraic checks in [Lean](Loops.lean) cover selected identities. The spectral and network deductions, dimension argument and constructions are written proofs. [Finite tests](Tests.md) give ways to challenge the model without resolving every spectral line. No observations on laboratory devices have been made here.
