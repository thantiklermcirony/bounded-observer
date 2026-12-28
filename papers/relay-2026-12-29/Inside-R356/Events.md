# Learn the motion without reading a stopwatch

**R356 · One detector, random intervals and a second experiment predicted in advance**

[Sign reconstruction](Signs.md) · [Clock to generator in Lean](Window.lean) · [Learner](events.py) · [Output](events.txt) · [Travel experiment](Travel.md) · [Memory test](Witness.md)

One detector gives yes or no. A bell tells the observer when to apply the next switch setting. **The observer never has to know how much time went by.** In the following model this still determines what a complete set of position detectors would see, even when a different rate is used later.

## 1. What must be supplied

Use the finite, connected, one-excitation Hamiltonian and labelled sign switches of [Signs](Signs.md). The observer prepares and tests only the root $r$. Each letter sets a sign mask, then waits for an independent exponential interval of common rate $\nu>0$. Include the all-idle setting. The signs act once and instantaneously. Read only at the end. No site is measured at an intermediate bell. Assume the clock is independent of the moving system, does not perturb it, and can repeat the same distribution. Exact probabilities are known for the theorem. If the rate is uncalibrated the generator is in units of that rate.

**Theorem.** For $n\ge2$ known addresses, all return probabilities through $2n^2-3$ bells determine $H/\nu$ up to a diagonal unitary, scalar shift and a single common reflection $H\mapsto-\overline H$. No energy bound is required. The same data therefore determine every conditional position probability between any pair of sites at any specified dimensionless time and any new specified ratio of rates. This includes controlled signs, recorded projective positions, and feedback that depends only on the records. The bell bound is sufficient. No claim of optimality is made.

In fact the alphabet can be restricted to idle and individual flips at $n-1$ non-root sites. Products will be available as algebraic operations in the proof. The bound counts the length of a single word, not the number of words, trials, or time to get an accurate table.

## 2. Why this timing rule works

Write $A X=-i[H,X]$ and $C_i X=S_i X S_i^\dagger$ for a mask $S_i$. Integration of the free evolution gives a linear map

```math
T=\int_0^\infty \nu e^{-\nu t}e^{tA}\,dt=(I-A/\nu)^{-1}.
```

The identity follows by integrating the derivative of the integrand, using bounded unitary motion. Independence makes each letter act on the ensemble by $T_i=T C_i$. In particular $T_0=T$. The inverse need never be implemented on a state.

Subtract $I/n$ from the initial projector and $1/n$ from the output probability. This leaves a linear system on the traceless Hermitian matrices of real dimension $d=n^2-1$. Compare two proposed models in their direct sum, starting at the pair of centered inputs, and reading the difference of the outputs. Denote by $V_k$ the span of all states reached through $k$ bells. If $V_k=V_{k+1}$ then it is invariant under every letter. Starting at dimension one, equality must occur for some $k\le2d-1$. The difference vanishes on that whole span by the hypothesis on the readings.

Since $T_0$ is invertible, its restriction to this finite invariant space is onto. The space is therefore also invariant under

$$
B=T_0^{-1},\qquad C_i=B T_i,\qquad A/\nu=I-B.
$$

So the outputs agree for **every** word of sign changes and infinitesimal motions. The abstract implication from the finite table to these words is proved by [timed_to_instant](Window.lean). The two system spaces, dimension count and integral above are supplied in this note. The word order in the Lean list places the last action at the head.

Apply [the sign theorem](Signs.md) to the recovered comparisons. In either remaining frame every position probability is the same, because initial and final site phases cancel and conjugation preserves absolute values. A projective readout resets to the observed site, proving the prediction for successive readings by conditioning. This gives the full [journey law](Travel.md) including characteristic passage times and the resistance inferred from them. It does not give a unique description of an unseen sector.

