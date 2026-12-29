# Which energy levels must a singlet source contain?

**Daniel John Murray · Bounded Observer R406 · 30 December 2026 · Written results for review**

[Delayed return](Return.md) · [Memory capacity](Capacity.md) · [Numerical audit](energy.py) · [Output](energy.txt)

A device releases a singlet on two successive calls with independently mixed inputs. If it conserves energy, a high singlet rate has further consequences. A Gibbs memory cannot even exceed one half in this test. In dimension four a rate above three quarters forces a particular energy spectrum under stationary preparation. Near certainty gives a test of the later outputs that needs only their energies.

## 1. Preparations and dynamics

Take a qubit with $h=\mathrm{diag}(0,\Delta)$, $\Delta>0$, and a finite memory with Hamiltonian $K$ and dimension $D$. In units with $k_B=1$, the Gibbs state is $\gamma_K=e^{-\beta K}/Z$ at inverse temperature $\beta\ge0$. Include all degrees of freedom participating between calls in the model. On each call the qubit and memory undergo the same closed unitary $U$ with
$$
 [U,h\otimes I+I\otimes K]=0.
$$
There is no extra drive, reset or thermal contact during a launch. The memory is initially independent of the incoming qubits. The singlet $\psi=(|01\rangle-|10\rangle)/\sqrt2$ has energy $\Delta$. Store outputs in isolation and measure the singlet projector in this common energy basis with controlled relative phases. Take $p$ to be the probability over all launches. Unless otherwise stated the inputs are independent $I/2$ qubits, including when the memory has finite temperature.

Three meanings of a steady preparation give distinct predictions.

* **Gibbs qubits at the same temperature as the memory.** The joint Gibbs state is fixed by each call because the unitary commutes with its generator. The outcomes are independent thermal outputs and $p=q/(1+q)^2$, where $q=e^{-\beta\Delta}$.
* **Memory unchanged by one call with $I/2$.** If its marginal returns to the same state $\rho$, entropy conservation gives total entropy $\ln2+S(\rho)$. Subadditivity and the one-qubit maximum force equality, so the joint output is $I/2\otimes\rho$. Iteration gives $p=1/4$ without any assumption on $K$.
* **Stationary before use.** The condition $[\rho,K]=0$ allows the memory to change when a qubit arrives. A pure energy eigenvector, even an entangled state of two internal slots, is stationary. Gibbs preparation is a further restriction. The following tests separate those conditions.

## 2. Thermal memory with independently mixed probes

Let $d_k$ be the multiplicity of energy $k$ in $K$, taken to be zero for absent energies. For any finite $\beta\ge0$,
$$
 \boxed{p\le \frac14\left[1+(1-q)
 \sum_{k}\frac{e^{-\beta k}}Z\min(d_k,d_{k+\Delta})\right]
 \le \frac{2-q}{4}<\frac12.} \tag{1}
$$
The sum runs over the memory energies. With no resonant pair of levels a gap $\Delta$ apart the upper bound is $1/4$.

**Proof.** The composite two-call unitary preserves each total-energy sector. For a final memory energy $l$, the singlet target has rank $d_l$ within the sector of energy $l+\Delta$. The initial eigenvalues there are $e^{-\beta(l-\Delta)}/(4Z)$ for the doubly excited input, $e^{-\beta l}/(4Z)$ for each single-excitation input, and $e^{-\beta(l+\Delta)}/(4Z)$ for the ground input, with respective multiplicities $d_{l-\Delta},2d_l,d_{l+\Delta}$. The sector probability is bounded by the sum of its largest $d_l$ eigenvalues. This follows by weighting the eigenvalues by diagonal entries of the pulled-back rank-$`d_l`$ projector, which lie in $[0,1]$ and sum to $d_l$. The excess over $d_l e^{-\beta l}/(4Z)$ thus comes from at most $\min(d_l,d_{l-\Delta})$ doubly excited inputs. Sum over $l$ and put $k=l-\Delta$. The sum in (1) is at most one. The proof allows any joint energy-conserving unitary on both inputs and memory. Attainment by repeated use of a single gate is a separate question.

