# A register can look fully reset while its correlations run out

**Daniel John Murray · Bounded Observer R406 · 30 December 2026 · Written theorems for review**

[Independent supply](Supply.md) · [Energy constraints](Energy.md) · [Numerical checks](loans.py) · [Output](loans.txt)

Suppose all incoming qubits together look exactly like independent fair inputs. The observer also checks the state of the device's register before and after each call and finds it unchanged. Can the device give out perfect singlets? **Yes, provided the register starts sufficiently correlated with future inputs.** The correlations have an exact price. An apparatus reading one qubit at a time can attain it under one repeated unitary.

Here is the smallest example. Let the first input and a one-qubit register form a singlet. The second input is independently mixed. Exchange each input with the register in turn. The outputs are the two halves of the singlet, in reverse order. The register is fully mixed at all three boundaries. Its final qubit is independent of the outputs and has lost the link to the source that made the experiment work.

## 1. The price of an entire record

Write $X$ for $N$ incoming pairs, $Y$ for the outputs, $L=4^N$ and $R$ for a register of dimension $D$. The initial state $\rho_{XR}$ has $\rho_X=I_L/L$. Allow arbitrary initial correlations across $X:R$. All participating devices are included. A closed unitary maps $XR$ to $YR$, and the register returns to its initial **marginal** state. The final register may remain correlated with the outputs. A sequence of contacts with the same gate is included in this model.

Let $q(w)$ be the joint law of the singlet and triplet outcomes, measured on the outputs in disjoint pairs. The word projector $\Pi_w$ has rank $`l_w=3^{\#\mathrm{triplets}(w)}`$. Its probability on complete disorder is $q_0(w)=l_w/L$. Use natural logarithms, von Neumann entropy $S$ and mutual information $I(X:R)=S(X)+S(R)-S(XR)$. Then

```math
 \boxed{D_{\rm KL}(q\|q_0)+ I(Y:R)_{\rm final}
 \le I(X:R)_{\rm initial}\le 2\ln D.} \tag{1}
```

For initial states with positive partial transpose across $X:R$, including mixtures of product states, replace $2\ln D$ by $\ln D$.

Indeed unitarity and marginal return give

```math
 I(X:R)_{\rm initial}-I(Y:R)_{\rm final}=\ln L-S(Y).
```

In an orthonormal basis refining the word projectors, the diagonal probabilities are mixtures of the eigenvalues by a doubly stochastic matrix of squared basis overlaps. Concavity of entropy and uniformization inside each word give $S(Y)\le H(q)+\sum_w q(w)\ln l_w$. This proves the first inequality. Section 2 proves both upper bounds.

Even when all one-pair rates equal $1/4$, a correlated word sequence can cost resources. If $p_i$ is the singlet rate at position $i$ and $q_i$ its binary marginal, expansion of the logarithm gives

```math
 D_{\rm KL}(q\|q_0)=
 D_{\rm KL}(q\|\textstyle\prod_i q_i)
 +\sum_i\left[p_i\ln(4p_i)+(1-p_i)\ln\frac{4(1-p_i)}3\right].
```

Include every launch. A record discarded conditionally or fed back into the machine changes the calculation. The entropy here counts output information before physical readout. Additional counters and storage for an observer keeping the outcomes are outside the stated operation.

## 2. A sharp register size for perfect release

For an output event with projector rank $l$,
$$
 \Pr(\mathcal E)\le\min(1,lD^2/L),\qquad
 \Pr(\mathcal E)\le\min(1,lD/L)\quad\text{under positive partial transpose}. \tag{2}
$$
These bounds apply even without marginal return.

To prove the first, decompose any test vector into its $D$ register components. The squared norm of the sum of their images under $\sqrt\rho$ is at most $D$ times the sum of their squared norms. Thus $\rho$ is bounded by $D$ times its block diagonal in the register basis. Each diagonal block is at most their sum $I_L/L$, so $\rho\le D I/L$.

For the second, let $\Gamma$ transpose the register indices. The real matrices $A_{jk}=|j\rangle\langle k|-|k\rangle\langle j|$ satisfy

```math
 \sum_{j<k} A_{jk} Z^{\mathsf T} A_{jk}^\dagger
 =(\mathrm{Tr}\,Z)I-Z
```

