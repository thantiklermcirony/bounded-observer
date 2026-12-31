# Can noise leave a Bell violation after every history?

**Daniel John Murray · Bounded Observer R485 · 31 December 2026 · Written theorem and finite checks**

[Main paper](Main.md) · [Recurrent support](Recurrent.md) · [Reversible case](../Draft-R484/Access.md) · [Exact calculations](correlations.py) · [Output](correlations.txt)

A device may drain one level into another, so that even a fully mixed input develops a preference. Can two observers still use the parts of the device that retain quantum information? There are two different meanings of survival.

* **Uniform survival.** A fixed experiment maintains a Bell score at least $2+\epsilon$ for some $\epsilon>0$ across every tuple of finite hidden histories.
* **Pointwise survival.** A fixed experiment beats two for each such tuple. The margin can approach zero as the histories lengthen.

The first property holds with three travelling carriers on each side exactly when a quantum bit can be stored with certainty. If storage fails, **no finite carrier count** gives uniform survival. The second property can hold even when no quantum bit survives indefinitely. Sections 5–7 give one explicit model with score $2+2^{-L}/8$ at every finite exposure count $L$. All these statements assume fresh, independent channel calls. They do not cover a common environment carrying state across calls.

## 1. Uniform survival and recurrent multiplicity

Take the [R484 Bell task](../Draft-R484/Access.md), replacing the buttons by arbitrary fixed completely positive trace-preserving channels on $D$ levels. The source starts with independent mixed carriers. It may call buttons, permute carriers and perform projective swap measurements with the Lüders update. A herald is a success signal decided before either party chooses a setting. The source must succeed with positive probability. The distributed carriers undergo independently chosen arbitrary finite button words, including the empty word. No quantum system bypasses this stage. Alice and Bob choose independent settings $`x,y\in\{0,1\}`$, use the same controls locally and report signs. Fresh mixed auxiliaries and classical records are allowed. There is no communication or rejection of trials during readout. Using mean products $E_{xy}$ on heralded preparations, the score is
$$
             \mathcal B=-E_{00}+E_{01}+E_{10}+E_{11}.
$$
The classical bound follows by assigning a pair of signs on each side. One of the sum and difference of Bob's signs vanishes. Shared randomness preserves the bound.

Mix identity and every button with fixed positive probabilities. Write $M$ for this channel and $E=\lim_{t\to\infty}M^t$ for its reset. The [recurrent decomposition](Recurrent.md) on $`R=\mathrm{supp}\, E(I/D)`$ has factors $A_i,B_i$ of dimensions $n_i,m_i$. On inputs supported on $R$,

```math
 E(X)=\bigoplus_i\tau_i\otimes\mathrm{Tr}_{A_i}X_{ii},\qquad
 E(I/D)=\bigoplus_i \tau_i\otimes s_i .
```

Here $\tau_i$ has trace one. Each $s_i$ retains its sector probability as its trace. In fact
$$
                 s_i\ge (n_i/D) I_{B_i}
$$
because $I/D\ge R/D$ yields $E(I/D)\ge E(R/D)$. All individual buttons preserve every $B_i$ in its sector.

**Necessity.** If every $m_i=1$, the entire range of $E$ consists of sums of the fixed states $\tau_i$ on orthogonal sectors. Even from transient inputs it is a measurement followed by preparation. The probabilities come from pairing the input with $E^\dagger$ applied to each sector projection, giving positive effects summing to identity. Independent application on all travelling carriers leaves a separable state across the two parties. A uniform margin across all histories would persist under independent random words of length $t$ on each carrier, and hence in their limit. That contradicts the classical bound on the separable state. This argument allows arbitrary encoders, readouts and finite ancillary systems subject to the same transmission restriction.

**Sufficiency.** If any $m_i\ge2$, three carriers per side suffice by the next three sections. Extra carriers can be ignored. This gives the worst-case carrier requirement across devices admitting storage. The reversible examples in [R484](../Draft-R484/Access.md) already require three on each side. A transient source of reference states can change the minimum for a particular device.

## 2. Detecting a swap without a preferred direction

