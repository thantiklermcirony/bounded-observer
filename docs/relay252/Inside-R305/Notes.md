[Reading edition](../README.md) · [R305 overview](../R305.md) · [Original source](../../../papers/relay-2026-12-28/Inside-R305/Notes.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R305/index.html)

# How far can the reader compress the notes?

Daniel John Murray · R305 · 27 December 2026 UTC

[Guide](README.md) · [Calculation](../../../papers/relay-2026-12-28/Inside-R305/notes.py) · [Results](../../../papers/relay-2026-12-28/Inside-R305/notes.txt)

Consider a reader who counts the first few pieces in one specified basis, then measures the rest together by the pretty good measurement. **Keeping only the guessed label preserves the chance that this guess is right.** Can a reader with that many final messages keep all the information too?

For a large random basis the answer depends on how many pieces were counted first. With one counted qubit, the loss tends to zero. With two, even the best compression into one message per possible start loses **0.28704 bits**. With three, it loses **0.44568 bits**. These are asymptotic costs of compressing a specified measurement record. They do not limit a reader who changes the physical measurement.

## 1. Three numbers to distinguish

Let $K=md$. The start $X$ is uniform on $K$ labels encoded in a known orthonormal basis, the columns of a unitary. Here $m$ counts prefix outcomes, equal to $2^q$ for $q$ counted qubits. Until the prefix note is fixed, no operation touches the retained block. A counted prefix has $m$ possible outcomes $j$. The retained block has dimension $d$. Let $V_j$ be the $d$ rows for prefix $j$ and $P_j=V_j^\dagger V_j$. The $P_j$ are orthogonal projections summing to identity. Given $j$, use the effects $V_j|i\rangle\langle i|V_j^\dagger$ to report a label $i$. Thus

```math
 \Pr(X=x,J=j,I=i)=\frac{|(P_j)_{ix}|^2}{K},
 \quad r_{ji}=(P_j)_{ii},
 \quad\Pr(J=j,I=i)=r_{ji}/K .
```

The proposed guess $I$ is uniform. A report with $B$ possible messages is any classical processing of $(J,I)$. The recipient has no uncounted side information. Its storage is $\lceil\log_2 B\rceil$ binary cells in a fixed-length realization. This cost differs from both the mutual information in the report and the storage used while making it.

### Exact guessing

The prescribed guess succeeds with probability $\sum_{ji}r_{ji}^2/K$. If only the score matters, a reader can sometimes do better by changing the guess. With $B$ messages the exact best success is

```math
\frac1K\max_{\substack{S\subseteq\{1,\ldots,K\}\\1\le |S|\le B}}
 \sum_{ji}\max_{x\in S}|(P_j)_{ix}|^2 .
```

Choose a best deterministic guess for each message. Its range is some $S$, and each record can be sent to its best member of $S$. Thus preserving the unconstrained best score requires a set meeting every positive record's maximizing set. Reproducing the actual guess $I$ always requires $K$ messages. For fixed $m$ and large $K$ in a complex Haar basis, with probability tending to one, $i$ uniquely maximizes every row. Then $K$ is also necessary for the score. Section 4 gives the concentration used here.

### Exact information

The least number of messages retaining full mutual information is the number of **distinct posterior distributions** of $X$ on positive records. Indeed the loss is the average relative entropy from the old posterior to the new one. It vanishes exactly when only identical posteriors share messages. Randomizing the report cannot circumvent this. For constrained maximization it suffices to search deterministic partitions, since drawing an independent random deterministic rule and revealing its identity can only improve information.

For $d\ge2$, a Haar basis almost surely requires all $mK$ messages. Two records with different guesses generically have different posteriors. To see the polynomial inequality is nontrivial, allocate the two respective coordinates to their respective projection ranges, possible even in one range since $d\ge2$. The two posteriors are then distinct point masses. For the same guess in two ranges the posterior at that coordinate is $r_{ji}$, generically unequal by a rotation between the ranges. Clear denominators and exclude the finitely many analytic zero sets, including zero marginals. For $d=1$ the guess adds no information given the prefix. The $m=K$ row distributions are generically distinct, by testing the identity unitary.

