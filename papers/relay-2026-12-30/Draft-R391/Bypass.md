# Did the signal travel through the specimen or its reader?

**Daniel John Murray · Bounded Observer · R391 · Written theorem and synthetic checks**

[Three readings and distance](../Draft-R390/Range.md) · [Earlier contact test](../Draft-R388/Contacts.md) · [Calculation](bypass.py) · [Output](bypass.txt)

A laboratory exchanges a specimen **and** the end of its measuring apparatus between two copies. It reports one sign. The other laboratory does the same. Which system carries the apparent link?

**An entire network can be assigned to the wrong carriers without changing a single ordinary exchange history.** With a choice of which copies meet at each socket, three short-delay contrasts using four independent copies isolate the exact two-specimen interaction strength. The reader can have its own dynamics, interact with the specimens and couple to unobserved systems. No Pauli axes or controls along the route are needed. A setting-independent common device shared by the copies can still defeat every exchange history. We give a sharp error bound for one form of sharing.

## 1. A network in the apparatus

Give each laboratory a specimen and a reader of equal dimension. Place any Hamiltonian network on the specimens and leave the readers idle. In a second world interchange their roles. The simultaneous specimen-reader interchange within each laboratory, repeated on every copy, conjugates one dynamics into the other. It preserves the tracial initial state and commutes with every exchange of whole laboratories. Consequently it preserves the probabilities of all sign histories, even with adaptive schedules or more copies. The example also works with interacting specimens and readers by conjugating the full law.

One can use a rank-three spin tree from R390. All the order tests on these bundled ports can work perfectly while the specimen Hamiltonian is zero. This ambiguity respects the larger measured port dimensions in both worlds. A bare qubit and a bundle of two qubits have different mean exchange signs.

**Extra resource.** Let the two endpoint laboratories be $`A=\{i,i'\}`$ and $`B=\{j,j'\}`$. Each contains two known finite tensor factors, for example a removable specimen and a socket. The rest of the world is arbitrary. Use independent identically evolving tracial copies of the whole finite system with Hamiltonian $H$. At each reading we can route the copies separately for the two factors. For example $(12,13)$ at $A$ reads the sign of the product of the exchange of copies 1 and 2 on $i$ and the exchange of copies 1 and 3 on $i'$. Use the two Lüders projectors of that **product**, preserving coherence inside each sign. Reading both component signs and multiplying their recorded answers can disturb more. The reader under investigation is part of $H$. The final sign comparison and the ability to route the right carriers remain trusted.

## 2. Three settings for a pure link

Write $G=\sum_\ell H_\ell$ on the copies and $L=-i[G,\cdot]$. Use $F_A,F_B$ for the routed exchanges and $P_B X=(X-F_B X F_B)/2$. Let $\Delta(t,t)$ be the R390 mean product of the outer $A$ signs without the middle $B$ reading minus the same quantity with that reading discarded. Each wait is $t$. With normalized trace,

```math
g(a,a'\mid b,b')=\lim_{t\downarrow0}-\Delta(t,t)/t^2
=\|P_B L F_A\|_2^2 .
```

The four labels in $g$ are transpositions on $i,i',j,j'$ respectively. Keep the time unit common across settings. A separate reference clock with the same calibration across settings leaves one overall scale.

Expand $H$ in orthonormal Hermitian product bases with the identity first. The weight $p_{ij}$ is the sum of squared coefficients acting on $i$ and $j$ alone, with identity on both readers and the whole unobserved system. Then

$$
\boxed{\displaystyle
p_{ij}=\tfrac12\big[
g(12,13\mid12,24)-g(13,34\mid12,12)-g(12,12\mid13,34)
\big].} \tag{1}
$$

A positive value excludes an account made entirely of interactions involving the apparatus or other factors in this model. It says nothing about a microscopic completion of the specified Hamiltonian. A zero value still allows interactions acting on both specimens together with other factors.

The earlier R388 contact score needs separate signs, and the exact support subtraction there can require access to additional sites. Here the three bundled contrasts remove even unobserved spectators in one subtraction.

## 3. Why routing works

For each of the nine endpoint supports $U$ meeting both $A$ and $B$, let $W_U$ sum squared coefficients with **exactly** this endpoint support, allowing arbitrary factors elsewhere. Write $p_U$ for the part with identity elsewhere. For a routing $q$, let $M_A(U)$ be the union of copy pairs used by the active factors $A\cap U$, and likewise $M_B(U)$. Then

