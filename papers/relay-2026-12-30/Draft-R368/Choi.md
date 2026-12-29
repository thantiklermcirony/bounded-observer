# Finite calibration with an unknown initial state

**R368 · Ancillary written proof · Exact outcome probabilities**

A detector can both report a bit and change the qubit it reads. This argument recovers both of its outcome maps from ordinary records. The initial register need not be maximally mixed. The decisive constraint is positivity of a multitime Choi matrix. Its use below is mathematical. No Bell pair, extra probe, controlled choice of histories or inverse wait is required in the experiment.

## Statement and scope

Take a distinguished root qubit and $k\ge1$ hidden qubits, with $m=2^k$. Assume the following.

* Trials begin in the same unknown joint state, possibly correlated. The hidden system is retained throughout a trial.
* The two labelled Pauli switch channels are ideal. Their products give the four Pauli conjugations. A binary detector applies one of two fixed completely positive maps on the root tensored with the identity on the hidden register. Their sum preserves trace. A specified branch sequence is scored by its unconditional joint probability. Switches and detector slots can be composed with no intervening wait.
* Available deterministic forward words act unitarily on the joint system. Their conjugations are dense in all unitary conjugations there. The generic control result in R367 supplies this premise in its model. Only approximation of the finite target circuits below is actually needed.
* The root maps pass the connectivity test of Section 1.

Then **some finite set of ordinary probabilities fixes the two detector maps** up to conjugating the root basis by a Pauli and possibly complex conjugating the whole description. This is uniqueness against every finite rival with the same local detector, switch and trial assumptions, allowing different detector parameters, different repeatable preparations, different hidden dimensions and different deterministic words' dynamics. No density or size bound is required of the rival.

This statement calibrates the detector. It does not assert recovery of a larger system from a nonfaithful state. A separate reconstruction relying on a faithful inner product still needs its own hypotheses. Finiteness here is existential, with no uniform precision, word length or stopping rule supplied.

## 1. The only remaining root freedom is three real scales

Use $P_0,P_1,P_2,P_3=I,X,Y,Z$, respectively. For a branch map $\mathcal M$ its Pauli transfer matrix is

$$
M_{ij}=\tfrac12\mathrm{Tr}(P_i\mathcal M(P_j)).
$$

Let $E_{ij}$ denote the superoperator $D\mapsto P_i\mathrm{Tr}(P_jD)/2$, with identity action on the hidden factor understood. Thus $E_{ij}E_{uv}=\delta_{ju}E_{iv}$. If $P_gP_iP_g=\chi_i(g)P_i$, then

```math
E_{ii}=\tfrac14\sum_{g=0}^3 \chi_i(g)\mathrm{Ad}_{P_g},\qquad
E_{ii}\mathcal M E_{jj}=M_{ij}E_{ij}.
```

These are finite linear combinations of operations on the recorded probabilities. In particular $E_{00}$ twirls the root to $I/2$ and leaves the hidden marginal $\tau$ unchanged. The resulting joint state is $(I/2)\otimes\tau$ even for an initially correlated state.

In the direct case $b_i=M_{0i}$ and $c_i=M_{i0}$ are nonzero for $i=1,2,3$, possibly using different branches for the two directions. More generally use the directed graph on $0,1,2,3$ with $j\to i$ when some branch has $M_{ij}\ne0$. It suffices that this graph be strongly connected. Compose filtered edges along simple paths from 0 to $i$ and back. Write the two products as $c_iE_{i0}$ and $b_iE_{0i}$, now using $b_i,c_i$ for the path coefficients. Each path needs at most three edges. Set $b_0=c_0=1$ using $E_{00}$.

The trace of the composed round trip on a normalized input gives $b_i c_i$, nonzero. Putting any branch between an outgoing path to $j$ and a return path from $i$ gives $b_i M_{ij} c_j$. A rival agreeing on this finite table has nonzero corresponding path coefficients and

$$
s_0=1,\qquad s_i=c_i'/c_i,\quad b_i'=b_i/s_i,\qquad
M'=S M S^{-1},\qquad S=\mathrm{diag}(1,s_1,s_2,s_3).
$$

All coefficients are real. A Pauli basis conjugation flips two coordinate signs and preserves the labelled switch channels. Complex conjugation of states, gates and branch Kraus operators in a product basis reverses the $Y$ coordinate and preserves the outcome probabilities. For Hamiltonian waits it sends $H$ to $-\bar H$. Together these choices permit $s_i>0$. We work in this convention below.

The path products also supply any desired $E_{ij}$ up to nonzero known-in-the-proof coefficients, by composing $c_i E_{i0}$ after $b_j E_{0j}$. The same raw probabilities therefore compare a formal slot $E_{ij}$ in the true model with $(s_i/s_j)E_{ij}$ in the rival. This is an equality between multilinear expansions of records. No prior knowledge of the true coefficients by the experimenter is needed to include all the raw settings in the table.