### Causal storage

Suppose the reader counts the prefix first, can keep only a classical note across that boundary, and must reproduce the specified conditional law of $I$ for each $x,j$. No extra copy of the prefix or phase reference carrying its value is supplied. For $d\ge2$ the reader almost surely needs all $m$ note values at the boundary, even allowing a random note and a general measurement on the retained block.

Indeed write $u_i=V_j|i\rangle$ at a fixed $j$. Let $F_i$ be the effective measurement after averaging the possible notes conditional on $j$. Matching the conditional probability of $i$ on input $i$ gives

```math
\langle u_i,F_i u_i\rangle=\|u_i\|^4,\qquad
\mathrm{Tr}\, F_i\ge\|u_i\|^2.
```

Both sides of the trace inequality sum to $d$, so equality holds throughout. Positivity forces $F_i=u_i u_i^\dagger$. Each measurement mixed into this one must have its $`i`$th effect supported on that same line. Across any two different prefixes, the corresponding two lines for each $i$ are almost surely nonparallel, since the two blocks of a Haar column have independent uniform directions. A shared note would therefore have all effects zero. This is impossible.

Likewise after any earlier $s$ binary counts all $2^s$ notes are needed. A shared note followed by the same remaining prefix would violate the boundary requirement. Every continuation has positive probability for each label almost surely. Storing the counts attains this cost. Erasing their names after using them is a separate physical operation. The argument assumes the fixed order and classical storage during counting. It does not exclude another reader with the same average score and a different conditional law.

## 2. The sharp large-size cost of keeping only $K$ messages

Use natural logarithms from here on. Let $m\ge2$ be fixed, $K=md\to\infty$, and the basis be complex Haar. All asymptotics are in probability. Define

$$
 a=1/m,\quad b=1-a,\quad h(a)=-a\ln a-b\ln b,\qquad
 g(x)=\int_0^\infty e^{-xt}\left(\frac1t-\frac1{e^t-1}\right)dt .
$$

For integers $s\ge1$, $g(s)=H_s-\gamma-\ln s$ with harmonic number $H_s$ and Euler constant $\gamma$. Let $`I_B^*`$ be the highest mutual information possible after processing these records into at most $B$ messages. The partition may depend on the known basis.

```math
\begin{aligned}
I(X;J,I)&=a\ln K-h(a)+b\,g(1)+o(1),\\
I_K^*&=I(X;I)+o(1)=a\ln K-h(a)+b\,g(m-1)+o(1).
\end{aligned}
```

In particular the loss in bits is $b[1-H_{m-1}+\ln(m-1)]/\ln 2+o(1)$. This is an additive result. Retaining just the guess always keeps the leading term here. Two other consequences are

* For $m\ge3$, retaining the full information up to $o(1)$ requires and suffices to have $mK-o(K)$ messages, allowing more if available. For $m=2$ the corresponding requirement is $K-o(K)$.
* More generally $`I_B^*=a\ln\min(B,K)+O_m(1)`$ uniformly in the budget. Thus a reader with $B=K^\beta$ for $0<\beta<1$ retains asymptotically the fraction $\beta$ of the full information.

The [finite example](../../../papers/relay-2026-12-28/Inside-R305/notes.txt) with four labels shows why the asymptotic statement is needed. The best four-message rule gives about 0.3883 bits, keeping the guess gives 0.3594, and all eight records give 0.4109.

## 3. A bound on combining records

We first give the argument, then justify uniformity in Section 4. For a cluster of $t$ distinct records, write $n_i$ for the number using guess $i$. For any fixed bound $t\le T$, simultaneously for every such cluster,