First work with ideal independent resets. For two equal sectors use a physical swap measurement between two resets on each carrier. Denote the multiplicity swap by $S_B$ and its projectors by $P_\lambda=(I+\lambda S_B)/2$. For physical sign $s$ the operation on the multiplicities, with possible spectators, is

```math
 X\longmapsto \sum_{\lambda=\pm1}
      \frac{1+s\lambda\,\mathrm{Tr}(\tau_i^2)}2\,P_\lambda X P_\lambda.
```

Indeed in the $\lambda$ branch one projects the moving factors onto $(I+s\lambda S_A)/2$. Opposite projectors have zero cross trace. The swap expectation on $\tau_i\otimes\tau_i$ is $`\mathrm{Tr}\,\tau_i^2\ge1/n_i`$. Repeating the pair test gives conditionally independent signs with this mean times $\lambda$. For unequal labels the two orders are orthogonal and the next resets erase the cross terms. Either sign is fair and the two labels remain unequal.

With $r$ readings declare positive or negative when the average exceeds $1/(2D)$ or falls below $-1/(2D)$, respectively. Otherwise report unequal. As in R484, the probability of an incorrect report is at most $e_r=2\exp[-r/(8D^2)]$. Conditional on an ideal multiplicity sign, the later reports leave its projected state intact. This implements an ordinary physical test to arbitrary accuracy. No signed preparation is used.

## 3. A certificate for every population distribution

Start six independently mixed carriers with independent resets. Use the ten logical tests of R484, retaining the indicated signs in order and rejecting all other outcomes,
$$
    13-,\quad26-,\quad45-,\quad24+,\quad12+,\quad36+,
          \quad56+,\quad45-,\quad24+,\quad15+ .
$$
In the ideal logical test equal labels stay equal. The connected test graph forces every accepted branch to use one common sector. A negative test rules out a one-dimensional multiplicity. Send slots 123 to Alice and 456 to Bob. Alice tests 12 or 23 and Bob tests 45 or 56. Any unequal readout in the approximation returns positive. Intervening histories can change moving factors but leave accepted multiplicity states unchanged.

In sector $i$ the unnormalized initial multiplicity state is $s_i^{\otimes6}$. It commutes with every permutation. Write $Y=KK^\dagger$ where $K$ is the chronological product of the ten factors $I\pm S_{ab}$, latest on the left. Define the score operator $C=-S_{12}S_{45}+S_{12}S_{56}+S_{23}S_{45}+S_{23}S_{56}$. For eigenvalues $u$ of $s_i$ set
$$
        P(u)=\mathrm{Tr}(Y s_i^{\otimes6}),\qquad
        H(u)=\mathrm{Tr}(CY s_i^{\otimes6}).
$$
Each permutation with cycle lengths $l_1,\dots,l_b$ contributes $\prod_c\sum_j u_j^{l_c}$. Thus the two traces are homogeneous symmetric polynomials. The table gives coefficients of **each distinct monomial** of the indicated type. For instance 321 means $u_a^3 u_b^2 u_c$ for any three distinct indices. To compute a coefficient, assign each cycle one index and count assignments with the required totals, weighting by the permutation coefficient. [The script](correlations.py) implements this integer rule and independently evaluates the six-slot matrices at small dimensions.

| Powers | $P$ | $H$ | $H-2P$ |
|---|---:|---:|---:|
| 6, 51, 42, 411 | 0 | 0 | 0 |
| 33 | 185856 | 464640 | 92928 |
| 321 | 216576 | 504480 | 71328 |
| 3111 | 248064 | 544896 | 48768 |
| 222 | 247296 | 544320 | 49728 |
| 2211 | 495360 | 1089216 | 98496 |
| 21111 | 806400 | 1714944 | 102144 |
| 111111 | 1428480 | 2966400 | 109440 |

The coefficient ratios give $H\ge (515/248)P$. The total success probability is $p=\sum_i P(u^{(i)})/4^{10}$ and $p\mathcal B=\sum_i H(u^{(i)})/4^{10}$. In a repeated sector any pair of distinct eigenvalues supplies the 33 monomial of weight at least $D^{-6}$. Hence
$$
             p\ge\frac{363}{2048D^6},\qquad
       p(\mathcal B-2)\ge\frac{363}{4096D^6}.
