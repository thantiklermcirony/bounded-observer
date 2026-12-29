# How long can a closed device look like a wandering classical sign?

**Daniel John Murray · Bounded Observer R401 · 30 December 2026 · Written proof for review**

[Calculation](drift.py) · [Checked examples](drift.txt)

A sign can persist, be replaced, or wander. Suppose a device flips its sign with probability one quarter between uses. Six calls can be reproduced exactly with three fully mixed hidden qubits. No experiment on the six transmitted letters can tell whether the sign really followed a classical random walk. On the seventh call a very simple test is optimal against the construction. Compare the first and last letters while letting the device run undisturbed in between. Their predicted product mean changes from $1/64$ to $-47/64$.

This extends the persistent sign of R400 *Repeat* to a different model of the transmission port. It does not derive the moving sign from the exchange mirror. It uses the closed reservoir question of R378 *Room*. R380 *Lower* asked about a single test against a family of unknown devices. Here one fixed device must pass **every** test through the chosen horizon, and the next-call calculation concerns that specified realization.

## 1. What is hidden and what is tested?

At slot $t$ an ideal qubit port applies $\mathrm{diag}(1,K_t)$. The first sign is fair. Each successive sign independently flips relative to its predecessor with probability $`0<a<1`$. Equivalently the flip indicators are independent Bernoulli variables, independent of $K_1$. Write
$$
 c=1-2a,\qquad s=\sqrt{1-c^2},\qquad
 \mathbb E[K_j K_k]=c^{|j-k|}.
$$
At $a=1/2$ the sign is replaced by a fresh fair sign each time. The port then dephases in the computational basis. It preserves populations.

In the closed model the hidden register starts in $I_D/D$, independent of the tester. A single fixed unitary acts at each call,
$$
 U=(I_2\otimes W)\left(|0\rangle\langle0|\otimes I_D+
                         |1\rangle\langle1|\otimes G\right),
 \qquad G=G^\dagger,\quad G^2=I_D .
$$
All internal clocks and memory count in $D$. The externally supplied letters are the only inputs. $W$ is unitary and can depend on the requested horizon $n$ and on $a$. The tester can use reference systems, coherent storage, adaptive operations and classical feedback in fixed causal order. It has no access to the register, a purification, or a controlled bypass of the joint gate. Error means the largest trace distance of unconditional final tester states, retaining all flags. Trace distance is half the trace norm.

Put $\tau(A)=\mathrm{Tr}(A)/D$ and $G_j=W^{-(j-1)}GW^{j-1}$. For a computational path $x$ of length $m$, moving the free rotations to the left leaves $W^m B_x$ with $B_x=G_m^{x_m}\cdots G_1^{x_1}$. The necessary and sufficient test for exact simulation is

```math
 F(x,y)=\tau(B_y^\dagger B_x)
   =\mathbb E\!\left[\prod_{j=1}^m K_j^{x_j+y_j}\right]
   =F_*(x,y) \quad\text{for every }x,y.                         \tag{1}
```

Indeed purify the tester and retain its auxiliary systems. Expanding the port projectors along its circuit gives path vectors $t_x$ independent of the bath. Its final state is $\sum_{x,y} F(x,y)|t_x\rangle\langle t_y|$. The ideal gives the same expansion with $`F_*`$. This proves sufficiency, including interventions. Conversely, input halves of independent Bell pairs, storing outputs and partners. In the basis $|x\rangle|x\rangle$ the resulting matrix is $2^{-m}F$. This proves necessity. Shorter paths can be padded with zero letters.

## 2. Exact cost and a rotating register

**Theorem.** Exactly $\lceil n/2\rceil$ hidden qubits are necessary and sufficient. For even $n$ the minimum dimension, allowing any integer dimension, is $2^{n/2}$.

The Bell experiment on the ideal gives orthogonal phase words. A word with $j$ flips has probability
$$
 p_w=\tfrac12 a^j(1-a)^{n-1-j},
 \qquad \text{multiplicity } 2\binom{n-1}{j}
$$
where multiplicities at equal probabilities are added. All $2^n$ words have positive weight. The actual Bell state has rank at most $D^2$ by (1), a Gram matrix of $D$ by $D$ matrices. The same bound holds for any unitary port with this initialization, by tracing out a $D$-dimensional system from a state of rank $D$. Thus $D^2\ge 2^n$. The exact one-slot sign condition $\tau(G)=0$ also forces $D$ even.

**Construction.** Take $q=\lceil n/2\rceil$ qubits. On them use $2q$ Hermitian Majorana matrices
$$
 \gamma_{2j-1}=Z_1\cdots Z_{j-1}X_j,\qquad
 \gamma_{2j}=Z_1\cdots Z_{j-1}Y_j .
