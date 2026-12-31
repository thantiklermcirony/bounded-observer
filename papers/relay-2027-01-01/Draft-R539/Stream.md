# How much of the past must a streaming reader keep?

**Daniel John Murray · Bounded Observer R539 · Paper theorem**  
[Direct checks](stream.py) · [Transcript](stream.txt)

A reader can improve its final answer by choosing which record comes next, even when **everything it has observed so far gives zero information about the answer**. In a five-record example the best fixed order succeeds with probability $9/16$. The adaptive reader reaches $19/32$, the limit even for a reader holding all five records at once. The physical constraint here is the energy range over which a memory can carry coherence from one input to the next.

## 1. Two histories

Use $n$ labelled carriers. The occupied input levels of carrier $j$ have energies $0,c_j$ for positive integers $c_j$. In the basis of bit strings $z$ let $E(z)=\sum_j c_j z_j$, let $\bar z$ be the bitwise complement, and put $N=2^n$. Write $S$ for strings satisfying $E(z)=E(\bar z)$. Consider equally probable preparations of sign $s=\pm1$,

$$
 \rho_s=N^{-1}\left(I+s\sum_{z\in S}|z\rangle\langle\bar z|\right).
$$

Here $I$ denotes the identity on the occupied input subspace. Each complementary pair in $S$ gives a single eigenvalue $2/N$ and a zero. Outside $S$ each eigenvalue is $1/N$. These are normalized, positive and stationary for the additive energy. Every proper subset has exactly the same maximally mixed state for both signs. Tracing out even one position kills every off-diagonal term.

One preparation chooses $n$ signs uniformly conditional on their product $s$, prepares the corresponding local equal-amplitude superpositions with those relative signs, then removes coherence between different total energies. The sign mixture leaves only the diagonal and the complementary paths. A common phase uniformly sampled on more than $\sum c_j$ points implements the final removal. This source specifies its own preparation resources.

**Stationary temporal case.** With all $c_j=1$ the state is unchanged by cycling a tape of $n$ carriers. Unread tape rotation is reversible. Every window of $n-1$ distinct successive sites looks independent. Even adaptive access to fewer than $n$ distinct sites gives the same transcript law, since each branch only involves a proper marginal. At even $n$ a complete pass distinguishes the sources. At odd $n$, $S$ is empty and this particular test family has no signal. For the five unequal gaps below the labels are fixed and can be addressed in different orders. Cycling their positions while keeping the gaps fixed is a different operation.

**Source cost.** A deterministic classical source supplying all $n-1$ fair sign observations on distinct positions needs at least $2^{n-1}$ initial alternatives by counting, attained by the parity ensemble before phase averaging. For the actual quantum output the exact dimension of a purifying register is $N-|S|/2$ by rank. Give every normalized eigenvector of energy $e$ with positive weight a distinct partner of energy $\sum c_j-e$. Their Schmidt sum is a pure state of one total energy, obtainable from a ready vector in that sector by a unitary in the sector. The sign can select the unitary by a sealed binary control. In the uniform tape case rotation permutes these eigenvectors up to signs. The corresponding conjugate action on the partners leaves the purification unchanged. The replay checks the rotations. This charges the hidden degrees of freedom to the model. It supplies no infinite sequence of fresh tapes.

## 2. Exact storage theorem

An instrument consumes one carrier at a time, with no later access to spent outputs. Every operation is covariant under common time translations. Energy-conserving gates with stationary, initially independent auxiliaries suffice. Between arrivals the entire accessible coherent memory has energy span at most $W$, a nonnegative integer in the same units. Arbitrary neutral degeneracy and classical account keeping are permitted. All persistent coherent references count toward $W$. Fresh auxiliaries cannot share a hidden reference. The order is fixed or chosen classically from previous observations. Unread sites remain untouched. There are no coherent queries in superposition over different orders.

For fixed order, renumber the carriers accordingly. Define

```math
 d_j(z)=\sum_{i\le j} c_i(2z_i-1),\qquad
 A=\#\{z:d_n=0,\ |d_j|\le W\ \text{at every cut}\}.
```

Then the maximum correct sign probability is exactly

$$
 P_{\rm correct}=\frac12+\frac{A}{2N}.
$$

