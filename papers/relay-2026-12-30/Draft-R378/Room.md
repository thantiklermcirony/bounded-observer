# How long can a finite world supply fresh operations?

**R378 · Resource theorem for the optimal channel · Written proof for review**

[Quantum test](Quantum.md) · [Uniqueness](Unique.md) · [Calculations](room.py) · [Output](room.txt) · [Selected inequalities in Lean](Fidelity.lean)

A mathematical description can use a channel over and over. A physical observer has to obtain each use somewhere. This note counts the hidden space needed when that supply is itself a closed quantum device. It connects the optimal gap of this study with the return tables of R347–348. It also gives a sharp large-sample cost for approximate service.

## 1. The stronger request

Use the strict ceiling, $\delta=0$, for a fixed vote length $m\ge3$, and maximize the entanglement fidelity under that ceiling. For a given optimal channel, request **independent service** for $N$ calls. Each call should implement the same channel even for an experimenter who stores earlier outputs, uses entangled inputs and chooses later interventions in response. A tester uses $N$ ordinary channel slots in fixed causal order. Between calls it can perform trace-preserving operations with classical feedback and coherent memory. Success and failure flags are retained. The distance guarantee concerns the unconditional state and can be amplified by conditioning on rare success. The tester cannot access the hidden reservoir or a purification of it, or coherently switch the physical joint unitary on and off. The device consists of one fixed joint unitary on a $d$-dimensional port and a $D$-dimensional reservoir. The reservoir starts independently in a state of rank $h$. Include every persistent hidden degree of freedom, with no further fresh inputs apart from the port.

For five votes there are four intervening calls. Certifying their joint channel is stronger than reproducing a specified vote probability. A tailored device might do the latter much more cheaply. We work in the state picture below. Taking the channel adjoint preserves Choi rank, spectrum and fidelity by conjugating and swapping the vectorized Kraus operators. The displayed optimal examples are self-adjoint.

### Exact service

Let $r$ be the rank of the normalized Choi state $\rho=Z/d$. Then
$$
                      D h\ \ge\ r^N. \tag{1}
$$
To see it, present the halves of $N$ independent maximally entangled pairs, storing all outputs with their partners. The target state is $\rho^{\otimes N}$. Before tracing out the device the total rank is still $h$, since the experiment uses pure pairs and unitaries. Each pure component gives rank at most $D$ after the trace. This proves (1).

For trace distance error at most $\epsilon$ in that one experiment, let $\lambda_j$ be the eigenvalues of $\rho^{\otimes N}$ in decreasing order, padded with zeros. Then
$$
                 \epsilon\ \ge\ 1-\sum_{j=1}^{Dh}\lambda_j. \tag{2}
$$
Project onto the actual output support. Its probability is one there. In the target eigenbasis the projection has diagonal entries in $[0,1]$ summing to at most $Dh$, so its target probability is at most the sum above. Trace distance is half the trace norm. This proof needs no preferred spatial metric.

### The founding comparison

For the full tracial reservoir take signal blocks $K_{ij}=\langle i|U|j\rangle$. For each ordered history $w$ of input-output pairs put $K_w=K_{i_Nj_N}\cdots K_{i_1j_1}$. The entangled-pair experiment has entries
$$
      G_{wv}=\frac{1}{d^N D}\mathrm{Tr}(K_v^\dagger K_w).
$$
This is precisely a normalized table of equal-duration journey comparisons, up to index convention. To obtain the entries from a joint return law $`F(X)=\mathrm{Tr}\,X`$, use a fixed port label $a$. Multiplying $U$ on its two sides by $E_{ai}\otimes I$ and $E_{ja}\otimes I$ gives $\widehat K_{ij}=E_{aa}\otimes K_{ij}$. Now $G_{wv}=F(\widehat K_v^\dagger\widehat K_w)/(d^N F(E_{aa}\otimes I))$. This identifies the resource being counted with a founding-law observable **if** these signal controls and coherent comparisons are available. The representation theorem alone supplies neither the signal split, the choice of state, the instruments, the controls nor independent service. No particular observer is guaranteed access to the test.

## 2. Which ranks does optimality force?

**Ordinary conjugation.** The minimum rank among the optima is $d$. Indeed equality in the ordinary swap bound of Quantum.md forces support of $Z$ on the symmetric subspace. Hence all Kraus matrices are symmetric and $`C=JC^*J`$. Then $H=JC$ is self-adjoint. The necessary tests in Quantum.md imply $0\le H\le I$ and equality gives $`\mathrm{Tr}_{\rm op} H=d`$. Reshuffling entries between the channel and Choi matrices preserves the sum of squared magnitudes. Thus

```math
  \mathrm{Tr}\,\rho^2=d^{-2}\mathrm{Tr}_{\rm op}(H^2)
              \le 1/d .
```