$$
They square to one and anticommute in distinct positions. Write $\Gamma(v)=\sum_i v_i\gamma_i$ for real coefficient vectors. The anticommutator of $\Gamma(v),\Gamma(w)$ equals $2(v\cdot w)I$. Every nonempty product of distinct generators has zero trace. Conjugate by a member for even length or an absent generator for odd length. The extra generator at odd $n$ matters here.

Set $G=\gamma_1$. For $n=1$ take $W=I$. Otherwise put $\eta=(-1)^{n-1}$ and use the rotation

```math
 Oe_1=ce_1+se_2,\qquad
 Oe_i=e_{i+1}\ (2\le i<n),\qquad
 Oe_n=\eta(se_1-ce_2).
```

Fix the spare axis when present. In the plane $i,i+1$ let $R_i(\theta)$ turn $e_i$ towards $e_{i+1}$. Put $\theta_1=\arccos c$ and $\theta_i=\pi/2$ for $`2\le i<n`$. Then $O=R_1(\theta_1)\cdots R_{n-1}(\theta_{n-1})$, so $\det O=1$. With these same angles take
$$
 w_i=\cos(\theta_i/2)I+\sin(\theta_i/2)\gamma_i\gamma_{i+1},
 \qquad W=w_{n-1}\cdots w_1 .
$$
Direct conjugation gives $w_i^\dagger\Gamma(v)w_i=\Gamma(R_i v)$ and $W^\dagger\Gamma(v)W=\Gamma(Ov)$. The controlled sign and the free evolution are identical on every call. Through slot $n$,
$$
 G_j=\Gamma(O^{j-1}e_1),\qquad
 G_j=cG_{j-1}+s\gamma_j \quad (2\le j\le n),                    \tag{2}
$$
since $O^{j-2}e_2=e_j$. Consecutive signs fail to commute for $`0<a<1`$.

**Why all histories agree.** At the center of $B_y^\dagger B_x$ the last two powers of $G_m$ cancel if equal. Otherwise replace the single $G_m$ by $cG_{m-1}$ inside the trace. The discarded part contains $\gamma_m$ once and only earlier generators elsewhere, hence has zero trace. The remaining $G_{m-1}$ toggles one adjacent exponent. This is precisely the classical recursion from $\mathbb E[K_m\mid K_1,\ldots,K_{m-1}]=cK_{m-1}$. At one call both single-sign means vanish. Induction proves (1).

### Odd horizons and a diagnostic

Suppose more generally that the temporal signs are real linear combinations of a common family of anticommuting Hermitian involutions. Within this **Clifford** class $D$ must be a multiple of $2^{\lceil n/2\rceil}$. In fact a small set of tests suffices to certify (1) in this class.

* The pair readings $\tau(G_iG_j)=c^{|i-j|}$ force $A_1=G_1$ and $A_j=(G_j-cG_{j-1})/s$ to have orthonormal coefficient vectors, by substitution. Thus they are $n$ anticommuting involutions. For even $n$ the trace argument above now works unchanged.
* For odd $n=2r+1$ additionally check $\tau(G_n\cdots G_1)=0$. This is a single complex history overlap, accessible as the coherence between the all-zero and all-one paths. The ideal value vanishes by global sign symmetry. In the expansion the coefficient of $A_n\cdots A_1$ is $s^{n-1}$. Every other term reduces to an odd product missing a generator and is traceless. The check therefore forces the central Hermitian involution $C=i^r A_1\cdots A_n$ to be traceless. This supplies exactly the missing trace identity for the induction. A single sector $C=I$ would pass all pair tests but fail the overlap in magnitude by $s^{n-1}$.
* For $r=\lfloor n/2\rfloor$ the commuting signs $i A_{2k-1}A_{2k}$ have equal dimensions for all $2^r$ joint eigenspaces because conjugation by $A_{2k-1}$ flips only sign $k$. For odd $n$ the flips preserve $C$ and its two sectors have equal size. This proves the divisibility.

Outside this class and for arbitrary integer dimensions the odd-horizon minimum is unresolved here when the bounds differ. For $n=5$, for instance, the rank and balance conditions allow $D=6$ while the construction uses eight.

## 3. The optimal next test for this device

For the rotation above and $n\ge2$ the **exact** worst-case error on $n+1$ calls is
$$
                       \boxed{\ s^2/2=2a(1-a)\ }.             \tag{3}
$$
The endpoint test attains it. Input $|+\rangle$ and read $X$ on slots $1$ and $n+1$, with $|0\rangle$ at all other slots. Each endpoint is fair and the mean product is $\tau(G_1 G_{n+1})$. Indeed the two readings correspond in the rotating frame to applying the two sign projectors successively to a tracial state. By (2),
$$
 G_{n+1}=cG_n+sH,\qquad
 H=\Gamma(Oe_n)=\eta(s\gamma_1-c\gamma_2),\qquad
 G_1=cG_2+\eta sH .
