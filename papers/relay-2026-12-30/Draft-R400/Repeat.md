# Two observers can calibrate a persistent unknown sign

**Daniel John Murray · Bounded Observer R400 · 30 December 2026 · Written proof**

[One-shot question](Main.md) · [Mirror experiment and prior work](Context.md) · [Checks](repeat.py) · [Output](repeat.txt)

One end sends a letter. The other sees only a fair random sign. If the device keeps the same hidden sign, one exchange of a known letter makes every subsequent letter readable in both directions. If the device resets to an independent fair sign each time, even an arbitrarily long conversation of this kind cannot send a message.

Here is a precise price when nobody outside the two ends can combine their records.

## 1. The physical memory

Use the exact exchange mirror in Section 4 of [Context](Context.md). The interior and the initial receiving qubit are in the diagonal preparation $2^{-d}(I+q\prod_{i=1}^d Z_i)$ with $0\le q\le1$. Condition on a definite background word and let $K$ be its parity sign, with $\Pr(K=1)=p=(1+q)/2$. The motion reflects this word onto the other $d$ sites and carries a transverse letter $x$ to the far qubit as $Kx$ after a fixed known phase correction. The next transmission goes the other way. Read and replace only the current endpoint. The hidden word reverses at each step and retains its parity. Its initial independence of the letters is essential.

First allow only the two transverse input letters and their binary read. Each party retains its own classical records. A letter can depend on everything that party already knows. There is no separate communication, advance information about $K$ or shared message. Use a fixed number of transmissions. The availability of perfect timing and local readout, writing and classical storage are assumptions.

## 2. Exact two-party success

Alice moves first and sends $n\ge1$ times. Bob sends $m=n$ or $n-1$ times in alternating order. Alice has one uniform message among $M\le2^n$ possibilities and Bob independently has $m$ uniform bits. They want **both** messages decoded correctly. The largest joint success probability over all adaptive protocols is

```math
 \boxed{\quad
 P_{\rm both}=p+(1-p)\min\{1,(2^n-M)/M\}.
 \quad}                                                     \tag{1}
```

Thus when $p<1$ one bit of the total $n+m$ binary slots suffices and is necessary for perfect transmission of independent binary payloads of maximum total size under this protocol. With a fair unknown parity and all slots used as payload, the best joint success is one half. This is a whole conversation error, which differs from an independent half-error on every letter.

**Converse.** Give both parties any private or common random seeds in advance, independently of the experiment, and condition on them. It suffices to bound deterministic strategies. Fix Bob's message. His complete record is determined by the $n$ signs he receives and that message. For each Alice message there are two distinct possible records since her first letter cannot depend on $K$, and its observed value changes with $K$. Each record decodes to at most one Alice message, so at most $2^n$ of the $2M$ weighted cases can be correct. Select the largest weights first. There are $M$ cases of weight $p/M$ and $M$ of weight $(1-p)/M$. Their best possible sum is (1). Joint success cannot exceed Bob's. This argument allows arbitrary feedback through the replies. Also Alice can decode at most $m$ independent bits perfectly because her observed record has at most $2^m$ possibilities for fixed own message. With both signs possible at most $2^{n-1}$ Alice messages can be perfect even if Bob sends fewer payloads.

**Construction.** Use the $2^{n-1}$ complementary pairs of binary words $`\{x,-x\}`$. If possible take just one word per pair. Otherwise include one per pair, then fill the remaining slots by adding their complements. Alice sends the assigned word. Bob recovers the pair with certainty and prefers $K=1$ when both words were used. A singleton is always right. A pair with both words used is right with probability $p$. This attains (1).

While receiving, Bob can also send his entire independent message. For reply bit $b_j$ he sends $b_j y_1$, where $y_1=K x_1$ was his very first observation. Alice sees $K b_j y_1=b_j x_1$, and knows $x_1$. Every reply is correct without a joint observer. In the maximum zero-error case Alice may simply fix $x_1=1$ as a pilot. Bob then knows the sign and can compensate for it in either direction.

