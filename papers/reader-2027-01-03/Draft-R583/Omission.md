# What can remain hidden if every laboratory misses one qubit?

**Daniel John Murray · Bounded Observer R583 · Written argument for review**  
[Supporting Lean statements](Omission.lean) · [Axiom log](Omission-log.txt) · [Checks](omission.py) · [Transcript](omission.txt) · [Thermodynamic consequence](Walls.md)

Give a team all the apparatus it wants on every site except one. Repeat on fresh preparations, changing which site is missing. Even with unlimited time records, could every such experiment give exactly the same answer in two different states of the same connected system?

For a finite set of coupled qubits there is an exact answer. **An ambiguity survives all these experiments precisely when each qubit has a conserved local axis.** In those axes the only invisible entries connect a bit string to its full complement. For stationary preparations the energies of the two strings must also agree. This permits a hidden difference between states that agree on every local equilibrium test. [The next paper](Walls.md) calculates the work that can be released when observations are combined.

## 1. Which comparisons count?

Take $n\ge2$ finite qubits, a specified tensor division and the **same** time-independent Hamiltonian $H$ in both alternatives. Assume every site participates in an interaction. At site $j$ this excludes $H=H_j\otimes I+I\otimes K$ in the split into that qubit and the others. The assumption includes connected two-body networks and allows more general interactions. Set $\hbar=1$.

On a run omitting qubit $j$, the team controls the full matrix algebra $\mathcal L_j=I_j\otimes M_{2^{n-1}}$. It can keep ancillary records independent of the preparation and compare histories coherently. No operation on the omitted qubit, no access to a purification of the state and no initial record correlated with it are supplied. The **same qubit** stays outside that run. Different runs may omit different qubits. All times and controls being compared are identical for the two preparations. A protocol that reaches all sites in succession on the same specimen is a stronger experiment.

The exact record algebra for this split is

```math
 \mathcal A_j=\mathrm{alg}^*\{e^{itH} X e^{-itH}:X\in\mathcal L_j,\ t\in\mathbb R\}.
```

To see why, write any circuit in the interaction picture. All its system coefficients are products and sums of these translates, and any final free evolution cancels from probabilities. This covers intermediate readouts and conditioning by storing their outcomes. Conversely a reference arm with no insertions and a second arm with a sequence of local unitaries give the complex expectation of their time-ordered product by two measurements of the path qubit. Local unitaries linearly span the local matrix algebra. For each word length the product expectations are real analytic in the insertion times. An ordered open simplex determines the function on all real time tuples. Equivalently the span of ordered words on any open window equals the unrestricted span, since a linear functional vanishing on the former vanishes on the latter by analyticity. Equality on that whole window is an exact-data premise. Neither continuation from noisy samples nor arbitrary coherent control is free.

Thus states $\rho,\sigma$ are indistinguishable on split $j$ exactly when $\mathrm{tr}((\rho-\sigma)M)=0$ for all $M\in\mathcal A_j$. This also implies equality for joint tests on independent copies that each omit a fixed site throughout the test. Expand in products of their respective algebras. The premise is much stronger than knowing all initial reduced density matrices.

## 2. The single missing qubit

Because the observed matrix units are available, $\mathcal A_j=\mathcal D_j\otimes M_{2^{n-1}}$ for a unital star algebra $\mathcal D_j\subset M_2$. Indeed multiplying a matrix on either side by observed matrix units isolates any hidden two-by-two coefficient and places it at any chosen matrix entry on the observed side.

There are three possibilities for $\mathcal D_j$.

* **Scalars.** The observed algebra is invariant under commutation with $H$. Write $H=I\otimes B_0+\sum_{a=1}^3 \sigma_a\otimes B_a$ in Pauli matrices on the missing site. Invariance implies each $B_a$ with $a>0$ commutes with every observed matrix. Hence these coefficients are scalar and this site does not interact. Excluded here.
* **One axis.** A nonscalar Hermitian element has two distinct eigenvalues. Its two spectral projections belong to the algebra. In this eigenbasis any off-diagonal entry, compressed by the projections and rescaled, gives a matrix unit. Its adjoint gives the other. Thus any proper nonscalar algebra is exactly the diagonal algebra in some basis. [Lean checks this matrix-unit argument](Omission.lean).
* **Full matrices.** The state is identifiable from this one split alone.

In the middle case the central projection onto one axis value is fixed by the dynamics. Indeed the algebra is invariant under time translation and its two minimal central projections cannot be continuously permuted. Hence $[H,Z_j]=0$ for the local axis $Z_j$ in this basis. Conversely such an axis makes the history algebra commute with $Z_j$. The noninteraction case has already been excluded, so this gives exactly the middle case.

**A finite algebra check.** Subtract scalar parts from the $B_a$. Their number of independent directions is the interaction rank at this cut. First derivatives $i[H,I\otimes M]$ and compression by observed matrix units yield all corresponding hidden Pauli directions. A linear combination would vanish for every $M$ only if its observed coefficient were a scalar. Rank at least two therefore gives full matrices. At rank one write the interaction as $Z\otimes B$ and keep a local field $h\otimes I$. If $[h,Z]\ne0$, commuting $Z\otimes I$ with $H$ gives a second axis. This can be done in the algebra of first and second derivatives by differentiating the expression for $Z\otimes I$ built from observed matrix units and first derivatives. Otherwise the axis is conserved. This concerns exact derivatives or a supplied Hamiltonian. Small departures can be hard to detect.

