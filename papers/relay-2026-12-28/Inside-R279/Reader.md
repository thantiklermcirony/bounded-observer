# One later reader for many earlier choices

**R278 background.** Reproduced for [the energy argument](Energy.md). Links to supporting materials outside this extract refer to the R278 archive.

[Guide](README.md) · Two settings (R278 Two.md) · [Continuous family](Every.md) · Fixed encoding (R278 Code.md)

## The experiment

There are two distinguished qubits. $B$ is a new signal and $D$ is a prospective partner decoded from an earlier signal. $R$ denotes everything else the late decoder may access. A preparation can have any finite additional inaccessible system. No geometric separation, continuum or bound on the size of $R$ is assumed. The tensor factors, quantum operations and causal order are supplied.

1. Prepare $BDR$, allowing correlations with protected registers. The first figure $p$ is the probability of the standard Bell outcome $\Phi=(|00\rangle+|11\rangle)/\sqrt2$ on $BD$. It is defined on the undisturbed preparation and can be estimated on other trials.
2. The earlier reader may do nothing or choose a complete Bell basis on $BD$, project onto it, and keep the result in an orthogonal pointer. There is no subsequent outcome-dependent preparation. The setting and the pointer are inaccessible to the decoder. Averaging over the stored results gives a dephasing channel on $BD$. All runs count.
3. A single fixed trace-preserving decoder on $DR$ returns a qubit $N$. It cannot act on $B$. Reusing $D$ is allowed. At the end measure the standard Bell effect on $BN$. Call the success probability $F_0$ if the earlier test was omitted and $F_s$ for setting $s$.

Fix $p$ and a lower bound on $F_0$. Maximize the **least** $F_s$ over allowed settings by choosing the preparation and the same decoder for every trial. This is an upper envelope over possible devices. A preassigned device can be worse. If an earlier record or a setting flag is supplied to the decoder, or it can alter $B$, the problem has changed. A success probability is the chance of a specified Bell outcome. Asking whether any two systems are entangled is a different test.

For a logical family with all inputs giving the same $p$, the scalar envelope remains an upper bound by restricting to any one input. It can be attained for unrestricted encodings with an independent spectator carrying the logical state. A particular interacting code must still be tested as in Code (R278 Code.md).

## One setting illustrates what the pointer costs

Write a given preparation isometry as $X=\sum_i|\Phi_i\rangle_{BD}V_i$, where $V_i$ maps the source into $R$ and an inaccessible register $H$. Bell labels are Pauli labels, $\Phi_i=(I\otimes\sigma_i)\Phi$. The best worst-input probability for a known setting, simultaneously for omission and recording, is

```math
 \max_{\{M_i\}}\lambda_{\min}\left(\sum_i V_i^\dagger(M_i\otimes I_H)V_i\right),
```

where $M_i$ are positive operators on $R$ summing to identity. Thus the problem is to guess the label from what remains accessible.

**Upper bound.** For any decoder its pulled-back Bell effect $Q$ satisfies $Q\succeq0$ and $`\mathrm{tr}_B Q=I_{DR}/2`$. The compressions $M_i=\langle\Phi_i|Q|\Phi_i\rangle$ are positive and sum to identity. With the outcome recorded there are no cross terms between different labels, giving precisely the displayed expression for this choice of $M_i$.

**Attainment.** Measure $M_i$ on $R$, undo the guessed Pauli on $D$ and use it as $N$. The pass effect is $\sum_i|\Phi_i\rangle\langle\Phi_i|\otimes M_i$. This gives the same success probability even for omission or partially distinguishable tags, since its cross blocks are zero. External references are allowed and remain untouched. The probability is one on the entire code exactly when the supports of $`\mathrm{tr}_H V_i V_i^\dagger`$ on $R$ are mutually orthogonal. If the recorded test is performed and $D$ is excluded from the decoder, the best success is exactly one quarter. On each branch $B$ is maximally mixed and independent of $R$.

