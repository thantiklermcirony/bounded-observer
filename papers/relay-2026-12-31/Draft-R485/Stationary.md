# Every single journey loses the state. A train of them can carry almost one qubit each.

**Daniel John Murray · Bounded Observer R485 · 31 December 2026 · Written results and model checks**

[Main paper](Main.md) · [The memoryless case](Recurrent.md) · [Calculation](stationary.py) · [Recorded output](stationary.txt)

A box completely randomizes every qubit that passes through it. Sending the same qubit through twice, or a million times, gives exactly the same answer. Could a sender still transmit a quantum state through this box? Yes, if the environment carries a record from one use to the next. The difference can survive stationarity and even reversal symmetry of the entire random sequence.

## 1. An arbitrarily late first difference on a fixed qubit

**Theorem.** For any integer $L\ge2$ and any $\epsilon>0$ there is a stationary finite classical register, controlling one Pauli operation on each passing qubit, with all of the following properties.

* Every nonempty length of uninterrupted evolution of one qubit gives the completely depolarizing channel. Equality is as channels, including inputs entangled with a reference.
* Every experiment making at most $L$ consecutive calls, even with arbitrary adaptive quantum operations, agrees with a box drawing a fresh uniform Pauli at each call.
* A swap comparison first separates the boxes at call $L+1$. The mean gap can approach $\tfrac34(1-1/L)$.
* The correlated box permits certain recovery at an asymptotic rate of at least $1-\epsilon$ logical qubits per passing qubit. Independent complete depolarization transmits none.
* The stochastic process of Pauli labels has the same law under time reversal. The hidden chain can even be chosen mixing. A stronger requirement of adjoint symmetry on the **joint transition** leads to a different conclusion in Section 5.

The register advances once per call, including dummy carriers. Storage elsewhere does not advance it. No label or phase of its internal clock is reported. The rate refers to a block of $n$ fresh qubits passed in order, with unrestricted joint encoding and decoding, no side channel and no feedback. Exactness is required for every error word in the support. The swap experiment needs much less control. The register size is finite for each choice of $L,\epsilon$ and can grow substantially as these targets are tightened.

### Construction

Use two-bit labels in $`G=\{0,1\}^2`$ with addition modulo two, and write $P(a,b)=X^a Z^b$. Products add labels up to a scalar phase. A uniform label depolarizes, as the four conjugations cancel each traceless Pauli component.

Choose an integer $r\ge1$ and put $m=L2^r$. Make an auxiliary sequence $x_t$ by concatenating independent blocks of length $m$. Each block draws $L+r$ independent uniform labels $B_0,\ldots,B_{L-1},C_0,\ldots,C_{r-1}$. At index $bL+j$ within that block, with $b_a$ the binary digits of $b$, set

```math
 x_{bL+j}=B_j+\sum_{a=0}^{r-1} b_a C_a,\qquad
 0\le b<2^r,\quad 0\le j<L .
```

Choose the initial offset uniformly among the $m$ positions, independently of all block labels. At call $t$ apply $P(y_t)$, where
$$
                          y_t=x_{t-1}+x_t .
$$
A causal implementation keeps the offset, the current block's labels and the preceding $x$. It needs at most $`m\,4^{L+r+1}`$ classical states. Initialize them in the distribution just described. At each boundary draw the next independent labels. The device never inspects the input. The chain is stationary, with a periodic phase. We do not assume mixing.

Reversing a block replaces $b$ by $2^r-1-b$ and $j$ by $L-1-j$. This is the same block formula with $C_a$ unchanged and $`B'_j=B_{L-1-j}+\sum_a C_a`$. The transformation is bijective and preserves the uniform law. Reversing block order and the uniform offset thus preserves the whole law of $x$. The differences $y$ inherit reversal symmetry since their defining sum is symmetric in its two arguments.

### Why the usual observations miss it

Two distinct $x$ values have independent uniform distributions. Within a block, their coefficient vectors are distinct and nonzero, hence linearly independent over the two-element field. Between blocks they use independent labels. The product of the moves in a contiguous interval has label
$$
                       y_t+\cdots+y_{t+n-1}=x_{t-1}+x_{t+n-1}.
$$
It is uniform for every $n\ge1$, even conditional on the offset.

Any $L+1$ consecutive $x$ values are jointly independent. Within one block every residue $j$ is used once except one used twice. Its two addresses differ. In a vanishing linear combination every singly used coefficient must vanish by inspecting $B_j$. The two remaining coefficients would have to agree, and their different address bits force both to vanish. Across a block boundary each fragment has distinct residues and the two blocks are independent. Taking consecutive differences gives $L$ independent uniform Pauli labels. Adaptive operations on the carriers act on the same distribution of full paths in both boxes, so they cannot change this equality.