```math
g(q)=\sum_U W_U |M_A(U)\cap M_B(U)|
  +2\sum_U p_U\,\mathbf1\{\text{all pairs on }U\text{ coincide}\}. \tag{2}
```

To prove this, right multiply $P_B L F_A$ by $F_A$. Apart from $-i/2$ this gives $`(I-\mathrm{Ad}_{F_B})(I-\mathrm{Ad}_{F_A})G`$. Terms missing either endpoint vanish. For one active basis word $XYZ$ on $A,B,$ and the remainder, the result before that scalar is

$$
\sum_\ell (X_\ell-F_A X_\ell F_A)
          (Y_\ell-F_B Y_\ell F_B) Z_\ell.
$$

Different basis words stay orthogonal because a routing changes only the copy labels. On an active side the squared norm of a difference is 2 if $\ell$ belongs to its union and 0 otherwise. Thus equal-index terms in the squared norm give the first sum of (2) after division by 4. For $\ell\ne k$ the inner product of two differences on one side is $-2$ exactly when every active factor on that side uses pair $`\{\ell,k\}`$. It is zero otherwise. On the remainder distinct copies are orthogonal unless $Z=I$. The two orders of that common pair give the second sum.

For clarity write $R_i=\sum_{U\ni i}W_U$ and $C_j=\sum_{U\ni j} W_U$. The last two settings of (1) read $R_i,C_j$. In the first setting slot 1 counts $C_j$, slot 2 counts $R_i$, and no other slot meets both sides. Only $`U=\{i,j\}`$ has a coincident pair across the two sides. This proves (1).

## 4. Four copies are sharp for these coefficients

Take five qubits, including an unseen $c$. Compare

```math
H_1=Z_i Z_j+\sqrt3\,Z_{i'}Z_j Z_c,\qquad
H_2=Z_{i'} Z_j+\sqrt3\,Z_i Z_j Z_c.
```

With three copies any two pairs overlap in one slot plus one extra if equal. A pure pair contributes $1+3\mathbf1_{\rm equal}$ per unit weight. A pair accompanied by $Z_c$ contributes $1+\mathbf1_{\rm equal}$. The swap of pure and accompanied roles leaves the sum unchanged for every routing. The pure specimen weights are 1 and 0. The same equality holds with two copies. With four, (1) separates them. This lower bound concerns the leading coefficients of bundled transposition contrasts. Other measurements or later terms can carry more information.

In fact four copies recover all 18 weights $W_U,p_U$ in 18 settings. Let $S=\sum W_U$ and $`D_{ij}=\sum_{U\supseteq\{i,j\}} W_U`$. Permute the roles within each laboratory as needed. Formula (2) gives

```math
\begin{aligned}
S&=g(12,12\mid13,13),\\
R_i&=g(13,34\mid12,12),\qquad C_j=g(12,12\mid13,34),\\
D_{ij}&=g(12,13\mid24,14)-C_{j'},\\
W_{\{i,j\}}&=S-R_{i'}-C_{j'}+D_{i'j'}.
\end{aligned}
```

For example $`W_{\{i,j,j'\}}=S-R_{i'}-W_{\{i,j\}}-W_{\{i,j'\}}`$. Use the corresponding column subtraction and obtain the full support by subtracting the other eight weights from $S$. For the pure terms use (1), then

```math
\begin{aligned}
\sum_{U\subseteq\{i,j,j'\}}p_U&=g(12,34\mid12,12)/2-R_i,\\
\sum_{U\subseteq\{i,i',j\}}p_U&=g(12,12\mid12,34)/2-C_j,\\
\sum_U p_U&=g(12,12\mid12,12)/2-S.
\end{aligned}
```

Subtract smaller supports first. Negative recovered weights or $p_U>W_U$ beyond the uncertainty reject some part of the model. Only the aggregate strength of the unseen remainder is identified.

## 5. Beyond a direct link

Take the first nonzero order $r$ between the **whole** endpoint algebras as in R390. Replace $g$ by $\lim_{t\downarrow0}(-1)^r(r!)^2\Delta(t,t)/t^{2r}$, using this same $r$ even for settings whose limit is zero. The same inversion now separates the endpoint supports of the first influence, with the following precise interpretation.

Let $Q_B$ remove terms proportional to the identity on all of $B$ and $D=-i[H,\cdot]$. There is a unique Hermitian $T_r$ supported in the span of words meeting both laboratories such that for every $X$ on $A$

$$
Q_B D^r X=-i[T_r,X].
$$