by expansion in matrix units. Apply the resulting sum of conjugations on the register of $\rho^\Gamma$. If $\rho^\Gamma\ge0$, the result $I_L/L\otimes I_R-\rho$ is positive. Product mixtures satisfy the premise since transposition preserves positivity of a single factor.

Pulling the event back through the circuit gives a projector of rank $lD$, proving (2). Also each eigenvalue of $\rho$ is at most $D/L$ in general or $1/L$ under the stronger premise. Hence $S(XR)\ge\ln L-\ln D$ or $\ln L$ respectively. Together with $S(R)\le\ln D$ these prove the upper bounds in (1).

The event of **all $N$ singlets** has $l=1$. It requires at least $N$ qubits of register capacity in general, or $2N$ bits when the initial register is classical. Sections 3 and 4 attain both sizes with the register returned. The classical example permits entangled states inside each incoming pair conditional on a classical label. Positive partial transpose refers to the cut between the entire input stream and the register.

## 3. A pair gate that attains every record price

Define the target state
$$
 \tau=\sum_w q(w)\Pi_w/l_w .
$$
It is a mixture of products of Bell states, using the singlet and the three orthogonal triplet Bell states. Each half of every Bell state is maximally mixed. In particular the joint state of all first halves of $\tau$ is $I/2^N$, and so is that of all second halves.

Give $R$ exactly $N$ qubits. Write the incoming pairs as $A_i,B_i$. Prepare $\tau$ on the $A_i$ and the corresponding register slots. Supply all $B_i$ as independent mixed qubits. The full marginal on the inputs is $I_L/L$. On each pair apply
$$
 (A_i,B_i,R_1,\ldots,R_N)\ \longmapsto\
 (A_i,R_1,R_2,\ldots,R_N,B_i)
$$
with the first two positions emitted. The same permutation each time gives the exact output $\tau$ and restores the mixed register independently of the outputs. The register marginal stays mixed after every pair. The initial mutual information is $`\ln L-S(\tau)=D_{\rm KL}(q\|q_0)`$, so (1) is tight for **every** word law.

If all physical qubits have the same energy gap, this permutation conserves the sum of their energies. With one incoming qubit per call it can be implemented using a separate two-state clock that toggles between passing the first qubit and performing the exchange and rotation on the second. The clock starts pure, returns pure and can have two equal energy levels. This version uses $N+1$ internal qubits when the clock is counted. The next construction removes that clock at the price of more general control.

## 4. One fixed unitary per incoming qubit, no clock bit

The following two constructions attain equality in (1) for any $q$ with the minimum capacities for perfect release. They use logical qubits with unrestricted gates. In particular they allow degenerate logical energy levels. The unitary depends on $N$ and is identical on every incoming wire. Each output leaves immediately. A single finite Hermitian generator over a fixed interval realizes either unitary by assigning a real angle to each eigenvalue. This gives no bound on elementary gate count, spatial locality or the labour of preparing the joint state.

### Quantum register of $N$ qubits

Number the register qubits $0,\ldots,N-1$ and write $X_i,Z_i$ for their Pauli matrices. The incoming wire is $b$. Use $2N$ register generators
$$
 P_{2i}=X_i,\qquad P_{2i+1}=Z_i Z_{i+1},\qquad Z_N=I.
$$
They generate all register Pauli products since the $Z_i$ are recovered successively from the end. Consecutive generators anticommute and other distinct ones commute.

Choose a unitary $U$ whose conjugation $O\mapsto UOU^\dagger$ has the following action, with unmentioned identities implicit.

```math
 \begin{aligned}
 P_0&\mapsto X_b,& P_1&\mapsto Z_b P_0,&
 P_j&\mapsto P_{j-1}\quad(2\le j<2N),\\
 X_b&\mapsto X_0\cdots X_{N-1},&
 Z_b&\mapsto X_b Z_0 .
 \end{aligned} \tag{3}
```

