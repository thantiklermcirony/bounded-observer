# Can one doorway reveal the size of a world?

**Bounded Observer R583 · Written derivations and finite checks**  
[Earlier energy-span problem](../Draft-R582/Transfer.md) · [Calculation](room.py) · [Numerical and integer checks](room.txt)

Repeatedly try to add a single excitation through one port. Count only uninterrupted runs in which every load succeeds. On an unknown tree with a nonzero exchange across every edge, the largest possible count is **exactly the number of qubits**. Even with loops and destructive interference it bounds the size under a stated interaction law. Yet two different interiors can give identical observations at both ends of every journey. A single observation inside can separate them perfectly.

We distinguish a connection that changes a phase from one that carries an excitation. We also distinguish knowing an event is impossible from failing to see it in a finite sample. Both distinctions affect what an observer can infer about the energy span used in R582.

## 1. Assumptions and exact observations

Use a finite system of $n$ qubits, a known port $b$, $R_i=|1\rangle_i\langle 0|$, $n_i=R_iR_i^\dagger$, $N=\sum_i n_i$. Set $\hbar=1$. Assume one fixed Hamiltonian

$$
 H=D(n_1,\ldots,n_n)+\sum_{i\ne j} g_{ji} R_j R_i^\dagger,
 \qquad g_{ji}=\overline{g_{ij}} .
$$

The diagonal function $D$ is real. The hopping graph has an edge precisely at a nonzero $g_{ji}$. Hopping strengths are independent of other occupations. All counterexamples below use at most two-site terms. No drawing, edge lengths, spatial dimension, number of sites or uniform coupling strength is supplied. This is a restricted Hamiltonian class. A law for making records alone does not imply it.

The reference is $\rho=e^{-\beta N}/Z$ for $0<\beta<\infty$. This state is stationary and has full rank. Whenever passivity is specified, it is [ordinary unitary passivity for the entire block](../Draft-R582/Transfer.md), including operations an observer at the port may be unable to carry out. Write $B$ for the difference between the largest and smallest energies.

One successful port load has Kraus operator $R_b$. Project onto vacancy and set the site to one if vacant. Let $q$ be the largest number of consecutive successes possible with positive probability for **some** choice of free waiting times, with no intervening discharges, resets or other operations. By charge conservation $1\le q\le n$. Knowing $q$ exactly includes knowing the next success is impossible. No finite string of failures supplies this fact in general.

## 2. A size bound without a known graph

**Theorem.** If the hopping graph is connected, the greatest distance $`r_*`$ in hops from $b$ and the total size obey

```math
 r_*\le q-1,\qquad
 \boxed{q\le n\le 1+(q-1)2^{q-1}} .
```

If the weighted sums over shortest paths from $b$ are all nonzero, then $q=n$. This includes every tree and every graph whose hopping amplitudes can be made positive by individual site phases. Passivity is unnecessary for these conclusions.

**What the pump detects.** Write $R(t)=e^{itH}R_b e^{-itH}$. Full rank gives positive success probability precisely when the product $R(t_k)\cdots R(t_1)$ is nonzero. An overall final phase evolution drops out of this test. If a mixed derivative at the origin is nonzero, this matrix-valued analytic function cannot vanish on the open region $`0<t_1<\cdots<t_k`$. Thus it suffices to exhibit a nonzero product of $k$ factors chosen from

$$
 Y_0=R_b,\qquad Y_{r+1}=[H,Y_r].
$$

Different factors correspond to derivatives in independent time variables. Derivatives only prove that a time choice exists. The pump experiment uses positive waits.

**The parts that first reach a shell.** Let $d_j$ be the hop distance and $A=\sum_j d_j n_j$. Give a matrix entry between configurations grade equal to the change in $A$. Grades add under multiplication. Each term of $H$ has grade at most one. Its grade-one part $H_+$ consists precisely of hops from one shell to the next. The grade-$`r`$ part of $Y_r$ is therefore $`\mathrm{ad}_{H_+}^r(R_b)`$. This observation excludes arbitrary diagonal shortcuts from the leading grade.

No term in that leading grade can touch a shell beyond $r$. A commutator with a hop disjoint from the current support vanishes. To reach shell $r$ in $r$ steps, the support must extend along a shortest path at every step. With $Z_i=1-2n_i$, the part reaching that shell is