### What a bounded observer can measure

Measure the swap sign on two independent maximally mixed qubits, pass the first at call 1 and the second at call $L+1$, then measure the swap sign again. Use a spare carrier for intervening calls. By [the swap identity](../Draft-R484/Main.md) the product of signs has conditional mean

```math
  \frac{|\mathrm{Tr}(P(y_1)^\dagger P(y_{L+1}))|^2}{4}
    =\mathbf1_{\{y_1=y_{L+1}\}} .
```

For independent labels the mean is $1/4$. In the correlated box it is exactly

```math
        \frac14+\frac34\,\frac{(L-1)(2^r-1)}{L2^r}.
```

Indeed at offset $bL+j$ with $j>0$ and $b<2^r-1$, both labels are $B_{j-1}+B_j$. For $j>0$ at the last address they use different blocks. At $j=0$ two neighboring address transitions within a block differ by the nonzero binary difference of addresses $b-1,b+1$, giving a uniform difference of labels. At either end an independent neighboring block supplies that uniform difference. This proves the formula and the minimal call count. The sign product is a random outcome. Estimating its expected value experimentally needs repetitions or a justified sampling model.

## 2. A rate bound for certain recovery

For $n$ successive uses the $n+1$ raw values meet at most $b_n=1+\lceil n/m\rceil$ blocks. The set $\mathcal E_n$ of possible Pauli strings modulo scalar phase therefore obeys

```math
         |\mathcal E_n|\le m\,4^{(L+r)b_n}.
```

The receiver need never learn the register itself. It suffices to measure which error occurred while leaving the encoded state intact.

For completeness write $n$-qubit Pauli labels as $(u,v)$ of length $2n$ in bits. The commutation sign exponent with $(u',v')$ is $u\cdot v'+v\cdot u'$ modulo two. This alternating form is nondegenerate. Pick uniformly an $s$-dimensional linear space of mutually commuting labels, $s\le n$. For any fixed nonzero error difference, the probability it commutes with every selected label is
$$
                \frac{2^{2n-s}-1}{2^{2n}-1}<2^{-s}\quad (s>0).
$$
Each chosen space has a symplectic orthogonal space of dimension $2n-s$. All nonzero labels have the same probability of lying in it by symmetry. To see the symmetry, extend any nonzero vector to a paired basis by adjoining a vector with pairing one and repeating on the orthogonal complement. Mapping one such basis to another preserves the form.

There are fewer than $|\mathcal E_n|^2$ nonzero pair differences. Take
$$
                s=\lceil 2\log_2 m\rceil + 4(L+r)b_n .