$$
Thus the device product mean is $c^n+\eta s^2$, while the true Markov mean is $c^n$. The total variation distance of the two product distributions is $s^2/2$. Even a completely fresh-looking sign at $a=1/2$ returns with perfect correlation or anticorrelation.

**Why no adaptive test does better.** Write $x=(b,u,d)$ and $y=(b',v,d')$ for endpoints and middle paths. Let $M(u,v)$ denote the ideal table for the middle $n-1$ slots. The full difference is

```math
 F(x,y)-F_*(x,y)=
 \begin{cases}
 \eta s^2(-1)^{|v|}M(u,v), & b\ne b',\ d\ne d',\\
 0,&\text{otherwise},
 \end{cases}                                                  \tag{4}
```

where $|v|$ counts ones. Equal last exponents cancel. For unequal last exponents the $cG_n$ term gives the ideal answer by the Markov recursion. In the remaining term cyclically join the first exponents. $H$ anticommutes with every middle sign and is orthogonal to their span. Any word with one $H$ and otherwise middle signs has zero trace by the distinct-product argument in an orthonormal basis beginning with $H$. Thus equal first exponents give zero, and for unequal ones only the $\eta sH$ part of $G_1$ contributes. Passing this $H$ across the left middle path contributes $(-1)^{|v|}$. The remaining trace is $M(u,v)$ by (1).

For a fixed middle sign string $k$ put $T_{bd}(k)=\sum_u (\prod_j k_j^{u_j}) t_{(b,u,d)}$. Then $`\sum_{b,d}\|T_{bd}(k)\|^2=1`$. These are the unnormalized output vectors of the tester with computational basis measurements of the two endpoint letters, outcomes retained, and fixed diagonal phases $k$ between them. This identity also holds for $-k$. The state difference from (4) is

```math
 \eta s^2\,\mathbb E_k \sum_{b,d}
 |T_{bd}(k)\rangle\langle T_{1-b,1-d}(-k)|
```

with $k$ drawn from the ideal middle process. Each outer product has trace norm equal to the product of the two vector norms. Triangle inequality and Cauchy–Schwarz bound the total trace norm by $s^2$, proving (3). The test is optimal against this construction. At odd $n$, using the rotation designed for $n+1$ instead would pass one more call in the same dimension.

## 4. A comparison with a classical hidden record

If $G_1,\ldots,G_n$ all commute, a common eigenbasis supplies $D$ equiprobable deterministic sign words, allowing repetitions. For $n\ge2$ irrational $a$ is then impossible exactly since even the first flip frequency must be rational. For reduced $a=p/q$ the **least commuting tracial dimension** is
$$
                              D=2q^{n-1}.
$$
Each word probability must be an integer multiple of $1/D$. The two extreme flip counts have numerators $p^{n-1}$ and $(q-p)^{n-1}$ over $2q^{n-1}$. They are coprime, proving necessity.

For sufficiency take $D p_w$ copies of each length-$`n`$ word as directed edges from its length-$`(n-1)`$ prefix to its suffix. At each vertex the numbers entering and leaving agree by stationarity. Match them bijectively. This defines a permutation of all edges. Use that permutation as $W$ and the first sign of each edge as its diagonal $G$. From each starting edge the next $n$ signs spell its word. This achieves the target with one fixed update and a uniform initial edge. At $a=1/3$ and $n=5$ this costs 162 states against eight dimensions in the rotating register. The comparison assumes a closed uniform source. An external stream of random flips changes the question.

## 5. Sharp cost when small error is allowed

Fix $a$ and a tolerance $0<\epsilon<1$. Write $D_n(\epsilon)$ for the minimum tracial dimension at horizon $n$ and $H=h_2(a)=-a\log_2 a-(1-a)\log_2(1-a)$. The limiting cost in binary units is

```math
 \lim_{n\to\infty}\frac{\log_2 D_n(\epsilon)}n=
 \begin{cases}
 H/2 &\text{without a commutativity requirement},\\
 H &\text{for commuting temporal signs}.
 \end{cases}
```

Both upper rates are achievable with qubit registers and error tending to zero. Rates strictly below them force error tending to one.

**Converse.** With $L=D^2$, or $L=D$ for commuting signs, the Bell output has rank at most $L$. Projecting onto its support gives
$$
                  \epsilon\ \ge\ 1-\sum_{i=1}^L p_i^\downarrow ,
$$
where the word weights are sorted and padded with zeros. The probability assigned by the ideal to any rank-$`L`$ subspace is bounded by that sum. For example $n=8$, $a=1/4$, $D=8$ gives a lower bound of about $0.229$ without assuming commutativity. The random information $-\log_2 p_w$ is one initial bit plus $n-1$ independent flip information variables of mean $H$. For any $\delta>0$ the mass of words heavier than $2^{-n(H-\delta)}$ tends to zero. Thus $L\le 2^{n(H-2\delta)}$ captures vanishing mass.

