# A fixed-duration test through one driven qubit

**Bounded Observer R583 · Conditional derivation and proposed experiment**  
[One-site model](Edge.md) · [Original transfer experiment](../Draft-R582/Transfer.md) · [Code](drive.py) · [Output](drive.txt)

The one-site [delay test](Edge.md) needs a continuous distribution of waiting times. Can the observer instead run experiments of just two fixed durations? Yes, if the port can apply a calibrated continuous rotating field. The second experiment starts directly from the resting preparation and ends with one occupation reading. No phase measurement or separate detector qubit is needed.

## 1. The physical contract

Use the qubit product preparation and fixed free generator $H$ of [Edge](Edge.md), in angular-frequency units. The initially occupied probability at each site is $q=1/3$. The hypothesis to test is ordinary three-copy passivity of this preparation for **undriven** $H$. The size and energy span are unknown. Three-copy passivity implies $[H,N]=0$ and all gaps between adjacent charge sectors are at least $2W$ where $W$ is the largest within-sector width.

Let $P$ be the tested site's occupation, $R=|1\rangle\langle0|$ there and $X=R+R^\dagger$. Choose a positive external reference frequency $\omega$. Two separate settings are required.

1. Load the tested site to one, leaving the remaining bits in the same product. Wait $2\pi/(3\omega)$ freely, then read the site. Count an **empty** result as a success.
2. Start from the unmodified reference. Apply the total generator

$$
 H+g(e^{-i\omega t}R+e^{i\omega t}R^\dagger),
 \qquad g=\frac{\omega}{64\sqrt2},
$$

for a duration $201/\omega$. Read the same site. Count an **occupied** result as a success.

The second field is circularly polarized in this model. Both quadratures matter. The calculation uses the exact time-dependent Hamiltonian and assumes it leaves the other couplings unchanged. A linearly polarized drive with discarded counter-rotating terms requires a separate approximation analysis. The observer supplies the work for the drive.

## 2. Bound at every drive duration

Write $p$ for the free success probability and $p_0=\sin^2(3\pi/16)$. If $p\ge p_0$, the survival arc of section 6 in [Edge](Edge.md) gives

$$
 W\ge\frac{2\arcsin\sqrt{p_0}}{2\pi/(3\omega)}
       =\frac{9\omega}{16}.
$$

Under the hypothesis, adjacent free energy sectors are separated by at least $9\omega/8$. Define $A=H-\omega N$. In this rotating frame the corresponding gap is at least $\Delta=\omega/8$. The same lower bound separates **any** two distinct charge sectors. The laboratory evolution is exactly $e^{-i\omega Nt}U$ where $U=e^{-it(A+gX)}$, by differentiation and $[N,R]=R$. The final rotation commutes with $P$.

**Escape probability.** Use an eigenbasis of $A,N$ with eigenvalues $a_j,N_j$ and reference weights $\lambda_j$. Since $[A+gX,U]=0$ and $`\|X\|=1`$,

$$
 \Delta^2\sum_{i,j:N_i\ne N_j}\lambda_j |U_{ij}|^2
 \le\sum_{ij}\lambda_j |a_i-a_j|^2|U_{ij}|^2
 =\mathrm{tr}(\rho[A,U]^\dagger[A,U])\le4g^2.
$$

Thus the probability $C$ of moving between charges in a hypothetical pair of total-count measurements is at most $4g^2/\Delta^2$. No measurement of total count is performed. The initial state commutes with count.

**How this limits the port reading.** The initial density in sector $k$ is $w_k I$ for a weight per vector $w_k$. Write $U_{kj}$ for the block from charge $j$ to charge $k$ in this paragraph. The change of the diagonal density block at $k$ is

$$
 \sum_{j\ne k}w_j U_{kj}U_{kj}^\dagger
 -w_k(I-U_{kk}U_{kk}^\dagger).
$$

Both terms before subtraction are positive semidefinite. The first terms have total trace $C$ over the sectors. The second terms have the same total by unitarity. Any charge-preserving effect between zero and identity therefore changes its expectation by at most $C$. Off-diagonal density blocks contribute nothing to such an effect. This argument does **not** give the same bound for a transverse reading.

Consequently the driven occupation probability satisfies, at every duration,

$$
 p_{\rm drive}\le q+\frac{4g^2}{\Delta^2}
 =\frac13+\frac1{32}=\frac{35}{96}.
$$

## 3. A two-passive alternative and numerical error guarantee