$$
When $s\le n$ the union bound yields a choice for which every two different errors change different lists of eigenvalue signs. Take the simultaneous positive eigenspace of the $s$ independent Hermitian Pauli checks as the code. Its projector has trace $2^{n-s}$ since only the identity term in the product of projections has nonzero trace. After any supported error, measure the commuting checks, identify the corresponding error and undo it. This restores every input including entanglement with a reference, with certainty. This is the standard [stabilizer method](https://arxiv.org/abs/quant-ph/9705052) applied to the specific support.

Writing $k_n$ for the largest number of logical qubits that can be recovered exactly gives
$$
                \liminf_{n\to\infty}\frac{k_n}{n}
                  \ \ge\ 1-\frac{4(L+r)}{L2^r}.
$$
Choosing $r$ large at fixed $L$ proves the rate statement. A product of fresh completely depolarizing channels outputs one fixed state for every input and cannot recover even one qubit. The rate bound is an existence result. The number of possible error records in the construction may be too large for an economical decoder.

### Removing the periodic clock

One can make the register mix while keeping reversal symmetry of the observed sequence. For each independent block toss a fair coin. On heads add one additional independent uniform label at the beginning or end, choosing the side fairly. On tails leave the block unchanged. Thus lengths are $m$ and $m+1$. Start in the stationary distribution by choosing the initial block with probability proportional to its length times its original probability, then choosing its offset uniformly. This distribution is invariant since each particular offset of a given block has probability equal to the block's original probability divided by $m+1/2$. At a boundary the total outgoing probability is $1/(m+1/2)$ and the next fresh block has the original distribution.

The finite register recording block data, offset and preceding label mixes. On the supported states it is irreducible, since a block of the requisite type and labels can always be drawn after a boundary and the previous block can end with any specified label. A fixed block-start state with a fixed preceding label can return after its own block followed by one intervening block of either length, by choosing that intervening block's last value appropriately. These two possible return times differ by one. Thus the chain is aperiodic. Reversing the stationary sequence preserves the length-biased initial law, reverses the ordinary parts as before and interchanges the two equally likely sides for an extra label.

Every pair of distinct raw values remains independent and any $L+1$ consecutive raw values remain jointly independent, conditional on the block layout. Four raw positions entering the two endpoint increments are distinct since $L\ge2$. If an extra label occurs among them or if they split across ordinary blocks, their sum is uniform. In the split case at least one block contributes only one or two independent labels. Dependence is therefore confined to the same $(L-1)(2^r-1)$ positions in each ordinary part as before. The sign gap becomes

```math
                     \frac34\,\frac{(L-1)(2^r-1)}{m+1/2}.
```

The maximum number of blocks met by $n+1$ raw labels remains $b_n$. There are at most $m+1$ initial offsets, three layouts per block and at most $L+r+1$ labels to choose per block. Thus $|\mathcal E_n|\le(m+1)4^{(L+r+2)b_n}$. The same code argument gives rate at least $1-4(L+r+2)/m$, again arbitrarily close to one at fixed $L$. No uniform mixing rate across the family is assumed.

## 3. A finite example with all phases covered

Take $L=2,r=6$. Every uninterrupted journey completely depolarizes, and every two-call experiment agrees with independent noise. The third-call sign test has mean $317/512$ versus $1/4$. The asymptotic rate bound is $3/4$.

The [script](stationary.py) supplies a specific 96-qubit example with **36 exactly protected logical qubits**. The conservative large-block counting bound is not needed to certify this example. For each of 128 starting offsets it forms the binary span of the possible error strings on one Pauli coordinate. The second coordinate has an independent copy of the same span. The script constructs 60 independent commuting checks. On the sum of the two error spaces for each unordered pair of starting offsets, including equal offsets, it verifies that the map to the 60 commutation signs has rank equal to the dimension of the sum. Thus no nonzero difference is missed. All 8,256 offset pairs pass. The random seed in the script specifies a reproducible choice of observables. The verification uses exact ranks and covers every supported error, independent of any randomness in choosing those observables.

## 4. Another box protects a quantum state on the very first distinguishing call

There is no claim that the qubit example permits transmission as soon as its correlations are detectable. Here is a separate model in which those events coincide.

Use a nine-level carrier consisting of two three-level factors. At each step draw a fresh independent uniform label $w_t$ in the nine-element set of pairs modulo three. For $w=(a,b)$ write $U_w|j\rangle=\exp(2\pi i b j/3)|j+a\rangle$, with indices modulo three. Apply
$$
                         U_{w_t}\otimes U_{w_{t-L}}.
$$
The hidden register is a stationary queue of the last $L$ labels. For any $L$ consecutive calls all factor labels are independent, giving independent complete depolarization. The product along a single journey has labels equal to sums over two shifted intervals, up to global phase. Each interval contains an endpoint outside the other, so the two sums are independent and uniform at **every** positive length. In fact the same holds for any fixed finite nonempty subset of calls by the extreme points.

At call $L+1$ the first factor from call 1 and the second factor from call $L+1$ undergo identical $U_w$. In coordinates $s=i+j$ and $v=i-j$ on this pair, their joint action is
$$
                 |s,v\rangle\longmapsto
                  \exp(2\pi i b s/3)|s+2a,v\rangle .
$$
The coordinate transformation is invertible modulo three. The three-level state on $v$ survives exactly. The uniform average depolarizes $s$ and all unmatched factors independently, so this is also the largest possible protected dimension on that block. Any larger input maximally entangled with a reference would have to pass through a single three-level subsystem with all other outputs fixed, which cannot retain its Schmidt rank.

The difference is visible with full-carrier swaps even without access to the two internal factors. At each endpoint compare the moving carrier to its own idle reference by the two-sign test, with fresh mixed pairs and independent instruments. Each conditional mean is one if both factor labels vanish and zero otherwise. The product mean is $9^{-3}$ versus $9^{-4}$ since the two endpoints share one of their four labels. No smaller number of calls works. This example assumes the given queue direction. Only the first model above asserts reversal symmetry of the observed process.

## 5. A stronger equilibrium premise makes two calls decisive

Stationarity and reversal symmetry of recorded labels leave the above counterexample intact. A particular adjoint symmetry on the carrier and hidden register together gives a much stronger conclusion. The following result specifies that symmetry because equilibrium can mean several different things.

Let a finite hidden register start in a faithful density matrix $\tau$, independent of the incoming $D$-level carrier and all laboratory systems. On joint matrices take the inner product
$$
 \langle X,Y\rangle_\tau
 =\mathrm{Tr}\left[X^\dagger W^{-1/2}Y W^{-1/2}\right],
 \qquad W=I_D\otimes\tau.
$$
Suppose each joint channel $\Phi_a$ has a reversed button $\Phi_{\bar a}$ equal to its adjoint for this inner product. A button may be its own reverse. This is a detailed balance assumption on **joint** transitions. It implies $\Phi_a(W)=W$ by trace preservation of the reverse. For context on the related observable convention see [Fagnola and Umanità](https://arxiv.org/abs/0908.0967).

Let $V(X)=X\otimes\tau$ be the isometry from the carrier matrix space with ordinary Hilbert–Schmidt inner product. Its adjoint $`V^*`$ is partial trace over the register. Write

```math
 A_a=V^*\Phi_a V,\qquad
 B_a=V^*\Phi_{\bar a}\Phi_a V,\qquad
 F_a=(I-VV^*)\Phi_a V .
```

The one-call channel is $A_a$. The two-call forward and reverse channel is $B_a$. Orthogonal decomposition gives

```math
 B_a-A_{\bar a}A_a=F_a^*F_a,\qquad
 \delta_a=\mathrm{Tr}_{\rm matrix\ space}(B_a-A_{\bar a}A_a)
          =\|F_a\|_{\rm HS}^2\ge0.
```

Here positivity is as an operator on matrix space. Each trace divided by $D^2$ is a two-sign mean on mixed carriers. The first experiment keeps the register between calls. The second uses a genuinely fresh independent register for the reverse, preserving the travelling carrier and its reference. This comparison requires such a reset or an independent duplicate device. The trace formula follows by expanding swap in matrix units.

If all these gaps are zero then $\Phi_a V=VA_a$ for every button. Each call returns the environment exactly to its initial state with no correlations to the laboratory. The equality holds entrywise with arbitrary spectators. Induction on the calls, including on every branch of an adaptive measurement, gives precisely the memoryless process for every length. Conversely, a memoryless process agrees on these experiments and has zero gaps. A negative true gap would disprove at least one premise.

### Error control for a finite experiment

Suppose $\delta_a\le\delta$ for every button. An $n$-call protocol with arbitrary ancillary systems and adaptive classical choices has outcome distribution within total variation distance

```math
                   \min\{1,\,n\sqrt{D\delta}/2\}
```

of the memoryless prediction. The bound assumes no access to the hidden register.

To prove it, start one call with fresh $\tau$ and an arbitrary pure input on carrier and spectator. In Schmidt form denote its positive coefficients by $\sqrt{p_i}$. The difference from returning a fresh register with the reduced output is

```math
 Z=\sum_{ij}\sqrt{p_i p_j}\, F_a(|i\rangle\langle j|)\otimes |i'\rangle\langle j'|.
```

On the occupied spectator support put $W'=W\otimes\sum_i p_i|i'\rangle\langle i'|$. By Schatten Hölder applied to the three factors with outer factors $(W')^{1/4}$,

```math
 \|Z\|_1^2\le\mathrm{Tr}(W')\,
       \|(W')^{-1/4} Z(W')^{-1/4}\|_2^2
    =D\sum_{ij}\sqrt{p_i p_j}\,\|F_a(|i\rangle\langle j|)\|_\tau^2
    \le D\delta .
```

Convexity handles mixed inputs. Compare protocols with the first $j$ calls idealized, returning fresh $\tau$, and the remaining calls physical. Two consecutive hybrids enter the differing call with independent $\tau$, and all later operations contract trace distance when the entire record is retained. Summing yields the bound. Postselecting on a rare accepted record can amplify conditional differences, so this statement covers the complete output distribution.

The [calculation](stationary.py) checks the gap identity on diagonal states for a classical joint transition that either interchanges a visible and hidden bit or leaves them untouched with equal probabilities. The two-step trace gap on that diagonal subspace is $1/4$. A second transition with stationary hidden probabilities $1/3,2/3$ gives gap $5/36$ and checks the weighted inner product. The general operator bound is a written argument.

## Scope

[Finite memory channels](https://arxiv.org/abs/quant-ph/0305010), [operational tests for memory](https://arxiv.org/abs/1801.09811) and [stabilizer codes](https://arxiv.org/abs/quant-ph/9705052) have established literatures. The constructions here isolate which comparisons fail, what can still be transmitted, and one explicit equilibrium premise that repairs the inference. The models assume finite quantum dynamics and a clock. The scripts test mathematical examples. No experiment, independent verification of the general proofs or claim of historical priority is implied.
