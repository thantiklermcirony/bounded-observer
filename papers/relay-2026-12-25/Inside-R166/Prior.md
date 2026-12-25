# What one shared reference can tell us about every interaction

**Daniel John Murray · The Bounded Observer · R165 · Local mathematical draft**

This copy includes the R165 mathematical argument for use in R166. Its navigation is adapted for this archive. The R165 tests and Lean reports belong to its own distribution.

[Return to R166](README.md) · [New sign test](Orientation.md) · [The previous two-profile experiment](https://github.com/thantiklermcirony/bounded-observer/blob/d6339a17acb6340407608318b5cdc2bb75fcf060/papers/relay-2026-12-25/Inside-R164/Profiles.md)

An observer can move a common field and a field with a gradient. Can that observer find which parts of the system interact without setting any individual spin to a chosen state? What will disappear if the only comparison discards the phase?

**Under the access assumptions below the loss is exactly one sign per connected group containing an even-site term, plus an overall energy zero.** The ideal observations identify every nonzero Pauli string and the absolute value of every coefficient. They identify every odd-site coefficient with its sign. All even-site coefficients in a connected group have determined relative signs. Flipping them all together is invisible. No other ambiguity survives.

The results use the same two profiles as R164, but change the preparation and measurement resources. One fixed, entangled, full trace preparation replaces all the independently chosen product preparations. Neither resource has been derived from the other. The exact theorem does not assert practical efficiency or universal quantum dynamics.

## 1. Data

Take a specified full register of $n\ge1$ labelled qubits of dimension $D=2^n$, a time-independent Hermitian $K$ and calibrated additive settings

$$
K,\qquad K+F,\qquad K+R,\qquad
F=\sum_{j=1}^n X_j,\quad R=\sum_{j=1}^n j Z_j.
$$

Here $X,Y,Z$ are the usual Pauli matrices in known frames. Write $\tau=\mathrm{Tr}/D$. A switched history of total duration $T$ gives active propagator $U$ with sign convention $e^{-itH}$. Measure only

$$
p(U)=|\tau(e^{iTK}U)|^2.
$$

For example, use two identical pure copies of the maximally entangled state between register and reference. Drive one with the chosen history and the other at baseline for the same elapsed time. Compare by swap of the two entire copies, including references. The negative probability is $(1-p)/2$. Identical reference motion independent of the register factors out. There is no inverse evolution on either arm. This preparation requires full trace weights on the active space and a repeatable means of comparing the copies.

Expand $K=\sum_P k_P P$ in Pauli strings with real coefficients. The support of a string consists of its nonidentity sites. Connect sites belonging to the same nonzero term. The connected components are exactly the finest partition for which $K$ is a sum of group drifts, by independence of the Pauli basis. An even or odd term below means the parity of its support size. The scalar is always excluded.

## 2. Extracting trace words from moving comparisons

On the complex vector space $\mathcal V$ of all $D$-by-$`D`$ matrices use $\langle P,Q\rangle=\tau(P^\dagger Q)$. Pauli strings form an orthonormal basis. Write $L_H Q=[H,Q]$ and $`\mathrm{Tr}_{\mathcal V}`$ for the unnormalized trace on this $D^2$-dimensional space. Conjugation by any unitary $V$ has trace $`|\mathrm{Tr}\,V|^2`$, by diagonalizing $V$ and using matrix units. Thus $D^2p$ is an ordinary trace of conjugation on $\mathcal V$.

Insert pulses of $A_j=F$ or $R$ at ordered start times $`0<s_1<\cdots<s_m<T`$, each with independent small width $u_j$. Between pulses use baseline. In the interaction picture the factor of one pulse is

$$
e^{is_jK}e^{iu_j K}e^{-iu_j(K+A_j)}e^{-is_jK}.
$$

Differentiate the comparison once in every width at zero. The first derivative of the conjugation for a pulse is $-iL_{A_j(s_j)}$, where $A(s)=e^{isK}Ae^{-isK}$. Consequently

```math
D^2\partial_{u_1}\cdots\partial_{u_m}p\big|_{u=0}
=(-i)^m\mathrm{Tr}_{\mathcal V}
  \left(L_{A_m(s_m)}\cdots L_{A_1(s_1)}\right).
```

Knowing this function on the open ordered region determines it everywhere by real analyticity. This removes the order constraint on the arguments, including coincident arguments. Each start variable is independent. We therefore have traces of all words in the two indicated letters at any times and their separate derivatives. Only widths near zero and positive ordered starts are used to prove separation. Neither the letters nor matrix units below must be applied as physical gates.

**Cost convention.** A trace expression of length $b$ is a known linear combination of trace words with at most $b$ letters of these two types, with derivatives allowed. Polynomial expressions inside the trace cost their largest word length, adding lengths on multiplication. This counts the maximum number of inserted pulses in one path. Expansions, derivatives and analytic inference can cost much more in data and precision.

## 3. Access to one coefficient without an individually addressed input

The relation $[L_A,L_B]=L_{[A,B]}$ and

```math
\mathrm{ad}_R^{2r} F=4^r\sum_j j^{2r}X_j,\qquad 0\le r<n
```

give every $L_{X_j}$ by Vandermonde inversion, since the $j^2$ are distinct. Commuting with $L_R$ gives $L_{Y_j}$ and then a further local bracket gives $L_{Z_j}$. The lengths are at most $2n-1,2n,4n-1$. Using a common time $s$ throughout the polynomial gives the conjugated letters. Differentiating the whole expression at zero therefore gives $L_{i[K,a_j]}$ for any single-site Pauli $a_j$, within the same length. One can take the derivative by summing the corresponding separate start derivatives in Section 2.

### Matrix units between strings of the same support

Locally let $\Pi$ project on the traceless span. For Pauli letters $a,b$ the identity

$$
L_a L_b=4(\delta_{ab}\Pi-|b\rangle\langle a|),\qquad
\Pi=(L_X^2+L_Y^2+L_Z^2)/8
$$

follows by acting on $I,X,Y,Z$. Thus all matrix units on the three traceless letters and the identity-letter projector $1-\Pi$ are known polynomials in the local letters. Tensoring these choices, equivalently multiplying lifts acting at distinct sites, gives $|P\rangle\langle Q|$ whenever $P,Q$ have the **same** support. Each costs at most $8n^2$. This is the point where relative calibration replaces the ability to choose individual preparations.

### Edges between support spaces

For a target nonscalar string $P$, choose an occupied site and a local Pauli $a$ that anticommutes with its letter. In $i[K,a]$ the target contributes $\pm2k_P B$, with $B$ a known Pauli string of the same support. No other string contributes to this coefficient, since right multiplication by $a$ is invertible. Write $H=L_{i[K,a]}$.

For an input string $Q$ anticommuting with $B$, let $Q'$ be the Pauli string proportional to $BQ$, ignoring its phase. Then

$$
\langle Q',H Q\rangle=\pm 4i k_P.
$$

The sign is calculated by ordinary Pauli multiplication. No other term can enter this matrix element because multiplication by $Q$ is also invertible. Regard this element as an edge from the support of $Q$ to the support of $Q'$. Its reverse is given by the conjugate entry since $H$ is self-adjoint.

## 4. Why only one sign per group remains

A single matrix element between different supports has not been measured. A product around a **closed walk of supports** has. For successive edges $`(Q_r,Q'_r,H_r)`$ insert $`E_r=|Q_{r+1}\rangle\langle Q'_r|`$ between steps with cyclic indexing. Each connector is available because the supports match. Then

```math
\mathrm{Tr}_{\mathcal V}(E_m H_m\cdots E_1 H_1)
=\prod_{r=1}^m\langle Q'_r,H_r Q_r\rangle .
```

One edge followed by its reverse reads $16k_P^2$. Thus all absolute coefficients, including exact zeros, are determined. This already identifies directly shared terms as well as the finest independent groups.

Now write $N$ for the full set of sites, and $`N_j=N\setminus\{j\}`$. There is a short way to route the required products using just these supports.

* **An odd term gives its sign.** Use an input with full support whose letters differ from $B$ at every site occupied by $B$. The number of differences is odd. The output has full support, so this edge is a closed walk of length one. Divide by its known factor $\pm 4i$.
* **An even term on $T$ connects $N$ to every $N_j$ with $j\in T$.** Use full input support, agree with $B$ at $j$ and differ at all other occupied sites of $B$. The number of differences is odd and precisely site $j$ disappears.
* **An odd term on $T$ connects $N_j$ to $N_k$ whenever $j,k\in T$ are distinct.** Start with $j$ missing, match $B$ at $k$ and differ at the remaining $|T|-2$ sites of $T$. This odd number of differences makes the edge nonzero whenever the coefficient is nonzero. The output restores $j$ and removes $k$.

Two nonzero even terms touching the same site have a two-edge walk that reads the product of their coefficients up to a known factor. More generally if their sites are joined by a path using only odd terms, connect the two even edges through that path and return to $N$. All intervening odd coefficients are known and nonzero. Divide them out to determine the relative signs of the endpoints. For arbitrary even terms in one connected group, walk from one to the other in the site graph. Split the walk at every even term used on the way. Each consecutive pair of even terms is either incident or connected by odd terms. This recovers the relative sign throughout the group. No comparison involves division by an unknown zero.

A simple site path between the two endpoint sets has at most $n-1$ edges. Each of the needed closed walks therefore uses at most $n+1$ entries. With $b=8n^2+4n$, words of length at most $(n+1)b$ suffice. Absolute coefficients alone use at most $2b$. For a word of length $m$, starting the first pulse immediately just translates all start times together, which conjugates all letters by the same evolution and preserves the trace. A final baseline cancels. At most $2m-1$ holds, including baseline gaps, suffice. These are sufficient bounds with variable times, without a minimality claim.

### The remaining ambiguity is real

On one independent group take complex conjugation in the computational basis followed by a Pauli $Y$ on every site. This antiunitary $J$ negates every single-site Pauli and sends $i$ to $-i$. Thus applying it to the propagators keeps both profiles fixed as Hamiltonian additions and replaces the drift by $-JKJ^{-1}$. Its odd terms are unchanged, its even terms change sign. The trace of the relative propagator is conjugated, so its squared magnitude is unchanged. The scalar energy shift cancels independently.

Different groups have factorized propagators and normalized traces multiply. Apply the argument to the separate factors, choosing any subset of groups. No partial antiunitary on an entangled register is required. This proves sufficiency of the ambiguity as well as its necessity. If $c$ groups contain even terms there are exactly $2^c$ distinct scalar-free candidates.

## 5. Exactly which extra calibration removes the ambiguity?

Repeat the protocol with the baseline changed from $K$ to $K+C$ and the same two additive profiles relative to that new baseline. Assume $C$ is a *known fixed sum of even nonidentity Pauli strings* and can be switched on for the complete comparison in both arms. This is an additional physical resource.

**Necessary and sufficient for universal identification modulo a scalar.** The union of the supports of the known nonzero terms in $C$ must contain at least $n-1$ sites.

**Proof.** Write $c_P$ for the coefficient of $C$ on $P$. The two absolute-value tables give, whenever $c_P\ne0$,

$$
k_P=\frac{|k_P+c_P|^2-|k_P|^2-c_P^2}{2c_P}.
$$

Every such coefficient is now signed in both experiments. Consider any untagged nonzero even coefficient $k_Q$. Its support contains at least two sites. One of them must be touched by some tag $P$ with $c_P\ne0$. If $k_P\ne0$, the two-edge walk of Section 4 in the first experiment fixes the sign of $k_Q$. If $k_P=0$, use the second experiment where $k_P+c_P\ne0$ and the coefficient at $Q$ is unchanged. Exact cancellation in the second experiment leaves the first experiment available. Only one-edge and two-edge walks are needed.

Conversely if two sites are untouched, take $K$ to be one nonzero pair term on those sites. Its negative is indistinguishable in both experiments, since the two sites factor from all the tags. Thus the condition is necessary in this fixed even-tag class. For $n=1$ no even term is possible and no tag is needed.

If only pair terms can be used, the minimum number of nonzero Pauli strings in this single calibration is $\lceil(n-1)/2\rceil=\lfloor n/2\rfloor$. Disjoint pairs suffice. A single known numerical scale attached to the whole specified pattern is enough. In contrast, adding any number of extra one-body control profiles cannot by itself break spin reversal in the full trace experiment.

### A direct signed reading

For an untagged $Q$ and a tag $P$ meeting it, let the calibrated two-edge products be $b_0=k_P k_Q$ and $b_1=(k_P+c_P) k_Q$ after dividing out the known Pauli phases. Then

$$
k_Q=\frac{b_1-b_0}{c_P}.
$$

This avoids division by any unknown coefficient. Errors of at most $\eta$ in each *recovered product* change the answer by at most $2\eta/|c_P|$. The bound prices the sign extraction step alone. It supplies no guarantee about the precision needed to recover products from probabilities.

### Two spins and one finite comparison

Take $K_\pm=\pm(3/4)Z_1 Z_2$. Without an even tag every allowed history has exactly the same probability for these two hypotheses. Now add $C=(3/4)Z_1 Z_2$ to both arms. Compare the new baseline to the new baseline plus $F=X_1+X_2$ for time $\pi$.

The negative hypothesis has zero new baseline. Since $e^{-i\pi F}=I$, its return probability is one. The positive hypothesis has new baseline $B=(3/2)Z_1 Z_2$. It anticommutes with $F$ and commutes with $F^2$. On the two-dimensional kernel of $F$ the relative unitary is the identity. On the other two dimensions $F^2=4I$, so $(B+F)^2=(25/4)I$. There the relative unitary is $(-i B/(3/2))(-i(B+F)/(5/2))$. The trace of $BF$ on that block vanishes by anticommutation. The block's mean trace is $-3/5$. The whole normalized trace is $(1-3/5)/2=1/5$. The probability is **one twenty-fifth**.

Using swap, ideal negative-outcome rates are zero and $12/25$. If each of twelve independent trials has absolute error at most $1/100$ in this event probability, select the positive coupling at two or more negative outcomes. The worst false selection under the negative coupling is bounded by the upper tail from two in a binomial with twelve trials at $0.01$. The miss under the positive coupling is bounded by the lower tail through one at $0.47$. Both are below $0.7$ percent. This rule separates just these two models with the specified devices. The extra calibrated interaction is a material resource.

## 6. Finite settings versus finite precision

There is also a finite exact separation statement. With $m$ the word bound, take the common schedule of $m$ cycles of baseline, $F$ added, $R$ added. Allow the three durations in each cycle to vary independently. Setting unwanted durations to zero in the analytic closure embeds every ordered pulse experiment above. Distinguishable candidates therefore differ as analytic functions on this one schedule, even if all actual intervals must be positive. For the tagged case use the same schedule on both baselines with $m=2b$.

For a fixed $a$-dimensional real linear family of scalar-free drifts, $2a+1$ choices of the duration vector with a joint density on an open domain almost surely separate all distinguishable pairs simultaneously. For the full register $a=4^n-1$. Use both baseline probabilities per vector in the tagged experiment. This is an existence bound.

To see the simultaneous quantifier, fix a distinguishable parameter pair. At least one of the baseline differences is analytic and nonzero as a function, although it may vanish on the chosen draws. At each such zero some derivative in the duration variables of finite least order is nonzero. A derivative one order lower vanishes with nonzero gradient. On the subset of collisions having those derivative choices at every draw, these give one independent regular equation per draw, because their duration coordinates are disjoint. For $r$ draws of dimension $q$, that subset lies locally in manifolds of dimension $2a+rq-r$. There are countably many derivative choices and coordinate patches. If $r>2a$, projection onto the $rq$ duration variables has measure zero by local smoothness. Take the finite union over the possible separating baselines.

There is no uniform separation with finitely many noisy trials. For instance adding a coupling of arbitrarily small norm can join two groups and changes bounded-time propagators continuously. Large drifts can also mask bounded controls. This argument does not supply an efficient reconstruction, a gap between all inequivalent models, or a general number of shots. The known labels, calibrated gradient, trace weighting and the additional even reference when used all carry physical costs. One cannot infer that nature selects these interactions just because an ideal reader can identify them.