## 2. A positive matrix for each finite list of words

Fix $n$ deterministic words $W_1,\ldots,W_n$. Define the following circuit solely to represent the probabilities. Initialize the hidden register in $\tau$. At round $j$ feed one half of a fresh normalized Bell pair into the root, retain the other half as reference $X_j$, apply $W_j$, and retain the output root as $Y_j$. Only the hidden register carries over to the next round. Trace it out after round $n$. The resulting matrix $P$ on all $Y$ and $X$ legs is positive of trace one. If $`r=\mathrm{rank}\,\tau`$, then

```math
\mathrm{rank}\, P\le mr .
```

Indeed purifying $\tau$ requires only $r$ additional dimensions and the final trace discards dimension $mr$. The same rank bound holds for every choice of the true words at this fixed initialization.

For multi-indices $x,y$ the Pauli coefficients of $P$ are

$$
C_{y,x}=\mathrm{Tr}\left[P\left(\bigotimes_j P_{y_j}\otimes
                       \bigotimes_j P_{x_j}^{T}\right)\right].
$$

Here output legs precede reference legs. Each $C_{y,x}$ equals the scalar obtained by using $E_{x_1,0}$ before the first word, $E_{x_{j+1},y_j}$ between successive words, and $E_{0,y_n}$ after the last, then tracing. This follows by expanding the normalized Bell projector as $\sum_i P_i\otimes P_i^T/4$, or tracing a reference against $P_i^T$ to insert $P_i/2$. It is valid with retained hidden memory. Thus finitely many ordinary settings determine the required comparisons, even though the individual formal slots need not be physical maps.

Matching these settings gives

```math
C'_{y,x}=\left(\prod_j\frac{s_{y_j}}{s_{x_j}}\right)C_{y,x}.
```

Indeed the first slot contributes $s_{x_1}$, each middle slot $s_{x_{j+1}}/s_{y_j}$, and the last $1/s_{y_n}$ on the rival side of the equality of raw expansions. Equivalently, with $v_i=\log s_i$, define $S_v(P_i)=e^{v_i}P_i$ for $i>0$ and $S_v(I)=I$. Then

```math
P'=\mathcal T_v(P),\qquad
\mathcal T_v=(S_v)^{\otimes n}_{Y}\otimes (S_{-v})^{\otimes n}_{X}.
```

The transpose on the reference Pauli convention does not change these diagonal scale factors. Every rival has $P'\ge0$ and $`|C'_{y,x}|\le1`$. This requirement uses no bound on the rival's rank.

## 3. A finite target with a controlled kernel

Use $n=2k+1$ rounds. In the first $k$ rounds swap the fresh root with hidden qubits $1,\ldots,k$ in order. This emits the original state $\tau$ on the first $k$ output legs and loads the fresh inputs into the hidden register. In round $k+1$ perform a controlled NOT between stored input 1 as control and the fresh root as target. In the last $k$ rounds swap the stored qubits out in order, replacing them with the final $k$ fresh inputs. The latter are discarded in the final trace.

After a permutation of legs, the ideal matrix is

```math
P_*=\tau\otimes(I_m/m)\otimes
 |\Omega_{\rm CNOT}\rangle\langle\Omega_{\rm CNOT}|
 \otimes (|\Phi\rangle\langle\Phi|)^{\otimes(k-1)} .
