# The finite recorder

**R52 · Hamiltonian, energy, movement and readout**  
[Guide](README.md) · [Transfer proof](Bound.md) · [Test the hardware](Hardware/README.md) · [Quantized branch](Branch/README.md)

Take a finite collection of tracks in expanding matter. A single moving excitation on a track carries an orthogonal sign $d=\pm1$. It can make a round trip of 128 steps. Each arrival writes the sign into a register attached to the site. A first visit leaves one energy unit there. A second visit leaves two. Moving backwards through the history undoes the corresponding operation. The time evolution is unitary. The design has no prescribed time schedule, irreversible latch or continuous hidden string.

Two problems have to be solved together. A fixed coherent coupling ordinarily lets the signal undo its own write. Also, storing energy changes how the universe expands, so a timetable computed without the apparatus is unreliable. Here the redshifting part of the Hamiltonian gradually loses influence compared with the energy in stationary registers. The change takes the system through an avoided crossing. This suppresses a later undoing to a calculable accuracy.

## 1. What is assumed

Use a finite periodic cubic lattice with at least 129 sites along each axis. Include a translated copy of a track from each site in each of the six axial directions. These are separate material channels even where they occupy the same physical site. One observer accesses the degrees of freedom at one site. In particular it has registers on two selected tracks with independent signs launched 10 and 60 links away. Choose a common outgoing axis so that both tracks pass that site. Other signs are held fixed or independently randomized. The material grid, its rest frame, its spatial dimension and the available read operations are explicit inputs.

On each track take $N=128$, with head index $n=0,\ldots,N$ and physical displacement $\ell(n)=\min(n,N-n)$ links along the track. The index includes the direction on the return path. One can realize these basis states with one excitation among a finite set of local modes. No track connects a site to another except through nearest-neighbor hopping in the matter Hamiltonian.


Each of the 65 sites of a track has a private five-state pointer with labels $a=0,1,2,-2,-1$ in cyclic order. The sign is carried with the moving head. A unitary $U_j$ adds $d$ modulo five to the pointer at $\ell(j)$ and preserves the sign. In a basis configuration $\psi_n$ denotes the vector of sign and pointer amplitudes with head index $n$. Define

```math
 (B_j\psi)=\sqrt{N-j}\,\psi_j+\epsilon\sqrt{j+1}\,U_{j+1}^\dagger\psi_{j+1},\quad 0\le j<N .
```

With $x=1/b$ the inverse relative scale and all energies in units of $H_0$, set
$$
 H(x)=M+xR,\qquad M=\Omega\rho\sum_{\ell=0}^{64}|a_\ell|,\qquad
 R=\Omega\sum_{j=0}^{N-1} B_j^\dagger B_j .
$$
In $M$, the absolute value means the diagonal operator on the five signed labels. Both operators are positive semidefinite on the **entire** Hilbert space. A forward matrix element applies the physical pointer increment at the destination. The reverse element uses its adjoint. A blank, inactive track can be included with a vacuum head sector where $R=0$. Take
$$
 \epsilon=1/50,\qquad \rho=1/2,\qquad\Omega=10^6 .
$$

The size and coefficients are design choices. No measured elementary particle, value of $H_0$ or cosmological parameter has been fitted. Initial pointer purity is a resource. Preparation, erasure and environmental errors are outside the model.


## 2. The exact history subspace

Start at zero with every pointer blank. Fix the sign. Define $|n;d\rangle$ to contain the head at $n$ and the pointer configuration obtained by the ordered product $U_n\cdots U_1$ acting on the blank. Each site is visited at most twice, so the sum of absolute pointer values is exactly $n$. The endpoint at zero receives its first write on the last step. Turning at 64 costs one write there. The entire span of the $N+1$ histories is invariant since each edge and its inverse produce the prescribed adjacent configurations. On it,
$$
 \frac{H_{nn}}\Omega=\rho n+x(N-n+\epsilon^2 n),\qquad
 \frac{H_{n+1,n}}\Omega=\epsilon x\sqrt{(N-n)(n+1)}.
$$
In particular $M$ counts energy sitting in **actual stationary pointers**, including the two near the observer. A [small exact implementation](Hardware/README.md) checks that the large pointer space does reduce this way.

These matrix elements are those of a sum of $N$ identical two-state generators restricted to the symmetric subspace. A state at level $n$ is represented by the normalized equal sum over strings with $n$ letters $S$. Counting the edges between levels gives the stated square root. For any given scale history in proper time the amplitude at $n$ is therefore

```math
 \langle n;d|\Psi\rangle=\sqrt{\binom Nn}L^{N-n} S^n,\quad
 i\frac{d}{d\tau}\binom L S
  =\Omega T(x)\binom L S,\quad
 T(x)=\begin{pmatrix}x&\epsilon x\\\epsilon x&\rho+\epsilon^2 x\end{pmatrix}.
```

