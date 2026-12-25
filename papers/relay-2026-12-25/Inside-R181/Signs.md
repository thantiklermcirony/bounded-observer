# How many contacts must one experiment connect?

**Daniel John Murray · Bounded Observer · R181 · Signed quadratic networks**  
[Guide](README.md) · [Clock derivation](Clocks.md) · [Exact examples](signs.py) · [Replay](signs.txt)

Even six oscillators can fool every two-clock experiment. The alternatives below have distinct positive frequencies, different stiffness signs around a triangle, and identical responses at every pair for all times. A third clock can settle the question. With twelve oscillators one can need six contacts.

**Sharp result.** Take $n\ge1$ hidden oscillators with real positive definite stiffness $K$, unit kinetic matrix, and a labelled orthonormal basis of $n$ accessible contacts. The only coupling to each contact is through its squared momentum as in [Clocks](Clocks.md). With exact calibrated data, the worst-case number of distinct contacts needed per experiment to determine $K$ up to independent axis reversals is

```math
 \boxed{k(n)=\max\{1,\lfloor n/2\rfloor\}.}
```

An experiment starts in a fresh hidden rest vacuum. Count the union of all contacts used before reset, across both arms, across controls and throughout the history. Many experiments on different subsets are allowed. One active contact at a time suffices for the upper bound. The theorem counts contact access. It gives no uniform bound on repetitions, time, or resolution.

## 1. Exactly what all pairs determine

Set $W=\sqrt K$ and let $E_\lambda$ be its real orthogonal spectral projections at distinct frequencies $\lambda>0$. Write

```math
 F_{ij}(u)=[W e^{-uW}]_{ij}
   =\sum_\lambda \lambda e^{-u\lambda}(E_\lambda)_{ij}.
```

The ideal weak data give $|F_{ij}(u)|$ for $u>0$, including the diagonal, by [Clocks](Clocks.md). We assume positive calibrated clock constants $M_i,b_i$. The repeated-contact data of [Clocks §§2–5](Clocks.md) supply the $b_i$ when bare inertias and the contact normalization are known.

Take two candidates with matching data. The diagonal functions are positive, so their sum gives the frequencies with multiplicities. Indeed, successively strip off the slowest decaying exponential and divide its coefficient by its frequency. Define $G$ with edge $ij$ for $i\ne j$ when $F_{ij}$ is **not identically zero**. An accidental zero in $W_{ij}$ or $K_{ij}$ need not remove an edge.

On every edge there is a constant $`\epsilon_{ij}=\epsilon_{ji}\in\{-1,1\}`$ with $`F'_{ij}=\epsilon_{ij}F_{ij}`$ throughout. The two functions are real analytic, so the vanishing product $`(F'_{ij}-F_{ij})(F'_{ij}+F_{ij})`$ forces one factor to vanish identically. The sign cannot be chosen anew after a zero. Set $\epsilon_{ii}=1$ and assign arbitrary signs on nonedges. Uniqueness of exponential coefficients gives

```math
 E'_\lambda=\epsilon\circ E_\lambda,\qquad
 f(W')=\epsilon\circ f(W) \quad\text{for every function on the spectrum},
 \tag{1}
```

where $\circ$ is entrywise multiplication.

Conversely, a signing of (1) is admissible precisely when every proposed $`E'_\lambda`$ is idempotent. They are symmetric and sum to $I$. As orthogonal projections they must then have mutually orthogonal ranges, since a vector in one range already saturates its full squared norm there. Their traces are unchanged. This is a finite test, also for repeated frequencies. It can start from measured diagonal entries and either analytic lift of each off-diagonal magnitude independently.