```math
 \sum_{j:\ d_j=r} R_j Z_b f_j(Z),\qquad
 f_j=
 \begin{cases}
 g_{jb},& r=1,\\
 \sum_{i:\ d_i=r-1}g_{ji} Z_i f_i,&r>1 .
 \end{cases}
```

Indeed the new commutator uses $[R_i^\dagger,R_i]=Z_i$. Other terms in grade $r$ can stay on earlier shells. Every shortest path to $j$ contributes a distinct monomial containing one sign per intermediate shell. The shell labels identify the order of its vertices. Its coefficient is a product of nonzero hopping amplitudes. Thus $f_j$ is a nonzero multilinear polynomial even if $f_j(1,\ldots,1)=0$.

**A product that cannot cancel.** Choose an initial bit string with $b$ vacant. In each shell mark any vacant sites with $f_j(Z)\ne0$ on that string. Also mark $b$. If there are $k_r$ marks at distance $r$, apply $`Y_{r_*}^{k_{r_*}}`$ first, then successively lower radii, finishing with $Y_0$. Look at the entry to the string that has exactly those marked sites filled. The change in $A$ is $\sum_r r k_r$, so each factor must contribute its top grade. The outermost shell needs $`k_{r_*}`$ new excitations and only the $`k_{r_*}`$ outer factors can reach it. Each must supply one of the marked raises in the displayed expression. These terms leave all previous shells unchanged. Now repeat the argument inward. The resulting entry is

```math
 \left(\prod_r k_r!\right)\prod_{j\text{ marked},\, j\ne b} f_j(Z) \ne 0 .
```

Consequently $q$ is at least the number of marks. With all sites initially vacant and all shortest-path sums nonzero, every site is marked.

**Radius and count in the presence of cancellations.** Choose one longest shortest path from $b$, keeping all its vertices vacant. The first neighbor is marked. To mark the next vertex choose signs on the preceding shell. The term from the selected path predecessor is nonzero by induction, with fixed positive sign $Z_i=1$. Averaging over the other signs on this shell leaves precisely that term. Some assignment therefore works. Earlier marks on this path remain valid. This gives $`q\ge r_*+1`$.

For the count, choose all signs except $Z_b=1$ independently and fairly. A nonzero multilinear polynomial of degree $r-1$ on the sign cube is nonzero for at least a fraction $2^{1-r}$ of assignments. Fix all variables outside one maximal-degree monomial. Its coefficient remains nonzero, so the restricted function cannot vanish everywhere by orthogonality of sign monomials. A site in shell $r$ is independently vacant with probability $1/2$. Its mark probability is at least $2^{-r}$. Hence

```math
 q\ge 1+\sum_{j\ne b}2^{-d_j}\ge 1+(n-1)2^{-r_*}.
```

This count uses random signs to prove existence of a string with nonzero weight. It does not assume fair occupation probabilities in the actual experiment.

**A frustration control.** Take vertices $b,c,i,j$ with hops $bi,bj,ci,cj$ of strengths $1,1,1,-1$, and a uniform field $\Omega N$. Swapping $i,j$ and applying $Z_c$ commutes with the Hamiltonian and the port load at $b$. Vacuum and full occupation have opposite eigenvalues under this symmetry. Four loads would have to connect them, so four are impossible. With both neighbors of $b$ vacant, the two first-shell marks and $b$ give three. Thus $q=3$ for this four-site graph. The count alone need not give the size exactly.

## 3. Bounding energy span with local frequencies

Suppose the reference is passive. The vacuum and full configurations are then energy extremes by the ordering of populations. If $q=n$ is assured and $W$ is a successful $n$-load product in the Heisenberg description, it must be proportional to $|\mathrm{full}\rangle\langle\mathrm{vac}|$. Shifting every time by $s$ multiplies it by $e^{isB}$. A coherent comparison with the unshifted product on a common final time interval yields

$$
 \frac{\mathrm{tr}(\rho W^\dagger W_s)}{\mathrm{tr}(\rho W^\dagger W)}
 =e^{isB}.
$$

This requires phase-calibrated comparison of two histories, including their successful branches. Success probabilities by themselves lose this phase. A single delay aliases frequencies.