There is a dimension refinement. Match individual states of neighbouring levels $k,k+\Delta$ one to one up to the smaller multiplicity for every such gap. A state may have both a predecessor and a successor. The matching partitions the energies with multiplicities into disjoint chains. The sum in (1) is the Gibbs mass of states with a successor. On a chain of length $j$ this fraction is $(1-q^{j-1})/(1-q^j)$ for $q<1$, increasing with $j$. Thus one may replace the sum by $(1-q^{D-1})/(1-q^D)$, using $(D-1)/D$ at $q=1$. At $\beta=0$ the whole initial state is maximally mixed and $p=1/4$.

## 3. A spectral test at minimum dimension

Allow any stationary memory preparation. Take $2N$ fresh mixed qubits and let $p_N$ denote the probability of $N$ consecutive singlet outcomes on disjoint successive output pairs. Assume $D=4^N$. This is the minimum for perfect release from a pure memory by the rank count in [Supply](Supply.md). Mixed starting states are allowed in this threshold test.

**Theorem.** If $p_N>1-1/D$ there is an energy $\kappa$ of $K$ such that its entire spectrum consists of
$$
 \boxed{\kappa+(j-N)\Delta\quad\text{with multiplicity }
 \binom{2N}{j},\quad j=0,\ldots,2N.} \tag{2}
$$
In particular for $D=4$ a probability $p>3/4$ requires energies $\kappa-\Delta,\kappa,\kappa,\kappa+\Delta$. The most populated memory eigenvector has the central energy. One can test a discrete spectral requirement without first resolving a probability of exactly one.

**Proof.** As in [Return](Return.md), the success effect on memory has trace one. In fact maximally mixed memory and qubits remain maximally mixed, giving probability $1/D$. Let $\lambda$ be the largest eigenvalue of $\rho$. It is at least $p_N$ by positivity of the effect and hence simple. Its eigenvector $x$ has definite energy $\kappa$ by stationarity. If $p_x$ is the all-singlet probability starting from $x$, the other eigenvalues contribute at most $(1-\lambda)(1-p_x)$. Therefore
$$
 p_N\le\lambda p_x+(1-\lambda)(1-p_x),
$$
which implies $p_x\ge p_N$ since $p_N>1/2$.

Write $Y$ for the isometry from the $2N$ inputs to outputs and memory with $x$ supplied, and $A=(\langle\psi|^{\otimes N}\otimes I)Y$. This is a square contraction. Its squared singular values sum to $Dp_x>D-1$, so every singular value is at least $\sqrt{Dp_N-D+1}>0$. Let $H_{\rm in}$ sum the $2N$ qubit Hamiltonians. Conservation and the energy of the target imply
$$
 KA=A L,\qquad L=H_{\rm in}+(\kappa-N\Delta)I .
$$
Thus $K$ and $L$ are similar. Moreover $A^\dagger A$ commutes with $L$, so the polar unitary $W$ of $A$ satisfies $KW=WL$. This proves (2).

In dimension four let $p_{\rm low}$ be the population of the lowest energy level. A controlled swap of that eigenvector with $x$ can reduce the memory's mean energy by
$$
 \Delta(\lambda-p_{\rm low})\ \ge\ \Delta(2p-1).
$$
This is an available energy reduction under arbitrary unitary control with a work sink. The measurement protocol does not itself supply that control. A stationary state giving such a high rate is an energy resource.

### Tolerance for imperfect conservation

Keep exact stationarity of the preparation. Allow a per-call operator-norm bound $`\|[U,h\otimes I+I\otimes K]\|_{\rm op}\le\eta`$. Telescoping the commutator over $2N$ calls and compressing onto the initial memory and final singlets gives $`\|KA-AL\|_{\rm op}\le2N\eta`$. With $A=WB$ the polar decomposition, put $E=W^\dagger KW-L$ and $X=W^\dagger(KA-AL)$. Then $BE+EB=X+X^\dagger$. Integrating $e^{-sB}(X+X^\dagger)e^{-sB}$ from zero to infinity gives $E$ and