Indeed the product rule has no surviving intermediate terms after $Q_B$. Each coefficient in a basis on $B$ and the remainder is therefore a star derivation on $A$. The matrix-unit argument in [R390 §2](../Draft-R390/Range.md) gives a commutator, with the scalar freedom fixed by removing the identity component on $A$. For $r=1$, $T_1$ is precisely the crossing part of $H$.

Expand the routed $F_A$ in products of single-copy operators on $A$. Terms splitting $r$ derivatives among two or more copies are independent of $B$ and killed by $P_B$. Terms applying all $r$ derivatives to one copy reduce, after projection, to the commutator with $T_r$ on that copy. Thus (2) works unchanged for the squared coefficients of $T_r$. It tells us which endpoint factors participate at first arrival. It cannot name unseen intermediate carriers or separate a longer, slower route masked by an earlier one. A test of the specimen graph using (1) on all accessible pairs should count only direct terms under the stated interaction assumptions.

## 6. A common device can still defeat the test

Suppose a single conserved hidden register selects one of $I,X,Y,Z$ uniformly at a qubit $i$, **the same choice for every copy**. Conditional on that choice $U$, evolve each copy under $U_i H U_i^\dagger$. This is an autonomous controlled Hamiltonian, block diagonal in the register. Every routed exchange commutes with the repeated basis change. Every exchange history, including adaptive histories, is therefore exactly the same as for $H$ alone. Yet the coefficient of the identity on the hidden register is the average over the four conjugations. This cancels every traceless term at $i$. In the joint law all those couplings depend on hardware. The effective network in each sector still carries real influence.

There is a quantitative version for a static classical control $c$ with uniform marginal. Given a batch variable $\lambda$, let the copy controls be conditionally independent with the same conditional law. Conditional on the controls the quantum states are tracial and the generators are $H(c_\ell)$. Let $h(c)$ be the vector of pair coefficients acting on $i,j$ alone in $H(c)$. The joint pure weight is $`p=\|\mathbb E h\|^2`$. This time (1) returns

```math
p_*=\mathbb E_\lambda\|\mathbb E[h\mid\lambda]\|^2 .
```

In the proof of (2) the diagonal terms still give the marginal $W_U$. The distinct-copy products now average to squared conditional means. Assume independent knowledge that $\mathrm{Var}(\mathbb E[f(c)\mid\lambda])\le\kappa\mathrm{Var}(f(c))$ for every real $f$, with $0\le\kappa<1$. Summing over coefficient coordinates and using $`\mathbb E\|h\|^2\le W_{\{i,j\}}`$ gives

```math
\boxed{\max\!\left(0,\frac{p_*-\kappa W_{\{i,j\}}}{1-\kappa}\right)
\le p\le p_*.} \tag{3}
```

The upper possible bias $`\kappa(W_{\{i,j\}}-p)`$ is attained by a pair with random coefficient and no other spectator, drawing one common control with probability $\kappa$ and fresh independent controls otherwise. Include the choice of regime and any common control in $\lambda$. At full sharing, even infinitely many exchange records need not certify any pure edge. A bound on common drift or a physically independent reset is a real experimental input.

## 7. Finite error and checks

If $`\|L\|_{2\to2}\le B`$ and each measured contrast has absolute error at most $\delta$, a uniform error per order-$`r`$ coefficient is

$$
E=\frac{(r!)^2}{t^{2r}}\left[\delta+\frac{(2Bt)^{2r+2}}{(2r+2)!}\right].
$$

Indeed $\Delta(t,t)=\langle P_B e^{-tL}F_A,P_B e^{tL}F_A\rangle$ is real and even. Its derivative of order $k$ is bounded by $(2B)^k$ by unitarity and the product rule. The first possible power is $2r$. Propagating the errors gives $3E/2$ on (1) and at most $5E$ on $`W_{\{i,j\}}`$. In (3) use the lower endpoint for $`p_*`$ and the upper for $`W_{\{i,j\}}`$. A positive result then excludes a purely hardware-dependent pair in this model.

The [script](bypass.py) checks all 18 weights by expanding the double difference of a five-qubit diagonal Hamiltonian in exact integer Pauli strings. It compares all 81 three-copy settings of the rivals, separates them with four, computes one finite-delay contrast combination by summing over all $2^{16}$ basis states, and checks the sharp sharing example. The higher-order extension is a written deduction. These are synthetic checks. No experimental independence certificate is assumed to have been obtained.