The span argument is a standard idea in finite linear systems and weighted automata. See [Tzeng](https://doi.org/10.1137/0221017) and [Kiefer et al.](https://arxiv.org/abs/1302.2818) for related equivalence problems. Here it is applied to real return data, then to the inverse averaged wait and the specific controls.

## 3. Recovering the matrices from a table

For a word $w$, let $f(w)$ be the chance of a yes. Form the table

```math
M_{s,p}=f(p\,s)-1/n
```

where the column index $p$ now denotes a prefix played first and row $s$ a suffix played last. Use all lengths up to $d-1$ on each side. Each side has already attained its full span by the same dimension argument, now applied to one system and also to its dual. Select a square nonsingular minor of maximal rank $r$. Call it $M$ again. Insert letter $i$ between its prefixes and suffixes to get $M_i$. The longest instruction is $2d-1$.

Use the selected prefix states as basis, identifying states with the same outputs for every future suffix. Their coordinates are found from the selected suffix readings by multiplying by $M^{-1}$. Hence the fitted letter matrices are $M^{-1}M_i$. The empty prefix in the same coordinates and the empty suffix on the chosen columns give input and output. The common kernel of all future tests is invariant under letters, so this quotient calculation is valid. An invertible idle map stays invertible there, since it maps each finite invariant subspace onto itself. Now compute $B,C_i,A/\nu$ and the scalar inputs to [the learner](signs.py). The centering constant drops out of all words containing a derivative.

## 4. How many different histories can affect what comes next?

There is a useful exact check on the rank. Fix the root energy and tree frame as in Signs. Call the resulting $K=-iH/\nu$ real if all its entries are real. The centered table rank is

```math
r=\begin{cases}
n(n+1)/2-1 & \text{real},\\
n^2-1 & \text{otherwise}.
\end{cases}
```

Without centering add one in each case. These statements use all words through the respective dimension bound. In particular diagonal shifts or a loop phase can change the minimum dimension of a predictor at fixed network size.

To see this, the reachable span contains the centered launch and is invariant under $A$ and all sign conjugations by Section 2. It contains every real tree-frame coherence at the root by Section 3 of Signs. Moving the second index along a tree path gives every real pair. If the path would meet the occupied index, start at the other endpoint instead, choosing a shallower target. If any imaginary entry is present after fixing the frame, Section 3 of Signs supplies a nonzero purely imaginary pair at the root. The transport in Section 4 of Signs then gives both directions in every pair plane. In the real case the system stays in real symmetric matrices.

For each edge choose the coherence with $ij$ entry $K_{ij}$ and conjugate entry at $ji$. Its commutator with $K$ has diagonal $2|K_{ij}|^2(P_i-P_j)$. Averaging all signs keeps that diagonal alone. Connectivity supplies every traceless diagonal, and the uncentered launch when used also supplies the missing trace direction. This proves the reachable dimensions. For the observable span start with the same test and use the adjoint letters $`C_i T^*`$. The idle inverse now gives $-A/\nu$ by subtraction from identity, and multiplying on the right by that inverse gives $C_i$. Thus the dual spans the identical space. The trace pairing there is nondegenerate, proving both rank formulas. In the raw experiment the same bound on lengths on each side suffices if one uses the raw dimension in place of $d$.

## 5. Five tests with the distant detectors hidden

[The replay](events.py) computes rational probabilities by solving the real commutator resolvent on a Hermitian basis. Only a function returning scalar probabilities, the site count and a certified rank bound enter the fit. The rank bound for the real three-site example uses advance knowledge of the real class. The other examples use the universal upper bound. The program stops early when a minor reaches the bound. Only idle and individual non-root flips are queried. A restricted set of short words suffices in these examples. The full table construction above requires no prior knowledge of the real class.

The table, inversion and derivative words are rational. Square roots and the final tree reconstruction use floating point. For the fixtures the recovered generator is within $10^{-8}$ of the correct integral matrix in its frame, up to reflection and the scalar. Rounding in that known unit allows **exact rational comparison** of all the held-out probabilities. This last rounding step is specific to these tests.

| Sites | Rate | Centered rank | Longest word at most | Distinct scalar queries | Predicted mean readings to last site and back |
|---|---:|---:|---:|---:|---:|
| 2 | 2 | 3 | 5 | 22 | 9 |
| 3, real | 3 | 5 | 5 | 60 | 105/4 |
| 3, loop | 1 | 8 | 7 | 391 | 333/40 |
| 3, same loop | 5 | 8 | 7 | 391 | 5679/344 |
| 4 | 2 | 15 | 7 | 1,429 | 35287/2998 |

In the four-site test, after one wait from the root the predicted chance of observing the last site is $884344/3359477$. That site had no detector available to the learner. This is a check against simulated data from a specified model. The [separate witness](Witness.md) gives a bounded trial count for one simpler rank question.

## 6. What is still assumed about a clock?

An exactly periodic wait $t$ can give identical records at different energies. On two sites compare $H=JX$ and $(J+\pi/t)X$ for $J>0$ and Pauli $X$. Each tick differs only by a common sign. With an arbitrary number of ticks and switches every record is identical. If both spectral widths times $t$ are strictly below $\pi$, the ambiguity disappears up to the usual freedoms. On the direct sum the principal logarithm of the idle adjoint step equals $tA$. It is a polynomial on its finite spectrum by interpolation, real on the real matrix space by conjugate pairing. Thus the same invariant-space proof goes through.

More generally, for an independent timing distribution with transfer function $\phi(\omega)=\mathbb E[e^{i\omega t}]$, it suffices that the values on the possible real frequencies be nonzero and injective. On the union of the two spectra interpolate $i\omega$ in $\phi(\omega)$, and use the idle inverse for the switches. The exponential law meets both conditions at all finite frequencies. High frequencies are strongly attenuated. Arbitrarily small edges or a nearly singular table can also demand arbitrarily precise data. A switchable time law whose shape is unknown need not satisfy the inference.

The absolute scale remains unavailable without a rate reference. A bounded internal device supplying the law, independent waits and controlled signs from the same dynamics still requires a physical construction. What has been eliminated is the need for a stopwatch reading on every trial.