Cauchy–Schwarz gives $r\ge d$. Real-basis dephasing attains this with $d$ equal eigenvalues. For any optimum, the same inequality gives $\sum_{j\le Dh}\lambda_j\le\sqrt{Dh/d^N}$ by Cauchy–Schwarz on the tensor spectrum.

**Skew reversal.** By Unique.md the optimum is forced. Set $s=d(d+1)/2$ and $L=d(d+2)/2$. Its Choi matrix is $(2P_++|\Omega\rangle\langle\Omega|)/(d+2)$ where $P_+=(I+W)/2$ has rank $s$ and $P_+\Omega=0$. Thus

```math
 r=1+s,\qquad p=\mathrm{spec}_{>0}(\rho)=
 \left(\frac{1}{d+2},\ \underbrace{\frac1L,\ldots,\frac1L}_{s}\right).
```

For **pure** reservoirs the minimum in both cases is $r^N$, using the smallest optimal rank. One fresh cell of dimension $r$ suffices at each call. The isometry from a Kraus representation sends $\psi$ to $\sum_i L_i\psi\otimes |i\rangle$ and extends to a unitary with the cell initialized in one basis state. Rotate the finite array of $N$ cells after acting on the front one. The interaction is identical at every step.

## 3. Exact service from a fully mixed reservoir

For dephasing, use the uniform mixture of $d$ diagonal Fourier phase powers. For the skew optimum there is a uniform mixture of $L$ unitaries. Here is a construction in every even dimension.

* Build $s$ symmetric unitaries, mutually orthogonal in the trace inner product. Take $d$ diagonal Fourier phase powers. Partition the off-diagonal pairs into $d-1$ perfect matchings. With one fixed vertex and the others numbered modulo $d-1$, match the fixed vertex with $t$ and pair $t-j$ with $t+j$ for $`1\le j<d/2`$. Each edge occurs once since two is invertible modulo the odd number $d-1$ (the $d=2$ case has just one edge).
* Within each matching use $d/2$ Fourier phase patterns along its edges, placing the same phase in both directions of the swap. Disjoint supports or Fourier orthogonality prove the assertion.
* Multiply each unitary on the left by $V$. Their vectorizations now span the positive space of $W$ and are orthogonal to $\Omega$. Include $d/2$ copies of the identity. The mixture has Choi matrix $(d/L)P_++(d/2L)|\Omega\rangle\langle\Omega|$, as required. On grouping identical labels the distribution on orthogonal unitaries is exactly $p$ above.

**A cell used twice.** For any uniform mixture of $L$ labels, use an $L$-dimensional maximally mixed cell. Apply the unitary specified by its computational basis label coherently, then apply the Fourier transform $B$ to the cell. Repeat the identical rule. The cell operators for two successive labels are $M_{ab}=B P_b B P_a$, where $P_a=|a\rangle\langle a|$. They satisfy
$$
 L^{-1}\mathrm{Tr}(M_{cd}^\dagger M_{ab})=\delta_{ac}\delta_{bd}/L^2
$$
since $|\langle b|B|a\rangle|^2=1/L$. When the cell is traced out, distinct label histories therefore have zero cross terms. The remaining histories have the product weights even when intervening actions of the tester store coherent information. In detail, dilate the tester by retaining all its auxiliary registers. The joint evolution has the form $\sum_w M_w\otimes T_w$ with $T_w$ the tester evolution at fixed label history $w$. Tracing the reservoir weights each pair of histories by the inner product above, so only identical histories survive. The same expansion holds for any number of cells. The single-use identity follows in the same way.

For even $N$, cycle through $N/2$ such cells. Every cell is visited twice. The two visits can be separated by any number of calls on the others. The cell inner products factor. The unitary including the cyclic shift is fixed. For dephasing take $L=d$ here. In the skew case the bounds are
$$
                r^{N/2}\ \le D_{\rm mixed}\le L^{N/2}.
$$
For a skew qubit, swapping with a new mixed qubit on each call also attains $2^N$ for every $N$.

| Four independent gaps | Smallest pure dimension | Fully mixed dimension |
|---|---:|---:|
| Ordinary, $d=2$ | 16 | 4 |
| Skew, $d=2$ | 256 | 16 |
| Ordinary, $d=4$ | 256 | 16 |
| Skew, $d=4$ | 14,641 | 121 to 144 |

The last finite interval remains open. For either qubit construction saturating (1) with a flat target spectrum, demanding one more independent use of the same target with no new resources gives trace distance at least $1-1/r$ by (2). This is a detectable failure for a suitable joint experiment. The original majority or vote report might never show it.

## 4. A sharp asymptotic rate even with no prepared clock

