# When a returning binary record forces a conserved quantity

**Daniel John Murray · R501 · Written proof for review**

[One detector](Forward.md) · [Between ticks](Intervals.md) · [Synthetic checks](motion.py) · [Results](motion.txt)

A tick sends one sign through three independent directions at each of several sites. Can that very tick carry a signal between sites? A whole interval of local returns would forbid it. A single return can hide perfect transfer between readings. Under a second, testable condition on short waits, **each family of sites turning through the same angle has a conserved occupation number at every instant**. That is a continuous symmetry obtained from a discrete return. Neither a spatial lattice nor a prior direction in space enters.

## 1. From raw signs to potential interactions

Use a finite full matrix algebra. At site $i$ let the three orthonormal Hermitian signs recovered from the [calibration test](Forward.md) be $\Gamma_{ia}$, so $`\{\Gamma_{ia},\Gamma_{ib}\}=2\delta_{ab} I`$. Require different sites to commute. This is checkable using zero tracial squared commutator norms on the raw generators. The groups of probes offered as sites and access to their products are inputs.

With cyclic indices $(a,b,c)$ put

$$
\chi_i=-\mathrm i\Gamma_{i1}\Gamma_{i2}\Gamma_{i3},\qquad
E_{ia}=-\mathrm i\Gamma_{ib}\Gamma_{ic}=\chi_i\Gamma_{ia}.
$$

Each $\chi_i$ is a Hermitian involution commuting with all the raw signs. The $E_{ia}$ obey the Pauli relations including $E_{i1}E_{i2}=\mathrm i E_{i3}$. Every site therefore supplies a unital copy of $M_2$. Their commuting product represents $M_{2^n}$ faithfully, since this matrix algebra is simple, hence is a tensor factor with multiplicity by the matrix units. Every $\chi_i$ lies in the multiplicity algebra. Opposite handed sectors may coexist. No identification of the raw signs themselves with pure qubit factors was needed.

Write $\mathcal P_i$ for the distinct Pauli words built out of $E$ on one or two sites and acting nontrivially at $i$. For each word set

$$
F_{iP,a}=\mathrm i[P,\Gamma_{ia}].
$$

Every nonzero entry is twice a signed involution, a raw sign at $i$ possibly times one even sign at another site. The lists $F_{iP}$ are linearly independent. In the normalized trace inner product their Gram matrix is $8I$ since a word has two nonzero commutators, and distinct words give orthogonal nonzero entries at a fixed $a$.

## 2. The record test

Assume one finite time-homogeneous quantum Markov evolution on observables,

```math
\Phi_t=e^{tL},\qquad L(X)=\mathrm i[H,X]+\sum_k\left(J_k^\dagger XJ_k-\tfrac12\{J_k^\dagger J_k,X\}\right).
```

There is no assumed interaction order, reversibility, trace stationarity or bound on the size of the spectator. At each site each trial starts in the same faithful state $\rho_i$, possibly unknown and different for different sites. For that site's table the positive waiting time $t=t_i(s)$ must be repeatable across settings and tend to zero. No derivative, numerical calibration or common rate for the knobs $s$ is needed. The common physical generator is an assumption.

Measure signed correlations

```math
C_i(A,B;t)=\tfrac12\rho_i\big(\{A,\Phi_t(B)\}\big).
```

For two signs this is the mean product of a sharp Lüders read of $A$ followed by a read of $B$ after the wait. Extend by linearity. An even word or a cross-site product must be available as a sharp sign, or its correlation must be accessible equivalently. Sequential measurements of the individual factors need not implement that measurement. Having identified the directions algebraically does not supply the operations.

Suppress the index $i$ inside sums. Form the static positive definite matrix $G_{PQ}=\sum_a C_i(F_{P,a},F_{Q,a};0)$ and

$$
d_i^2=\sum_a2(1-C_i(\Gamma_a,\Gamma_a;t)),\qquad
b_{iP}=\lim_{t_i(s)\to0^+}
\frac{\sum_a[C_i(F_{P,a},\Gamma_a;t)-C_i(F_{P,a},\Gamma_a;0)]}{d_i}.
$$

At a moving site put $u_i=G^{-1}b_i$ and $p_i=b_i^\top G^{-1} b_i$. If $d_i$ vanishes along positive waits approaching zero, mark the site **still**, set all its reported coefficients to zero and omit the quotient. An isolated finite return does not suffice for this convention.

**Theorem.** Every moving site has $0\le p_i\le1$. Equality $p_i=1$ at all moving sites, with the stated convention at still sites, is equivalent to