## 3. Order beyond the individual bits

For $M=2^n$ the maximum joint success is $p$. In this one-parameter family the stored entropy deficit of the initial background is $1-h_2(p)$ bits. For $M=2^{n-1}$ it may be zero with perfect delivery. The pilot is a known reference, and the receiver remembers its value after transmission. Removing the stored order from one place therefore has a price elsewhere in the experiment.

For comparison, replace the background at every step by a fresh independent version with $p=1/2$. Conditional on all earlier events and messages the next observed letter is fair. Induction gives independent uniform received records even for adaptive encoding. With Alice's own message fixed, her record contains no information about Bob's message, and conversely. This model and the persistent model have identical single-use performance.

## 4. Coherent storage across several uses

Consider $n$ forward letters now encoded as qubits, with the intervening reverse transmissions merely returning the mirror in a fixed manner. The receiver can store the forward outputs coherently. No feedback, extra entanglement, access to the hidden word or communication through the reverse slots is permitted in this comparison. Reset the sending endpoint each time by swapping in the next input qubit. The receiving end swaps the output into memory.

For a definite hidden computational word, the relative phase between the two possible input occupations is $K$ after local phase correction. The reflected background word is independent of the input state. Linearity, including any external reference, therefore gives the block channel
$$
 \rho\longmapsto p\rho+(1-p)Z^{\otimes n}\rho Z^{\otimes n}.
$$
A uniform mixture over words of the same parity has the same action. Both eigenspaces of $Z^{\otimes n}$ have dimension $2^{n-1}$. Either carries $n-1$ logical qubits perfectly. This is the usual protection against collective phase noise by encoding within a common eigenspace.

The dimension is optimal for $p<1$. If an encoder and decoder correct the mixture exactly on a logical space of dimension $L$, they also correct both branches separately. Indeed every pure target including an entangled reference has rank one and is a convex combination of two output states with positive weights. Hence they correct the half-half mixture, which projects onto the two sectors and forgets the result. Every Kraus operator of the composite logical channel formed by multiplying the encoder, one sector projection and the decoder has rank at most $2^{n-1}$. The identity channel has a pure maximally entangled output on half of a maximally entangled pair, so every nonzero such operator must be proportional to the identity on the logical input. This forces $L\le2^{n-1}$.

In fact for $L=2^n$ the largest entanglement fidelity is exactly $p$. Write the channel as $(2p-1)$ times identity plus $2(1-p)$ times the half-half mixture. For the latter and any encoder and decoder, with composite Kraus operators $A_i$,

```math
 F_e=\sum_i|\mathrm{Tr}\, A_i|^2/L^2
     \le 2^{n-1}\sum_i\mathrm{Tr}(A_i^\dagger A_i)/L^2=1/2.
```

The inequality uses Cauchy–Schwarz on the singular values. The first term has fidelity at most one. Direct use has fidelity $p$ since the global sign is traceless. At $p=1/2$ each isolated use destroys transverse coherence, yet $n-1$ logical qubits travel without error as a block. Independent refresh at $p=1/2$ instead completely dephases every qubit, a measurement followed by preparing the corresponding classical word, which cannot preserve entanglement.

## 5. What could be observed

In a blinded repeated trial compare the parity of two corrected read errors, using input records only at the analysis stage. Under ideal persistent motion the two errors are equal with certainty. Under independent refresh with the same $q$ they agree with probability $(1+q^2)/2$. Pulse errors, an unrecorded reset and retention of other control variables can all change this comparison. The result tests a specified physical memory mechanism. It does not identify a conscious observer or establish how a natural system would acquire the required control.

See [Context](Context.md) for spin-chain antecedents, [a correlated-noise model by Macchiavello and Palma](https://arxiv.org/abs/quant-ph/0107052) and [the decoherence-free subspace construction of Lidar, Chuang and Whaley](https://arxiv.org/abs/quant-ph/9807004). The estimates here concern the stated exact alternating mirror and access model.