There is also an upper bound requiring only local frequency supports and $q$. Let $F$ be the largest absolute frequency in the stationary functions $\mathrm{tr}(\rho X^\dagger X(t))$ for $X=R_b,n_b$. Full rank makes each nonzero matrix entry in a joint energy and charge basis contribute a positive squared weight at its energy difference. Thus these two operators and their adjoints have energy support within $[-F,F]$. This is exact spectral information. Unresolved rare lines can invalidate the bound.

**Theorem.** For $n\ge2$ and a port with at least one nonzero hopping edge,

$$
 B\le (3n-3)F.
$$

For $m\ge2$ passive copies, even without a hopping edge,

$$
 B\le \left(n+\frac{n-1}{m-1}\right)F .
$$

For a connected hopping graph one can replace $n$ on either right side by the upper bound in section 2.

**Proof.** If a contraction $V$ has no entries between energies more than $f$ apart, then for any $u$,

```math
 \|\mathbf1_{H>u+f}Vv\|\le\|\mathbf1_{H>u}v\|.
```

This follows by inserting the input projector on the right. If $v,Vv$ both have norm one, integrate the squared inequality over thresholds after shifting the energy minimum to zero. The mean energy increase is at most $f$.

Let $D_j$ and $E_j$ be the port-zero and port-one diagonal blocks of $H$ on the remaining sites with charge $j$. Denote the smallest and largest eigenvalues of $D_j$ by $a_j,b_j$. One-copy passivity orders the entire charge-$`j`$ sector below the next. In particular $b_j\le\lambda_{\min}(E_j)$. The port load preserves norm on the port-zero subspace, so the preceding estimate gives $E_j-D_j\le F I$. Therefore $b_j-a_j\le F$.

With $P_0=1-n_b$, the operator $P_0[H,R_b]=P_0\sum_{i\ne b}g_{ib}R_i$ has frequency support at most $2F$ by matrix multiplication. Right multiply it by the projector onto total charge $j$, commuting with $H$. For $0\le j\le n-2$ the result is nonzero because a neighbor can be vacant. Divide by its norm and choose a maximizing unit vector in the port-zero domain. Its image is a unit vector in the port-zero block at hidden charge $j+1$. The energy estimate gives $a_{j+1}\le b_j+2F$. Since $a_0$ is the vacuum energy, $a_{n-1}$ is a scalar and the final load costs at most $F$,

$$
 B\le 2(n-1)F+(n-2)F+F.
$$

For the second result, [R582](../Draft-R582/Transfer.md) gives $g_j\ge(m-1)W$ for each successive sector gap and the widest sector width $W$. Each adjacent pair has a nonzero port-load matrix entry, so $g_j\le F$. Sum the $n$ gaps and at most $n-1$ interior widths. For a single site $B=F$ directly.

## 4. Different hopping geometries with identical boundary histories

Choose units in which the four hopping strengths from the two boundary sites $b,c$ to the two inner sites $i,j$ are all one. Set

```math
 K=(R_b+R_c)(R_i^\dagger+R_j^\dagger)+\mathrm{h.c.},\qquad
 P_-=\frac{I-\mathrm{SWAP}_{ij}}2,\qquad
 H_h=\Omega N+K+hP_-,\qquad h\in\{0,2\}.
```

The singlet projector $P_-$ adds a hop of strength $-h/2$ between $i,j$, plus diagonal terms. Consequently $h=2$ introduces triangles and makes the two middle sites adjacent. Either way all four sites participate. The singlet projector commutes with $K,N$ and every operation confined to $b,c$ and an external memory. Thus the extra evolution factors entirely to the end of any sequence of boundary controls and disappears upon tracing the interior. This holds for any common input state. It includes coherent controls, instruments with stored outcomes, feedback and repeated observations over a common elapsed interval. A controlled halt of the entire Hamiltonian or direct measurement of its total energy is an additional operation.

A single excitation at $b$ goes to $c$ with certainty at $T=\pi/2$. Halfway, $i$ and $j$ each have occupation probability $1/4$. Indeed in the single-excitation sector $K$ couples the two symmetric combinations with strength two and annihilates the antisymmetric combinations. Neither branch from $b$ reaches the inner antisymmetric combination. Load $i$ instead with all other sites empty. Now its symmetric component acquires a minus sign at $T$ and its antisymmetric component acquires $e^{-ihT}$ relative to the common field. Measuring $i$ then gives