```math
\begin{aligned}
 \Pr(\text{cluster})&=\frac{t}{mK}(1+o(1/\ln K)),\\
 \ln K-H(X\mid\text{cluster})
 &\le a\ln K-h(a)-aH((n_i/t)_i)+b\,g(bt)+o(1).
\end{aligned}
```

The posterior has sharp entries of total mass $a+o(1/\ln K)$ on the mentioned guesses. The remaining mass $b+o(1/\ln K)$ spreads over the other coordinates. The entropy of those coordinates is controlled by the rank and eigenvalues of a sum of projected vectors.

Here is the scalar inequality behind the bound. For positive weights $\lambda_j$ summing to one and independent unit-mean exponentials $Z_j$ put $Y=\sum_j\lambda_j Z_j$. If $\lambda_j\le1/x$, then

```math
\mathbb E(Y\ln Y)
=\int_0^\infty \frac{\prod_j(1+u\lambda_j)^{-1}-e^{-u}}{u^2}\,du
\le g(x).
```

For the identity integrate the nonnegative remainder of $e^{-uy}$ above its tangent at $y=1$, divided by $u^2$. The integral is $y\ln y-y+1$ by differentiating twice. The inequality follows by concavity of $\ln(1+u\lambda)$ above the chord from zero to $1/x$. The product is bounded by $(1+u/x)^{-x}$. Integration by parts and the substitution $t=\ln(1+u/x)$ in the resulting second term give $g(x)$. Keep a common positive lower cutoff before subtracting the two improper terms. After rescaling, the ratio of the lower cutoffs tends to one, so the logarithmic mismatch vanishes. Equality holds for $x$ equal nonzero weights when $x$ is an integer, also giving the harmonic-number formula by integration of the gamma density.

