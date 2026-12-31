# Can hidden interactions counterfeit agreement?

**Daniel John Murray · Bounded Observer R543 · Seven-cell test**

[Why records constrain dynamics](Dynamics.md) · [Trace test](Record.md) · [Direct contraction](cross.py) · [Numerical receipt](cross.txt)

**Yes.** A device can keep six messages perfectly stationary while its three readers have completely different free energies. There is an exact way to expose this deception in a finite model. Use seven cells and change which registers share a prepared record. One test of the rearranged system separates the contributions of the interactions into a sum of nonnegative quantities.

Nothing in this procedure assumes a distance, shape or propagation speed for the layout. The arrangement uses the familiar seven-point incidence design of the Fano plane. The purpose of its lines here is to prevent two contributions from cancelling.

## 1. What can change and what cannot

There are seven cells $j=0,\ldots,6$, each containing three labelled registers $A_j,B_j,C_j$ of dimension $d$. During storage the Hamiltonian is the sum of seven **disjoint** cell Hamiltonians. These need not be identical. Each is arbitrary within its cell. The same physical terms are present during both tests. We assume preparation can link different cells and that the preparer can subsequently be decoupled. Distinct registers, tensor factors, a known boundary between cells and reproducibility are inputs.

Remove scalar energy origins. Uniquely resolve each Hamiltonian by taking normalized partial traces,

$$
 H_j=h_{jA}+h_{jB}+h_{jC}+W_{j,AB}+W_{j,AC}+W_{j,BC}+W_{j,ABC}.
$$

Here $h$ is traceless and each $W_{j,S}$ has vanishing partial trace over **each** member of its support $S$. Identities on other registers are understood. This expansion is obtained by using the identity and traceless matrices as an orthogonal operator basis at every register. It includes arbitrary three-body terms. Write $`\|W\|_{\rm rms}^2=\mathrm{tr}(W^\dagger W)/d^{|S|}`$ on the support.

In the home test the record in cell $j$ uses $(A_j,B_j,C_j)$. In the crossed test prepare a product of seven records on

$$
 G_i=(A_i,B_{i-1},C_{i-3}),\qquad \Psi=\bigotimes_i \psi_i.
$$

Indices wrap modulo seven. Each $\psi_i$ is pure with every individual reduction $I/d$. A complete hidden alphabet supplies this property by section 2 of [Dynamics](Dynamics.md). Only one test state per group is needed for the interaction test. One can also establish the property by separate preparation and marginal checks.

Physical cell $j$ acts on groups $`\{j,j+1,j+3\}`$. The six directed differences among $0,1,3$ use each nonzero residue exactly once. Thus no two different cells act on the same pair of groups. These combinatorial statements are checked in [Lean](Archive.lean).

## 2. Exact separation

Let $L_i=h_{iA}+h_{i-1,B}+h_{i-3,C}$ on group $G_i$. For the full generator $H=\sum_j H_j$,

```math
 \boxed{\mathrm{Var}_{\Psi}(H)=
 \sum_i \mathrm{Var}_{\psi_i}(L_i)
 +\sum_j\sum_{S\subseteq\{A,B,C\},\ |S|\ge2}
             \|W_{j,S}\|_{\rm rms}^2.}
```

**Proof.** Split each group space into its prepared ray and the orthogonal complement. A traceless matrix acting at just one register of a group takes its prepared vector into the complement, since that register is maximally mixed. All one-body terms exciting a given group therefore add as $L_i$. Expand an interaction into products of traceless matrices on its support. Each term acts on different groups, exciting precisely that set of groups. Unequal sets have orthogonal images. By the incidence property no two distinct interaction supports excite the same set, even for arbitrary couplings within a cell. None of these terms has a mean. Its squared norm on the launch is its normalized trace square since the affected registers are independently maximally mixed across groups. Summing orthogonal squared norms proves the identity.

Consequently a stationary crossed product forces **every interaction to vanish**, and the new group states are stationary under the resulting separate fields. A small measured energy spread upper bounds the root sum of squares of all the hidden couplings in this normalization. Converting an individual bound to operator norm can cost $d^{|S|/2}$.