$$
These bounds on the ideal protocol are sharp over the whole class by the reversible examples of R484. The six-test shortcut from the two-level example there cannot be used across all sectors. For three equal populations it yields only $21/13$, while the ten-test sequence yields $1293/548$.

## 4. A finite implementation and a way to choose its length

Replace each reset with an independent length-$`t`$ word sampled from the lazy mixture defining $M$. Ignore the sampled letters. Put $`\eta_t=\|M^t-E\|_\diamond`$. In finite dimension the convergence of the lazy average is exponential up to polynomial factors from Jordan blocks. For each setting pair the total variation distance between the records of herald and answers and the ideal records is at most
$$
          \delta=12 e_r+[6+24(r+1)]\eta_t .
$$
Use a union bound until the first erroneous sign or label across ten source and two readout blocks. Replace the six initial resets and the $2(r+1)$ individual resets per block one at a time. The diamond norm allows spectators, and subsequent physical operations including the unknown histories cannot increase trace distance. This bound allows redundant initial resets. It applies uniformly to all history tuples.

Use the herald indicator in each score contribution, so a failed preparation contributes zero. Each product mean changes by at most $2\delta$, and the herald probability by at most $\delta$. Consequently $\delta<363/(40960D^6)$ guarantees positive herald probability and a uniform margin. Taking $r=t$ sufficiently large works for every fixed family.

**Calibration with exact means.** A reader with the exact polynomial for $E$ in [Recurrent](Recurrent.md) can bound the required norm using only swap tests. Write $Q=M^t-E$. Measure swap signs on two fresh mixed carriers before and after applying independent signed expansions of $Q$ on both slots. Restoring the signed weights gives the mean

```math
  D^{-2}\mathrm{Tr}\big[S(Q\otimes Q)(S)\big]
       =D^{-2}\sum_{a,b}\|Q(|a\rangle\langle b|)\|_2^2 .
```

Expand the swap in paired matrix units and use that $Q$ preserves adjoints. Calling the sum on the right before normalization $h$, we have $\eta_t\le D\sqrt h$. Indeed the Hilbert–Schmidt induced norm is at most the Frobenius norm of the superoperator, unchanged as an induced norm on adding an identity spectator. On a $D$-level reference the output trace norm is at most $D$ times its Hilbert–Schmidt norm. A reference of this size suffices for distinguishing two channels by Schmidt decomposition as in [R484](../Draft-R484/Access.md). Thus one can choose finite lengths without a prior gap value in the exact-mean model. Signed data select the lengths only. Actual heralds and Bell scores use positive physical probabilities. No uniform noisy calibration guarantee follows.

## 5. A vanishing margin can persist for every finite tuple

Here is a separate example with no repeated recurrent sector. It uses a large but finite local carrier dimension, a finite button list and seventeen travelling carriers per party. Its preparation is extremely inefficient. Its purpose is to distinguish two quantifiers.

First consider the following effective four-level experiment on each side. Let

```math
 X=\begin{pmatrix}1&0&1&0\\0&0&1&1\\1&1&0&0\\0&1&0&1\end{pmatrix},
 \qquad |\psi\rangle=\frac{1}{\sqrt8}\sum_{i,j=0}^3 X_{ij}|i,j\rangle .
```

A coherent party measures the pair of observables $(Z,U)$ according to the setting. A party that has lost coherence receives a classical measurement in the displayed basis and reports according to $(Z,Y)$. Here

```math
 Z=\mathrm{diag}(1,1,-1,-1),\quad
 Y=\mathrm{diag}(1,-1,1,-1),\quad
 U=\begin{pmatrix}1&0&0&0\\0&0&0&-1\\0&0&1&0\\0&-1&0&0\end{pmatrix}.
```

For any pair $A,B$ the product mean is $\mathrm{Tr}(X^\top A X B^\top)/8$. Substitution gives the four CHSH scores

```math
\begin{array}{c|cc}
 &\text{coherent}&\text{classical}\\ \hline
 \text{coherent}&17/8&2\\
 \text{classical}&2&2
\end{array}.
```

The exact saturation in both mixed cases matters. A small fixed deficit in either case could defeat the example over long histories.

### The actual buttons