Here $\tau$ is proper time times $H_0$, and $(L,S)=(1,0)$ at launch. These are computational coordinates, not extra physical spins or 128 independent copies of the message.


A sign change is implemented by reversing every pointer label on that track and swapping the sign on the head. The symmetry preserves $R,M$ separately. Independent such operations are available on every track. Thus **all** correlations of these source operators agree between the messages, including unequal-time products. A separate detector interacting only with these sources cannot resolve the signs. A local pointer detector can. A superposition of signs evolves coherently into entangled records. The records copy the values in the selected orthogonal basis only.

The engineered coupling and unitary-decorated propagation use ideas with substantial precedents. See [Christandl et al. on spin networks](https://arxiv.org/abs/quant-ph/0309131) and [Nagaj on Hamiltonian computation](https://arxiv.org/abs/0908.4219). The result to check here is the combination with stationary energy storage, redshift, gravitational dynamics and the explicit return bounds.

## 3. Gravitational response

Let $V_i$ be the initial physical volume, $K_g$ the positive gravitational coefficient, $\mathcal A=6K_g H_0 V_i$, and $J=N$ times the number of active tracks. The initial load is $\lambda=J\Omega/\mathcal A$. To compare two loads with unchanged physical laws, allow four copies of each track and activate one or all four by their initial state. Choose $\mathcal A$ for $\lambda=1$ at full occupation. This gives the two examples $1/4$ and $1$. All blank, inactive tracks remain at zero energy. Static material costs, if present, belong to the stipulated background.

Use the [homogeneous action](Gravity/README.md) with the sum of the track Hamiltonians replacing the one-body operator in that example. The variation needs only a time-independent basis and linearity in $x$ of the total Hamiltonian. It also holds for these pointer interactions. In the semiclassical calculation the common spinor gives
$$
 p=|S|^2,\quad q=\rho p,\quad r=|L+\epsilon S|^2,\quad e=q+xr .
$$

Here $e$ is energy per active track divided by $N\Omega$. The track pressure in units of $6K_gH_0^2$ is $\lambda x^4 r/3$ and the density in those units is $\lambda x^3 e$. They source
$$
 \dot x=-xh,\qquad h^2=(1+x^3)^2+\lambda x^3 e,\qquad
 \dot e=\dot x r,\qquad \dot q=-x\dot r .
$$
Choose $h>0$, where $h$ is the expansion rate divided by $H_0$. Differentiating the energy expectation gives the third relation. The $q$ and $xr$ terms trade energy exactly after pressure work. In particular $e=1$ at launch, $0\le e\le1$ and $1\le h\le\sqrt5$ with $h$ decreasing. Smoothness, spinor normalization and these bounds ensure unique continuation to every finite future time. The work law gives $d(be)/db=q\ge0$. At $b=4$ the [transfer bound](Bound.md) forces the expansion rate to exceed that of a pure redshifting contribution at the same load by more than 0.18% at full load and 0.045% at quarter load. These are differences between computed solutions.

The scale is dynamical. Calling the $xR$ part radiation-like refers to its pressure under volume variation. It includes the interaction energy and does not implement Maxwell electrodynamics. Spatial averaging is assumed. Six directions restore a discrete cubic symmetry of the source, which cannot replace checking the full Einstein constraints for a continuous spacetime. An [alternative treatment of the same constraint](Branch/README.md) lets the square root act on the full quantum system. It produces a different generator.


## 4. What a receiver is allowed to see

A site at distance $0<\ell<64$ receives the sign at step $\ell$ and receives it again at $128-\ell$. The unqueried semiclassical probabilities follow directly from the binomial distribution. [The complete local test](Read/History.md) includes the passing head, hidden phases and the effect of a first measurement on a later one. A finite pointer can have additional redundant copies. Apply the same increment to each of several local registers on the same edge, and split its rest energy equally among the registers. All the legal history matrix elements and bounds are unchanged. This makes several records readable in the chosen basis. All can be undone by the inverse motion.

Nearest-neighbor hopping does **not** enforce an exact light cone. In the semiclassical model, integrating the equation for $S$ after removing its diagonal phase gives $`|S|\le\Omega\epsilon\int x\,d\tau`$. The probability of any record at distance $\ell$ is therefore at most

```math
 \binom{128}{\ell}\left(\Omega\epsilon\int x\,d\tau\right)^{2\ell}.
```

This is the union bound on $\ell$ successes. It can be tiny yet strictly positive at arbitrarily short times. The square-root evolution is even globally coupled. No interpretation of the lattice spacing makes these theories exact local relativistic dynamics.

The stored signs are orthogonal input values. A graded pointer reading is a stipulated local operation. Its transducer, external control if any, the source of the prepared bits and unused blanks, and environmental decoherence are not derived. Neither a finite measurement cost in this construction nor long retention in expansion establishes a universal cost for an observer.
