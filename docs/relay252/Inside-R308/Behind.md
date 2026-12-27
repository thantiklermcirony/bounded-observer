[Reading edition](../README.md) · [R308 overview](../R308.md) · [Original source](../../../papers/relay-2026-12-28/Inside-R308/Behind.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R308/index.html)

# Where is the partner, and who can reach it?

Daniel John Murray · Bounded Observer · R308 · 27 December 2026 UTC · [Guide](README.md)

**The ledger and the local mixing result can hold simultaneously.** Even when the entire remaining body contains a nearly perfect partner of a new qubit, the best decoder with access to a fixed small region can do little better than a random Bell answer. This follows quantitatively from the same Haar moment used by Wang, Das and Braunstein.

## 1 · Which systems are counted?

Let $D$ be an emitted packet, $C$ the whole remaining body, $A$ a specified part of $C$, $L$ the older radiation and $K$ an external reference that purifies newly supplied matter. Use entropy in bits and include any other purifying systems with $L,K$.

The ledger counts $I(D:C)/2$ in bits. The fraction is $I(D:C)/(2S(D))$ when $S(D)>0$. If each step takes the previous body $C_{i-1}$ isometrically to $D_i C_i$ with no further inputs, then

$$
 \sum_i I(D_i:C_i)=\sum_i S(D_i)+S(C_{\rm end})-S(C_0).
$$

This telescopes because $S(D_i C_i)=S(C_{i-1})$. For $m$ emitted qubits and an empty final body the sum of the half-information terms is at most $(m-S(C_0))/2$. Equality requires each emitted qubit individually maximally mixed. The normalized fractions need not obey that sum. These are correlations with the whole body at successive times.

[Wang, Das and Braunstein, v2, §§III–IV, equations 7–19](https://arxiv.org/pdf/2206.02053v2#page=4) compare a **fixed neighborhood's marginal** $\rho_A$ to $I_A/a$ for $a=\dim A$. Their averaging model uses Haar unitaries. In their radiation calculation $N$ is the initial dimension, including factors subsequently emitted. Their pure-input mean root fidelity lower bound is $1-a/(2\sqrt N)$. It is informative near unity for $a\ll\sqrt N$. Their [equations 20–23](https://arxiv.org/pdf/2206.02053v2#page=7) express this in qubits. At $a=\sqrt N$ that bound alone gives only $1/2$. Neither the dimension nor the degree of mixing of $A$ determines $I(D:C)$.

The authors also address the external reference explicitly. In [their introduction, page 2](https://arxiv.org/pdf/2206.02053v2#page=2), the old radiation and the reference together purify the enlarged maximally mixed body. In that case a unitary on that body followed by an exact tensor split leaves $\rho_{DC}=I_D/d\otimes I_C/\dim C$ with $d=\dim D$. Hence $I(D:C)=0$ exactly. Yet global purity gives

$$
 I(D:CK)+I(D:L)=2S(D).
$$

When $D$ loses correlation with $L$, it can have a partner in $CK$ even while $C$ alone has none. [Yoshida, equation 19 and the paragraph following it](https://arxiv.org/pdf/1910.11346#page=10) explicitly includes the reference in that reconstruction. [Section 3.3](https://arxiv.org/pdf/1910.11346#page=11) treats a pure probe separately. The difference matters operationally whenever an observer lacks $K$.

## 2 · A quantitative comparison on the same state

Here is a deduction from the paper's moment formula. Apply a Haar unitary to a fixed state of dimension $N>1$ and purity $\tau$. Split the output into one qubit $D$, a fixed $a$-dimensional accessible factor $A$, and the rest. Allow a decoder to know the unitary and process $A$ arbitrarily by a trace-preserving quantum channel to a qubit. Let $f_A$ be the optimal probability of passing a specified Bell test with $D$. The decoder gets no other correlated systems and may discard nothing from the score. Then

$$
 \boxed{\mathbb E f_A\le \frac14+\frac{3a}{4}\sqrt{\frac{N\tau-1}{N^2-1}}.}
$$

**Proof.** For a fixed factor of dimension $n$, [Wang, Das and Braunstein, Appendix F, equation 89](https://arxiv.org/pdf/2206.02053v2#page=16) give

```math
 \mathbb E\|\rho_n-I_n/n\|_2^2
 =\frac{n^2-1}{n}\,\frac{N\tau-1}{N^2-1}.
```

Here $`\|\cdot\|_2`$ is the Hilbert–Schmidt norm. Set $Y=\rho_{DA}-(I_D/2)\otimes\rho_A$. Since $`\mathrm{tr}_D Y=0`$, subtracting half the moment at $n=a$ from that at $n=2a$ gives $`\mathbb E\|Y\|_2^2=(3a/2)(N\tau-1)/(N^2-1)`$.

The pulled-back Bell effect $Q$ obeys $0\le Q\le I$ and $`\mathrm{tr}_D Q=I_A/2`$ because the channel adjoint is unital. Its score on $(I_D/2)\otimes\rho_A$ is $1/4$. Also $`\|Q-I/4\|_2^2\le 3a/8`$ by $Q^2\le Q$ and $`\mathrm{tr}\,Q=a/2`$. Thus the advantage is bounded pointwise by $`\sqrt{3a/8}\,\|Y\|_2`$ for **all** decoders. Squaring and averaging proves the claim. The same proof bounds the probability of advantage at least $s>0$ by $9a^2(N\tau-1)/(16s^2(N^2-1))$. Choosing the factor itself after seeing the state requires a separate bound.

**A pure first emission.** With no older radiation or reference, $DC$ is pure and $I(D:C)=2S(D)$ identically. If $D$ has Bloch vector length $r$, decoding its Schmidt vectors on $C$ gives Bell score $(1+\sqrt{1-r^2})/2\ge1-r^2/2$. The same moment at $n=2$ gives $\mathbb E r^2=3/(N+1)$. For a 40-qubit body and an accessible eight-qubit region, the whole-body mean score is at least $1-3/(2(2^{40}+1))$ while the local mean score is below $0.250184$. Both statements concern the same ensemble. They assume the tensor split and the stated controls.

## 3 · What reaches the observer?

The paper interprets local near-maximal mixing as extreme heat. [Appendix D, equations 74–79](https://arxiv.org/pdf/2206.02053v2#page=13) shows that a finite Gibbs state tends to the maximally mixed state as inverse temperature goes to zero. The converse inference from a near-uniform marginal requires physical assumptions about equilibrium, energy scales and coupling. [Section II](https://arxiv.org/pdf/2206.02053v2#page=3) supplies a separate lattice permutation example with a fit to sampled local energies.

For a direct check, couple a maximally mixed qubit to a resonant ground-state detector with exchange Hamiltonian $g(|10\rangle\langle01|+|01\rangle\langle10|)$ in units $\hbar=1$. Rotation in the one-excitation subspace gives excitation probability $\sin^2(gt)/2$. The same marginal permits zero response or a half chance of excitation depending on the interaction. A detector prediction needs that interaction. Neither the ledger nor local typicality by itself decides whether crossing an actual horizon is harmless or destructive.