Each physical carrier has three orthogonal spaces $K,S,F$. The workspace $K$ is used only at the source. The signal space $S$ has eight basis letters $a=(i,b)$ with $i=0,\ldots,3$ and a sign bit $b=0,1$. The flag space $F$ has nine basis states, one $f_a$ for each letter and a separate neutral $`f_*`$. Use a single exposure button. On $S\oplus F$ it acts with probability $1/2$ as identity and otherwise as the following measurement and preparation channel. Measure in the letter and flag basis, send letter $a$ to $f_a$, and leave every measured flag in its own basis state. Take identity on $K$ with coherences across the split discarded. Other buttons are the individual sign flips on flag levels and the finite workspace controls specified in Section 7. All workspace controls act as identity on $S\oplus F$ when the input lies there.

A button can drain all of $K$ into $`f_*`$. No button returns any flag to $K$ or $S$. The exposure drains $S$ and damps all flag coherences. In any positive mixture of all buttons with identity, stationarity forces zero weight in $K$, then zero in $S$, and a diagonal flag state. Every flag itself is stationary. Thus every recurrent multiplicity is one.

## 6. Realizing the readout with swaps and phase buttons

Represent $Z$ and $U$ as permutations $a_0,a_1$ of the eight signed letters. A signed matrix taking $|i\rangle$ to $(-1)^c|j\rangle$ sends $(i,b)$ to $(j,b\mathbin{\mathrm{xor}} c)$. These two involutions generate a group $G$ of order eight, verified by closing their table in [the calculation](correlations.py). Give each party sixteen signal slots labelled $(g,d)$ with $g\in G$ and $d=1,2$. The word $w_a$ has letter $g(a)$ in both slots for $g$. Encode
$$
         |i\rangle\longmapsto
         (|w_{(i,0)}\rangle-|w_{(i,1)}\rangle)/\sqrt2 .
$$
A seventeenth carrier is the neutral flag $`f_*`$. The source prepares the encoded $|\psi\rangle$ and these two neutral flags.

For setting $x$, the slot permutation $(g,d)\mapsto(ga_x,d)$ is a product of disjoint swaps. Measure the individual signs and retain their product. On coherent words the permutation takes $w_a$ to $w_{a_x(a)}$. Therefore its product sign realizes exactly the required logical observable. Refining this measurement into individual signs preserves its product probabilities.

A single signal erasure on that side dephases the complete local signed-letter code because each position separately is an injective function of $a$. Conditioned on the erased positions, this gives the same remote state as a local computational-basis measurement with a random sign bit. The party must now use the classical answer. After the swap tests a flag in position $(g,d)$ may have come from either member of that pair. For either origin, applying $g^{-1}$ to its letter recovers $a$ or $a_x(a)$. Both give the same classical sign for setting $x$. Indeed $a_0$ preserves $i$ and $a_1$ only exchanges the two indices 1 and 3 whose $Y$ entries agree.

**How to find a flag.** For a pair of carriers measure swap parity, apply a single-level phase flip to the first, and measure parity again. On the subspace with exactly one occurrence of the marked level, conjugating the flip by the swap gives its negative. Therefore parity changes. With zero or two occurrences it stays unchanged. Further such comparisons on that pair preserve the unordered categories. Use the neutral reference as one member of the pair and scan the signal slots, testing the eight nonneutral flag markers. Until the first detection the reference stays in the unmarked space, even if a comparison exchanged it with a signal. On detection return the classical sign just specified. If no flag is detected return the original product of signs. The later scan cannot change already recorded product statistics on the no-erasure branch. All scans terminate without postselection.

Let $L$ count all exposure-button applications on the 32 signal slots across both parties, with any other buttons inserted in any order. The probability of no erasure anywhere is $2^{-L}$. Further exposures never remove an existing flag, and phases on measured flags have no effect. The four scores in Section 5 therefore give
$$
                         \boxed{\mathcal B=2+2^{-L}/8}.
$$
Every finite tuple beats two, but the infimum is two. In particular the guaranteed margin of Section 1 cannot be dropped in the general nonunital model.

## 7. Exact heralded preparation using only local buttons and swaps

This construction supplies the state in Section 6 from independent fully mixed carriers. It also explains why allowing the source simply to assume the displayed entangled state would leave a gap.