**Coding the changes.** Adapt R378 *Room*, Sections 3–4, to the innovations in the sign. Take $b$ the smallest power of two at least $\sqrt n$, $\gamma=b^{-1/4}$ and $Q=2^{\lceil b(H+2\gamma)\rceil}$. Keep the length-$`b`$ flip words of information at most $b(H+\gamma)$. There are at most $2^{b(H+\gamma)}$ of them. Hoeffding's bound on independent bounded information variables gives discarded mass at most $\exp(-C_a\sqrt b)$ for some $C_a>0$, zero for constant information. Renormalize, multiply by $Q$, round down and allocate missing counts by largest fractional remainders. Each count changes by at most one from its real value. The resulting uniform list of $Q$ words with repetitions has total variation error at most
$$
                      e_b=\exp(-C_a\sqrt b)+2^{-b\gamma}.
$$

**A tracial clock and a sign bit.** Use a fair latch qubit, a $b$-position counter and $M=\lceil(n+b-1)/(2b)\rceil$ cells of dimension $Q$, all maximally mixed. The port phase uses $G=Z$ on the latch. In $W$ toggle the latch by the flip indicated by the counter in the front cell's word, then advance the counter. On wrap apply the $Q$-point Fourier unitary to the front cell and cycle the cells once. These are reversible operations. The first letter uses the initial fair latch. The last flip can be ignored after the trace.

For each starting counter phase at most $\lceil(n+b-1)/b\rceil\le 2M$ words are visited, counting partial words. No cell is visited more than twice. To see why this yields independent list choices even in a coherent experiment, expand in label projectors $P_i=|i\rangle\langle i|$ of the cells. Within each visit the cell label is unchanged. All latch updates and all tester actions belong to the other factor of this expansion. Across two visits to one cell with Fourier transform $B$ in between, the cell histories $A_{ji}=P_j B P_i$ satisfy
$$
 Q^{-1}\mathrm{Tr}(A_{lk}^\dagger A_{ji})=
                    \delta_{lj}\delta_{ki}/Q^2 .
$$
A final rotation cancels and single visits give $\delta_{ki}/Q$. Moving cell permutations to the end, these trace factors multiply. Hence every cross term between distinct visit histories vanishes. Conditional on the resulting labels, the initial latch is an independent fair bit and its updates give exactly the corresponding sign sequence.

The total variation error is at most $2M e_b$ by coupling the independent words and truncating at the ends. The same bound holds after averaging over the counter phase and for the final trace distance of every tester, by conditioning on the sign sequence. This tends to zero and $\log_2(2bQ^M)/n\to H/2$. For commuting signs omit the Fourier transforms and use $\lceil(n+b-1)/b\rceil$ cells, so no cell is revisited. All updates are permutations, the temporal signs are diagonal, and the rate becomes $H$.

## 6. Scope and precedents

These are hidden dimension costs. The description and precision of the fixed gate, its implementation time, the external controls and the tester's memory are outside the budget. The real inner product used in the construction is on matrix coefficients. It supplies no physical spatial metric. The singular cases $a=0,1$ need only one tracial qubit, held fixed or toggled each call. The results do not establish that a physical device uses this microscopic mechanism or that an observer has access to the specified instruments.

* Markov dephasing and its entropy rate are established models. See [D'Arrigo, Benenti and Falci, equations 15–24](https://arxiv.org/pdf/quant-ph/0703014). Their transmission capacity and the register cost here answer different questions.
* Reversible dilations of classical Markov evolutions appear in [Gregoratti](https://arxiv.org/abs/math/0512393). The general language of adaptive quantum networks and testers appears in [Chiribella, D'Ariano and Perinotti](https://arxiv.org/abs/0904.4483).
* For Majorana rotations see [Bravyi, equations 4–5](https://arxiv.org/pdf/quant-ph/0404180). For tracial fermionic factorizations of real Schur multipliers see [Ricard, Theorem 3](https://arxiv.org/pdf/0803.2979).
* The square-root dimension saving for dephasing has a precedent in [Boes et al.](https://arxiv.org/abs/1804.03027). The finite-list estimate uses [Hoeffding's inequality](https://doi.org/10.1080/01621459.1963.10500830). No priority claim is made.

Run `python -B drift.py` with NumPy. The program compares the full history tables and spectra for five flip probabilities through eight calls, checks the odd single-sector failure, verifies (4) entry by entry and propagates the two actual endpoint measurements. It also checks a commuting permutation and a small coded latch at every clock phase. These calculations are finite verification examples. The general results above are written proofs, without a claim of machine formalization or laboratory confirmation.