Take two sites and $H/\omega=2N-|\psi\rangle\langle\psi|-|11\rangle\langle11|$ with $\psi=(|01\rangle-|10\rangle)/\sqrt2$. The charge-zero, charge-one and charge-two energies in units of $\omega$ are $0$, $`\{1,2\}`$ and $3$. The same interval argument as in [R582](../Draft-R582/Transfer.md) shows two-copy passivity. Three charge-one vectors of energy 2 each have total energy 6 while two charge-one vectors of energy 1 and a full pair have total energy 5. The latter configuration is less likely, so three copies admit work extraction.

The free loss probability is $(2/3)\sin^2(\pi/3)=1/2$. For the driven calculation use the basis $00,\psi,(01+10)/\sqrt2,11$, abbreviating kets. In these coordinates $\rho=\mathrm{diag}(4,2,2,1)/9$ and

```math
 M=(A+gX)/\omega=\frac1{128}
 \begin{pmatrix}
 0&-1&1&0\\
 -1&0&0&1\\
 1&0&128&1\\
 0&1&1&128
 \end{pmatrix},
 \qquad
 P=\frac12\begin{pmatrix}
 0&0&0&0\\
 0&1&-1&0\\
 0&-1&1&0\\
 0&0&0&2
 \end{pmatrix}.
```

The driven success probability $\mathrm{tr}(P e^{-201iM}\rho e^{201iM})$ is 0.499959212147 to within $10^{-12}$. For a rigorous lower check, $`\|201 M/1024\|\le 201\cdot130/(128\cdot1024)<1/4`$ by the absolute row sums and symmetry. Approximate the scaled exponential by its Taylor polynomial through degree 12. The operator error $\eta$ is at most $2/(4^{13}13!)<10^{-17}$. Ten squarings amplify this to at most $1024\eta(1+\eta)^{1023}<2\times10^{-14}$ by telescoping. For an operator error $\delta$ relative to a unitary, the probability error is at most $2\delta+\delta^2$ by expansion. The [script](drive.py) uses integer matrix products and exact rational denominators for the polynomial and squaring. It verifies a lower bound of 0.4999 before reporting decimal approximations. Independent diagonalization in two bases checks the calculation.

## 4. Prespecified decision

Use independent repetitions on a fixed calibrated device. Reject the conjunction of three-copy passivity and the model assumptions only if **both** conditions hold.

* At least **62 of 155** free trials end empty.
* At least **139 of 324** driven trials end occupied.

If $p\le p_0$, the first upper tail is below 0.009852. Otherwise the second probability is at most $35/96$, giving an upper tail below 0.009864. The larger of those two bounds suffices. The two-site alternative has independent probabilities $1/2$ and at least 0.4999, so its joint power exceeds 0.99054. The [transcript](drive.txt) records rational binomial tails and 300 additional checks of the rotating-frame escape bound. These are calculations, with no experimental runs.

The fixed-duration solution has a cost. The rotating field acts throughout the delay, introducing a calibrated frequency reference into the dynamics. Finite instantaneous pulses on a fixed clock grid still have the frequency ambiguity in [Edge](Edge.md). A real drive with leakage, drift or an uncertain frame needs revised bounds. Neither experiment derives its timing resource from boundedness alone.

## 5. Extension to an unknown interior through the observed port

The same fixed-duration decision also applies to a stationary faithful product **across the tested cut alone** with $q=1/3$ and arbitrary finite hidden state, under the hypothesis of no work accessible through three pooled ports as in [Pool](Pool.md). This extension uses arbitrary joint gates for defining that work hypothesis. The two experimental settings still touch just one qubit. The label in the proof need no longer be a physical count.

Use [Repeat, section 2](Repeat.md) without invoking the emptying optimum or a zero tail. Decompose into visible blocks. In each, write $J$ for port occupation plus the hidden logarithmic label $\log x/\log r$ for hidden population $x$ and $r=1/2$. The reference is scalar at each label, the drift preserves $J$, and $[J,R]=R$. The largest energy width $W$ at a label in any block bounds the absolute frequencies of the port projector. Thus $p\ge p_0$ still implies $W\ge9\omega/16$ by [Bridge](Bridge.md). The swap argument with two other copies at a widest level gives energy separation at least $2W$ between **any** two labels in increasing order in the same block.

Replace $N$ by $J$ in the rotating frame. Nonintegral or skipped labels require care. The drive connects only labels differing by exactly one. Partition the occupied label set into maximal strings in unit steps, separately for each residue modulo one. The driven dynamics preserves these strings. Within a string each step after rotation has a gap of at least $2W-\omega\ge\omega/8$. Telescope for more distant labels. Across strings the transition entries in the escape sum vanish, regardless of energy separation. The escape estimate and the scalar density argument therefore hold in every block, and averaging over blocks leaves the bound unchanged. Silent multiplicities cancel throughout. The power calculation uses the same two-site example.