```math
 \Pr(i\text{ occupied at }T)=\tfrac12(1-\cos hT)
 =\begin{cases}0,&h=0,\\1,&h=2.\end{cases}
```

This is a decisive one-setting interior test in the ideal model. Both endpoint descriptions have $q=4$ and the same $B$. The ambiguity concerns the internal adjacency. In the initial product reference even the stationary boundary correlation of the load is nonconstant, since the vacuum has positive weight and the one-excitation response contains distinct frequencies.

## 5. An arbitrarily large interior with the same records

Keep the four-site example. Introduce a fifth site $s$ and $l\ge0$ more sites $z_1,\ldots,z_l$, with $z_0=s$. Choose a target passivity depth $m\ge1$, set $`\Omega=4\sqrt2\,m+2`$, and write $N_4=n_b+n_c+n_i+n_j$. For $n=5+l$ take

$$
 H=\Omega N+K+hP_-+V,\qquad
 V=\frac{N_4n_s}{8m}+\frac1m\sum_{k=1}^l 2^{-(k+1)}n_{z_{k-1}}n_{z_k}.
$$

Every site is connected by two-body interactions. The hopping graph is disconnected. The extra site $s$ produces a real frequency shift on the active four. Under the prescribed product preparation, every boundary experiment sees a mixture of the two shifts with probabilities fixed by $\beta$. Since $n_s$ is conserved, all the remaining tail terms commute through the entire experiment, even with controls on the active four. They disappear in the partial trace. Thus every value of $l$ gives identical boundary histories and the same $q=4$. The transfer in section 4 still works for every tail string. At the same time

$$
 B=\Omega n+\frac1{2m}+\frac{1-2^{-l}}{2m}
$$

grows without bound. Stationarity, exact passive depth and a connected interaction graph alone cannot cap the interior energy span.

**Passivity proof for all examples in sections 4 and 5.** On one or three excitations the extrema of $K$ are $\pm2$. On two excitations, the state symmetric on each pair with one excitation per pair couples to the two fully packed pairs with strength two each, giving $\pm2\sqrt2$. The other states have zero hopping energy. On the inner singlet $K=0$, so $0\le h\le2$ leaves the global extremes of $K+hP_-$ at $\pm2\sqrt2$. The added diagonal satisfies $0\le V\le I/m$ and can be omitted for the four-site comparison. In $m$ copies the sum of terms other than the uniform field has width at most $`4\sqrt2\,m+1<\Omega`$. Therefore energy is ordered between distinct total charges. This proves passivity, and the formula for $B$ follows by evaluating full and empty energies.

For $m+1$ copies compare $m+1$ charge-two states of energy $2\Omega+2\sqrt2$ to $m$ charge-two states of energy $2\Omega-2\sqrt2$ and one charge-three state of energy $3\Omega-2$, keeping all extra sites empty. The lower total charge has higher probability and its energy exceeds the other by $2\sqrt2$. Swapping the two vectors yields work. Hence the exact passive depth is $m$ throughout.

## 6. Every site can carry an excitation and still evade a finite test

Add hopping along $b,s,z_1,\ldots,z_l$ with every bond strength $\epsilon/(l+1)$ for $0<\epsilon\le 1/(2m)$. The perturbation has operator norm at most $\epsilon$. It annihilates both energy extremes. The residual width in $m$ copies can increase by at most $2m\epsilon\le1$, so passivity still holds. The two vectors witnessing failure at $m+1$ need no change. The additional hopping has zero expectation on each, and their probabilities in the reference remain ordered. A swap still extracts work even if these vectors are no longer eigenstates.

Now every vertex is connected by hopping. All shortest-path sums from $b$ are nonzero and $q=n$. The distant cells have genuine, possibly tiny responses. For each fixed total duration $T_{\rm tot}$ the change of probability of any event in a port experiment is bounded by

$$
 \epsilon T_{\rm tot}.
$$

Indeed Duhamel's integral bounds the norm difference of evolutions for one interval by $\epsilon|t|$. On an arbitrary input, including a reference, trace distance with the factor $1/2$ is at most this operator norm difference. Between intervals, storing every measurement result and applying controlled operations cannot increase trace distance. Telescope over intervals, summing duration across independent repeats if used. For feedback one can keep a common fixed time schedule with controls conditioned on stored outcomes. The bound concerns unconditional events, including a specified postselection outcome and its probability. A conditional statistic on a very rare branch need not obey it.