```

Here $\Phi$ is a normalized Bell vector and $\Omega_U=(U\otimes I)|\Phi_4\rangle$ is the normalized two-qubit Choi vector. The $I_m/m$ is on the final discarded inputs' references. Thus $`P_*`$ has rank exactly $mr$. This is why the circuit swaps **all** hidden qubits, including those playing no role in the controlled NOT.

Every round is a joint unitary, so a true forward word can approximate it arbitrarily closely. With the same fixed initialization the achievable matrices $P$ converge to $`P_*`$. They have rank at most $mr$ and near the target have at least $mr$ positive eigenvalues by continuity. Thus their kernel projectors $K_P$ converge to $`K_*`$, the kernel projector of $`P_*`$. For instance, separate zero from the smallest positive eigenvalue of $`P_*`$ by a contour and use the resolvent formula for the spectral projection. This is a property of the true model only.

## 4. One nearby achievable circuit excludes every small nonzero scale change

For a unit direction $u=(u_1,u_2,u_3)$ in log scale space, the derivative of $S_{tu}$ at $t=0$ annihilates $I$ and multiplies $P_i$ by $u_i$. It equals

```math
L_u=\sum_{i=1}^3 \eta_i(\mathrm{Ad}_{P_i}-\mathrm{id}),\qquad
\eta_i=(u_i-u_j-u_\ell)/4,\qquad \{i,j,\ell\}=\{1,2,3\}.
```

This follows from the two sign changes under each Pauli conjugation. The linear map $u\mapsto\eta$ is invertible, with matrix $(2I-\mathbf1\mathbf1^T)/4$. Hence $\max_i|\eta_i|\ge1/(4\sqrt3)$ on the unit sphere. Write $`\dot{\mathcal T}_u`$ for the derivative at zero along $u$. It sums $L_u$ over the output legs and subtracts it on the reference legs.

On the controlled NOT choose the control leg for $X$, the target leg for $Z$, and either leg for $Y$. The Pauli $P_i$ on the chosen leg spreads to a product of two nonidentity Paulis under CNOT conjugation. This holds in both directions since CNOT is its own inverse. Applying that single Pauli to the output side of $\Omega_{\rm CNOT}$ gives a vector perpendicular to the original vector and to **every** single reference-side Pauli error. It is also perpendicular to all other single output-side Pauli errors. Indeed the inner product of Choi vectors is normalized Hilbert–Schmidt inner product, and a Pauli on a reference leg moves to the input as its transpose. Distinct Pauli strings are orthogonal. The same reasoning holds with output and reference interchanged.

Tensor these two error vectors separately with the unchanged Bell wires and a unit vector of positive weight $w$ for $\tau\otimes(I_m/m)$. Both resulting vectors lie in the kernel of $`P_*`$. Their expectations of $`\dot{\mathcal T}_u(P_*)`$ are respectively $w\eta_i$ and $-w\eta_i$. Terms acting only on the other legs have zero expectation because the controlled NOT factor is orthogonal. Taking the largest $|\eta_i|$ proves

```math
\lambda_{\min}\!\left(K_*\dot{\mathcal T}_u(P_*)K_*\right)
\le -w/(4\sqrt3)
```

for every unit $u$. The two opposite signs are essential.

By continuity of the kernel projectors and compactness of the unit sphere, one sufficiently close **finite achievable** circuit has the same bound with $-w/(8\sqrt3)$ for every unit $u$. Fix that circuit and its $P$. The expansion

```math
K_P\mathcal T_{tu}(P)K_P
=tK_P\dot{\mathcal T}_u(P)K_P+O(t^2)
```

has a uniform operator-norm remainder over unit directions because the dimension is finite and the entries are finite sums of exponentials. Consequently some $\epsilon>0$ exists such that the rival positivity condition fails for **all** $`0<\|v\|_2<\epsilon`$. This step uses rank and continuity at the true target. Plain approximation of a saturated probability would not by itself exclude arbitrarily small scale errors.

## 5. Finitely many additional settings force the scales into that neighbourhood

For each $i=1,2,3$ choose a local rotation of the controlled NOT that exchanges $P_i\otimes I$ and $P_i\otimes P_i$ under conjugation. For example rotate the control and target $X$ axes to $P_i$ by the same single-qubit basis change. Use the target circuit of Section 3 with this rotated gate. It has two Pauli coefficients equal to one, testing the two indicated directions and identity on every other leg. In the rival the two coefficients scale by $s_i$ and $1/s_i$, respectively.

For any chosen $0<\xi<1$, finite forward words can put both true coefficients above $1-\xi$. Since rival coefficients have magnitude at most one, agreement implies

$$
1-\xi\le s_i\le(1-\xi)^{-1}.
$$

Choose $\xi$ so small that $\sqrt3[-\log(1-\xi)]<\epsilon$. These three circuits force $`\|v\|_2<\epsilon`$, while Section 4 excludes every nonzero $v$ there. Hence $S=I$ in the chosen sign convention. Section 1 now identifies every entry of both detector branches.

The proof uses a finite zero-wait table, one finite word circuit to exclude the punctured neighbourhood, and at most three more finite word circuits to enter it. Each circuit stands for all required Pauli coefficients and their finite expansions into unconditional settings. This can be a very large table. The argument does not infer a useful noise tolerance from exact positivity.

## 6. Why an interacting register matters

On a lone qubit take a tracial initial state, a unit Bloch vector $n$ with all components nonzero and two measure-and-prepare branches

```math
\mathcal M_\pm(D)=\mathrm{Tr}(E_\pm D)\rho_\pm,\qquad
E_\pm=(I\pm a\,n\cdot\sigma)/2,\quad
\rho_\pm=(I\pm b\,n\cdot\sigma)/2,
\qquad 0<a,b<1.
```

For $a<\lambda<1/b$, replacing $a$ by $a/\lambda$ and $b$ by $\lambda b$ gives physical branches related by $S=\mathrm{diag}(1,\lambda,\lambda,\lambda)$. This commutes with every single-qubit unitary channel, fixes the initial state and preserves trace. All ordinary records agree, even though the sharpness of the effect and the prepared purity vary. The contact graph of Section 1 is strongly connected. Appending an uncoupled spectator does not resolve this ambiguity.

The proof above uses the ability of an interaction to send a one-qubit Pauli to a two-qubit product and back. This is what makes preparation strength and measurement strength separately identifiable under the stated conditions.
