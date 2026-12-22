[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Branches/Rank.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# What one spin can reveal about an entire branch

[Single-site response](../../collection/Inside-Branches/Fork.lean) · [Direct rank calculation](../../collection/Inside-Branches/rank.py) · [Results](../../collection/Inside-Branches/rank.txt)

On an eight-site path, eight real means suffice to predict one chosen spin after every possible sequence of redraws. Give one site a third neighbour, keeping the network connected and the same total of eight spins. **Now the exact prediction can require 128 independent real numbers**, even if we still read only that same spin.

For the project's common coupling $v=2mn/(m^2+n^2)$ the same jump occurs on **every connected simple branching graph**, even at higher degrees. The arithmetic of the two distinct integer sizes prevents a cancellation in the proof.

This concerns prediction from an arbitrary initial **distribution**. One actual eight-spin configuration takes eight bits. The distinction is between retaining a realized configuration and retaining enough of an unknown ensemble to give all its future means. The experiment permits a prescribed sequence of local updates, with no auxiliary spins, fixed external references, changes of coupling or observations along the way.

## 1. Exact rank

Let $G=(V,E)$ be a finite connected simple graph on $N$ sites. Take a zero-field Ising law

```math
\mu(\sigma)=Z^{-1}\exp\left(\sum_{ij\in E}J_{ij}\sigma_i\sigma_j\right),
\qquad \sigma_i\in\{-1,1\},\qquad 0<J_{ij}<\infty.
```

The couplings include the inverse temperature. Updating site $i$ means a fresh draw from its conditional law while all other sites stay unchanged. The backward operator on observables is $`P_i f=\mathbb E_\mu[f\mid\sigma_{V\setminus\{i\}}]`$. In particular,

$$
P_i\sigma_i=\tanh\left(\sum_{j\sim i}J_{ij}\sigma_j\right).
$$

The initial distribution $\nu$ need not be $\mu$. Fix any root $o$. When the sites are updated in the chronological order $i_1,\ldots,i_l$, the final root mean is the $\nu$-expectation of $P_{i_1}\cdots P_{i_l}\sigma_o$. Let $W_o$ be the real linear span of these functions for all finite words, including the empty word. This is the smallest subspace containing $\sigma_o$ and invariant under every $P_i$.

**Theorem.** For maximum degree at most three,

```math
\boxed{\displaystyle
\dim W_o=
\begin{cases}
N,&\text{maximum degree at most two},\\
2^{N-1}-\mathbf 1_{\{N\ {\rm odd}\}},&\text{a degree-three vertex exists}.
\end{cases}}
```

The first space is spanned by the single spins. The second space has basis **all products of an odd number of different spins, except the product of the entire graph**. Every root gives the same space. Allowing all single-spin readouts therefore has exactly the same rank. The second conclusion also holds with vertices of higher degree elsewhere if even one vertex has degree exactly three. Section 6 extends it to all branching trees, to generic edge couplings and to [every common comparator value on every branching graph](#every-common-comparator-value-on-every-branching-graph).

Write $\chi_A=\prod_{i\in A}\sigma_i$. These Walsh characters form an orthonormal basis under the uniform law, since a nonempty product averages to zero. We use this basis for coefficients even though the update law is $\mu$. Every update commutes with simultaneous reversal of all spins, so the span is odd under that reversal. Also the outermost $P_i$ gives a function independent of $i$. For $N>1$ the empty-word readout likewise omits at least one site. This removes the full-set character. For degree at most two, every odd function of at most two signs is linear, giving the smaller upper bound. We now show why the lower bounds reach these limits.

## 2. A projection already in the span

For any $T\subseteq V$ let $E_T f=\mathbb E_\mu[f\mid \sigma_T]$. Then $E_T W_o\subseteq W_o$. This says that a certain linear combination of root predictions lies in the span. It requires no ability to read the spins in $T$ or set them to known values.

**Proof.** Choose a sweep that redraws every vertex outside $T$ once in some fixed order. If none remain, the projection is the identity. Otherwise fix a value of $\sigma_T$. The sweep kernel $K$ on the remaining $M=2^{N-|T|}$ configurations has every entry positive. To reach a desired configuration, each redraw can take its desired final value with positive probability. Each step preserves the conditioned Gibbs law $\pi$, hence so does the sweep. If $\epsilon$ is the smallest entry, each row has a common uniform part of mass $M\epsilon>0$. Consequently the range of values of $Kf$ has width at most $(1-M\epsilon)$ times the width of $f$. The $\pi$-mean is unchanged. Iterating therefore converges uniformly on this finite slice to the constant $\pi(f)$. This holds on all finitely many slices. The iterates belong to $W_o$, which is a subspace of a finite-dimensional vector space and hence closed. Their limit is $E_T f$. $\square$

There is no infinite-time operation in the definition of rank. For example, if the spans of words of length at most $l$ and $l+1$ agree, the former is already invariant under every update. Starting at dimension one, the span must stabilize by length $\dim W_o-1$. This is an existence bound on a finite spanning family. It makes no claim about numerical conditioning.

## 3. Moving one factor without observing it

Suppose all odd characters of sizes below an odd $k$ are in $W_o$, and $\chi_A$ is in it for some $`|A|=k<N`$. Pick adjacent $i\in A$, $j\notin A$. Write $`C=A\setminus\{i\}`$ and $`T=C\cup\{j\}`$. Then

```math
E_T\chi_A=\chi_C\,m(\sigma_C,\sigma_j),\qquad
m=\mathbb E_\mu[\sigma_i\mid\sigma_C,\sigma_j].
```

The coefficient of $\chi_T$ in this function is

```math
2^{-|C|-1}\sum_{\eta\in\{-1,1\}^C}
 \left[m(\eta,+1)-m(\eta,-1)\right]>0 .
```

**Strictness.** For each fixed $\eta$ couple two sweeps on $V\setminus T$ with boundary values $+1,-1$ at $j$. Start with equal free spins, use the same sequence of updated sites and the same uniform random number for both redraws of each site. The probability of a plus is $(1+\tanh H)/2$ for local field $H$. Positive couplings preserve the coordinate order by this [monotone coupling](https://documents.epfl.ch/groups/i/ip/ipg/www/2013-2014/Random_Walks/markovmixing.pdf#page=305). At the redraw of $i$, the upper field exceeds the lower by at least $2J_{ij}>0$. The probability gap is bounded below by a positive number because there are finitely many ordered configurations. End each sweep at $i$. The mean difference there is at least twice this bound, also in the limit of section 2. This argument holds on graphs with cycles and with any common boundary $\eta$.

The projected function is odd and depends only on $T$. Its only possible degree-$`k`$ term is $\chi_T$. Subtracting known lower terms and dividing by the positive coefficient places $\chi_T$ in $W_o$.

**Every $k$-set is reachable from every other.** View a set as $k$ occupied vertices. The allowed move exchanges an occupied vertex with a vacant neighbour. Work on a spanning tree. Choose a leaf and match its required occupancy. If the leaf must be filled, move the nearest occupied vertex toward it through the intervening vacancies. If the leaf must be emptied, move the nearest vacancy toward it through the intervening occupied vertices. The required vertex exists because the two sets have equal size. Once the leaf agrees, delete it and continue on the remaining tree. This induction includes the trivial all-empty and all-occupied cases.

At $k=1$ there are no lower terms. Starting at the root recovers the entire linear spin space. This proves the no-branch case, including the isolated site by the empty word.

## 4. One junction supplies every higher odd degree

Choose a degree-three vertex $i$ with neighbours $j,l,h$ and positive couplings $A,B,C$ on those edges. Its redraw contains three linear terms and a cubic coefficient

$$
\frac{g(A+B)-g(A-B)}4,\qquad
g(u)=\tanh(u+C)-\tanh(u-C)
=\frac{2\sinh(2C)}{\cosh(2u)+\cosh(2C)}.
$$

This coefficient is strictly negative because $|A+B|>|A-B|$. At equal couplings and $v=\tanh A$ it is $-2v^3/(1+3v^2)$, as in [Fork.response](../../collection/Inside-Branches/Fork.lean).

Suppose all odd terms through degree $k$ are known and $k+2\le N-1$. Pick any $k-1$ sites $D$ outside $i$ and its neighbours. There are enough since $k-1\le N-4$. The redraw

```math
P_i\chi_{D\cup\{i\}}=\chi_D P_i\sigma_i
```

has exactly one term of size $k+2$, the product on $`D\cup\{j,l,h\}`$ with the nonzero coefficient just computed. The other terms have size $k$. Subtract them. Section 3 moves this new character to every set of that size. Induction gives every odd proper set. Counting the odd subsets and deleting the full set when odd completes the proof.

A long unbranched arm therefore has a different role depending on what it connects to. A single junction anywhere in the connected component creates high-order products, and repeated legal updates can make them visible all the way out at a leaf.

## 5. What the dimension costs a predictor

Let $\mathcal B$ be the family of sets indexing the basis above, $D=|\mathcal B|$. Storing the $D$ numbers $\mathbb E_\nu\chi_A$ suffices. After an update, each new number is the previous expectation of $P_i\chi_A$, a known linear combination of basis functions. Two starting laws are indistinguishable by all allowed root schedules exactly when these $D$ numbers agree. This is an instance of the observable-space question in systems with arbitrary switching, related to [Petreczky's realization theory](https://www.numdam.org/item/10.1051/cocv/2010015.pdf#page=7). The proof here deals directly with this finite family of measurements.

The numbers vary independently on an open set. For $\sum_{A\in\mathcal B}|u_A|<1$ use the strictly positive law

$$
\nu_u(\sigma)=2^{-N}\left(1+\sum_{A\in\mathcal B}u_A\chi_A(\sigma)\right).
$$

Orthonormality gives the specified moments $u_A$. If a single summary prepared **before the schedule is chosen** can predict every such output exactly, it must distinguish every pair of these laws.

* For summaries made of expectations of fixed features this requires at least $D$ real coordinates, by linear rank, even if the decoder is nonlinear.
* More generally any continuous encoding in $\mathbb R^d$ requires $d\ge D$. Otherwise restrict to the displayed open set and pad the encoding with zeros to $\mathbb R^D$. This is a continuous injection whose image has empty interior, contradicting [invariance of domain](https://www.math.unipd.it/~barilari/notesv25.pdf#page=24). No regularity of the decoder is required.
* For an odd graph size $N>1$ the two distributions $2^{-N}(1\pm c\chi_V)$, $`0<c<1`$, are an explicit blind pair. They agree on every prediction in this problem. Global spin-flip-even terms are invisible at every size.

An unrestricted discontinuous real coding, a predictor told the one schedule in advance, a restricted family of initial laws, approximate forecasts and the cost of sampling an unknown ensemble are different questions. Exact rank does not by itself show that high moments make a measurable contribution at fixed noise. In particular the proof divides by coefficients that can be arbitrarily small.

## 6. Wider scope and limitations

**Any branching tree.** A useful extension of the degree step works when a vertex $i$ has at least three neighbours in distinct branches of a tree, even if its degree exceeds three. Choose $T$ of size $k+2$ omitting $i$ and containing three such neighbours. Write $m_T=E_T\sigma_i$.

The conditional mean $m_T$ is nonlinear in the spins on $T$. To see this, fix the values on $T$ except for the three selected neighbours. Deleting $i$ separates the branches. Summing the unobserved spins gives a product of branch weights conditional on $\sigma_i$. In a selected branch its pinned neighbour separates $i$ from every other vertex in that branch, so only the direct bond contributes to the odds of $\sigma_i$. Thus the dependence on those three remaining signs is

$$
\tanh(F+A\sigma_j+B\sigma_l+C\sigma_h)
$$

for a finite residual field $F$. At a fixed value of $\sigma_h$ the mixed difference in the other two signs vanishes exactly when $F+C\sigma_h=0$. This follows by the same $g$ identity as in section 4, with $B$ as the differenced coupling. Both values of $\sigma_h$ cannot give zero. Hence $m_T$ has a nonzero Walsh coefficient on some $U\subseteq T$ of odd size at least three. Oddness here refers to reversing all of $T$.

Set $D_0=T\setminus U$. The character $`\chi_{D_0\cup\{i\}}`$ has odd size at most $k$, so is known. Project onto $T$ to obtain $\chi_{D_0}m_T$. Its coefficient at $\chi_T$ is precisely the nonzero coefficient at $U$ in $m_T$. All other terms are lower odd degrees. This supplies the induction step for the tree. Independent sign changes of site variables also handle nonzero signed couplings on trees and any other graph whose edge signs can all be made positive that way.

**Generic branching graphs.** In any connected graph with some degree at least three, keep three edges incident to one vertex and extend that forest to a spanning tree by adding edges that join distinct components. Set all non-tree couplings temporarily to zero. The tree result shows that for each root a finite collection of $D$ words gives a nonzero $D\times D$ determinant in the odd proper basis. Each entry is a rational function of $R_{ij}=\exp(2J_{ij})>0$, because a redraw's odds are $\prod_{j\sim i}R_{ij}^{\sigma_j}$. All denominators are nonzero in this domain. The numerator of this determinant is therefore a nonzero polynomial, since it is nonzero at the tree instance. Off its zero set the same words certify full rank. Taking the product of the finitely many root determinants works for all roots at once. This gives the same result for generic independent edge parameters, including signed couplings. This argument alone leaves open exceptional parameter choices and families with tied couplings on higher-degree graphs outside the earlier proofs.

**Disconnected graphs.** A root only sees its connected component since every outside operator fixes functions of that component. For a request covering every site, add the component ranks. Their nonempty Walsh supports are disjoint. Delete zero bonds before determining the components. The proof assumes finite couplings and zero field. It gives no automatic conclusion for a frozen configuration, a nonzero field or a single averaged clock that hides the site schedule.

### Every common comparator value on every branching graph

There is a stronger conclusion for the tied couplings of this project. **Let every edge of a connected simple graph use $\tanh J=v=2mn/(m^2+n^2)$ for any two distinct positive integers $m,n$. As soon as any vertex has at least three neighbours, the entire odd proper basis is necessary and sufficient.** No restriction on higher degrees, cycles or choice of root remains. This applies the common [comparison parameter](../Inside-Comparison/Control.md) to the stated heat-bath rule. The rule itself remains an input.

As in section 4, suppose we already have all odd characters through size $k$, where $k$ is odd and $k+2\le N-1$. Choose a vertex $i$ with at least three neighbours and let $U$ consist of any three of them. Take any $T$ of size $k+2$ containing $U$ and excluding $i$. For $j\notin T$ write

$$
m_j(\sigma_T;v)=\mathbb E_{\mu_v}[\sigma_j\mid\sigma_T],
\qquad c_j(v)=[\chi_U]m_j(\cdot;v),
$$

where brackets extract the uniform Walsh coefficient on the pinned signs. It suffices to prove $c_i(v)\ne0$. Indeed, $D_0=T\setminus U$ has size $k-1$, and $`E_T\chi_{D_0\cup\{i\}}=\chi_{D_0}m_i`$ has coefficient $c_i(v)$ at $\chi_T$. Subtract all the lower terms and use section 3.

**First compute the leading coefficient at zero coupling.** Put $H_j=\sum_{l\sim j}\sigma_l$. The conditional mean given every other spin is

```math
\tanh(H_j\mathrm{atanh}\,v)
=vH_j+\tfrac13v^3(H_j-H_j^3)+O(v^5).
```

Average this identity conditional on $T$ and extract $\chi_U$. The pinned part of $H_j$ is linear and the free part contributes the neighbouring $c_l$. With $A$ the adjacency matrix of the induced graph on $V\setminus T$, these equations give

$$
(I-vA)c=v^3 d+O(v^4),\qquad
d_j=\tfrac13[\chi_U]\mathbb E_{\mu_0}[H_j-H_j^3\mid\sigma_T].
$$

There are finitely many spins and every conditional probability is analytic near zero. The coefficient multiplying $v^3$ can therefore be evaluated at zero with an $O(v^4)$ error. At vertex $i$ the six permutations of the three selected neighbours in $H_i^3$ each contribute one to the specified coefficient. Every other term misses a selected neighbour, and the free spins are independent fair signs at zero coupling. Hence $d_i=-2$. Inverting $I-vA$ near zero gives $c_i(v)=-2v^3+O(v^4)$.

**Next keep track of the integers.** Factor the Gibbs weight over edges using $\exp(J\sigma_j\sigma_l)=\cosh J(1+v\sigma_j\sigma_l)$. Average the product of the parenthesized factors over uniform free spins, keeping the signs in $T$ fixed. Call the resulting function $D$. Do the same with an extra factor $\sigma_i$ to obtain $B$. The common factors cancel, giving $D m_i=B$. Both $D$ and $B$ have Walsh coefficients in $\mathbb Z[v]$. Every expanded monomial containing an odd power of a free spin averages to zero, and every surviving monomial contributes one copy of a Walsh character times an integer power of $v$.

Multiplication by $D$ in the Walsh basis on $T$ thus has a matrix with entries in $\mathbb Z[v]$, since multiplying two characters takes the symmetric difference of their sets. At zero it is the identity. For $`0<v<1`$ it is invertible since $D$ is pointwise positive. Let $L(v)$ be its determinant. Cramer's rule and the leading coefficient above give

$$
c_i(v)=\frac{v^3 P(v)}{L(v)},\qquad
P\in\mathbb Z[v],\qquad P(0)=-2,\qquad L(0)=1.
$$

A positive rational zero $p/q$ of $P$ in lowest terms must have $p$ dividing two. Multiply the equation $P(p/q)=0$ by $q^{\deg P}$ and reduce modulo $p$.

Finally cancel any common factor of $m,n$ before computing $v$. Now $\gcd(mn,m^2+n^2)=1$. If both are odd the reduced numerator is $mn\ge3$. If their parities differ it is $2mn\ge4$. In either case the required cancellation is impossible. This proves the induction step for every comparator value. More generally it works for any rational $`0<v<1`$ whose reduced numerator exceeds two. For each fixed graph the same proof leaves at most finitely many exceptional common real $v$ in that interval, since only finitely many nonzero polynomials are used.

The expansion near zero finds an exact integer coefficient. The final conclusion holds at the specified finite coupling, with no small-coupling approximation. The proof shows nonvanishing. It gives no practical lower bound on the size of the response.

## 7. Reproduce the finite certificates

Run **python -B rank.py** with Python 3.9 or later and the standard library. The [script](../../collection/Inside-Branches/rank.py) starts with a single root. It computes local Walsh coefficients from every neighbour configuration, without using the sign or movement lemmas. It closes the basis under $P_i-I$, equivalent to closing under $P_i$, by incremental elimination. The arithmetic uses the prime $`1\,000\,003`$ and checks that denominators are invertible. All chosen edge odds are integers, with $R=3$ corresponding to $\tanh J=1/2$.

Each independent row modulo this prime certifies a real rank lower bound. Indeed the modular word matrix is the reduction of the rational one. A nonzero minor survives reduction only if the original minor was nonzero. The script also records a sufficient word length. A row created at length $l$ is a linear combination of words of length at most $l$ because elimination uses only rows of that length or shorter. A deficient modular rank alone would not certify an upper bound.

| Network | Sites | Root rank | Sufficient length in this check |
|---|---:|---:|---:|
| Path | 8 | 8 | 7 |
| Cycle with unequal couplings | 8 | 8 | 4 |
| Three-arm star, leaf root | 4 | 8 | 4 |
| One junction with one long arm, distant root | 8 | 128 | 29 |
| Three arms with degree-two inserts | 7 | 63 | 9 |
| Two junctions with two inserts | 8 | 128 | 14 |
| Three-junction caterpillar | 8 | 128 | 8 |
| Complete bipartite graph $K_{3,3}$ | 6 | 32 | 4 |
| Cube | 8 | 128 | 6 |
| Seven-arm star | 8 | 128 | 6 |
| Complete graph $K_5$ | 5 | 15 | 3 |

The [full output](../../collection/Inside-Branches/rank.txt) includes the profile by degree and additional cases. The $K_5$ entry certifies its particular equal-coupling instance $v=1/2$ even though its numerator is too small for the rational argument. The comparator theorem is proved analytically above. The finite ranks are additional checks on the explicitly addressed dynamics. No experimental measurements or priority claim are involved.
