# A record that must survive the return

**Daniel John Murray · Bounded Observer R398 · 30 December 2026**

[The four-state precursor](../Draft-R397/Tones.md) · [Calculation](four.py) · [Output](four.txt)

A source carries one fair bit. A receiver takes it, leaving the source blank. A tick later the bit has to come back with a reversed sign. If the record is lost while the source is blank, no procedure looking at the remaining state can predict the correct return better than chance.

One constant interaction achieves this task. The two signs participating in the transfer also give the strongest possible failure of the equal-interval test in R397. Three physical memory bits and a finite supply of clean storage let the same motion correct an error at each of several successive tick boundaries.

## 1. The smallest exchange

Work in units with $\hbar=1$. Label two qubits $f,s$ for receiver and source and put

```math
 R=Z_f,\qquad P=-Y_s,\qquad T=\pi/2,\qquad
 H_*=-\tfrac12 X_fX_s-\tfrac1{\sqrt2}(X_s+Y_fY_s).
```

This is the four-state generator in [Tones, section 2](../Draft-R397/Tones.md) conjugated by controlled NOT with control $f$ and target $s$. We choose a local source sign $P$ for this experiment. The pair $R,P$ has four one-dimensional joint answer spaces. Four is the smallest dimension allowing both signs to be specified independently in this way.

Write $A=X_fX_s$, $B=(X_s+Y_fY_s)/\sqrt2$. These are commuting Hermitian involutions, and

```math
 U=e^{-iTH_*}=i(I+iA)B/\sqrt2,\qquad
 \boxed{U^\dagger R U=P,\qquad U^\dagger P U=-R.}
```

Indeed both signs anticommute with $A$. Conjugation by $(I+iA)/\sqrt2$ in the Heisenberg picture takes them to $iRA=-Y_fX_s$ and $iPA=-X_fZ_s$. Conjugation by $B$ then gives $-Y_s$ and $-Z_f$.

At the tick times the joint answers evolve by $(r,p)\mapsto(p,-r)$. Each basis vector goes to the indicated vector up to a phase. The motion does not need an intervening read.

| Time | Receiver | Source |
|---|---:|---:|
| $0$ | $+1$ | $p$ |
| $T$ | $p$ | $-1$ |
| $2T$ | $-1$ | $-p$ |
| $3T$ | $-p$ | $+1$ |
| $4T$ | $+1$ | $p$ |

At $T$ the state of the source is identical for both possible input bits. Replace the receiver by any fixed state independent of $p$ while discarding its former contents. The entire remaining state is now independent of $p$. Any subsequent fixed processing has the same output law for both inputs. Its chance of returning the required $-p$ is exactly $1/2$ for a fair bit and a compulsory binary answer. This argument excludes any additional copy, external record or access to the discarded memory. The replacement is a counterfactual intervention. It is absent during successful operation.

In a separate diagnostic, measure $R$ at $0,T,2T$ with ideal binary Lüders reads and discard the middle answer. In Heisenberg coordinates the list is $R,P,-R$, which commute. The outside answers are always opposite for every initial state. The same holds for the source list $P,-R,-P$. In the [R397 class](../Draft-R397/Spectrum.md) the mean outer product for a single repeated label at equal intervals is a mixture of squares and must be nonnegative. Here it is $-1$. The very operators that carry the record violate the restriction. A conclusion about other observables or the energy spectrum alone would be stronger than this test allows.

## 2. A speed bound for this four-state task

Any unitary mapping these four one-dimensional joint answer spaces by the indicated cycle is a four-cycle with phases on the arrows. Its fourth power is a common scalar, and a single starting vector visits four orthogonal directions. Thus all four fourth roots of that scalar are eigenvalues. The shortest arc containing the four eigenphases has length $3\pi/2$. For any constant Hermitian generator $H$ implementing this cycle in duration $T$,
$$
 (\lambda_{\max}(H)-\lambda_{\min}(H))T\ge3\pi/2 .
$$
The spectrum of $`H_*`$ is $-3/2,-1/2,1/2,3/2$, attaining the bound. For example, the signs $A,B$ have all four joint eigenvalue pairs since $A,B,AB$ are traceless. This is a spectral width bound for the specified cyclic transformation. It does not determine free energy, the cost of a reset or the cost of a clock.