## 3. All omissions together

If even one split yields full matrices, no two different density matrices can agree on every split. Otherwise every site has a conserved local axis. These axes act on distinct factors and therefore give a single product basis of strings $s$. The Hamiltonian is diagonal in that basis. All its interactions can be written as functions of commuting bits.

For each $j$ the accessible matrices include **every** matrix unit $|s\rangle\langle t|$ with $s_j=t_j$, and no entries with $s_j\ne t_j$. The simultaneous null space on Hermitian differences $D=\rho-\sigma$ is exactly

$$
 D_{st}=0\quad\text{unless } t=\bar s,
 \qquad \bar s_j=1-s_j\quad\text{for every } j.
$$

It has real dimension $2^n$, two real parameters for each unordered complement pair. Nonzero examples exist by perturbing the maximally mixed state by a sufficiently small such Hermitian matrix. For **stationary** states the dimension is twice the number of unordered pairs satisfying $E_s=E_{\bar s}$, by $[H,D]=0$. A generic longitudinal field can remove these degeneracies without making the full state measurable outside the stationary class. [The support and stationarity steps](Omission.lean) are machine checked.

For a diagonal Gibbs reference $\tau$, all indistinguishable states consist of pair blocks with diagonal entries $\tau_s,\tau_{\bar s}$ and off-diagonal $z_s$ of modulus at most $\sqrt{\tau_s\tau_{\bar s}}$. This is the two-by-two positivity condition. For stationary alternatives set $z_s=0$ when the energies differ. Pinching one bit recovers $\tau$, so $S(\tau)-S(\rho)\le\log 2$. Indeed pinching is the equal mixture of $\rho$ and $Z_j\rho Z_j$, and the entropy increase of a mixture is at most its label entropy. Thus the hidden entropy is at most **one bit**, independently of the system size. Many complement pairs can carry that same total uncertainty. The bound need not control hidden energy on a different, enlarged system.

## 4. Opening a missing axis in a calibrated experiment

Take the open chain $H_0=-J\sum_{i=1}^{n-1} Z_i Z_{i+1}$ with $J>0$, its Gibbs state $\tau$, and $\rho_c=\tau(I+c X_1\cdots X_n)$ with $`0<c<1`$. Both are stationary under $H_0$ and indistinguishable on all proper splits. Now change the common drift during readout to

$$
 H_\epsilon=H_0+\epsilon Y_1 .
$$

The team still cannot control site 1. The changed field is part of an **additional calibrated physical intervention**. Under this new drift, how much can any such team see in time $T$?

On a single specimen, let $C(T)$ be the supremum of the absolute difference in expectation of a final score bounded between −1 and 1, allowing arbitrary controls on the remaining spins and fresh ancillas, and counting all outcomes. With $\Omega=\sqrt{J^2+\epsilon^2}$,

```math
 \frac{2cJ|\epsilon|}{\Omega^2}\sin^2(\Omega T)
 \ \le\ C(T)\ \le\
 \min\left\{c,\ 4cJ\int_0^T|\sin(\epsilon s)|\,ds\right\}
 \ \le\ \min\{c,2cJ|\epsilon|T^2\}.
```

In particular the small-time coefficient is exact. When $|\epsilon|=J$ a single free wait of $\pi/(2\sqrt2 J)$ attains the full accessible contrast $c$. The contrast convention gives optimal binary guessing probability $1/2+C(T)/4$ at equal priors.

**Lower bound.** Read $Y_2 X_3\cdots X_n$. The terms on bonds wholly in the observed region commute with this product and with the first-bond Hamiltonian $K=-JZ_1Z_2+\epsilon Y_1$. Since $K^2=\Omega^2 I$, expand the evolution as $\cos(\Omega T)I-iK\sin(\Omega T)/\Omega$. In $K O K$, the two cross terms sum to $2J\epsilon X_1\cdots X_n$. All terms with identity or $Z_1$ on the first spin have zero contrast. The remaining parity has contrast $c$, proving the expression including its sign before taking absolute values.

**Upper bound for every protocol.** The initial trace norm of the difference is $c$ because $\rho_c-\tau=c\tau X_1\cdots X_n$. Move to the rotating frame of the missing spin. The final hidden rotation changes no observed probabilities. The only difference from the invisible experiment is a rotation of $Z_1$ in the interaction, of operator norm difference $2J|\sin(\epsilon s)|$ for the Hamiltonians. Dilate the observed controls to common unitaries with records, or telescope the differences over successive waiting intervals. Duhamel's inequality bounds the difference of the two total propagators by the integrated Hamiltonian difference. Their conjugations of the initial difference cost at most twice this norm times $c$. Under the original drift the contrast is zero. Trace norm contraction also bounds the real contrast by $c$. This proves both ceilings without a control complexity bound. Conditional processing of rare successes alone is outside the score convention.

The [calculation](omission.txt) checks 140 coherent history pairs, four small algebra classes and 100 transverse contrasts. All use model data.

## Context

The relation of control to accessible subalgebras has substantial background in [Kato, Owari and Maruyama](https://arxiv.org/abs/1803.11128). The pure-state marginal ambiguity of generalized GHZ states was studied by [Walck and Lyons](https://arxiv.org/abs/0808.0859). Here the comparisons include full time histories on every fixed omission, mixed states and a specified common drift. No priority claim is made. The theorem classifies one precise source of ambiguity. It presupposes finite qubits and a laboratory cut. It does not choose the world partition or its dynamics from positivity alone.