```math
H=H_{\rm vis}+K,\qquad H_{\rm vis}=\sum_{1\le|\mathrm{supp}\,P|\le2}h_P P,
\qquad [K,\Gamma_{ia}]=[J_k,\Gamma_{ia}]=0\quad\text{for all }i,a,k.
```

The visible evolution on the entire raw algebra is consequently unitary for all times. When there is motion, the data give $u_{iP}=h_P/c_i$ with one positive scale $c_i$ per moving site before matching shared coefficients. No terms touch a still site. In the tracial case $G=8I$ and the normalized local coefficient list $`\sqrt8\,u_i`$ has Euclidean norm one at saturation. This norm is a consequence of the measured matrix inner product.

**Proof.** Write $B=\Gamma_{ia}$. The product identity

$$
L(XY)-L(X)Y-XL(Y)=\sum_k[J_k^\dagger,X][Y,J_k]
$$

applied to $B^2=I$ gives

```math
-\{B,L(B)\}=\sum_k[J_k,B]^\dagger[J_k,B].
```

Hence the linear coefficient of $d_i^2$ is a sum of positive terms. If it is positive then $d_i$ is of order $\sqrt t$ while every numerator is $O(t)$, so $p_i=0$. Otherwise faithfulness implies each jump commutes with each sign at the site. Then $D_a=L(B)=\mathrm i[H,B]$ and $`\{B,D_a\}=0`$. Apply $L$ to that last identity. The product defects vanish because one factor is $B$, giving $`\{B,L^2(B)\}=-2D_a^2`$. Therefore

$$
d_i^2=t^2 c_i^2+O(t^3),\qquad c_i^2=\sum_a\rho_i(D_a^2).
$$

If $c_i=0$ then $L(B)=0$ for every sign at the site and the site stays fixed forever. These alternatives also prove the still-site rule and positivity for all sufficiently short waits at any moving site.

Otherwise $b_i$ is the list of inner products of $D/c_i$ with $F_{iP}$ in the real list inner product $`\sum_a\rho_i(\{X_a,Y_a\}/2)`$. This is positive definite by faithfulness. Thus $p_i$ is the squared length of an orthogonal projection of a unit vector. Equality says $D=\sum_P c_i u_{iP}F_{iP}$. Equivalently $H-\sum_{P\in\mathcal P_i} c_i u_{iP}P$ commutes with that site's signs. This difference also commutes with its even factor, so its normalized trace coefficient at every $P\in\mathcal P_i$ vanishes. Hence $c_i u_{iP}=\tau(HP)=h_P$, independently of the end used to read a pair. The same coefficients vanish at still sites. Subtracting all these words once leaves $K$ commuting with every raw sign. The jumps and $K$ commute with the whole raw algebra and $H_{\rm vis}$ belongs to it. The converse follows by the same projection. $\square$

For each nonzero pair, align the order of its two Pauli axes in the two tables. Its reported coefficient matrices satisfy $c_i u_{i,ij}=c_j u_{j,ij}$. The ratio $c_j/c_i$ is their positive proportionality factor, even at rank one. Along a spanning tree this fixes all scales up to one positive multiplier on each connected component. All cycle products must be one. Conversely these conditions and zero agreement on absent edges glue normalized tables to a visible generator reproducing their normalized leading records for the specified states. Multiplying each component independently by a positive factor and rescaling its local waiting times inversely preserves those records. There is no way to obtain absolute energy from them alone.

The test uses an exact limit. With no lower bound on a jump rate, finite waits can mistake very weak dissipation for coherent motion. Without faithfulness a jump acting only on an unoccupied invariant block can escape. Without time homogeneity a perturbation switched on after the sampled interval can escape. The test alone neither establishes the Markov model nor supplies the calibration controls.

## 3. If the same motion supplies the calibration tick

Now suppose saturation holds. If the calibration is a separate operation, nothing in Section 2 imposes a return symmetry on the drift. Instead suppose **one and the same physical duration** $\Delta>0$ of that drift gives the calibration tick at every site. Require it to map each raw three-space to itself, with a cyclic orbit of a single sign spanning the space. This is stronger than checking just three samples without closure. Still sites are then excluded.

The visible tick $U=e^{\mathrm i\Delta H_{\rm vis}}$ commutes with every $\chi_i$. Its conjugation therefore acts on each even triple by the same matrix as on its raw triple. The Pauli product fixes orientation, so these are rotations. Their angles satisfy $0<\theta_i<\pi$ since angle zero or $\pi$ permits at most a two-dimensional cyclic orbit. In local axes $X_i,Y_i,Z_i$ choose $S_i^+=(X_i+\mathrm iY_i)/2$ with $U S_i^+ U^\dagger=e^{\mathrm i\theta_i}S_i^+$ and set $S_i^-=(S_i^+)^\dagger$. Then $U$ equals $\prod_i e^{\mathrm i\theta_i Z_i/2}$ up to a scalar because they agree on all even factors.