Independent coordinate reversals act by conjugation with a diagonal matrix of signs. They give precisely $\epsilon_{ij}=d_i d_j$ on edges. Equivalently, the product of the relative signs around every cycle is positive. To see sufficiency, propagate signs from a root along each spanning tree. The cycle formed by each remaining edge and its tree path forces that edge to agree. This is the [signed-graph switching criterion, Zaslavsky, Proposition 4.1](https://people.math.binghamton.edu/zaslav/Tpapers/petersen.pdf#page=8).

A useful shortcut applies to a rank-one projection $vv^T$. Its nonzero coordinates form a clique of $G$. An admissible relative signing restricted to that clique must come from signs on those coordinates, since the diagonal already fixes $|v_i|$. Checking the product on the triangles **within the support of this eigenvector** suffices, by rooting the clique at one vertex. In a simple spectrum imposing these conditions for each eigenvector is exact, since the proposed projections then pass the preceding test. A single such mode of full support suffices to fix all relative signs up to reversals. Having distinct frequencies alone does not suffice.

### Why even stronger two-clock experiments cannot help

Suppose the signs switch on a subset $J$, so $\epsilon_{ij}=d_i d_j$ for edges in $J$. For each frequency the two lists

```math
 (E_\lambda e_i)_{i\in J},\qquad(d_i E'_\lambda e_i)_{i\in J}
```

have equal Gram matrices by (1). Hence the indicated correspondence is an isometry of their spans. Extend it to an orthogonal map between the equal-dimensional eigenspaces, then take the direct sum $O$. It satisfies $OW=W'O$ and $Oe_i=d_i e_i$ for $i\in J$. Applying $O$ to hidden positions and momenta carries one vacuum and free dynamics to the other while preserving each accessed $P_i^2$.

Thus the *entire* clock dynamics on $J$ agree, including the exact momentum-dependent coupling, repeated pulses and visible feedback restricted to $J$. Every pair admits such an $O$. Different experiments may use different intertwining maps because they reset the hidden state. A state carried from one pair to the next would connect more sites. Linear oriented probes, freely rotated contacts or additional hidden preparations would change the question.

## 2. Why the first pair ambiguity costs six dimensions with full access

If a relative signing fails to switch, take a shortest negative cycle of length $m\ge3$ in $G$. It has no chord, since splitting along a chord would give one shorter negative cycle. Let $`r_\lambda=\mathrm{rank}\,E_\lambda`$ and let $k_\lambda$ count the cycle edges where $`(E_\lambda)_{ij}\ne0`$.

**Claim.** $r_\lambda\ge k_\lambda$ for each frequency. Restrict both projections at that frequency to the $m$ cycle vertices.

* If $`k_\lambda<m`$, the nonzero edges form disjoint paths and isolated vertices. A path block with $k$ edges has rank at least $k$. Its first $k$ rows and last $k$ columns in path order give a triangular minor with the edge entries on its diagonal. Add over blocks.
* If $k_\lambda=m$, let $B,B'$ be the two restricted matrices. Every term in the determinant expansion made of fixed points and transpositions agrees. The only other permutations follow the whole cycle in either direction. Both products reverse sign, giving
  $$
   \det B-\det B'=4(-1)^{m-1}\prod_{ij\ \text{on cycle}}B_{ij}\ne0 .
   \tag{2}
  $$
  At least one restriction has full rank $m$. Both full projections have the same rank, proving the claim.

Every cycle edge occurs in at least two different projections, since their off-diagonal entries sum to zero. Therefore

$$
 n=\sum_\lambda r_\lambda\ \ge\ \sum_\lambda k_\lambda\ \ge\ 2m .
 \tag{3}
$$

Pairs consequently suffice through $n=5$. In any larger system a remaining discrepancy has a witness on at most $\lfloor n/2\rfloor$ sites. The count uses projections of *all* frequencies and allows multiplicity.

## 3. Reading the witness with a single variable wait

There is a direct real-time averaging formula in finite dimension. For the $m$ successive sites of the chosen cycle let $Z(t)$ be [Clocks (1)](Clocks.md) with the same free wait $t$ between each pair of consecutive pulses. Here $H_0$ has vacuum energy zero, $A_i=(M_i+b_iP_i^2)^{-1}$ and

$$
 Z(t)=\langle\Omega,A_{i_m}e^{-itH_0}A_{i_{m-1}}\cdots e^{-itH_0}A_{i_1}\Omega\rangle .
$$

Then, for $u>0$,

```math
 Y(u)=Z(-iu)=\frac{2u}{\pi}\int_0^\infty
              \frac{\mathrm{Re}\,Z(t)}{u^2+t^2}\,dt .
 \tag{4}
```

Insert finite excitation-energy cutoffs in each gap. In momentum space use real Hermite eigenfunctions, so all coefficients are real. A term has phase $e^{-itE}$ with $E$ a sum of nonnegative excitation energies. The normalized half-line cosine integral in (4) equals $e^{-uE}$, by integrating $e^{izE}/(z^2+u^2)$ over the upper half-plane. Remove the cutoffs by strong convergence and dominated convergence using $|Z|\le\prod_r M_{i_r}^{-1}$. The same bound times $2u/(\pi T)$ controls the discarded tail after $T>0$. This formula needs calibrated chronological amplitudes at real times. It bypasses general extrapolation from a short time window.

Write $L_{rs}=F_{i_r i_s}(|r-s|u)$ and $D=\mathrm{diag}(b_{i_r}v_r)$. In these unnormalized variables the joint Gaussian in [Clocks §§2–3](Clocks.md) has covariance $L/2$. Thus

```math
 Y(u)=\int_{(0,\infty)^m}
 \frac{\exp(-\sum_r M_{i_r}v_r)}
 {\sqrt{\det(I+\sqrt D\,L\sqrt D)}}\,d^m v .
 \tag{5}
```

Choose $u$ away from the isolated zeros of the finitely many edge functions at their prescribed lags. A chordless cycle then gives exactly the pattern of (2) in the determinant of (5). Its difference between candidates is $4(-1)^{m-1}\prod_r D_{rr}\prod_{rs\ \mathrm{on\ cycle}}L_{rs}$, strictly of one sign for all positive $v$. The cycle product is observable. This also works at $u=0$ by continuity when all its edge entries are nonzero there.

For a quantitative check let $\mu_i=W_{ii}$. Each positive determinant in (5) is at most $\prod_r(1+b_{i_r}v_r\mu_{i_r})$ by the diagonal product bound. Apply the mean value theorem to $x^{-1/2}$ and use the fixed sign of the difference. This yields

$$
 |Y(u)-Y'(u)|\ \ge\
 2\left|\prod_{rs\ \mathrm{on\ cycle}} L_{rs}\right|
 \prod_{i\ \mathrm{on\ cycle}}
 \frac{b_i}{M_i^2}\left(1+\frac{2 b_i\mu_i}{M_i}\right)^{-3/2}.
 \tag{6}
$$

Indeed, for each site the integral of $b_i v e^{-M_i v}(1+b_i v\mu_i)^{-3/2}$ is bounded below as displayed by convexity under the probability density $M_i^2v e^{-M_i v}$ of mean $2/M_i$. Equation (6) concerns recovered weak moments. Pulse differencing can amplify raw measurement error.

Testing all chordless cycles of lengths $3$ through $\lfloor n/2\rfloor$ is enough, since any two surviving inequivalent possibilities would contradict (3)–(5). For a particular ambiguous pair the shortest negative cycle gives the **exact** number of different contacts required. Every smaller subset switches, so §1 excludes all protocols on it.

## 4. A family attaining the bound at every order

For $m\ge3$ take $n=2m$. Arrange pairs of contacts in groups $j=0,\ldots,m-1$ with cyclic indexing. In each group choose local unit vectors

$$
 p_j=(3,4)/5,\qquad q_j=(-4,3)/5
$$

supported only there. Decompose the full space into the mutually orthogonal planes spanned by $(p_j,q_{j+1})$. On plane $j$ prescribe

```math
 W_j=\begin{pmatrix}d_j&\tau_j\\\tau_j&d_j\end{pmatrix},
 \qquad d_j=2\cdot5^j,\qquad \tau_j=\pm1,\qquad K=W^2.
```

The first model has all $\tau_j=1$. The second reverses just $\tau_0$. The frequencies $d_j\pm1$ are positive and all distinct. On each plane $f(W)$ has equal diagonal entries given by the half-sum of $f(d_j+1)$ and $f(d_j-1)$, with off-diagonal entries $\tau_j$ times the half-difference. Each adjacent pair of groups shares just one plane. Hence changing $\tau_0$ reverses the entire off-diagonal block between groups 0 and 1 for **every** $f$ and keeps all other blocks unchanged. All pair histories agree.

Select the first contact of each group. The entry between successive selected contacts is $-12\tau_j/25$ in $W$ and $2d_j$ times this in $K$. The loop product reverses. Even relabelling cannot identify the two matrices. Their $K$ diagonals in group $j$ are

$$
 1+\frac4{25}\left(9\cdot25^j+16\cdot25^{(j-1)\bmod m}\right)
$$

and the value with 9 and 16 interchanged. All are distinct by base-25 digits and the orientation of the ring for $m\ge3$.

Fewer than $m$ contacts miss at least one group. The remaining group graph is a forest, so use one sign per occupied group to switch all relative signs there. No experiment restricted to such a subset can distinguish the models. Exactly $m$ suffice by the first-contact cycle already at zero wait. Each frequency contributes one cycle edge and each edge occurs twice, saturating (3). One extra uncoupled spectator of a new, larger frequency gives the same lower bound at $n=2m+1$.

**Smallest pair ambiguity.** For $m=3$ the frequencies are $1,3,9,11,49,51$. Every off-diagonal entry of $W$ and $K$ is nonzero. The six-port replay gives exactly two possible classes after fixing the five signs of a spanning star. The determinant difference at $u=0$ and $D=I$ is $-6912/15625$. The three selected $\mu_i$ are $818/25,122/25,610/25$. With $M_i=1$ and $b_i=1/\mu_i$, (6) gives a weak-moment difference exceeding $4\cdot10^{-7}$. It is a lower bound for this particular calibration. The determinant check at $u=\log 2$ also illustrates how fast the signature can shrink with delay.

## 5. The small dimensions

**$n\le3$.** Repeated visits to one contact at a time already give all diagonal spectral weights. For each frequency its rank is known. A nontrivial projection has either rank one or corank one, so the diagonal determines the absolute value of each off-diagonal entry using the projection or its complement. At a fixed pair, the at most three real off-diagonal coefficients across frequencies sum to zero. Their magnitudes therefore fix their signs up to a common sign. With three nonzero terms the largest magnitude equals the sum of the others. With two terms they must be opposite. Thus all pair magnitudes follow and (3) rules out ambiguity. At least one contact is needed to learn an unknown frequency.

**$n=4,5$.** Single contacts can fail. In dimension four set

```math
 W=\begin{pmatrix}2I_2&R\\ R^T&2I_2\end{pmatrix},\qquad
 R=\begin{pmatrix}c&-s\\s&c\end{pmatrix},
 \qquad (c,s)=(3/5,4/5)\ \text{or}\ (5/13,12/13).
```

Since $(W-2I)^2=I$, the projections at 1 and 3 are $(I\mp(W-2I))/2$. All diagonal weights are $1/2$. The isometry argument of §1 on each singleton makes every single-contact experiment agree. The first-to-third entry of $W$ has magnitude $c$, which distinguishes the models by pair data at zero lag. Add an unchanged free spectator for five. The upper bound follows from (3). This completes the count.

## 6. Why seeing a complete basis matters

With only some orthonormal contacts, even **five** oscillators can hide a three-contact discrepancy. The precise dimension threshold for a shortest negative cycle of length $m\ge3$ is $2m-1$ for odd $m$ and $2m$ for even $m$, allowing partial access. Here dimension is an upper bound on either realization. We compare only their accessible frequency measures.

Indeed, restrict the frequency measures to the cycle vertices. Their matrix weights $`B_\lambda,B'_\lambda`$ are positive semidefinite, sum separately to $I_m$, and satisfy the same sign rule (1). Their ranks need no longer agree. The sum of ranks in each model is at most its dimension, since each weight is a Gram matrix inside its own eigenspace.

The path bound of §2 still holds in both models. For a weight with all $m$ edges, (2) forces one matrix to be positive definite. Thus all its principal minors of size $m-1$ are positive. These minors agree in the other model because deleting one vertex leaves a forest, so its rank is at least $m-1$. Let $t$ count weights containing all edges. Together the two models lose at most $t$ units relative to counting each edge in each weight in both models. With $n$ the larger dimension,

$$
 n\ge \sum_\lambda k_\lambda-\lfloor t/2\rfloor
   \ge\max(2m,tm)-\lfloor t/2\rfloor .
$$

Only $t=2$ allows $n=2m-1$. Then the two full weights exhaust all edge entries, which must therefore be opposite in those weights. The two determinant differences in (2) have relative sign $(-1)^m$. If $m$ is even the same candidate has the larger determinant at both frequencies, giving it rank at least $2m$ in total.

For odd $m$ let $A$ be the adjacency matrix of an ordinary $m$-cycle and give the $m$ contacts just two frequency weights

$$
 B_+=I/2+A/4,\qquad B_-=I/2-A/4 .
$$

Swap the weights at frequencies 1 and 3 for the rival. The quadratic forms are sums of $(x_i\pm x_j)^2/4$ over edges. Thus $B_+$ has rank $m$ since alternating signs cannot close an odd cycle, and $B_-$ has rank $m-1$ since its kernel consists of constants. Factor each weight as a Gram matrix in its rank dimension. Combining the two lists of vectors by direct sum gives $m$ orthonormal contacts in dimension $2m-1$ because $B_++B_-=I$. Assign the frequencies on those summands. The contacts can be rotated to the first $m$ labelled axes in each realization.

Every edge function reverses sign, and the cycle is odd. Proper subsets still switch. The isometry in §1 applies on the spans generated by the accessed projections, with the orthogonal complements left in their free vacua. The unused eigenspace dimensions may differ. All $m$ contacts together distinguish the models by (5). The even bound is attained by §4, retaining just one contact per group.

## Scope and replay

The cost here counts distinct accessible axes in one coherent experiment. An unobserved sector or an uncalibrated family of rotated probes changes the inverse problem. The result uses a free Gaussian rest sector and independent squared-momentum couplings. [Echo](Echo.md) illustrates a different source of ambiguity when an additional interaction is allowed. Neither the six-dimensional threshold nor the contact count asserts a dimension or a law of nature.

Run [signs.py](signs.py) with ordinary Python 3 and assertions enabled. [The transcript](signs.txt) checks the four-site example, exact spectral signs, cycle ranks, every nonempty smaller subset for $m=3,\ldots,7$, determinant differences, the two classes at six sites and three odd cycles with partial access. These are rational arithmetic checks of examples. The general proof is above.