Keep a fixed target channel admitting an orthogonal unitary mixture with positive weights $p_i$. This includes the skew optimum and ordinary dephasing. Allow error in the final state, uniformly over all $N$-call strategies including any retained reference. We count $\log_2 D$ per call as $N$ grows, with the unitary allowed to depend on the horizon but identical within a run. Write $H(p)=-\sum_i p_i\log_2 p_i$. The minimum limiting rates are
$$
             \text{pure}\quad H(p),\qquad
             \text{fully mixed}\quad H(p)/2 .
$$
They hold for every fixed tolerance strictly between zero and one. The upper constructions also have error tending to zero. The lower bounds give error tending to one strictly below rate. Ordinary dephasing minimizes these rates over **all** ordinary optima by the purity bound of Section 2. In the skew case the optimum was unique.

**Lower bound.** The nonzero spectrum of $\rho^{\otimes N}$ is the product law $p^N$ by orthogonality. For any $\gamma>0$, the mass of words with probability greater than $2^{-N(H(p)-\gamma)}$ tends to zero by the law of large numbers for $-\log_2 p_i$. If $Dh\le 2^{N(H(p)-2\gamma)}$, (2) gives error at least $1-o(1)-2^{-N\gamma}$. Set $h=1$ or $h=D$.

**A finite code.** For a block of $b$ letters let $\gamma_b=b^{-1/4}$. Discard words with information per letter greater than $H(p)+\gamma_b$. For bounded independent information variables the discarded mass is at most $\exp(-c\sqrt b)$ for a positive constant depending on $p$, by the bounded-sum inequality of Hoeffding. It is zero for a constant variable. There are at most $2^{b(H(p)+\gamma_b)}$ retained words. Renormalize and round their probabilities to integer multiples of $1/Q_b$ with
$$
 Q_b=\lceil 2^{b(H(p)+2\gamma_b)}\rceil .
$$
Round counts down and distribute the missing units by largest fractional remainder. The resulting uniform list with repetitions has total variation error at most $e_b=\exp(-c\sqrt b)+2^{-b\gamma_b}$. A mixture of unitary sequences with this error changes the final state by at most $e_b$ in trace distance for any tester, by conditioning on the entire word. This is an existence argument. We do not charge for the size of the fixed unitary description.

For the **pure** case take $b=N$. Prepare an equal superposition of the $Q_N$ labels and use a reversible cyclic counter initialized to zero to control successive letters. Orthogonal labels remain orthogonal for the final trace. The dimension $NQ_N$ achieves the limit.

**The clock problem for a fully mixed bath.** A pure counter would spoil the initialization condition. Instead use a maximally mixed $b$-position counter and
$$
 b=\lceil\sqrt N\rceil,\qquad M=\left\lceil\frac{N+b-1}{2b}\right\rceil
$$
maximally mixed cells of dimension $Q_b$ each. Read the letter indicated by the counter from the word controlled by the front cell. Advance the counter cyclically. On its wrap apply the cell Fourier transform and cycle the array by one. This is one fixed unitary, a controlled operation followed by a permutation of the clock. No pure initial phase is required.

For **each** starting phase the run touches at most $\lceil(N+b-1)/b\rceil\le2M$ successive words, counting partial end words. Hence each cell is used for at most two words. During one word the controlling projectors commute with every intervening action and do not change labels. Grouping repeated projectors reduces each visit to the one- or two-label calculation of Section 3, including partial visits. A missing final Fourier transform cancels in the trace. The word choices therefore have the independent uniform list law even at an unknown phase. Truncating end words cannot increase total variation. The error is at most $2M e_b\to0$, also after averaging over the phase. Finally
$$
  \frac{\log_2(b Q_b^M)}{N}\ \longrightarrow\ \frac{H(p)}2 .
$$
For a skew four-level memory this limit is about 1.70915 binary units of log dimension per use, despite the unresolved exact four-use dimension. For a qubit the ordinary and skew rates are respectively $1/2$ and $1$ with a fully mixed reservoir.

### Scope and prior work

An approximate channel simulation with error $\epsilon$ can raise a specified event probability by up to $\epsilon$. It need not preserve a saturated strict bound exactly. The result is about the dimension needed to supply independent operations. It gives no heat cost, universal arrow of time, spatial dimension or proof that a finite observer can command arbitrary coherent controls. The dimension of the external tester, time needed to realize a large unitary and cost of its design are outside this count.

The square-root saving for quantum randomness has important precedents. See [Boes et al., Catalytic quantum randomness](https://arxiv.org/abs/1804.03027) and [Lie and Jeong on catalytic correlations](https://arxiv.org/abs/2104.00300). Recovering the marginal state of a resource alone can leave correlations in its outputs. Here the requirement is independent channel service for a whole sequence with interventions. For the probability bound see [Hoeffding, 1963](https://doi.org/10.1080/01621459.1963.10500830). No priority claim is made.

The proof is mathematical. The script checks low-dimensional bases, mixtures, spectra, two-visit inner products, a rounding example and the coverage of the cyclic schedule at finite horizons. It does not prove the asymptotic theorem by sampling.