**Conservation theorem.** Up to an additive scalar, the only possible visible generator is of the form

```math
H_{\rm vis}=\sum_i a_iZ_i+\sum_{i<j}b_{ij} Z_i Z_j+
\sum_{\substack{i<j\\\theta_i=\theta_j}}\left(g_{ij}S_i^+S_j^-+\overline{g_{ij}}S_i^-S_j^+\right).
```

Indeed $H_{\rm vis}$ commutes with its exponential. Expand it in the basis of products of $I,Z,S^+,S^-$. Single raising terms have a nontrivial tick phase, two raising terms have angle strictly between zero and $2\pi$, and a raising and lowering pair is invariant only when the angles agree. The same exclusions apply to their adjoints. Consequently

$$
N_\theta=\sum_{i:\theta_i=\theta}(I+Z_i)/2,\qquad [H_{\rm vis},N_\theta]=0
$$

for every distinct angle, at **all** times. These are occupations of the recovered two-level systems. They do not identify a particle species.

The form alone is necessary. A complete additional check is spectral. In each joint occupation sector $\mathbf m$, every energy $E$ must satisfy

$$
\Delta(E-E_0)\ \in\ \sum_\theta m_\theta\theta+2\pi\mathbb Z,
$$

where $E_0$ is the energy with all $Z_i=-1$. This condition is sufficient as well by diagonalizing in each sector. In the sector of a single excitation of angle $\theta$, the hopping matrix has off-diagonals $g_{ij}$ in the indicated order and diagonal energies relative to $E_0$ equal to $2a_i-2\sum_{j\ne i} b_{ij}$ with symmetric $b$. Actual hopping requires two energies at least $2\pi/\Delta$ apart in that sector. If all angles are distinct, only the diagonal terms remain. Taking the mixed difference of the spectral condition over the four signs of a pair yields $4\Delta b_{ij}\in2\pi\mathbb Z$.

**When interactions are impossible.** If the same local spaces are invariant for all sufficiently short waits, differentiating gives $\mathrm i[H_{\rm vis},\Gamma_{ia}]$ in the local raw space. Each nonzero edge creates a component outside that space for some $a$ by the independence in Section 1, hence all edges vanish. Two common return durations of irrational ratio also suffice by density, continuity and invertibility on the recovered algebra. When the calibration condition holds throughout the motion, an interacting drift needs a separate calibration operation or an interval in which the interactions are suspended.

**A finite tick can conceal transfer.** Choose $\Delta=1$, two sites and

$$
H=\tfrac\pi3(Z_1+Z_2)+2\pi(S_1^+S_2^-+S_1^-S_2^+).
$$

The terms commute. The second has identity exponential at the tick, yet transfers an excitation perfectly at time $1/4$. The first term rotates each site by $2\pi/3$ at the tick. The orbit of $(\sqrt2 X_i+Z_i)/\sqrt3$ gives three orthogonal signs. Integer-tick records alone cannot detect the transfer.

**Why test the interaction order?** For three sites start with $H_0=\pi(Z_1+Z_2+Z_3)/3$. On the all-up and all-down block replace its diagonal entries $\pi,-\pi$ by $\pi$ times the off-diagonal swap. The exponential on this block is still $-I$ at time one. All calibration records at integer ticks are unchanged. The modified generator fails to conserve total occupation because it flips all three signs at once. The ordinary three-site term is excluded by the short-wait test, not by the discrete orbit.

## 4. Relation to earlier work

R376 Sharing uses the Lindblad product defect. R402 Paths recovered clock ratios and contact distances with trusted parts and intermediate rotations. R427 Drift projected calibrated signed slopes and used return curvature to test an offered span. R431 Universal economized measurements for a proposed pair Hamiltonian on trusted qubit sites. R462 Bell tested candidate motion against semigroups using a stationary state and a known random wait law. Here the even factors arise from raw sign spaces, and signed short-wait records with independently uncalibrated delays and nonstationary resets can test pair dynamics against a general finite Lindblad alternative. More correlations are required than for the targeted R431 test. The same-tick result then asks a different question about continuous conservation. These are conditional statements and synthetic examples. No claim of external priority or empirical verification is made.

Run `python motion.py` with NumPy. The accompanying `motion.txt` gives one deterministic numerical check. The script approximates the limiting score by finite waits and checks the exact tick examples to floating-point precision.