This is the distinction between reusing an available carrier and requiring an additional independent carrier. For another formulation of Bell recovery with side information see [König, Renner and Schaffner](https://arxiv.org/abs/0807.1338). For general interactive strategy fidelity see [Gutoski, Rosmanis and Sikora, Theorem 10](https://arxiv.org/pdf/1704.04033#page=7).

## The first universal ceiling

For the calculation use $\sigma_0=I$ and the three Pauli matrices. A bar denotes entrywise complex conjugation. Dephasing in a rotated Bell basis can be written as a uniform mixture of identity and three operators

$$
 V_i=\overline{(u_i\cdot\sigma)}\otimes(v_i\cdot\sigma),
$$

where the two sets of real unit vectors are orthonormal triads. For the standard basis these operators have the four Bell vectors as their common eigenbasis. Their sign characters cancel all off-diagonal entries under averaging. Local rotations give the general case. Conversely any orthonormal maximally entangled qubit basis can be put into this form. Under vectorization it is a trace-orthogonal list of four unitaries. Rotate the first to identity. Each remaining traceless two-by-two unitary is a Pauli direction up to phase, and their directions are mutually orthogonal. Signs and label permutations make oriented triads. See also [Shaari et al. on mutually unbiased unitary bases](https://journals.aps.org/pra/abstract/10.1103/PhysRevA.94.052328).

Take $k=1,2,3$ choices by keeping the first triad fixed and using identity, one cyclic permutation and its inverse for the second in that order. Each nonidentity Pauli product occurs at most once. Put $r_{ij}$ equal to the pass probability if the only intervention is $\bar\sigma_i\otimes\sigma_j$. Uniformly randomizing the first qubit alone replaces it by the maximally mixed state independent of the decoder input, so $\sum_i r_{ij}=1$ for every $j$. In particular the total available over all nine products with $i,j\ne0$ is at most three.

Thus the least of the $k$ success probabilities cannot exceed

$$
 \frac{F_0+3/k}{4}\ \le\ \frac{1+3/k}{4}.
$$

With unrestricted $p$ this is sharp. Choose one of the $k$ bases uniformly before the earlier reader acts, prepare a Bell vector of that basis and store the preparation label in $R$. The decoder rotates the prepared vector to the standard pair. Omission and a matching reading preserve the pair. The bases are mutually unbiased because their traceless diagonal Pauli products are orthogonal, so a mismatched reading gives $1/4$. The decoder learns nothing about which test the earlier reader actually chose.

The ceiling for two settings is 62.5%. Three settings already force 50%. The [continuous analysis](Every.md) shows exactly what happens when $p$ is specified as well. In particular the best preparation for the first outside test can be poor for the second question.

## Equivalent channel constraints

Every allowed decoder has $`Q=(\mathrm{id}_B\otimes\mathcal D^*)(|\Phi\rangle\langle\Phi|)`$ with the positivity and partial-trace constraints above. Conversely write any such $Q=\sum_l q_l q_l^\dagger$ and define a matrix $K_l$ from $DR$ to $N$ by $`(K_l)_{b,r}=\sqrt2\overline{(q_l)_{b,r}}`$ with $r$ indexing $DR$. The trace constraint gives $\sum_l K_l^\dagger K_l=I$. These Kraus matrices implement the effect. This identity is tested by [bell.py](bell.py).

For both families one may upper-bound the optimum by using a purification of a Bell-diagonal state on $BD$ with weights $p,t,t,t$, where $t=(1-p)/3$. Average a strategy over simultaneous conjugate Pauli rotations on $B,D$ and the cyclic rotation of the axes, with the random choice available in $R$ and undone on the returned qubit. The Pauli rotations kill Bell coherences. The cycle averages the other three weights. These transformations preserve $p$ and omission and permute the relevant settings, or preserve the two averaged tests in [Every](Every.md). The least guarantee cannot decrease under this averaging. Giving the decoder a full purification can only help. Any such extension can be generated by a channel on the purifying register, as is seen by purifying the extension and matching Schmidt vectors. Hence four auxiliary levels suffice for this optimization. Explicit decoders on those four levels attain the bounds.

This reduction uses the freedom to optimize the device. It does not entitle a reader in a fixed world to operate on inaccessible purifications.