**Why seven?** For a layout with $n$ cells and $n$ groups of size three, with each cell reaching three distinct groups, pair uniqueness requires $3n\le n(n-1)/2$. Hence $n\ge7$. This is a minimum for the stated universal separation design. Indeed if a pair of groups repeats, choose both states to be uniform superpositions of matching basis words. A traceless diagonal action on either copy of the same group label acts identically on that state. Opposite pair terms in the two cells can then cancel exactly. The numerical check also constructs an identical repeated-cell counterexample. Other interventions may need fewer devices.

## 3. What this test lets us infer

Consider a three-level implementation with two complete hidden alphabets tested in every home cell and every crossed group. In each grouping suppose fixed tests read the messages and meet the zero-error trace budget of [Record](Record.md) through a waiting distribution with interval support. Prepare all seven crossed states independently for each selected label tuple. Verify joint distinguishability of the two alphabets within a group and equality of quantum pair reductions within each alphabet. Matching correlations alone do not establish these last two requirements.

The trace argument forces the relevant states to be pure and stationary through the waits. In the crossed setting a pure marginal for every group forces the full state to be their product. The identity above removes all internal interactions. Now assume each remaining local field has a simple spectrum. The [spectral inverse theorem](Dynamics.md) forces equal centered spectra within every home cell and every crossed group. The incidence pattern is connected, so **all 21 registers must share one centered spectrum**. The actual gap ratio remains free. This is a route from reliable hidden records to a common spectral scale under explicit isolation, measurement, capacity and preparation conditions.

## 4. A quantitative intervention

With $\hbar=1$, the return loss of the full pure preparation is

$$
 L(t)=1-|\langle\Psi|e^{-itH}|\Psi\rangle|^2
 =\sum_{a,b}p_a p_b[1-\cos((E_a-E_b)t)] .
$$

It can be read by checking return to each prepared group state and retaining the joint pass count. As $t\to0$, $`L(t)/t^2\to\mathrm{Var}_\Psi H`$. If a known upper bound $D$ on the full energy range gives $0<|t|D\le\pi$, then

```math
 \frac{4}{\pi^2}t^2\mathrm{Var}_\Psi H\le L(t)\le t^2\mathrm{Var}_\Psi H .
```

This follows from the two quadratic bounds on $1-\cos x$ on that interval. A lower confidence bound on loss can reject exact stationarity. A small loss gives a quantitative interaction bound only with the scale or timing premise. The sum also includes bare motion. A failed return need not be an interaction unless that motion has been independently bounded.

The diagonal impostor of [Dynamics](Dynamics.md) uses three unequal local spectra with specially chosen pair interactions. The original six home records each have zero variance. Repeating that cell seven times and crossing the records gives the following predictions in the chosen units. The calculation sums all $3^7=2187$ configurations in each order independently of the identity.

| Preparation order | Crossed variance | Return loss at $t=0.001$ |
|---|---:|---:|
| Forward | 1535.333333 | 0.001534150 |
| Reverse | 1451.333333 | 0.001450283 |

The [script](cross.py) also contracts all term pairs for 13 random seven-cell tests with rotated bases and arbitrary one-, two- and three-register products. These are mathematical checks. No experiment has been performed.

## 5. The remaining escape

Let each register carry the same centered diagonal operator $Z$ and use permutation words. The collective interaction $(\sum_{i=1}^{21} Z_i)^2$ annihilates every product of the balanced words under both arrangements. It includes couplings **between** cells. Even infinitely precise returns in these two tests cannot rule it out. Testing a state outside that balanced sector is necessary to distinguish it from zero by evolution. A further experiment also needs a coherent comparison across distinct squared-charge values, since a phase of a single eigenstate is unobservable.

This identifies where the next premise sits. The tests can discover whether an apparently isolated cell contains hidden interactions, given independent cells. They cannot certify the boundary of the entire world from the same restricted preparations. For related, broader work on identifying generators from short-time data see [Robust and Efficient Hamiltonian Learning](https://arxiv.org/abs/2201.00190). No historical priority is claimed for the techniques used here.