The function $g$ decreases strictly, and $xg(x)$ is increasing and concave. Indeed the bracket $f(t)$ in its definition decreases from $1/2$ to zero, as $f'(t)=-1/t^2+1/(4\sinh^2(t/2))<0$. Integration by parts gives $`xg(x)=1/2+\int_0^\infty e^{-xt}f'(t)\,dt`$.

For any partition into at most $K$ clusters, split large clusters into pieces of size at most $T$. This can only increase information. The resulting number $B'$ is at most $K+mK/T$. Drop the nonpositive guess-entropy term and use concavity to get

```math
 \frac{1}{mK}\sum_{\text{pieces}}t\,g(bt)
 \le g(bmK/B')\le g\left(\frac{m-1}{1+m/T}\right).
```

Take $K$ to infinity at fixed $T$, then $T$ to infinity. This gives the upper bound. For the matching rule, merge exactly the $m$ records sharing $i$. The guess entropy is zero and, as verified below, the diffuse part has $m-1$ asymptotically equal weights. For unmerged records its single weight gives $g(1)$ directly.

For $m\ge3$ each merged pair loses a positive amount per unit of pair probability since $`g(2b)<g(1)`$. Splitting clusters into disjoint pairs and leftover singletons gives at least $(mK-B)/2$ pairs if $B\le mK$. For $m=2$ a pair mentioning different guesses loses at least $a\ln 2+o(1)$ per unit of pair probability. Select one record for each guess and pair these selected records within clusters, giving at least $(K-B)/2$ such pairs if $`B<K`$. Conversely merging $o(K)$ disjoint pairs of original records, or of the $K$ guess reports for $m=2$, costs $o(1)$ since a pair loses at most $\ln 2$ times its probability.

For the general leading term, condition on the event $X=I$, of probability $a+o(1/\ln K)$. On failure even the full record has only $O_m(1)$ conditional information by the single-record diffuse entropy estimate. On success any report has at most $\ln B$ nats. Revealing this event costs at most $\ln 2$. In the other direction, sort the $K$ guesses into $\min(B,K)$ nearly equal bins. When $X=I$ the report gives the bin of $X$ exactly. Its conditional entropy given success is at least $\ln\min(B,K)-O_m(1)$ by near-uniformity of the successful guesses. Hiding the success indicator costs at most $\ln 2$.

## 4. Uniformity over reports chosen after seeing the basis

For each prefix $j$, all entries of $P_j-aI$ are $O(K^{-1/4})$ with probability tending to one. For any fixed unit vector the quadratic form of $P_j$ is a ratio of the sum of $d$ unit-mean exponentials to the sum of $K$ including those $d$. This follows by normalizing a complex Gaussian vector. The centered $`2p`$th moment of each sample mean is $O_p(K^{-p})$ for fixed integer $p$, by expanding and omitting terms with singleton indices. Markov's inequality with arbitrarily large fixed $p$, followed by polarization on coordinate pairs, gives the simultaneous bound. In particular the proposed guesses are all uniquely most likely.

For a cluster let $F$ be the coordinate set of its distinct guesses. Its posterior is the diagonal of the trace-one matrix

$$
 \frac{\sum_{(j,i)\text{ in cluster}}P_j|i\rangle\langle i|P_j}
 {\sum_{(j,i)\text{ in cluster}}r_{ji}}.
$$

The mass at each $i\in F$ is $a n_i/t+O_T(K^{-1/4})$. Off $F$ normalize the remaining matrix to trace one. Its rank is at most $t$. Its largest eigenvalue is at most $1/(bt)+O_T(K^{-1/4})$. Indeed the Gram matrix of the unnormalized vectors $P_j|i\rangle$ before restriction is $aI_t+O_T(K^{-1/4})$ by orthogonality between prefixes and the entry bound within each. Restriction only decreases this Gram matrix, whose remaining trace is $abt+O_T(K^{-1/4})$. When all $m$ records for a single guess are used, the restricted Gram matrix is exactly $\mathrm{diag}(r)-rr^\top$, where $r$ lists its $m$ prefix weights. Since $r\to a\mathbf 1$, the normalized nonzero eigenvalues tend to $1/(m-1)$.

It remains to evaluate the diagonal entropy in the $n=K-|F|$ remaining coordinates. For a fixed cluster the Haar law is invariant under conjugation by any unitary there fixing $F$ pointwise. Thus conditional on its eigenvalues the normalized restricted matrix has uniform orientation. This argument conditions only on invariant data for that cluster. Apply the simultaneous entry bound separately.

For clarity, with eigenvalues $\lambda_j$ of rank at most $T$, a uniform frame is obtained from an $n$ by $t$ matrix $G$ of independent standard complex Gaussians divided by $\sqrt n$, by multiplying on the right by $(G^\dagger G)^{-1/2}$. The Gram matrix differs from identity by $O_T(n^{-1/4})$ except with probability smaller than any fixed inverse power, by the same high-moment argument. Orthogonalizing alters the diagonal law of $G\mathrm{diag}(\lambda)G^\dagger$ by $O_T(n^{-1/4})$ in summed absolute error, by Cauchy–Schwarz on the columns. Before orthogonalizing, the diagonal entries are independent copies of $Y/n$ from Section 3. Their sum and the empirical mean of $Y\ln Y$ differ from their expectations by $O_T(n^{-1/4})$ with the same tail guarantee, uniformly in the fixed weights. All moments needed are bounded since $Y$ is a convex combination of at most $T$ exponentials.

After normalizing, the entropy is therefore $\ln n-\mathbb E(Y\ln Y)+o(1)$. An absolute change of order $n^{-1/4}$ in total variation costs only $O(n^{-1/4}\ln n)$ in entropy, by coupling the common mass. The failure probabilities cover a union bound over $O_{m,T}(K^T)$ candidate clusters. Applying Section 3 to the eigenvalue cap and combining the two parts of the posterior proves the stated uniform bound. No independence between different clusters was needed.

## 5. Erase notes before using them

There is a sharper operational distinction. Count the same fixed prefix, but retain only $R$ classical values about it, $1\le R\le m$. Leave the retained block untouched while compressing this note. Then allow **any** measurement of the retained block chosen using that note. Count all surviving classical outputs together against a final budget $B$. With fixed $m,R$ in the same Haar limit,

```math
\begin{aligned}
 \max\Pr(\text{right label})&=R/m^2+o(1) \quad (B\ge K),\\
 \max I(X;\text{final report})&=(R/m^2)\ln\min(B,K)+o(\ln K).
\end{aligned}
```

In particular, forgetting one binary prefix outcome before the final measurement can halve the leading information. Forgetting it afterwards can cost vanishing information. The upper bounds allow unlimited earlier storage. The matching rule for binary counts uses only $R$ classical values at every stage.

**Lower bounds.** Number prefixes from zero. Keep their residue modulo $R$, updating the note by $z\mapsto(2z+x)\bmod R$ as each binary count $x$ arrives. Use the pretty good measurement for the selected prefix with index equal to that residue. The cases $`0\le j<R`$ alone give success $R/m^2+o(1)$ by the uniform entry estimate. If necessary send just the bin of this guess in a balanced partition into $\min(B,K)$ bins. The true bin has entropy at least $\ln\min(B,K)-\ln 2$, and its uncertainty given the report is at most $\ln 2$ plus the label error probability times $\ln\min(B,K)$, by revealing the bin error indicator. This is a logical memory count. A reversible implementation must account separately for overwritten values and measurement apparatus.

**Upper bounds.** It suffices to partition the prefixes deterministically, by the independent random rule argument. Refine the chosen measurements to rank-one effects, giving the final processing every possible advantage. At a note pooling $g$ prefixes in a group $G$, an outcome in a unit direction $v$ induces the posterior

$$
 p_x=\frac1g\sum_{j\in G}|\langle v|V_j|x\rangle|^2 .
$$

With probability tending to one, simultaneously for all such choices, the $s=\lfloor K/(\ln K)^4\rfloor$ largest entries sum to at most $(a+o(1))/g$. Thus the probability of a right guess, averaged with group weights $g/m$, is at most $R/m^2+o(1)$.

To see the information bound let $A$ be the event that the true label is among those $s$ entries for the refined outcome. Reveal this one extra bit. Its probability is at most $R/m^2+o(1)$ and on that event at most $\ln\min(B,K)$ nats are available in the final report. On the complement each normalized posterior entry is bounded by $1/[s(1-p_A)]$, with $p_A$ the top mass for that outcome. Here $1-p_A$ is bounded below by a positive constant. Even the entire refined outcome therefore gives at most $\ln(K/s)+O(1)=o(\ln K)$ conditional information on the complement.

**Uniform top-mass estimate.** For each set of $s$ labels concatenate their $d$-row blocks horizontally over all $m$ prefixes. The squared operator norm of this $d$ by $ms$ matrix bounds the numerator summed over that label set, also when prefixes are omitted. For a fixed set, generate the $s$ Haar columns as $Z(Z^\dagger Z)^{-1/2}$ for a $K$ by $s$ matrix of independent standard complex Gaussians divided by $\sqrt K$. Before orthogonalization the horizontal array $L$ is just a rearrangement of independent entries. With $\delta=1/\ln K$, both $Z^\dagger Z-I$ and $L^\dagger L-aI$ have norm at most $2\delta$ except with probability $\exp(O(ms)-\Omega_m(K\delta^2))$. Indeed on any fixed unit vector each squared length times $K$ is a sum of $K$ or $d$ independent exponentials. The exponential moment $(1-t)^{-1}$ gives this tail by Markov's inequality with $t$ of order $\pm\delta$. Take a $1/4$-net of at most $9^{2ms}$ points by packing balls. The maximum absolute quadratic form on the net controls the norm within a factor two by approximation of an extremizing unit vector. A union over at most $K^s$ sets still has vanishing failure probability. Orthogonalizing right-multiplies the horizontal array by identical inverse square-root blocks, so its squared norm is at most $(a+2\delta)/(1-2\delta)$ as required.
