[All studies](../../ORDER.md) · [Original source](../../collection/Internal-Paths/Equilibrium.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A record without a start signal

**Bounded Observer · 22 December 2026 · Mathematical model**

[Single theorem](../../collection/Internal-Paths/Capacity.lean#L172) · [Reader construction](../../collection/Internal-Paths/Realize.lean#L90) · [Memory cost](Capacity.md) · [Decision cost](Power.md) · [Dense replay](../../collection/Internal-Paths/equilibrium.txt)

Can a system at rest contain a readable answer to a question about motion? Here the answer is yes. Two routes through the apparatus can differ by a sign that leaves an isolated device completely unchanged. That sign controls which of two lamps is more likely to light. Even a reader with no ability to launch a timed experiment can in principle have access to this correlation. The price includes the way the two routes are physically joined.

## 1. What the lamps must measure

Take the programme's [exchange law](../../collection/One-Proof/InsideKernel/Law.lean#L107), a nonzero value at the identity and a menu generating all the labelled trips, including their reverses. The [reconstruction theorem](../One-Proof/README.md) gives a complex matrix representation $Q$ with $`W(g)=\mathrm{tr}\,Q(g)`$ and $W(1)=n$. It respects multiplication and takes a reversal to an adjoint. Define

$$
\tau(g)=W(g)/n,\qquad
G(x,y)=\mathrm{Re}[\tau(x)\overline{\tau(y)}].
$$

A branch with matrix $K$ has outcome map $\rho\mapsto K\rho K^\dagger$. An isolated map cannot fix the phase of $K$. A coherent choice between the branch and a reference can reveal it. We assume the apparatus implements these amplitudes with their relative phases. [Gauge](Gauge.md) proves exactly where channel access fails and provides alternatives when the relative phases are unavailable. The normalized trace has a familiar role in [one-clean-qubit computation](https://arxiv.org/pdf/quant-ph/0505213#page=2). Here we want a stationary joint readout of **two** traces on separate copies.

A short test checks probability conservation. For action $i$, let $`e_y=a_{iy}^* a_{iy}`$ and $C_i=\sum_y Q(e_y)-I$. Then

$$
\Delta_i=\sum_{y,z} G(e_y e_z,1)-2\sum_y G(e_y,1)+G(1,1)
=\frac1n\mathrm{tr}(C_i^\dagger C_i)\ge0.
$$

This follows by expansion because each $Q(e_y)$ is Hermitian. A single vanishing sum per action is equivalent to completeness on **every** input. It uses products of at most four elementary factors if reverse branches are available as single steps. Otherwise their generating words must be included. This replaces checking probability conservation on all the short histories. The number of paired comparisons of $G$ can still grow very quickly. [Lean expansion and zero test](../../collection/Internal-Paths/Inside.lean#L43).

For an imperfect test, if $\Delta_i\le\epsilon$ then the largest possible absolute normalization error on a density matrix is at most $`\|C_i\|_{\rm op}\le\sqrt{n\epsilon}`$. If each calibrated term has absolute error at most $\eta$ and there are $s$ outcomes, use $`\epsilon=\max(0,\widehat{\Delta}_i+(s+1)^2\eta)`$ on the event that the error bounds hold. This bound concerns one action. It gives no general stability bound for reconstructing the entire dynamics.

## 2. Constructing the paths

Put $q=n^2$. The two arms operate on the same pair of data registers. One acts on the first register and the other on the second. In the frame that follows the apparatus, let $J$ embed the input into the balanced superposition of the live arms. Let $U,V$ take the two live outputs after the programmed operations. The required conditions are

$$
J^\dagger J=I,\quad UU^\dagger=VV^\dagger=I,\quad UV^\dagger=0,\quad
UJ=(Q(x)\otimes I)/\sqrt2,\quad VJ=(I\otimes Q(y))/\sqrt2.
$$

These matrices exist for every pair in a valid complete model. Completeness implies $K^\dagger K\le I$ on each branch. Contractivity is preserved by multiplication. Apply it also to a generating word for the adjoint. Thus for every accessible $K$ there exists $B$ with $KK^\dagger+BB^\dagger=I$. On each arm use a live and an auxiliary copy of the data. The row $[K,B]$ tensored with the identity on the unused data is a coisometry. Place the two rows on disjoint arms and split the input only over the two live copies. This realizes all the equations with workspace dimension $4q$. The rows can be completed to a unitary by extending an orthonormal family. [Lean constructs the rows](../../collection/Internal-Paths/Realize.lean#L90), with no assumption that there is an oracle reporting the desired traces.

This compact design compiles each whole product. There is a second, sequential design. Pad both paths to $L$ steps. Give each arm one live mode and one failure mode per step, each of dimension $q$. At step $j$ mix the live mode with failure mode $j$ using the selected contraction $K$, including the spectator data factor, through

```math
\mathcal U(K)=
\begin{pmatrix}
K&\sqrt{I-KK^\dagger}\\
\sqrt{I-K^\dagger K}&-K^\dagger
\end{pmatrix}.
```

Singular value decomposition reduces this to unitary two-by-two blocks. Earlier failures bypass this step. The live output is exactly the ordered product, with no division by the probability of success. The total workspace is $Dq$ with $D=2(L+1)$. The compact design can also be placed on $L$ steps by padding with idle gates. [Which intermediate instructions must remain physically accessible](Capacity.md) determines how much room is needed.

An instrument that is being tested could fail completeness. If the elementary operators are known to be contractions, the construction still works. Given only a common finite norm bound, one can attenuate every elementary operator, all padding and the reference by the same positive factor $s\le 1$ sufficient for contractivity. The two signals both acquire $s^{2L}$, which cancels exactly and may be expensive to resolve. This attenuation extension is outside the formal unattenuated port identities.

## 3. A thermal clock

The clock has $N=L+1$ positions numbered from $0$ to $L$. Use a path Laplacian and its version with a penalty at the entrance,

$$
A=\sum_{j=1}^L (|j\rangle-|j-1\rangle)(\langle j|-\langle j-1|),\quad
B=A+|0\rangle\langle0|.
$$

Write $P=JJ^\dagger$. If the step gates are $U_j$, let $T_j=U_j\cdots U_1$, $T_0=I$ and $T=\sum_j |j\rangle\langle j|\otimes T_j$. The Hamiltonian is

$$
H=T[A\otimes P+B\otimes(I-P)]T^\dagger.
$$

The physical hopping terms are $-U_j$ and their adjoints between neighbouring clock positions. The diagonal is the path degree times identity plus an entrance penalty $I-P$ at position zero. Only adjacency in the clock label has been specified. Gate interactions can be spatially nonlocal. The construction uses the established idea of a [history Hamiltonian with endpoint terms](https://arxiv.org/abs/1712.07395). No ambient Euclidean distance is needed to define the graph.

At dimensionless inverse temperature $\beta>0$, take $\rho=e^{-\beta H}/(qZ)$ with

```math
a=(e^{-\beta A})_{LL},\quad b=(e^{-\beta B})_{LL},\quad
Z=\mathrm{tr}\,e^{-\beta A}+(D-1)\mathrm{tr}\,e^{-\beta B}.
```

The trace formula follows from $`\mathrm{rank}\,P=q`$. Orthogonality of $P$ and $I-P$ splits every power of the exponential. In the transported frame the last diagonal clock block before normalization is $bI+(a-b)P$. The live cross block after normalization is

$$
\frac{U[bI+(a-b)P]V^\dagger}{qZ}
=\frac{a-b}{2qZ}(Q(x)\otimes I)(I\otimes Q(y))^\dagger.
$$

Measure the symmetric versus antisymmetric combination of the two live outputs at the terminal. Set every other outcome to zero. Twice the real trace of the cross block gives the signed mean

$$
\boxed{R(x,y)=cG(x,y),\qquad c=(a-b)/Z>0.}
$$

To see strict positivity, shift by $2I$. Both $2I-A$ and $2I-B$ have nonnegative entries and differ by one loop at the root. Every returning walk of the pinned matrix occurs in the free matrix. At length $2L+1$ a walk reaches the root, uses the extra loop and comes home. Its Taylor coefficient is strictly positive. The shift gives the same positive factor in numerator and denominator.

[Heat.lean](../../collection/Internal-Paths/Heat.lean) proves this order argument for any entrywise ordered pair with a positive return through a strict diagonal gap. [Sectors.lean](../../collection/Internal-Paths/Sectors.lean#L90) proves the matrix exponential and cross block formula in the transported frame. A formal reader supplies the shifted matrices and a common positive denominator per data dimension. Its hypotheses also allow nonphysical matrices. The specific Hermitian path energy, basis change and partition formula above supply the physical interpretation. They are a paper construction.

## 4. How the reference can be inside

For a finite menu and the two model dimensions, list the pairs needed by the completeness test and all pairs of words with each length below $n^2+m^2$, plus the idle reference. Choose a common padding length and workspace. Include the label as an orthogonal program register with Hamiltonian the direct sum of these blocks. Within one apparatus all programs have identical spectra, including multiplicities. In the Gibbs state the labels are uniform. A joint observation of label and sign therefore suffices. Conditional means, or joint signed means at equal label weight, give

$$
R(x,y)/R(1,1)=G(x,y).
$$

At $\beta=0$ the reference vanishes. At positive temperature each candidate can have a different response, but each must share it with its own reference. A known fixed program label, conditional Gibbs sample and a random mixture of labels are different resources. A reader with $p$ equiprobable labels needs $p$ draws on average for one draw of a particular label. The direct sum specifies an equilibrium distribution. Since the label is conserved, free evolution of one block will never populate the others.

The local output measurement need not commute with the energy. There is an energy-conserving implementation with the same outcome distribution in equilibrium. Let $E_y$ be any of the three effects, including the label if desired, and $\Pi_e$ the spectral projections of the full Hamiltonian. Replace each effect by

$$
F_y=\sum_e\Pi_e E_y\Pi_e.
$$

Positivity and the sum to identity survive. Every state diagonal in energy blocks gives the same probabilities for $F_y$ as for $E_y$. The isometry $\psi\mapsto\sum_y\sqrt{F_y}\psi\otimes|y\rangle$ preserves energy with a degenerate pointer. Given a blank pointer, complete the isometry within each energy sector to a conserving unitary. Discarding the pointer leaves the **unconditional Gibbs state** unchanged since $\sum_y\sqrt{F_y}\rho\sqrt{F_y}=\rho$. Selected states can change. Repeated readings need not be independent. The device may require highly nonlocal control tailored to the Hamiltonian. The clean pointer and the interaction are resources, and the construction supplies no process that autonomously switches the interaction on. [Dense verification](../../collection/Internal-Paths/stationary.txt) and [reset accounting for the timed reader](Ledger.md).

## 5. Coupling to another quantum system

Now put the clock under a finite quantum load,

$$
H_{\rm total}=I\otimes G_0+H\otimes R_0,\qquad
G_0=G_0^\dagger,\quad R_0\ge0,\quad R_0\ne0.
$$

The two load matrices need not commute. Diagonalize $H$ and trace out the load. The unnormalized reader state is $f(H)$ where $`f(t)=\mathrm{tr}\,\exp[-\beta(G_0+tR_0)]`$. By [Stahl's proof of the BMV conjecture](https://arxiv.org/abs/1107.4875), $f(t)=\int_0^\infty e^{-st}d\mu(s)$ for a positive finite measure. There is positive mass at $s>0$ because $f'(0)=-\beta\mathrm{tr}(R_0e^{-\beta G_0})<0$. For this nonnegative path energy, integrate the two endpoint kernels and partition factors separately. The integrated contrast is positive, and dividing by its own reference gives the same $G(x,y)$. The energy-block measurement works on the joint system as well.

This covers one form of energy rescaling like that in the [earlier clock and expansion model](../Collective/Clock.md) when the scale becomes a finite positive operator. No equation for that scale or spacetime has been obtained. General local couplings need not factor. The matrix experiment tests both cases.

| Two-step program, $\beta=12$ | Idle mean | Signal mean | Ratio |
|---|---:|---:|---:|
| No load | 0.19320609 | 0.09660305 | 0.50000000 |
| Noncommuting load | 0.05200408 | 0.02600204 | 0.50000000 |
| Output field of strength 0.01 on signal only, no load | 0.19320609 | about 0.08410 | 0.43528635 |

The signal uses $\mathrm{diag}(1,i)$ versus the identity with idle padding. The field is the terminal signed observable added to the signal Hamiltonian. The [full calculation](../../collection/Internal-Paths/equilibrium.py) includes projections, negative and zero signals and a spectral check for all programs. These are calculated means. A matched apparatus should preserve the ratio while its raw response changes with temperature or load. Failure after controlling the matching conditions would challenge this apparatus model. Ordinary finite quantum mechanics predicts the same result.

## 6. The thermal window

Use the unloaded sequential design. The path eigenvalues are $4\sin^2(\theta/2)$. Counting backwards by $j$ sites from the terminal, the wave $\cos[(j+1/2)\theta]$ has a reflecting end there. At the entrance the free ghost equals its neighbour and the pinned ghost is zero. For $k=0,\dots,N-1$ this gives

| Sector | Angles | Squared amplitude at the terminal |
|---|---|---|
| Free | $\theta_k=\pi k/N$ | $1/N$ at zero, otherwise $2\cos^2(\theta_k/2)/N$ |
| Pinned | $\phi_k=\pi(k+1/2)/(N+1/2)$ | $2\cos^2(\phi_k/2)/(N+1/2)$ |

The normalizations follow by summing the squared cosines. For instance the pinned norm squared is $N/2+\sin(2N\phi_k)/(4\sin\phi_k)=N/2+1/4$.

Let $v=(a-b)/(a+(D-1)b)$ be the reference mean conditional on **any terminal occupancy**, including failure modes. The occupation probability is $p_T=(a+(D-1)b)/Z$. For $D=2N$ take

```math
\beta=\frac{4(N+1/2)^2}{\pi^2}\,[\log(2D)+x].
```

At fixed $x$ the Boltzmann weight of the **lowest pinned energy** is $(1+o(1))e^{-x}/(2D)$. The free ground weight is one. To control the tails use $\sin u\ge 2u/\pi$ on $[0,\pi/2]$. With $w=\log(2D)+x$ the free excited weights are at most $\exp[-16 k^2 w/\pi^2]$, and the excited pinned weights at most $\exp[-16(k+1/2)^2 w/\pi^2]$ for $k\ge1$. Their respective sums are $o(1)$ and $o(1/D)$ by geometric comparison. Thus $Na\to1$, $NDb\to e^{-x}$ and $Z\to 1+e^{-x}/2$. In particular

$$
v\longrightarrow\frac1{1+e^{-x}},\qquad
Nc\longrightarrow\frac1{1+e^{-x}/2},\qquad
Np_T\longrightarrow\frac{1+e^{-x}}{1+e^{-x}/2}.
$$

At $x=0$ these approach $1/2,2/3,4/3$. The [spectral replay](../../collection/Internal-Paths/equilibrium.txt) reaches $N=16384$. The calculation generalizes to growing $D=O(N)$ by the same bounds. [Decision cost](Power.md) derives the error of a specified three-outcome experiment including null trials. [Capacity](Capacity.md) explains why padding the workspace affects this temperature scale and when that cost can be avoided.

## 7. Status

The formal result joins the exchange law, thermal comparison in the specified frame, normalized outcome weights, reconstruction and a memory obstruction. The sequential unitary circuit, specific Gibbs preparation, measurement implementation, thermal asymptotics and load extension are mathematical arguments with independent finite calculations. Nothing here establishes which exchange law a world must have, how often it realizes these controls, or that a system can identify the entire universe containing its own meter.
