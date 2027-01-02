# How long can a system hide almost all its available energy?

**Daniel John Murray · Bounded Observer R585 · Finite access theorem on paper**  
[Matching chain](Chain.md) · [Exact local agreement](Size.md) · [Code](horizon.py) · [Results](horizon.txt) · [Lean reductions](Horizon.lean) · [Log](Horizon-log.txt)

A laboratory may have arbitrary memory, an exact clock, unrestricted gates and as many interventions as it can fit into the allowed time. Its access to the system is through a fixed set of $h$ qubits. For any Hamiltonian with bounded interaction order, degree and incident strength we construct a stationary preparation that looks thermal to **all** such laboratories for a prescribed time. If the thermal excitation energy is extensive, almost all that energy can nevertheless be extracted by a sufficiently capable global control.

The construction does not require a spatial dimension, distance function, translation invariance, disorder, an integrable spectrum, a recurrence time, or commuting interactions. It permits a highly coordinated initial state. This last freedom is essential to the interpretation.

## 1. Assumptions and theorem

There are $n$ qubits, one time-independent Hamiltonian $H$ and $\hbar=1$. Each term involves at most $k$ qubits. Join any sites sharing a term and let $d$ bound the maximum number of neighbors. Let $g>0$ bound the sum of norms of terms containing any one site. Ignore scalar terms. Denote the ground energy by $E_0$, put $E=H-E_0 I$, and let $\tau=e^{-\beta H}/Z$ at fixed positive inverse temperature. We have $0\le E\le2gn I$.

Choose $1\le h\le n$, $T>0$, $0<\epsilon<1$. On each specimen choose a fixed set $S$ of at most $h$ qubits. All experiments can use finite independent laboratory systems of arbitrary size, local gates, instruments, feedback and any intervening Hamiltonian confined to laboratory and $S$. The system drift keeps running. The elapsed time is at most $T$. A measurement can stop early and store its answer. There is no ability to pause, reverse or rescale the unknown drift on the inaccessible system. All output probabilities include failures. No bound on a conditional postselected result is implied.

There exists a stationary state $\sigma$ of rank $r$ with **exactly the thermal mean energy** and

$$
 \boxed{\log_2 r\le
 O_{k,d}\big(h\log_2(en/h)+hgT+\log_2(1/\epsilon)\big).}
$$

For the same $\sigma$, simultaneously for every allowed experiment,

* the final laboratory and port outputs differ from the thermal outputs by at most $\epsilon$ in trace distance, including all retained records,
* the mean final system energy differs by at most $2gn\epsilon$.

The second statement uses a fixed final time $T$. A stored answer can be read later, and a terminated experiment can let the system run freely for the remaining time without changing its energy. Controlled early stopping of individual branches can use an ordinary classical record. The fully global maximum work of $\sigma$ under unitary cycles satisfies

$$
 \boxed{W_{\rm all}(\sigma)\ge
 \mathrm{tr}(\tau E)-2g\lceil\log_2 r\rceil .}
$$

For a faithful example mix $\rho=(1-\eta)\sigma+\eta\tau$, $0<\eta<1$. The two error guarantees only improve. The work lower bound loses at most $2gn\eta$. The rank bound concerns the unmixed state. Its mixture can have full rank and still have very low entropy.

In particular if the logarithmic bound is $o(n)$ and $\mathrm{tr}(\tau E)\ge c n$ for fixed $c>0$, the fraction of thermal excitation energy hidden as global work tends to one with $\eta\to0$. More generally one may take small fixed linear budgets and retain a positive fraction. The [explicit chain](Chain.md) supplies those hypotheses and a protocol of matching time order.

## 2. Why unlimited pulses do not invalidate the bound

For each $S$ decompose $H=H_0+V$ where $H_0$ is the sum of terms disjoint from $S$. Then $`\|V\|\le hg`$. Use an interaction picture with respect to $H_0$ on the complement and the laboratory's entire chosen control evolution $L(t)$ on laboratory and $S$. The latter need have no derivative bound. In this picture