```math
 \|E\|_{\rm op}\le\frac{2N\eta}{\sqrt{Dp_N-D+1}} .
```

The same bound applies to the displacement of each ordered energy by the variational characterization of Hermitian eigenvalues. This controls the spectral claim only. The delayed energy test below uses exact conservation.

## 4. A delayed reading with no fitted rotation

Return to $D=4$, $N=1$, exact conservation and $p\ge1-\epsilon$ with $\epsilon\le0.01$. Use a separate launch with four calls. Send independent uniform random energy eigenstates on calls one and two and record their labels. Send independently mixed qubits on calls three and four. Count a success precisely when

* the first two outputs pass the singlet projection,
* the third output has the first input's energy, and
* the fourth output has the second input's energy.

No correction on the outputs is necessary. **The joint probability is at least the common-rotation bound of [Return](Return.md).** Explicitly, put
$$
 \delta=2\sqrt{1-\sqrt{1-4\epsilon}},\qquad
 l=\delta\left(1+\frac2{1-\delta/\sqrt2}\right),\qquad
 b=l\sqrt{\frac2{1+\sqrt{1-l^2/4}}}.
$$
The lower bound is $(1-\epsilon)[1-(\delta+2b)^2/8]$. The prefactor may be omitted for a pure memory. Thus $p\ge0.999$ forces success probability at least $0.9459$ for this joint test. The energy comparison by itself does not test preservation of relative phases.

**Why it works.** Use the polar frame $W$ just obtained. The memory Hamiltonian in that frame is the sum of the two slot Hamiltonians plus a scalar. Consequently the transformed pulse $U'=(I\otimes W^\dagger)U(I\otimes W)$ commutes with the sum of the three qubit energies. The cyclic slot permutation $C$ also commutes with this sum, hence so does $D_0=U'C^\dagger$. The normalized partial trace

```math
 L_0=\mathrm{Tr}_{\rm slots}(D_0^\dagger)/4
```

commutes with $h$, since the partial trace of the commutator with the slot energy vanishes. In the notation of [Return section 3](Return.md), $T=L_0 r$ where $r|0\rangle=|1\rangle$ and $r|1\rangle=-|0\rangle$. The same argument there bounds the smallest singular value away from zero. Its common return rotation is therefore

```math
 R=r\,\mathrm{polar}(T)^\dagger
   =\mathrm{polar}(L_0)^\dagger .
```

This is diagonal in the energy basis. The corrected Bell-pair success subspace on each returned output and its input reference lies inside the space of matching energy labels. These two enlargements commute with the first singlet test. Measuring each reference in the energy basis at preparation instead of at the end just prepares the corresponding random energy input. This proves the stated test, with no change in the success bound even for the mixed launch.

For a simple held-out check, under independent identical trials with ideal readout, 114 or fewer joint successes in 128 launches have probability below 1% at a true first-pair rate at least $0.999$. The first-pair premise needs its own support. For example, zero misses among 4,603 independent first-pair launches rejects $p\le0.999$ at the 1% level under ideal detection. These are separate sampling statements. Calibration uncertainty, drift, postselection and any missing energy supply must be addressed before interpreting a physical discrepancy.

## 5. Scope of the calculations

The [numerical audit](energy.py) uses the [four-call code](recover.py) and synthetic energy-sector unitaries. It checks the thermal inequalities, the Gibbs fixed state, the exact binomial spectra, a perturbation of conservation, and the rotation-free energy event against the coherent Bell comparison. The tests allow different memory coordinates and both pure and stationary mixed preparations. All counts above are trial designs. There are no observed physical frequencies. Thermal preparation, the energy calibration, the dimension bound and the exclusion of an external reservoir remain explicit hypotheses.
