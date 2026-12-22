[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Relay/Proof.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# What does it take for a clock to write a record?

**Daniel John Murray · The Bounded Observer · 22 December 2026 · Working paper**

[Guide](README.md) · [Formal index](Checks.md) · [Test design](Tests.md) · [Printable edition](../../collection/Inside-Relay/Clock-writes.pdf)

**Abstract.** A clock can move through the same perfectly readable states at the same minimum preparation cost whether it copies a source or ignores it. We prove a sharp bound including a blank receiver. We then ask which interactions can attain it. When a retained source controls the simultaneous change of a receiver and a clock, no sum of pair interactions attains that minimum. For a two-reading writer with an exact return, a probability difference halfway through the first step is $1/2$ at minimum cost and $1/4$ for pair interactions at their bandwidth threshold. These are model predictions. A further paper proof gives an exact bandwidth law for multiple local records.

## 1. The test between two ticks

Take a source bit, a blank receiver and a clock. The source starts in $i=0$ or $1$. The required positions at three successive instants are

$$
|i,0,0\rangle \longrightarrow |i,i,1\rangle \longrightarrow |i,0,0\rangle .
$$

Allow overall phases on each path. The same fixed Hamiltonian must work for both inputs. In fresh trials interrupt at fraction $s$ of the first step. Measure all three bits. Let $P_i(s)$ be the probability of finding precisely $|i,1,1\rangle$ given input $i$. Count every trial, including trials in which the source changes. Define $\Delta=P_1-P_0$.

**Prediction.** Write $d(s)=(1-\cos(\pi s))/2$. The minimum-cost writer gives $\Delta=d$. A writer assembled from pair interactions at the lowest possible spectral width for its exact return gives $\Delta=d^2$. With the same allowed bandwidth, both can copy perfectly at $s=1$ and reset at $s=2$.

Looking only at input one can hide the distinction. One pair design gives $P_1=1/2$ at halfway, exactly as the minimum-cost design does. Its control input gives $P_0=1/4$. The control exposes the difference. Sections 4 and 5 prove the claims. Sections 6 through 8 examine how the cost in bandwidth grows as records spread.

## 2. What has to exist in the same system?

**Starting point.** In the earlier [finite reconstruction](../One-Proof/README.md), labelled operations compose, reversal reverses their order, and a constrained complex loop reading has a finite matrix representation $`f(x)=\mathrm{Tr}\,Q(x)`$. The exchange positivity law for arbitrarily many paths supplies the finite bound and trace identities. A limited human memory by itself does not establish that law.

A marked operation with $B=Q(z)Q(z)^\dagger>0$ supplies a faithful reference $`\rho=B/\mathrm{Tr}\,B`$ in a chosen spectral frame. The normalized reading of $`z^*xz`$ is $\mathrm{Tr}(\rho Q(x))$. We require an available mark. Full matrix systems provide all such references.

**The scale.** Let $p_j$ be the eigenvalues of $\rho$. In the same basis suppose independent copies carry product populations and additive energies $\epsilon_j$. For all pairs of strings made of two constant blocks of lengths $k,l$, require that the more populous string has no higher energy. Otherwise swapping the two lowers mean energy. Comparing all positive integer ratios against one nonzero ordered gap gives the [earlier theorem](../Inside-Odds/Proof.md)

$$
\epsilon_j=d_0-c\log p_j,\qquad c>0.
$$

The ratio test fixes relative gaps. The choice that these energies also generate the motion of the apparatus is a physical input. Put $H=-\log\rho$, $U(s)=\exp(-isH)$. In a thermal interpretation, $c=1/\beta$ and a physical step $\tau$ corresponds to $t=\tau/(\beta\hbar)>0$. A dimensionless spectral span $W$ then gives $`tW=\tau\,\mathrm{span}(\epsilon)/\hbar`$.

**What is being minimized?** Write $\sigma=\sum_{i=1}^r q_i |X_i\rangle\langle X_i|$ in its orthonormal eigenbasis on its support, with $q_i>0$. Put $\mu_i=\langle X_i|H|X_i\rangle$. The resource in nats is

$$
D(\sigma\Vert\rho)=\sum_i q_i(\log q_i+\mu_i).
$$

It is conserved by this motion. It measures the preparation's distinguishability from equilibrium. No factory for producing exact blanks is provided. Compare [Guryanova and colleagues](https://arxiv.org/abs/1805.11899) on the physical resources required for ideal measurement. This problem takes the initial state as given.

**Readability.** Require mutual orthogonality of the $K$ translated supports at times $0,t,\ldots,(K-1)t$. The earlier dial formulation uses $h$ positions and $R$ distinguishable laps, $K=hR$. The choice $h=1$ includes any such finite list. The apparatus has dimension $n\ge (K+F)r$ and $H$ lies in an interval $[b,b+W]$. Here $F$ is a nonnegative integer. No distance in space occurs in these assumptions.

## 3. The price of unused states

Set $a=\pi(K-1)/(Kt)$ and $P=\log[\sinh(\pi/t)/\sinh(\pi/(Kt))]$. With the hypotheses of Section 2 we obtain

```math
\boxed{W\ge 2a,\qquad D(\sigma\Vert\rho)\ \ge\ \log\!\left(e^P+F e^{a-W}\right).}
```

The term containing $F$ is strictly positive for $F>0$ at finite $W$. It comes from the equilibrium population of unused states. A fixed dimension and preparation rank matter. A mixed receiver with a different starting rank changes this calculation.

**First step.** In the energy basis write $E_j=-\log p_j$, $w_{ij}=|X_i(j)|^2$ and $x_j=E_j-\mu_i$ for a fixed $i$. Orthogonality makes the circular moments at $mt$ vanish for $`1\le m<K`$. The [centered moment bound](../Inside-Odds/Proof.md) gives $\sum_j w_{ij}e^{-x_j}\ge e^P/K$. Apply it also to $s x_j$ at step $t/s$ for $s>0$. The largest term in the geometric sum defining $e^{P(K,t/s)}$ is $e^{sa}$. Thus

$$
e^{sa}/K\le \sum_j w_{ij}e^{-s x_j}\le e^{s(\mu_i-b)}.
$$

Taking $s$ large yields $\mu_i\ge b+a$. Reflecting the centered energies gives $\mu_i\le b+W-a$. These bounds also hold with the actual endpoints of the occupied energies of each input.

**Second step.** Put $Z=\sum_i e^{-\mu_i}$ and $u_j=K\sum_i w_{ij}$. Bessel's inequality for the $Kr$ orthonormal vectors gives $0\le u_j\le1$. Also $\sum_j(1-u_j)=n-Kr$. The occupied and unoccupied parts of the same normalized reference satisfy

```math
\begin{aligned}
\sum_j p_j u_j &\ge e^P Z,\\
\sum_j p_j (1-u_j)&\ge Fr e^{-b-W}\ge F e^{a-W} Z .
\end{aligned}
```

Add these bounds. The log-sum inequality gives $D\ge-\log Z$, proving the claim.

**Equality.** Each positive-weight input must saturate the centered moment bound. Its occupied energies satisfy

```math
t(E_j-\mu_i)\in \{\theta_l=(2l+1-K)\pi/K\mid 0\le l<K\}.
```

The $K$ Fourier equations give total weight $1/K$ at each node, even with degeneracy. Every $X_i$ returns up to phase at step $K$. The probability of reaching its $`m`$th translate at time $st$ is, by continuity at removable singularities,

$
\left[\frac{\sin(\pi(s-m))}{K\sin(\pi(s-m)/K)}\right]^2 .
$

 Lean proves the finite sum for the amplitude. The ratio is its geometric sum.

## 4. What makes a clock a writer?

**Attainment.** Fix a product basis with $r$ source values, $M$ receiver values and $K$ times. Here $F=K(M-1)$. Choose any table $A(i,l)$ with a common blank at $l=0$. For each $i$ take the ordered path $|i,A(i,l),l\rangle$. In the Fourier basis of this path put energies $2\pi l/(Kt)$. Give the unused states energy $W\ge2a$. Normalize the exponential of the negative generator by adding a scalar to the generator. Each path advances by one position per step up to a phase.

Before normalization each initial vector has mean $a$ and the partition sum is $r(e^{P-a}+F e^{-W})$. The uniform mixture of initial vectors therefore attains the bound. Conditioning on a known pure input adds $\log r$ in this construction. Copying and ignoring the source can have exactly the same spectrum and price. They need different generators in the fixed physical basis. In Lean this choice is the embedding of that basis into spectral coordinates. The numerical test keeps the physical coordinates fixed.

**Three ports.** Let $K>1$ and require the receiver to display $f(i)$ at every tick $1,\ldots,K-1$. Pick $i,j$ with $f(i)$ different from the blank and $f(j)\ne f(i)$. Use $u_i=|i,0,0\rangle$ and $y_i=|i,f(i),1\rangle$, where zero denotes blank. In the comparison $y_j$ retains the same receiver value $f(i)$. At minimum cost,

$$
|\langle y_i|H|u_i\rangle|>0,\qquad \langle y_j|H|u_j\rangle=0 .
$$

For the first entry, remove the mean phase. Its magnitude is nonzero because the average of $\theta_l\sin\theta_l$ is strictly positive. All nodes lie strictly between $-\pi$ and $\pi$. For the second entry $y_j$ is orthogonal to every sampled state on its path. The $K$ distinct phases give an invertible Fourier matrix, so it is orthogonal to every occupied spectral component of $u_j$.

A term missing either receiver or clock has both entries zero. A term missing the source has identical entries in the product convention. Their sum cannot give this difference. Thus pair interactions have strictly higher cost. Compare [Innocenti and colleagues](https://arxiv.org/abs/1803.07119) on what static pair interactions can accomplish under other gate specifications.

**A second obstruction.** Even away from minimum cost, impose $U(Kt)u_i\propto u_i$ for every input. If $tW<2\pi$, the energies occupied by each input are spaced by integer multiples of $2\pi/(Kt)$. Their span is at most $2a$. The two mean bounds in Section 3 force the midpoint and hence the same node set. The entry argument applies again. A returning pair writer must have $tW\ge 2\pi$. For $K=2$ the next section attains this, twice the unrestricted threshold.

## 5. Why the control input works

Let $K=2$, require the exact return and suppose $tW\le 2\pi$. For each input separately take the lowest occupied energy $L$. The return implies $`r'=t(E-L)/\pi\in\{0,1,2\}`$ on the occupied spectrum. Put $v'=e^{itL}U(t)u$. Its coefficients are those of $u$ multiplied by $(-1)^{r'}$. The elementary identity

$$
e^{i\pi s(1-r')}=1-d(s)-d(s)(-1)^{r'}+i(1-r')\sin(\pi s)
$$

determines the whole curve. For a target $y$ orthogonal to $u$, put $A=\langle y|v'\rangle$ and $B=(t/\pi)\langle y|H|u\rangle$. Multiplying the amplitude by a phase gives

$$
e^{is(tL+\pi)}\langle y|U(st)|u\rangle=-d(s)A-i\sin(\pi s)B.
$$

On the successful input $y$ agrees with $v'$ up to phase. Choose that phase so $A=1$. Then $B$ is real by the signed spectral weights. On the control input $A=0$. Thus

$$
\Delta(s)=d(s)^2+\sin^2(\pi s)\left(|B_1|^2-|B_0|^2\right).
$$

Equal magnitudes suffice to remove the second term. Pair interactions guarantee equality for the two specified changes of clock and receiver. At the minimum preparation cost, with any permitted width, Section 3 gives just the two nodes $\pm\pi/2$. After the mean phase is removed, evolution stays in the span of the initial and first translated vectors with coefficients $\cos(\pi s/2)$ and $\sin(\pi s/2)$. Hence $\Delta=d$ there.

**Two realizations.** Let $X_C,X_M$ flip the clock and receiver, and $\Pi_i$ project onto source $i$. Implicit identity factors act on other ports. Take

```math
\begin{aligned}
H_A&=\frac{\pi}{2t}\big[(I-X_C)+\Pi_1(I-X_M)\big],\\
H_B&=\frac{\pi}{2t}\big[(I-X_M X_C)+\Pi_0(I-X_M)\big].
\end{aligned}
```

The terms commute within each device and have span $2\pi/t$. Direct exponentiation gives $(P_0,P_1)=(0,d^2)$ and $(d(1-d),d)$ respectively. Both copy and reset exactly. Multiplying $H_A$ by three preserves both endpoints while giving $\Delta(1/3)=1$ instead of $1/16$. The width hypothesis does real work.

**A finite separation.** At the optimum $t(H-\mu_i)u_i$ equals the first translated vector times a scalar of modulus $\pi/2$, directly from the two nodes. The scaled generator entries into the tested outcomes have magnitudes $\pi/2$ and zero. For any candidate $J$ whose two corresponding entry magnitudes agree, each magnitude can change by at most $`t\|H-J\|_{\rm op}`$. The [formal bound](../../collection/Inside-Relay/PairGap.lean) is therefore

$
\boxed{t\|H-J\|_{\rm op}\ \ge\ \pi/4 .}
$

The [formal result](../../collection/Inside-Relay/TwoRead.lean) uses exact basis representatives. Rephasing any path leaves the magnitude condition and probabilities unchanged. The [test protocol](Tests.md) separates ideal predictions from measurement errors.

## 6. When several systems can read the same time

**Extension proved here on paper.** Let a finite time-independent Hermitian generator be a sum of terms. At times $0,t,\ldots,(K-1)t$, with $K\ge2$, each designated reader must individually distinguish every time without error. Its local supports at different times are orthogonal. Let $b$ be the minimum number of terms whose supports together cover all readers. We use $b$ here for a count, independently of the interval endpoint in Section 2. More generally, declare that a term misses a reader when it commutes with all its readout projectors. This convention can give a stronger bound. Assume a nonempty finite cover. For an initial unit vector $\psi$, let $`W_*`$ be its occupied energy span. Then

```math
\boxed{t W_*\ \ge\ 2\pi b(1-1/K).}
```

No return or preparation optimum is required. If each term can affect at most $q$ of $N$ readers, $b\ge\lceil N/q\rceil$. A reader untouched by all terms cannot change its reading. A single common readout duplicated only in a description does not count as multiple independent factors. The cover depends on the specified decomposition.

**Why orders of vanishing count.** Any product of fewer than $b$ terms misses some reader. It cannot have a matrix element between two times that this reader distinguishes. Expand $H^l$ into products. With $\psi_m=U(mt)\psi$, this proves

```math
\langle\psi_m|H^l|\psi\rangle=0,\qquad 1\le m<K,\quad 0\le l<b.
```

Shift to the lowest occupied energy $L$ and use the random variable $x=Kt(E-L)/(2\pi)$ under the spectral weights of $\psi$. The preceding equations and their conjugates become

$$
\mathbb E[x^l e^{2\pi i m x/K}]=0 .
$$

For $K=2$, the mechanism is visible in real variables. On $[0,b]$, $\sin(\pi x)\prod_{j=1}^{b-1}(x-j)$ has one strict sign off the integers. Its expectation vanishes by the displayed constraints. Thus if the width is no larger than the claimed bound, only integers are occupied. The next page generalizes the sign argument.

**At the threshold** the probability of reaching the complete first translated state at fraction $s$ is

$$
\left|\frac{\sin(\pi(s-1))}{K\sin(\pi(s-1)/K)}\right|^{2b}.
$$

This observable is a global projection. It differs from the two-input subtraction in Section 5. For binary readers its halfway value is $2^{-b}$.

## 7. A sharp bound for all numbers of readings

Write $`D_*=b(K-1)`$ and suppose the support of $x$ lies in $`[0,D_*]`$. Use the polynomial and the finite sum of residues

```math
P_*(z)=\left(\frac{z^K-(-1)^K}{z+1}\right)^b,\qquad
f(x)=\sum_{P_*(\lambda)=0}\mathrm{Res}_{z=\lambda}\frac{z^{x-1}}{P_*(z)} .
```

Sum once per distinct root and use the principal logarithm. The roots have arguments $(2j/K-1)\pi$ for $`1\le j<K`$, each with multiplicity $b$. Each residue is a polynomial in $x$ of degree at most $b-1$ times $e^{i(2j/K-1)\pi x}$. Multiplying by $\sin(\pi x)$ yields only the frequencies $j$ and $j-K$ in the units of Section 6. Thus $\mathbb E[\sin(\pi x)f(x)]=0$.

**Sign.** Integrate on a slit annulus about the negative real axis. For $`0<x<D_*`$, the two circular boundaries contribute $O(\epsilon^x)$ and $`O(R^{x-D_*})`$. The upper bank runs from $-R$ to $-\epsilon$, the lower in reverse. Using $`P_*(-u)=(-1)^{D_*}(1+u+\cdots+u^{K-1})^b`$, the residue theorem gives

```math
\sin(\pi x)f(x)=\frac{(-1)^{D_*+1}\sin^2(\pi x)}{\pi}
\int_0^\infty\frac{u^{x-1}\,du}{(1+u+\cdots+u^{K-1})^b}.
```

The integral is positive and finite. At the endpoints the finite residue sum is continuous and the sine vanishes. Zero expectation therefore forces integer support.

**Rigidity.** Let $`G(z)=\sum_{j=0}^{D_*}\Pr(x=j)z^j`$. Applying $`(z\,d/dz)^l`$ to $G$ at each nontrivial $`K`$th root gives zero for $`l<b`$. These roots are nonzero, so ordinary derivatives through order $b-1$ vanish there as well. Degree and normalization force

$$
G(z)=K^{-b}(1+z+\cdots+z^{K-1})^b.
$$

Both endpoint coefficients are positive. Hence the interval cannot be shorter, proving the bound. Evaluating $G$ on the unit circle gives the threshold probability in Section 6.

**Attainment.** Partition the readers into $b$ groups. Within each group use the $K$ aligned basis states, a Fourier ladder on their span and a constant energy within the band on its complement. Sum the disjoint group generators and start aligned at zero. Every reader sees every time. The span adds and the spectral weights convolve as above. This realizes the bound for this grouping. Extra hardware restrictions can raise the minimum. This construction transmits a time label and assumes no unknown source to copy.

## 8. When the preparation cost also adds

**A consequence for isolated groups.** Suppose there are $b$ disjoint groups and $H$ is a sum of generators each acting on just one group. Include all apparatus degrees of freedom in these groups. Let $\rho_j$ be the normalized exponential of the negative generator of group $j$. Then $\rho=\bigotimes_j\rho_j$. Each group must carry a full, locally readable $K$-valued time. The initial state $\sigma$ may correlate the groups arbitrarily.

Since evolution factorizes, each reduced state $\sigma_j$ follows its own generator. Orthogonality of the local records means each marginal satisfies the clock bound of Section 3 with $F=0$. Expanding the logarithm of the tensor products gives

```math
D(\sigma\Vert\rho)
= D\!\left(\sigma\middle\Vert\bigotimes_j\sigma_j\right)
+\sum_j D(\sigma_j\Vert\rho_j)
\ \ge\ bP .
```

The first term is finite because the support of the joint state lies inside the product of its marginal supports. To see its sign, diagonalize $\sigma$ on that product space and apply scalar concavity of $\log$ to each diagonal entry of the second logarithm. The resulting lower bound is a classical relative entropy, hence nonnegative. The product of minimal $K$-level clocks attains $bP$. With mandatory extra dimensions add each group's surcharge from Section 3 using its own preparation rank and width.

For instance, three uncoupled binary clocks at unit step cost at least $3\log(2\cosh(\pi/2))$ nats even if the initial preparation is entangled. Section 6 permits overlapping terms. The product calculation here needs isolation. Neither result says that observing a system always requires that much heat.

**Context for comparison.** [Margolus](https://arxiv.org/abs/2111.00297) counts orthogonal states in unitary evolution. [Yung](https://arxiv.org/abs/quant-ph/0603179) considers transfer speed on a chain, [Song](https://arxiv.org/abs/2609.23633) polynomial Hamiltonians for perfect transfer and [Sarkar and Ghosh](https://arxiv.org/abs/2501.12000) interaction locality in battery charging. Our question specifies a receiver and asks which records are separately readable. No historical priority is claimed.

**Scope and audit.** The [Lean theorem](../../collection/Inside-Relay/RelayLaw.lean#L112) carries the preceding finite programme and the conditional results of Sections 2 through 5. The tensor interpretation, laboratory protocol and Sections 6 through 8 require separate scrutiny. The [checks](Checks.md) give exact boundaries. This is a finite quantum model. The result leaves open which interactions exist, how a subsystem is selected as a reader and whether any record is experienced.
