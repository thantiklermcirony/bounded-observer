[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Matter/Electric.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# How many colours can a position record reveal?

[Candidate tables](../Collective/Rival.md) · [Single-source electric model](../Reference/Record.md) · [Two-use device](../Internal-Paths/Channel.md) · [Calculation](../../collection/Inside-Matter/electric.py) · [Results](../../collection/Inside-Matter/electric.txt)

Send the moving members of two neutral pairs together round a loop. Read only how far the pair travelled. The electric field they create pushes back on their motion. That response can reveal the size of the colour representation, even with unknown electric couplings and a clock whose phase was lost.

In the model below there are **three ways to infer the same integer**. Two rely on the proportions of different kinds of electric flux. The third uses ratios of their energy gaps. With the four-link design in section 5, a binary reading at the starting station can separate the specified two- and three-colour alternatives with worst-case error below 5% in 400 trials under a stated lower bound on the gap.

This is an inverse result for a specified model. A different preparation can fake the integer. A pair of individually hopping sources with a strong attraction approximates the ideal joint hops on finite time intervals.

## 1. A reversible walk on a loop

Take a cycle of $L$ distinct links, mark a start and give the returning port its own label. The position $j=0,\ldots,L$ records progress along the cycle. The initial and final modes are at the same vertex, with no direct hop between them. Each forward step crosses one link, and its adjoint crosses back. When $L=2$ use two parallel links. This is an engineered programme of hops on a graph. No distance between points in an ambient space enters.

Use $SU(n)$ or the [earlier](../Collective/Rival.md) group $S(U(n)\times U(2))$ with $n\ge 2$. Let $A$ be the defining colour representation or its dual, with a trivial weak factor and continuous central charge $q$. For the earlier three-colour and two-colour tables $q=2,1$ respectively. Put $\hbar=1$. Use independent Haar link spaces with initial constant wavefunction, the ground state of the pure electric term. Take that term to be the sum over links of the colour quadratic Casimir times $\alpha>0$ and the squared central generator times $\gamma\ge 0$. Omit the second term for $SU(n)$. Only colour and central flux are excited. These are inputs of a Hamiltonian lattice model, with background in [Kogut and Susskind](https://doi.org/10.1103/PhysRevD.11.395) and [the group-valued link construction](https://doi.org/10.1088/1367-2630/16/10/103015).

Make two independent local singlets, each a moving source contracted with its own stationary conjugate at the root. Use distinct source labels, so exchange statistics do not project the moving pair onto just one sector. The moving representations are either $A,A$ or $A,\bar A$. Their joint colour state after ignoring the stationary partners is $I/n^2$. No preparation of a chosen colour vector is required. The supply of the two singlets and of separately mobile labels is an assumption. [The source analysis](Source.md) gives the representation content for $n=2,3$. A spectator multiplicity does not change this experiment when every copy has the same transport, energy and hopping and the apparatus traces over the spectator. Indeed on $A\otimes I_d$ the two-source projectors act on the two colour factors tensored with $I_{d^2}$. Their traces and the total dimension acquire the same factor $d^2$.

For the first construction, the moving members hop together. Write $R=A\otimes A$ or $A\otimes\bar A$, and let $g_\ell$ be the connection matrix on link $\ell$. The hopping term is

$$
-\sum_{j=0}^{L-1} J_j
\left(|j+1\rangle\langle j|\otimes R(g_{j+1})+\mathrm{h.c.}\right),
\qquad J_j=J\sqrt{(j+1)(L-j)},\quad J>0.
$$

The matrices act by multiplication on the link wavefunction and on the moving indices. Under independent vertex gauge transformations the link factors at each intermediate vertex cancel. At the endpoint the remaining transformation acts on the moving indices, and at the root on their stationary partners. Thus the transported wavefunctions obey the local gauge constraint. A position reading is gauge invariant.

### The field made by the reader

In either two-source representation decompose the moving colours into sectors with projectors $P_s$. In matrix notation for the two moving indices and their two stationary partners the normalized state for sector $s$ at step $j$ is

```math
\frac{R(g_j\cdots g_1)P_s}{\sqrt{\mathrm{tr}\, P_s}}
```

with the ordinary matrix trace inner product integrated over links. The empty product is identity. These states are orthonormal including their position labels. The step maps each sector to the next position in the same sector. The electric Laplacian on each used link acts by its sector Casimir and gives zero on unused links. Each used link occurs once even at the terminal. A backstep cancels its most recent link. The resulting invariant subspace is exact, despite the unrestricted link Hilbert space.

Let $g_s$ denote electric energy **per occupied link**. The weight $`w_s=\mathrm{tr}\, P_s/n^2`$ comes from the initial singlets. Coherence between sectors is allowed since the position effects do not couple them.

| Moving pair | Sector | $w_s$ | $g_s$ |
|---|---|---:|---:|
| $A,A$ | Symmetric $+$ | $(n+1)/(2n)$ | $\alpha(n+1-2/n)+4\gamma q^2$ |
| $A,A$ | Antisymmetric $-$ | $(n-1)/(2n)$ | $\alpha(n-1-2/n)+4\gamma q^2$ |
| $A,\bar A$ | Singlet $0$ | $1/n^2$ | $0$ |
| $A,\bar A$ | Adjoint $a$ | $1-1/n^2$ | $n\alpha$ |

For the proof normalize generators by $\mathrm{tr}(T_bT_c)=\delta_{bc}/2$. The completeness identity $\sum_b T_b\otimes T_b=(\mathrm{Swap}-I/n)/2$ follows by adjoining $I/\sqrt{2n}$ to the basis, as in [Haber, equations 5–6](https://arxiv.org/pdf/1912.13302#page=2). The joint Casimir is twice $(n^2-1)/(2n)$ plus the cross term $\mathrm{Swap}-I/n$, with eigenvalues shown above before adding the centre. For the conjugate second source the cross term is $I/n-nP_0$ by partial transpose and sign reversal. Therefore the total colour term is $n(I-P_0)$. The continuous charges add before squaring. In particular the two equal charges deposit $4\gamma q^2$ per link.

## 2. Three formulas for the size

In sector $s$ the Hamiltonian is the ordinary real hopping chain above with diagonal potential $j g_s$. This reduces the field backreaction to a slope. During motion the electric energy increases by $g_s\mathbb E[j\mid s]$ at the expense of the hopping energy in expectation. The total is conserved. A constant energy shift can make the full Hamiltonian nonnegative without changing the motion.

The square-root hopping is the [engineered spin chain of Christandl et al.](https://arxiv.org/abs/quant-ph/0309131). In the symmetric basis of $L$ bits with $j$ ones, the sum of $L$ copies of the matrix with rows $(0,-J)$ and $(-J,g_s)$ has exactly these entries. Starting at zero, each bit evolves independently in this representation. Thus

$$
j\mid s,t\ \sim\ \mathrm{Binomial}(L,r_s(t)),\qquad
r_s(t)=z_s\sin^2(\Omega_s t/2),\quad
z_s=\frac{4J^2}{4J^2+g_s^2},\quad
\Omega_s=\sqrt{4J^2+g_s^2}.
$$

The bits are a mathematical representation. The apparatus need only report $j$.

For a uniformly sampled time over an increasingly long window put

$$
m_k=\frac{\mathbb E[\binom jk]}{\binom Lk c_k},\qquad
c_k=4^{-k}\binom{2k}{k},\qquad k=0,\ldots,L.
$$

The $`k`$th binomial factorial moment conditional on a sector and time gives $r_s^k$ after division by $\binom Lk$. The average of $\sin^{2k}$ over a period is $c_k$. Hence $m_k=\sum_s w_s z_s^k$. This uses a long-time ensemble or the energy-dephased state of this launch. Thermal occupation of the whole lattice would require a different proof. In repeated experiments with one common fixed time, even an unknown one, omit $c_k$ and use $r_s(t)$ in place of $z_s$ for the first formula below. Uncontrolled clock jitter need not obey either law.

**First reading, two equal charges.** Let $V=m_2-m_1^2$ and $K=m_3-3m_1m_2+2m_1^3$. For two locations differing by $\delta$, $V=w_+w_-\delta^2$ and $K^2=(w_+w_-)^2(w_+-w_-)^2\delta^6$. This is the two-component moment method for [binomial mixtures](https://doi.org/10.1080/01621459.1964.10482176). When $V>0$ the first three moments give

$$
\boxed{\frac{K^2}{K^2+4V^3}=(w_+-w_-)^2=\frac1{n^2}.}
$$

The slopes differ for $\alpha>0$ in the dephased experiment. At a common fixed time the two responses can coincide. In that event the observer must abstain.

**Second reading, conjugate charges.** In the dephased experiment $z_0=1$ exactly and $z_a<1$. Eliminating $z_a$ gives, from only two moments,

$$
\boxed{\frac{m_2-m_1^2}{1-2m_1+m_2}=w_0=\frac1{n^2}.}
$$

**Third reading, the energy gaps.** Fit the two locations in each dephased experiment by the roots of $u^2-Su+P=0$, where $S=(m_3-m_1m_2)/V$ and $P=S m_1-m_2$. This follows by averaging the quadratic at orders zero and one. Check higher moments against $m_{k+2}=S m_{k+1}-P m_k$ before interpreting the model. Convert a root to the dimensionless slope $b_s=\sqrt{z_s^{-1}-1}=g_s/(2J)$. The larger slope of equal charges is $b_+$. With the same $J$ and couplings in both experiments,

$$
\boxed{\frac{2b_a}{b_+-b_-}=n.}
$$

The central cost cancels. Now $\alpha/J=b_+-b_-$ and $4\gamma q^2/J=2b_--(\alpha/J)(n-1-2/n)$. Only the product $\gamma q^2$ in hopping units follows without a separate charge calibration. These are distinct algebraic constraints, with correlated errors if evaluated on the same data. A single ratio cannot identify all underlying physics.

## 3. What can fool the reader?

**Two links are insufficient for the first reading.** Fix $J=1/2$. Use $\mu=1/2,\ \sigma=1/8,\ p=(n+1)/(2n)$ and choose $z_+=\mu-\sigma\sqrt{(1-p)/p}$ and $z_-=\mu+\sigma\sqrt{p/(1-p)}$. Their mean and variance agree at both sizes. Solving for the couplings gives positive values in both models.

| $n$ | $q$ | $\alpha$ | $\gamma$ | Dephased probability at the end for three links |
|---:|---:|---:|---:|---:|
| 2 | 1 | 0.263715683 | 0.157253983 | 0.04709149 |
| 3 | 2 | 0.252262912 | 0.022170622 | 0.04681830 |

The entire two-link position law in **both** cases is $(307,154,51)/512$. Three links separate the ideal moments. The tiny probability difference illustrates why a mathematically sufficient observation can be statistically expensive.

**Changing the preparation.** An invariant joint input can choose different weights of $P_0$ and $I-P_0$ by entangling the two singlet pairs differently. Impose weight $1/4$ on $P_0$ in either size, use $\alpha=4/n$ and the same $J$. Both then have identical opposing-charge position laws for all lengths and times. The second formula returns two even for three colours. The first and third readings provide additional checks when available. Magnetic terms, screening, uncontrolled source phases, extra link charges, sector-dependent hoppings or nonuniform slopes can change the reduction. Small $V$ or small denominators make the estimates ill-conditioned.

## 4. Can the two sources move by ordinary separate hops?

Yes in a controlled limit with an added local attraction and a compensating potential. Index the two distinct sources by positions $i,j$ on the same labelled route. Their link products act on separate colour factors. Where paths overlap each link sees the joint representation. Elsewhere it sees one fundamental or dual. With $g_1=\alpha(n^2-1)/(2n)+\gamma q^2$, the exact sector energy is

$$
g_s\min(i,j)+g_1|i-j|.
$$

This follows from the same transported basis, with the two products ending at their respective positions. The common prefix carries the projector $P_s$ at its input. A simultaneous hop has not been assumed in this space.

Write $P$ for the projection onto $i=j$ and $Q=I-P$. Add binding energy $\Delta Q$ (an on-site attraction up to a constant), and add $J_{j-1}+J_j$ at coincidence $j$ with missing boundary terms zero. Let $W$ be the resulting diagonal including electric energy but excluding $\Delta Q$. Let $V$ here denote separate nearest-neighbour hops with matrix element $-\sqrt{J_j/2}$ for either source across bond $j$, in the transported basis. The physical single-source hops still carry the corresponding one-link representation matrices. Set

```math
H_\Delta=\Delta Q+\sqrt{\Delta}\,V+W.
```

The exact reduced operator on the diagonal at leading order is $`H_* = PWP-PVQVP`$. There are two orders of hopping to the next coincidence, giving $-J_j$. Two orders of going out and back across each adjacent bond supply the negative diagonal shift which cancels the added positive term. The remaining potential is precisely $jg_s$.

For a finite-time justification let $\tau=\Delta^{-1/2}$, $B=P-\tau QVP+\tau^2 QVQVP$, $`v=\|V\|`$, $`w=\|W\|`$, $`h=\|H_*\|`$. Using $PVP=0$ and $QWP=0$, multiplication cancels the terms of order $\tau^{-1}$ and $\tau^0$ in $`H_\Delta B-BH_*`$. Its norm is at most

$$
D=\tau[v^3+v(w+h)]+\tau^2v^2(w+h).
$$

Integrating the intertwining error between the two unitary groups then gives

```math
\|e^{-itH_\Delta}P-P e^{-itH_*}\|
\le 2(\tau v+\tau^2v^2)+|t|D.
```

This bound controls each probability difference on a normalized bound input, since pure-state trace distance is bounded by vector distance. It is uniform over fixed finite times at fixed $L$. The limit requires growing local couplings and a designed counterterm. Taking the infinite-time average first is unjustified.

In the [explicit two-position calculation](../../collection/Inside-Matter/electric.txt) with $L=4,\ J=\alpha=1,\ \gamma=1/20,\ t=1.43$ the largest total variation distance across the four examples falls from about 0.0855 at binding 100 to below 0.001 at 10,000. Separated outcomes are included in the error. These illustrative parameters differ from the finite decision guarantee below.

## 5. A finite observation with only a return lamp

Use the ideal paired hops with **opposing charges** and $L=4$. Prepare independent copies and sample their ages independently and uniformly on $[0,T]$. Count only whether the pair occupies the terminal mode. Assume $\alpha/J\ge2$ and $JT\ge200$. The centre costs nothing on this route. There is no requirement to hit a particular oscillation phase.

The cosine series of $\sin^{2L}(\Omega t/2)$ has constant $c_L$ and the absolute values of all its other cosine coefficients sum to $1-c_L$ by the binomial expansion. Each cosine has average bounded in magnitude by $1/(\Omega T)$ or less. Since $\Omega\ge2J$, the mean differs from $c_L=35/128$ by at most $e=(1-c_L)/400$. Under two colours the singlet alone gives terminal probability at least $(c_L-e)/4$. Under three colours $z_a\le1/10$, so the probability is at most $(c_L+e)(1/9+(8/9)10^{-4})$.

| Candidate | Bound on return probability | Wrong decision in 400 trials |
|---|---:|---:|
| Two colours | At least 0.06790527 | At most 0.036765 |
| Three colours | At most 0.03060824 | At most 0.041474 |

Choose two colours at **19 or more returns**, three otherwise. [The calculation](../../collection/Inside-Matter/electric.py) sums the two worst binomial tails with exact fractions. These are finite bounds under the hypotheses. For separate hopping at finite binding, a preparation or implementation error bound has to be added to the per-trial intervals before recomputing the tails.

### Status and checks

Run **python -B electric.py** with NumPy. The calculation checks explicit generators, joint Casimirs and sector dimensions, dense colour and position evolution, energy conservation, dephasing by spectral decomposition, exact moments, collisions, binding control and rational decision bounds. The first two parameter rows reuse the energy scales of the [earlier rival comparison](../Collective/Rival.md) with $J=1/2$. Later rows are algebraic controls.

The proofs in this file are analytic. They do not supply a microscopic origin for the group, mobile matter, engineered couplings, clock preparation or memory reset. The field degrees of freedom are dynamical and their energy is included. Restriction to the electric Hamiltonian, the specified singlet preparations and position measurement remains essential. An apparatus reproducing these results would test a realization of that model. Nature's choice of gauge group has not been derived from observation alone.