$$
 V_I(t)=L(t)^\dagger e^{itH_0}V e^{-itH_0}L(t).
$$

Instantaneous gates become jumps of $L$. Instruments can be unitarily dilated with extra registers retained, different choices controlled by those registers, and all final discarded registers traced out. Common forward laboratory time suffices for the feedback schedules here. The resulting bound is uniform in the dimension of these registers.

Split $[0,T]$ into $b=\lceil8kgT\rceil$ pieces of length at most $1/(8kg)$. On each piece starting at $a$ expand only the exterior evolution in powers of $s=t-a$. The coefficient of $s^p$ before the conjugations by $e^{iaH_0}$ and $L(t)$ is $`i^p\mathrm{ad}_{H_0}^p(V)/p!`$. Its norm is at most

$$
 hg(2kg)^p .
$$

To prove this bound, expand into individual terms. At the $`j`$th commutator the support accumulated so far has at most $kj$ sites. Only intersecting terms matter, with summed norms at most $kjg$. Each commutator costs at most twice the product of norms. Iteration and division by $p!$ give the result. Each contributing support can be joined to $S$ by the terms already used.

Give a factor of order $p$ the integer cost $p+1$. At any time the sum of coefficient norm bounds after multiplying each by $2^{p+1}s^p$ is at most $4hg$. The chronological integral series for the propagator therefore has total weighted norm at most $\exp(4hgT)$, by the ordered simplex volumes $T^j/j!$. Truncate at total cost

$$
 D=\left\lceil(4hgT+\log(8/\epsilon))/\log2\right\rceil.
$$

The operator norm error is at most $\delta=\epsilon/8$, uniformly in the controls. No power series approximation of $L(t)$ was made.

## 3. Count a space of operators, not the possible controllers

In a piece with total cost $m$, remove the common exterior conjugation at its starting time $a$. All the exterior factors between the laboratory matrices expand in Pauli strings on a set of at most $km$ additional sites. Including $S$, every component of the union has a path to $S$. The laboratory matrices only change coefficients and operations on $S$. The successive conjugations by the same exterior drift at $a$ telescope within a piece.

There are at most $2^{d(h+km)+1}$ such sets. Start a search with all of $S$ in a queue. In fixed neighbor order query once whether each new neighbor belongs to the set. Add it to the queue only on yes. At most $d(h+km)$ answers determine the set since each component meets the starting set. The bound counts binary strings up to this length. Each set needs at most $4^{km}$ exterior Pauli strings. This argument allows the actual product to have missing sites inside its support envelope.

Restore the known conjugation for each piece and multiply in chronological order. There are $\binom{D+b}{b}$ allocations of total cost at most $D$. Thus for any controls the truncated propagator is a sum of laboratory operators tensored with members of a **single fixed list** of system operators $Q_a$ of length at most

```math
 R=4^h\binom{D+b}b\,2^{(dh+1)b+(d+2)kD}.
```

Here $4^h$ accounts once for the final arbitrary matrix basis on $S$. Include the common final $e^{-iTH_0}$ in the list and absorb the final $L(T)$ into the laboratory and port coefficients. A protocol stopping early can simply include the remaining free wait. For reading a port earlier, swap its answer to a protected register and retain it. The fixed list concerns the final time.

The size of the laboratory never appears. Its coefficients need not be individually bounded because the error was estimated **before** expanding in this list.

## 4. One state for every experiment

Collect the Hermitian real and imaginary parts of

$$
 Q_a^\dagger P Q_c,\qquad Q_a^\dagger E Q_c
$$

for every pair in the list, every $S$, and each port Pauli string $P$ including the identity. Include $E$ itself. There are at most

$$
 M=1+2(4^h+1)R^2\sum_{j=0}^h\binom nj
$$

