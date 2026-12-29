# Which part of this prediction has already been seen?

**Daniel John Murray · Bounded Observer R400 · 30 December 2026**

[Research guide](README.md) · [The previous tracial test](../Draft-R399/Message.md)

**Parity-dependent transfer is established physics.** In a six-qubit superconducting chain, Roy and colleagues measured the phase of a transferred superposition for every computational assignment of the four interior qubits. Figure 3 reports a phase change tied to the parity of those assignments, with deviations attributed to unwanted couplings. The paper's data statement offers supporting data on request. No raw trial records were obtained. [Contrast](Contrast.md) checks fifteen resolvable central estimates from the authors’ figure. [Roy et al., Nature Communications 16, 2660 (2025), Fig. 3 and Data availability](https://pmc.ncbi.nlm.nih.gov/articles/PMC11920060/).

That is an important check of the transfer mechanism. It does not by itself test an entropy optimum. In particular, conditioning on each individually known configuration provides the experimenter with more information than receiving a random unknown configuration with just its parity distribution specified. The difference matters whenever the decoder is allowed to use the preparation log.

## 1. What a referee should compare

| Subject | Prior result | Consequence here |
|---|---|---|
| Engineered exchange | [Christandl et al.](https://arxiv.org/abs/quant-ph/0309131) exhibit perfect transfer using fixed couplings. [Banchi, Eqs. 6–9 and Section 3](https://arxiv.org/pdf/1309.0069) develops the quasi-free boundary map and the parity factor. | The square-root coupling profile, mirror motion and dependence on parity have antecedents. |
| Arbitrary initial media | [Liu and Zhou](https://doi.org/10.1103/PhysRevA.89.062331) relate average qubit fidelity to mean parity under specified endpoint basis choices, including optimization by adjusting that basis. | A new derivation of the parity factor alone would add little. Average fidelity over input qubits and optimum discrimination of two fixed letters are different measurements. |
| Access to two spins | [Markiewicz and Wieśniak](https://arxiv.org/abs/0902.1095) obtain transfer with two spins accessible at each end independently of the initial chain state. [Cappellaro, Viola and Ramanathan](https://arxiv.org/abs/1011.0736) study coherent transmission with highly mixed chains. [Banchi, Section 5](https://arxiv.org/pdf/1309.0069) shows how paired operators remove the parity dependence. | A one-spin transverse letter, a longitudinal letter and an encoded pair need separate resource accounts. No universal one-bit preparation tax on all communication follows. |
| Reuse | [Bayat et al.](https://arxiv.org/abs/0710.2348) work out changes on a second use without resetting. [Zammit et al., preprint](https://arxiv.org/abs/2511.05661) study repeated use and timing errors in a nominally perfect channel. | A factorized initial state in the first trial gives no automatic license to reuse a memoryless model. |
| State preparation and information | [Horodecki, Horodecki and Oppenheim](https://arxiv.org/abs/quant-ph/0212019) study reversible asymptotic state conversion with noisy operations. [Gour et al.](https://arxiv.org/abs/1309.6586) discuss nonuniformity with a trivial Hamiltonian. [Petz, Sections 2–3](https://arxiv.org/pdf/quant-ph/0209053) gives relative entropy monotonicity and equality conditions. | Entropy deficit and its monotonicity are prior mathematics. Interpreting a bit of deficit as a fixed energy expenditure needs additional assumptions on the Hamiltonian, temperature and allowed operations. |

The question worth testing here is **how large a decoding advantage can be bought at fixed preparation entropy, distance, read time and physical access**, and what near-saturation would reveal about the initial state. The following calculation checks a possible loophole in making that comparison.

## 2. An endpoint can learn something even at zero mean parity

Assume a number-conserving, open, nearest-neighbour XX chain of $d+1$ qubits with $d\ge1$. Sender 0 prepares the $s=\pm1$ eigenstates of $X_0$ with equal probabilities, independently of a common background $\sigma$ on sites $1,\ldots,d$. The receiver has only site $d$, with no record of individual preparations. For the two possible output Bloch vectors, write $\Delta$ for **half** their difference. The best success probability is $`(1+\|\Delta\|)/2`$, by measuring along this difference.

Use the convention $a_j=Z_0\cdots Z_{j-1}(X_j+iY_j)/2$ and write the backwards evolution of the receiver mode as $a_d(t)=\sum_{j=0}^d v_j a_j$ with $\sum|v_j|^2=1$. On the background put
$$
 P=Z_1\cdots Z_d,\qquad p=\mathrm{Tr}(\sigma P),\qquad
 c_j=Z_1\cdots Z_{j-1}(X_j+iY_j)/2\quad (j\ge1).
$$
The right endpoint matrix $(X_d+iY_d)/2$ equals total parity times $a_d$. Total parity is conserved. In the difference of the two preparations only the term from $a_0$ contributes to that transverse read. For $Z_d(t)=I-2a_d^\dagger(t)a_d(t)$ only cross terms with a single sender index contribute, since $\langle a_0^\dagger Z_0\rangle_s=s/2$. Consequently
$$
 \Delta_x+i\Delta_y=v_0p,\qquad
 \Delta_z=-2\mathrm{Re}\left[\overline{v_0}
                      \sum_{j=1}^d v_j\mathrm{Tr}(\sigma c_j)\right].
$$
A change of conventions may rotate the reported transverse direction. The length is unchanged.

If $\sigma$ commutes with $P$, the second expression vanishes since the $c_j$ are parity odd. It also vanishes at perfect mirror time, when $|v_0|=1$. In general it can be nonzero. For a single link of strength $b$ at $bt=\pi/4$ take $v_0=-i/\sqrt 2$, $v_1=1/\sqrt 2$ and the receiver initially in the $+Y$ state. Then $p=0$, yet $\Delta_z=1/2$. A longitudinal read succeeds with probability $3/4$. At the later mirror time that advantage disappears. **Zero parity rules out the transverse response, but a fully optimized reader can exploit another component at intermediate times.**

## 3. Can that extra component beat the entropy optimum?

In this decision problem it cannot. Put $r=|v_0|$, take $`0<r<1`$, and define
$$
 L=e^{-i\arg v_0}\sum_{j=1}^d v_j c_j/\sqrt{1-r^2},
 \qquad A=L+L^\dagger,\qquad a=\mathrm{Tr}(\sigma A).
$$
The fermion relations give $A^2=I$ and $`\{A,P\}=0`$. Thus
$$
 \beta^2=(2P_{\rm best}-1)^2=r^2\big[p^2+(1-r^2)a^2\big].
$$
Each unit linear combination of $P,A$ with real coefficients is a traceless sign. Measuring the sign parallel to $(p,a)$ gives mean $\sqrt{p^2+a^2}$ and zero on the maximally mixed state. Use bits throughout and write
$$
 E=d-S_2(\sigma),\quad f(u)=1-h_2((1+u)/2),\quad
 u=f^{-1}(\min(E,1))\in[0,1].
$$
Relative entropy monotonicity for this binary read gives $p^2+a^2\le u^2$, including the trivial case $(p,a)=(0,0)$. Therefore
$$
 \boxed{\beta\le r u,\qquad
 p^2\ge\max\left(0,\frac{\beta^2/r^2-(1-r^2)u^2}{r^2}\right).}
$$
At $r=1$ these hold by $\beta=|p|$. At $r=0$ there is no message. The upper bound is sharp under an entropy deficit **budget** $E$ at every time, with the *same* background $(I+uP)/2^d$. For the engineered exchange chain $r=|\sin(bt)|^d$. The lower bound on $p^2$ at fixed $r>0$ gives a way to infer a collective property of the preparation from receiver performance and an independently justified budget. A near-optimal read at small $r$ is a weak probe of that property.

For $0\le E\le1$ saturation at any $r>0$ forces $|p|=u$. The sign of $p$ can be absorbed into the decoding convention. The state is fixed too, since

```math
 D_2\!\left(\sigma\,\middle\|\,(I+pP)/2^d\right)=E-f(|p|).
```

This identity follows by taking the trace of the logarithm separately in the two parity subspaces. At $|p|=1$ the state is supported in the selected subspace and the formula holds there. It quantifies how much of the preparation budget could still be stored in other structure. For $E>1$ the upper bound can be reached by many states of definite parity. These arguments concern local decoding of a fixed transverse classical letter, with arbitrary background coherence allowed. They make no assertion of historical priority.

## 4. A repeated-use control that changes the interpretation

In the ideal exchange mirror take the diagonal ensemble $(I+qP)/2^d$. Each computational word of the background has a parity sign $K$, with $\Pr(K=+1)=(1+q)/2$. At mirror time each occupied mode is reflected with the same one-body phase. Reversing $m$ occupied modes introduces the fermionic reordering factor $(-1)^{m(m-1)/2}$. Adding the sender excitation changes this factor by $(-1)^m=K$. Thus, conditional on the background word, its reflection is left on the other $d$ sites and the receiver obtains $sK$ in the phase-corrected basis. These facts also follow from the mirror construction in [Banchi, Section 3](https://arxiv.org/pdf/1309.0069).

Consider a deliberately different experiment with **alternating direction**. At each arrival read the end qubit, replace it with the next independent letter and reflect back. The other sites carry the same parity throughout. Use the known phase correction and give one analyst the output signs from both ends. For $n$ independent fair letters,
$$
 Y_i=K s_i,\qquad I(s_1,\ldots,s_n;Y_1,\ldots,Y_n)=n-h_2((1+q)/2).
$$
Indeed the outputs are uniform as a string and conditioning on the inputs leaves a single random sign. At $q=0$ each separate use gives no advantage, while every relative product $s_i s_j$ is readable from $Y_iY_j$. A known pilot can reveal $K$ if the relevant reader has access to the pilot result. The background in a fresh independent experiment would instead give independently sampled errors. At $q=0$ the entire fresh-run output sequence would then be independent of the messages.

This control requires ideal mirror evolution, fresh writes, endpoint reads and access to the specified joint record. It does not establish a one-way rate with no side information. The original parity can survive while the history of readouts carries information about it. Any repeated-use claim should specify what is kept, who can compare the records, and which sites are reset.

## 5. A discriminating measurement

Fix the source alphabet, time and decoding axes before collecting the test data. Compare uniformly mixed backgrounds, biased mixtures of parity sectors, and a parity-coherent control such as the one-link example. Include the **initial receiver** in the background. Keep the decoder blind to the individual background words. Estimate all three components of the signed Bloch difference on separate trials, reporting a confidence region rather than maximizing over noisy directions and treating the result as exact. The recorded phase alone does not determine a success probability. It also takes a contrast measurement.

For repeated runs compare the errors with and without fresh background draws. Under ideal alternating mirrors all corrected error signs agree, even when individual outputs appear random. A change in that prediction would expose an incorrect preparation, hidden intervention, timing issue or imperfect dynamics. A fit would support the specified quantum model. It would leave the physical origin of the Hamiltonian, the allowed interventions and any claim of a universal law of observers open.