**Necessity.** A prefix operator $|z_{1:j}\rangle\langle\bar z_{1:j}|$ acquires phase $e^{-it d_j}$ under translation. Covariance carries this phase into the memory. Every entry between memory energies $e,f$ acquires phase $e^{-it(e-f)}$. Where $|d_j|>W$ no matching entry exists, so the entire operator vanishes. No later operation can restore that term. Classical outcomes obey the same argument separately in each branch. This is the mode restriction of [Marvian and Spekkens](https://arxiv.org/abs/1312.0680), applied at every cut.

For a yes effect $F$, the sign advantage over half is $N^{-1}\sum_{z\in S}\mathrm{Re}\langle\bar z|F|z\rangle$. Since $2F-I$ is a contraction, each term in the sum is at most $1/2$. Only the $A$ surviving paths can contribute.

**Attainment.** A memory label $(d,b)$ carries energy $r(d)=\max(0,d)$ and the first input bit $b$. The symbol $d$ is internal bookkeeping. There is no negative physical energy. From a separate blank state the first bit $x$ sets $d=c_1(2x-1)$ and $b=x$ if within range. On each later arrival set

$$
 d'=d+c(2x-1),\qquad
 g=r(d)+cx-r(d').
$$

A surviving transition keeps $(d',b)$, emits energy $g$ into a spent ladder $0,\ldots,c$, and emits the neutral label $x\mathbin{\mathrm{xor}} b$. The formula gives $0\le g\le c$. Complementary inputs have exactly the same $g$, since $r(d)-r(-d)=d$. Their neutral labels also agree. The first step emits a common launch label and zero energy. Keep a failure flag if the width is exceeded, routing the incoming energy into the spent system and recording enough labels there for reversibility.

The good update is injective since $b$ and the emitted label recover $x$, then $d'$ recovers $d$. Any injection of basis states within each total energy extends to a permutation by pairing unused inputs and outputs. At the end project onto $d=0$ with tag $(|0\rangle+|1\rangle)/\sqrt2$. A surviving complementary pair reaches the same spent state with opposite tags. This gives precisely $1/2$ on each surviving off-diagonal entry of the induced effect. Its yes probabilities are $A/N$ for the positive sign and zero for the negative sign.

For unit gaps and $W\ge1$ the explicit register uses $4W+5$ basis labels, comprising a blank, $2(2W+1)$ active labels and two failure labels of charges zero and $W$. Overflow occurs only at the two boundaries. Each spent bit has eight neutral tag choices in the replay. At $W=0$ constant guessing suffices. Width is optimized here. No minimum is claimed for dimension or for the discarded tag space.

## 3. Uniform arrivals

For $n=2m$ equal unit gaps, $A$ counts walks from zero back to zero confined to $[-W,W]$. The path adjacency matrix has sine eigenvectors with components proportional to $\sin(\pi j r/(2W+2))$ at sites $r=1,\ldots,2W+1$. The sine addition formula gives eigenvalues $2\cos(\pi j/(2W+2))$. At the central site only odd indices contribute, each with squared amplitude $1/(W+1)$ after normalization. Hence

```math
 A=\frac1{W+1}\sum_{\substack{1\le j\le 2W+1\\j\ \mathrm{odd}}}
 \left(2\cos\frac{\pi j}{2W+2}\right)^n .
```

Width $m$ is necessary and sufficient to reach all $\binom{2m}m$ central paths. The first $m$ ones followed by $m$ zeros require this width. No returning walk can go farther. At width one only $2^m$ paths survive.

## 4. The best order can depend on an uninformative result

For remaining multiset $R$ of gaps and current magnitude $h=|d|$, put $B(R,h)=0$ outside the width, $B(\varnothing,h)=\mathbf1[h=0]$ inside it, and otherwise

```math
 B(R,h)=\max_{c\in R}
 \big(B(R\setminus\{c\},h+c)+B(R\setminus\{c\},|h-c|)\big).
```

Here removal takes one occurrence. With classical adaptive choice the same success formula holds with $A=B(R_{\rm initial},0)$.

For the upper bound split the signed decision observable into contributions $D_\pi=F_{\pi,+}-F_{\pi,-}$ for complete orders $\pi$, with order effect $G_\pi=F_{\pi,+}+F_{\pi,-}$. Each off-diagonal entry has magnitude at most the geometric mean of the two corresponding diagonal entries of $G_\pi$, by positivity and Cauchy–Schwarz. Overflows kill the contribution as above. Bound the geometric mean by the arithmetic mean and sum over complementary paths. The resulting bound on $2P_{\rm correct}-1$ is the probability of a surviving return when the same policy is fed uniform independent basis bits. Even giving the policy all previous bits cannot raise this above $B/N$ by backward induction. Conversely the attaining gate can report $|d|$ into a neutral control without separating complementary paths. Choosing a maximizing carrier now attains the bound. A finite log of routing choices is allowed and must be counted as storage.

**Example.** Take gaps $1,2,2,2,3$ and width three. The central strings have the gap three and one of the three twos on one side, the other two twos and the one on the other. There are six strings including complements. In any fixed order either the first two or the last two positions omit the one. A pair of twos can be aligned on one side. A three and a two can also be aligned. Either case excludes at least two complementary strings by violating the width. Enumeration gives four survivors in each of the 20 orders.

Start with two then one. If $|d|=3$ take three, two, two. If $|d|=1$ take two, three, two. All six central strings return within the width. A single neutral routing bit carries the choice. Even this bit is statistically identical in the two preparations. It determines how to preserve the possibility of observing the eventual difference.

## 5. Paying for the readout

For the fixed-order device a cyclic controller makes the $n$ gates, copies the terminal projection into a blank bit, holds it for $r$ readable positions, undoes the copy and reverses the gates. The period is $2n+r+1$ including $r-1$ idle steps. A single step shifts the controller and applies its indicated gate. It is reversible and conserves bare energy. The input tape, spent slots, control and blank bits are physical inputs. A uniform orbit average is stationary. A census conditioned on a readable position gives the probabilities above. An unconditioned census multiplies both yes probabilities by $r/(2n+r+1)$.

This distinction matters. A reader needs access to the controller or its mark for that operational interpretation. The unconditional average can also be represented by an invariant effect averaged over the cycle, which may require access to the entire device. A blank launch at a known stage is a separate preparation. Repetition resets the original marks. A permanent additional report would have to be included before claiming a closed return.

The [replay](stream.txt) verifies the source matrices and proper marginals, the actual stored and discarded labels, complete unit-gap gate permutations, reversal with an explicit mark, the confined walk count and the adaptive example. These are conditional calculations. Their assumptions include a particular quantum preparation, charge scale, permitted interactions and access to selected carriers. They make no experimental or priority claim.