The images preserve all commutations and anticommutations by direct inspection. Recovering the images of the individual $Z_i$ by products of the odd-index images gives the ordinary set of Pauli relations. To construct $U$, take a unit common eigenvector of the new commuting $Z$ operators. Apply their corresponding new $X$ operators to adjust all eigenvalues to $+1$. The $2^{N+1}$ products of the new $X$ operators on this vector give an orthonormal basis with distinct $Z$ eigenvalue patterns. Map the original computational basis to this basis. The resulting unitary implements (3).

Let $W$ be the product of $2N$ calls in input order. Prepare the input and register in
$$
 \rho_{XR}=W^\dagger(\tau\otimes I_R/2^N)W . \tag{4}
$$
The output is correct by construction. The important question is whether both marginals have the stipulated form.

**Proof of the input marginal.** First fix one product of Bell states in the mixture for $\tau$. In the reverse evolution, feed that product and any register state through $W^\dagger$. The resulting channel on the register sends every state to $I_R/2^N$.

Indeed take a register Pauli product with binary exponents $h_0,\ldots,h_{2N-1}$ in the $P_j$ basis, ignoring an overall phase. Set higher exponents to zero. To compute its expectation after the reverse evolution conjugate it forward through $W$. At each call (3) places the first two current exponents on the wire as the $X,Z$ labels and shifts the remaining register label left by **one** place. Thus the successive wires have labels
$$
 (h_0,h_1),\ (h_1,h_2),\ \ldots,\ (h_{2N-1},0).
$$
A Bell state has zero expectation for a pair of Pauli operators with different labels. This follows from its equal or opposite eigenvalues for matching Pauli pairs and anticommutation with at least one matching pair when the labels differ. A nonzero expectation therefore requires $h_{2i}=h_{2i+1}=h_{2i+2}$ on every pair. The final zero forces all exponents to vanish. Every nonidentity register expectation is zero whatever the initial register state, proving the channel assertion by linearity.

Purify the final mixed register by a second register $R'$ in a maximally entangled pair. Reversing the evolution on this purification leaves $RR'$ in $I/4^N$ because the register channel is completely depolarizing. The full state for this Bell word is pure and $X$ has the same dimension as $RR'$. Its reduced state is consequently $I_L/L$. Mixing over the words preserves this property.

**At every call boundary** the register is mixed as well. Reverse only the remaining suffix from the target state. A nonzero expectation on the final mixed register requires all exponents surviving the suffix shifts to be zero. The paired wires in the suffix again force equality of consecutive exponents. An odd suffix starts with one unpaired half, whose mixed marginal forces its two exponents to be zero. Thus only the identity survives, including for an empty suffix. This proves the assertion for every partial run. Equation (4) is a joint preparation prescription. Its preparation process has access to the full block before the forward trial.

### Classical register of $2N$ bits

Label the Bell states by applying $X^a Z^b$ on one half of the singlet, with label $(a,b)$. Applying local Paulis adds their binary labels modulo two to the Bell label, up to a physically irrelevant phase. A classical label can control a quantum Pauli gate. This example still needs the ability to prepare the conditional Bell states.

Take a uniform register $r=(r_0,\ldots,r_{2N-1})$. At each call apply the Pauli with label $(r_0,r_1)$ to the incoming qubit and update the register by
$$
 (r_0,r_1,\ldots,r_{2N-1})\mapsto(r_1,\ldots,r_{2N-1},r_0\oplus r_1).
$$
This update is a permutation. After all calls the accumulated mask on the Bell labels is the list of consecutive differences $r_j\oplus r_{j+1}$ for $0\le j<2N$ with $r_{2N}=r_0\oplus r_1$. This mask is bijective. Its kernel requires all bits equal, and the last equation then forces zero.

Draw a target Bell word according to $\tau$, independently of $r$, and prepare the input Bell word shifted by this mask. Averaged over the register every word has probability $1/L$, giving exactly $I_L/L$. The initial state is a mixture of products across $X:R$. The fixed gate removes the mask, gives the target distribution and leaves the register uniform at every step and independent at the end. This proves equality in (1) at the classical capacity. Applying $X$ on a bare qubit with nonzero gap can exchange energy. This particular classical control is unrestricted in that respect.

## 5. A spectrum forced by nearly perfect correlated release

Take physical qubits of gap $\Delta>0$ and register Hamiltonian $K$. Suppose the full operation conserves the sum of the qubit and register energies. This holds if every individual gate conserves its corresponding sum. The register can be correlated with all inputs and need not start stationary or finish restored. Let $d_k$ be the multiplicity of register energy $k$, zero if it is absent. Put