real moments. On every energy eigenvector take the list of expectations of these observables. The Gibbs list is a convex combination of the resulting vectors in $\mathbb R^M$. Some combination of at most $M+1$ vectors gives exactly the same list. Indeed any longer positive combination is affinely dependent and its weights can be moved along a dependence until one vanishes. Repeat. Use those weights on the corresponding eigenvectors to form $\sigma$. Degeneracies pose no problem. This proves stationarity and exact equality of the mean energies.

Inserting a laboratory and port effect between the two truncated propagators now gives exactly equal expectations. Expand the port part in Paulis and absorb all laboratory parts into the coefficients by tracing against the shared laboratory input. Likewise for the normalized final energy $E/(2gn)$. For an effect $F$ and true and truncated propagators $U,V$,

```math
 \|U^\dagger F U-V^\dagger F V\|\le2\delta+\delta^2
```

by adding and subtracting a cross term. For the two initial states the total error is at most $4\delta+2\delta^2\le\epsilon$. Taking the supremum over effects proves the trace distance claim. Finally $\binom{D+b}b\le2^{D+b}$ and $\sum_{j\le h}\binom nj\le(en/h)^h$, the latter by weighting with $(h/n)^j$. These bounds prove section 1.

For $m$ independent copies with **joint** control across their selected ports, replace one initial specimen at a time. Everything else belongs to that specimen's laboratory. Thus the whole output difference is at most $m\epsilon$. The same estimate holds for total energy normalized by $2gnm$, by splitting out the selected specimen and the laboratory contribution at each replacement. For a unitary work cycle on the ports, global Gibbs cannot supply work, so the mean work per specimen is at most $2gnm\epsilon$. A controller returned exactly and independently in its original state gives the same comparison if that return is guaranteed on the Gibbs reference as well. For a consumable controller the appropriate comparison is to the same experiment on Gibbs, which may itself cool by spending the controller's resources. The bound does not justify treating that cooling as free work.

## 5. Where the stored resource went

Write $\ell=\lceil\log_2 r\rceil$. Take a ground state and replace any $\ell$ sites by independent maximally mixed qubits, retaining the marginal on the other sites. The result has maximum eigenvalue at most $2^{-\ell}$. Only terms touching these sites change expectation, by at most $2g\ell$ in total. Its energy bounds from above the uniform mean of the lowest $2^\ell$ levels, since that is the smallest mean under this eigenvalue ceiling.

Assign the largest eigenvalues of $\sigma$ to the lowest energies in descending probability order. The resulting mean excitation is at most the uniform mean of the lowest $r$ levels, hence at most $2g\ell$. This proves the claimed work bound. Applying the same unitary to the faithful mixture costs at most an additional $`\eta\,2gn`$ compared with the unmixed estimate.

An independent global check uses the projector onto the chosen energy eigenvectors. Its probability is one on $\sigma$ and at most $`r\|\tau\|`$ on Gibbs. If the largest thermal probability decays exponentially and $r$ grows slowly enough, the states are nearly perfectly distinguishable in a global experiment. In the mixture, $S(\rho)\le h_2(\eta)+(1-\eta)\log r+\eta n\log2$ in nats. A low entropy initial preparation paid for the hidden work. No energy is created by learning that it is present.

## 6. Comparison with other questions

[Canonical typicality](https://arxiv.org/abs/quant-ph/0511225) concerns reduced states under a global constraint. [Local energy extraction](https://arxiv.org/abs/1902.02357) studies restrictions on access to strongly coupled systems. The argument here constructs a stationary adversarial preparation for **all interventions through fixed contacts over a time budget**, while matching the initial energy exactly. [R584](../Draft-R584/Common.md) instead assumed exact global work protection and independent equal biases.

The rank count is very conservative. For small systems it can exceed the whole dimension and give no restriction. [Numerics](horizon.txt) test the expansion, counting and elementary inequalities. Neither the simulation nor the supporting Lean reductions verifies the full asymptotic operator argument. This is an existence theorem. It gives no efficient method for discovering or preparing the adversarial state. Completely unrestricted global history measurements, movement of the contact during one trial and feedback directly coupling to inaccessible sites are outside the assumptions.