**Initialize.** Choose two distinct workspace basis levels. Start a fresh pair, measure swap parity, and demand a parity change on the first level's phase test and another change on the second. This selects exactly one occurrence of each by the same parity argument. It has positive probability. A workspace reset channel maps all of $K$ to a chosen logical zero on each carrier. Thus pure logical zeros are available at the source by heralding. Convert two into neutral references using the drain button. The other 32 remain workspace carriers.

**One controlled reflection.** Reserve an eight-level logical subspace and two disjoint eight-level temporary subspaces in $K$. On a pair embed the two logical inputs into the two temporary spaces by separate local unitaries, denoting the resulting basis vectors by $A_x,B_y$. Project the pair onto positive swap parity. Apply local unitaries whose components back into the logical space are the following maps for chosen logical indices $a,b$,

```math
\begin{array}{c|cc}
 & A_x & B_y\\ \hline
 \text{first carrier}& |x\rangle/3 & \delta_{yb}|a\rangle/3\\
 \text{second carrier}&-2\delta_{xa}|b\rangle/3 & |y\rangle/3 .
\end{array}
```

Each row defines a contraction $V$ on the 16-dimensional input, since $VV^\dagger$ has norm at most $5/9$. Add the component $\sqrt{I-V^\dagger V}$ into a fresh 16-dimensional failure subspace for that invocation and side. The combined isometry extends to a workspace unitary. On both logical outputs the operation is exactly
$$
          |x,y\rangle\longmapsto
             \tfrac1{18}(1-2\delta_{xa}\delta_{yb})|x,y\rangle.
$$
The two terms come from the identity and swapped paths. Local changes of basis thus realize a reflection on any specified target vector conditional on one control value. All later workspace unitaries fix all earlier failure subspaces pointwise.

**Assemble the words.** Use the first identity slot on each side as the seed of its word. Prepare Alice's seed in the signed uniform superposition of eight labels, with amplitude $(-1)^b/\sqrt8$ on $(i,b)$. For each of those eight control values condition a reflection on Bob's seed that sends its zero to
$$
         \tfrac12\sum_{j,c} X_{ij}(-1)^c|j,c\rangle .
$$
For real unit vectors $u,v$, reflection in the plane perpendicular to $u-v$ takes $u$ to $v$ when they differ. Thus one controlled reflection per control value suffices. To fill any of the other fifteen slots on either side, conditionally send its zero to the specified $g(a)$ for each seed value $a$. One of the eight desired values is already zero, so at most seven controlled reflections suffice per slot. The ideal logical branch has used $8+2\cdot15\cdot7=218$ controlled reflections. It gives exactly the two encoded words in the desired superposition, with an overall nonzero amplitude.

**Detect all failures at the end.** Every failure subspace is used for exactly one carrier at exactly one invocation. The local unitaries thereafter preserve it and a swap only transports its occurrence. Thus a failure marker occurs at most once across all slots, and once created cannot disappear. For each final duplicate pair require positive swap parity, then use a phase flip on each possible failure subspace of the first carrier in turn, requiring parity to remain positive after every flip. The parity rule for a single level also holds for a marked subspace. Each nonempty failure pattern is eliminated since one of its markers occurs in exactly one member of some pair. The good branch is symmetric on each duplicate pair, so it survives intact. This last step is why slots were duplicated.

Finally a workspace channel embeds the logical eight levels isometrically in $S$, sending residual workspace levels to $`f_*`$ and acting as identity on inputs already in $S\oplus F$. These alternatives can use separate Kraus operators. All workspace resets, drains and unitaries have the stipulated identity action outside $K$. Only finitely many specific unitaries and phase flips from this circuit are included as buttons. A workspace dimension $8+16+2\cdot218\cdot16$ suffices. Including signals and flags gives $D=7017$. After initialization the success probability of the selected preparation branch is $18^{-436}$. The branch is complete before distribution and settings. This tiny probability rules out a practical interpretation of the construction.

The [saved checks](correlations.txt) cover the polynomial coefficients, direct two- and three-level calculations, power-of-two score formula, signed group action, routing of erased flags, controlled logical block and seed reflections. They do not simulate the full 34-carrier circuit. The dilation, marker and limiting arguments are written proofs. The construction has no experimental validation.