```math
 b_j=\sum_k d_k\,d_{k+(j-N)\Delta},\qquad j=0,\ldots,2N .
```

Then the probability of all singlets obeys

```math
 \boxed{p_N\le\frac1{4^N}\sum_{j=0}^{2N}\min\left\{\binom{2N}j,b_j\right\}.} \tag{5}
```

In particular a register energy range below $N\Delta$ excludes perfect release. A completely degenerate register gives the upper bound $\binom{2N}N/4^N$ for these nondegenerate inputs.

**Proof.** Pull the target subspace back through the unitary. It is spanned by the inverse images of the product of $N$ singlets and each possible final register basis vector of definite energy $l$. Contract each such inverse image with an initial register basis bra of energy $k$. The resulting vector on $X$ lies in the $j$-excitation sector with $j\Delta=N\Delta+l-k$, or is zero if no such sector exists. At most $b_j$ vectors occur in sector $j$. Their total span $T$ therefore has dimension bounded by the sum in (5). The pulled-back target is contained in $T\otimes R$. Its probability is at most $\mathrm{Tr}(\Pi_T I_L/L)$, which proves the bound including coherent input preparations.

**At the minimum quantum size $D=2^N$**, a rate $p_N>1-4^{-N}$ forces the entire spectrum
$$
 \kappa+j\Delta\quad\text{with multiplicity }\binom Nj,\qquad j=0,\ldots,N .
$$
In fact the integer sum in (5) must equal $4^N=D^2$, the total number of ordered register basis pairs. Every energy difference must therefore be counted, and every $b_j$ must equal $\binom{2N}j$. The extreme differences put the spectrum on the stated grid of width $N\Delta$. Writing $F(x)=\sum_{j=0}^N d_{\kappa+j\Delta} x^j$ from its minimum energy $\kappa$ gives

```math
 F(x)\,x^N F(1/x)=(1+x)^{2N}.
```

All roots of the degree-$`N`$ polynomial $F$ are $-1$, and $F(1)=2^N$. This proves the multiplicities. The $N$-qubit register in section 3 realizes this spectrum and attains perfect release with pair access. The [independent-input spectrum](Energy.md) concerns a different preparation and a register of dimension $4^N$.

**Classical pair access can also attain the minimum energy range.** For perfect singlets give each of the $N$ classical four-state slots a label $`i\in\{00,01,10,11\}`$ and energies $\Delta,0,0,0$ in that order. Prepare each slot and incoming pair with the same uniform computational label. On the occupied basis vectors use the map
$$
 |i\rangle_X |i\rangle_R\ \longmapsto\
 |\psi\rangle_Y |\overline i\rangle_R ,
$$
where the bar flips both bits and $\psi$ is the singlet. The two sides have equal total energy for each $i$, and the outputs are orthonormal. Complete these columns to a unitary within each energy sector. Rotate the slots and repeat the same pair gate. The register remains uniform after each pair and has energy range $N\Delta$. This version uses an interaction of the two incoming qubits and a slot. The energy range and dimension attainments here do not assert joint optimality under the additional requirement of one identical contact per nondegenerate bare qubit.

## 6. What must be replenished

If $R$ is finite and a single source prepares an arbitrarily long jointly mixed stream with no further inputs to the apparatus, (1) limits the cumulative word divergence at every boundary where the register marginal returns. With return after every pair this forces $p_i\to1/4$. Repeated production above that rate requires changing some resource assumption. In the exact constructions the final register has the same marginal as at launch. Feeding it an independent new mixed block would now give no excess at all. Repeating the successful preparation requires rebuilding its correlations with the next block. The calculation gives a cost in information and a constraint on available energies. A heat or work cost requires additional physical assumptions about the source and its environment.

The [calculations](loans.py) test both quantum constructions on full density matrices through $N=3$, including intermediate register marginals and a correlated target word distribution. They check the Pauli recurrence, classical masks, partial-transpose identity, sector-preserving classical extension and the difference counts separately. The [transcript](loans.txt) contains synthetic checks. No physical measurements enter these results.