## 3. Correction by the same continuing motion

Use three physical receiver bits. Decode each three-bit word reversibly into its majority $f$ and a four-valued syndrome $d$. A syndrome of zero denotes unanimity. Otherwise $d=1,2,3$ names the odd bit. Each pair $(f,d)$ reconstructs one word by starting with three copies of $f$ and flipping the indicated position if needed. The majority sign on the physical receiver is
$$
 M=(Z_1+Z_2+Z_3-Z_1Z_2Z_3)/2.
$$
Add $L-1$ extra four-state slots, with $L\ge2$. The syndrome is slot zero of a length-$`L`$ register. Write $D$ for the basis permutation giving this decoded description and $S$ for the shift $(d_0,\ldots,d_{L-1})\mapsto(d_{L-1},d_0,\ldots,d_{L-2})$.

A finite constant generator for the shift is
$$
 E_k=\frac1L\sum_{j=0}^{L-1}e^{2\pi i kj/L}S^j,\qquad
 K=\frac{2\pi}{LT}\sum_k k E_k ,
$$
where $k$ runs through $L$ consecutive integers starting at $-\lfloor L/2\rfloor$. The $E_k$ are the orthogonal spectral projections of the shift and $e^{-iTK}=S$. Install

```math
 H_{\rm live}=D^\dagger(H_*\otimes I+I\otimes K)D .
```

The change of coordinates specifies a fixed Hamiltonian. There is no scheduled decoding or correction gate. The two decoded terms commute, giving a tick map $D^\dagger(U\otimes S)D$. The majority and source therefore obey $M(T)=P$ and $P(T)=-M$ even for a used tape. This remains the same forbidden equal-interval experiment in clean operation.

The physical action on basis states is simple. The source receives the opposite of the incoming majority. The receiver gets three copies of the old source bit, modified only by the incoming syndrome from the last slot. The old syndrome moves into the tape. These operations preserve all information, including which bit was wrong. In the physical coordinates the syndrome mechanism couples directly to the three bits whose errors it removes.

Begin with a unanimous receiver and all additional slots zero. Allow either no error or one physical receiver bit flip immediately before each tick interval. For the first $L-1$ intervals the incoming syndrome is always zero, since none of the newly stored syndromes can have travelled all the way back. A single fault leaves the majority unchanged. By induction the next source sign is correct and the receiver word is unanimous after every such interval, for every fault history. In particular, if $L\ge3$, an error in the receiver during the midpoint handoff can be corrected before the bit is returned. On a clean midpoint the side slots contain no copy of the bit, so the erasure argument still applies to loss of the whole receiver.

## 4. Resources and a failure at exhaustion

There are $2L+2$ physical qubits including source and receiver, of total dimension $4^{L+1}$. The receiver begins with one known majority and two clean syndrome bits, and the tape contributes another $2(L-1)$ clean bits. The worst-case guarantee spends one fresh four-state slot per interval. The width of $H_{\rm live}$ times $T$ is $3\pi/2+2\pi(L-1)/L$. The two decoded spectra add independently, and a word with a single nonzero slot has a length-$`L`$ orbit, so every shift eigenphase occurs. The bounded width does not imply bounded wiring complexity. The shift generator may couple distant slots.

The clean-output guarantee can fail on interval $L$. With $L=3$, flip position 1 before the first interval and introduce no error on the next two. The stale syndrome returns at the end of interval 3 and creates an odd first bit. Flip position 2 before interval 4. The majority is now incorrect and the next source answer is wrong. There is no permanent entropy sink. Without faults the machine repeats on clean storage for arbitrarily many cycles.

This construction protects one classical bit for a specified fault model. It assumes fault-free source and tape, known timing, the given interaction, and clean preparation. It does not cover arbitrary faults during the continuous evolution, erase entropy for free or explain the emergence of a living observer. It shows a precise sense in which a record can be causally indispensable and actively restored in a finite world outside the R397 reconstruction.

[The numerical check](four.py) exponentiates the four-state and 256-dimensional generators, checks all 256 basis transitions for $L=3$, and uses the resulting permutation rule to enumerate fault histories for $L=3,5$. It also checks the exhaustion example. The [recorded values](four.txt) are synthetic.