Thus a finite-duration protocol with nonzero tolerance cannot uniformly cap the number of active sites over this family without further promises. Each weakly coupled example is arbitrarily close to the same diagonal-linked record, and two such examples differ by at most the sum of their bounds. Even the exact count in section 2 needs access to arbitrarily unlikely successes. One cannot replace an unobserved event by a forbidden one.

## 7. A finite tree test with two extra promises

Assume a connected tree, $k\ge2$, all hopping magnitudes at least $g>0$, and a prior upper cutoff $F\ge g$ on the port-load frequencies. Assume passivity, so those frequencies lie in $[0,F]$. This cutoff must be justified independently. Put $s=k(k-1)/2$, $L=k+s$ and

```math
 \Delta=\frac{(g/F)^s}{2kLF},\qquad
 p_*=\frac{(g\Delta/2)^{2s}}{4\cdot 2^k}.
```

Try the schedules consisting of $k$ increasingly ordered instants chosen from $\Delta,2\Delta,\ldots,L\Delta$. If $`n<k`$, no schedule permits all $k$ loads. If $n\ge k$, at least one schedule succeeds with probability at least $`p_*`$.

**Derivative control.** For any operator $X$ with frequency support in $[0,F]$, $`\|[H,X]\|\le F\|X\|`$ in operator norm. Indeed set $Q_u=\lfloor(H-uI)/F\rfloor$. At $`0\le u<F`$, $[Q_u,X]$ keeps just the blocks going from each band to its next higher band. Their domains and ranges are separately orthogonal, so the norm is at most $`\|X\|`$. Integration over $u$ gives $[H,X]$ because $`\int_0^F Q_u\,du=H-FI`$. Repeating the argument bounds the order-$`r`$ derivative of $R(t)$ by $F^r$.

**Finite differences.** Take any rooted connected subtree of $k$ sites containing the port. Let $r_1,\ldots,r_k$ be its depths in decreasing order, with ties allowed, and $a=\sum r_i\le s$. On every string vacant there, the chosen target entry of the mixed derivative product from section 2 has modulus at least $g^a$, by the unique paths. Assign consecutive disjoint grid blocks of lengths $r_i+1$ to the successive load times. Use the order-$`r_i`$ forward difference on each block, dividing by $\Delta^{r_i}$. This mixed difference averages the corresponding mixed derivatives over times in the blocks, by repeated integration. Its norm error against the derivative at the origin is at most $kL\Delta F^{a+1}\le g^a/2$, by telescoping the factors.

Thus every target entry retains modulus at least $g^a/2$. Such initial strings have total probability at least $2^{-k}$. The Frobenius norm after right multiplication by $\sqrt\rho$ is therefore at least $2^{-k/2}g^a/2$. The difference coefficients have absolute sum $(2/\Delta)^a$. By the triangle inequality at least one underlying schedule has success probability at least $`2^{-k}(g\Delta/2)^{2a}/4\ge p_*`$. The experiment only counts successes. It need not take numerical derivatives or know which subtree was used.

Try each schedule independently on fresh references at least $`\lceil\log(1/\alpha)/p_*\rceil`$ times. If $n\ge k$, the chance of missing every success is at most $\alpha$. This sufficient count can be enormous. The result assumes exact timing and error-free heralding, and does not contradict the weak-coupling obstruction.

## 8. Reproduction and scope

[room.py](room.py) checks a perfect endpoint transfer and the separating interior experiment. It tests $m$-copy ordering and failure on the next copy by exact enumeration of sector extrema up to numerical diagonalization precision for 72 Hamiltonians. A four-step coherent boundary sequence compares up to eight sites. The integer calculation expands leading words for all 646 connected signed labelled graphs of sizes two through four with edge weights zero or $\pm1$. It checks the constructed entries directly and verifies the frustrated diamond symmetry. [Transcript](room.txt)

The distance used in the proof is a count of allowed hops. The result does not assume or derive a spatial metric. It supplies operational restrictions on a candidate finite dynamics and an explicit obstruction to reconstructing that dynamics uniquely. No physical measurement, formal verification in Lean or historical priority claim is implied.
