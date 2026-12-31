# Can all the reported outcomes come from one measurement?

**Bounded Observer R551 · Written mathematics**

[Exact calculations](joint.py) · [Replay](joint.txt)

Suppose an apparatus can report red, amber or green. We know how often each colour appears in ordinary use. Someone proposes a second distribution for the same apparatus after uniformly reassigning its selector. Every yes-or-no question about the colours might pass the R551 probability bounds, even though no single measurement gives those two distributions.

There is an exact joint test. Its proof also shows why the symmetric simplex used for the binary bounds works for every finite list of outcomes. One channel sends its pair of states to any other admissible pair at the same selector size and uniform-component probability.

## 1. What is compared

Use a finite-dimensional Hilbert space, real or complex. Write $[v]=|v\rangle\langle v|$ even for an unnormalized vector. Let $G$ be a group of size $m\ge2$, with identity $e$. Take unit vectors $z_g$ whose Gram matrix is invariant under simultaneous left translation. Set

```math
 z=z_e,\qquad u=\frac1m\sum_g z_g,\qquad p=\|u\|^2,
 \qquad \rho_0=[z],\qquad \rho_1=\frac1m\sum_g[z_g].
```

An experiment here has two possible preparations, ordinary and reassigned. A single measurement with effects $M_i\ge0$, $\sum_i M_i=I$, gives the two report distributions $r_i=\mathrm{Tr}(M_i\rho_0)$ and $q_i=\mathrm{Tr}(M_i\rho_1)$. The reassignment includes the identity and its label is hidden from the measurement. The list of reports is finite. We ask for existence over preparations and measurements at fixed $m,p$. A given device may have further restrictions.

**Selector interpretation.** For a selector $S$ with basis indexed by $G$ and arbitrary memory $E$, purify their joint state $\omega$ to $z$. Translate only the selector basis by $g$ to get $z_g$. Averaging these translations as operators projects onto the uniform selector vector $|+\rangle=m^{-1/2}\sum_s|s\rangle$, so $p$ is its probability before the response. If the response reads the selector as a classical control, its effects are block diagonal in this basis. For such effects the two effective inputs are

```math
 (\Delta_S\otimes{\rm id})(\omega),\qquad
 (I_S/m)\otimes\mathrm{Tr}_S\omega,
```

where $\Delta_S$ discards the off-diagonal selector blocks. Each original diagonal block is assigned to each label once in the average. Memory is retained. These two inputs follow from the pair above by dephasing and discarding the purification. For a general coherent response, averaging translations can preserve coherences. For instance, a uniform pure selector passes a projection onto itself with probability one after any translation and only $1/m$ after replacement by $I_S/m$.

## 2. One experiment simulates the others

Translation invariance gives $\langle z_g,u\rangle=p$ for every $g$ by averaging the common value. Put

```math
 b=\frac{mu-z}{m-1},\quad
 c=\langle z,b\rangle=\frac{mp-1}{m-1},\quad
 d=\|b\|^2=p+\frac{1-p}{(m-1)^2}.
```

In particular $d>0$ and $d-c^2=m^2p(1-p)/(m-1)^2$. Subtracting the mean of the nonidentity vectors gives

```math
 \rho_1=\frac{[z]+(m-1)[b]}m+R,\qquad
 R=\frac1m\sum_{g\ne e}[z_g-b]\ge0,\qquad
 \tau=\mathrm{Tr}\,R=\frac{m-2}{m-1}(1-p).
```

In general $R$ can have support along $z$. A symmetric preparation puts this entire residual on a separate subspace.

Choose a unit vector $a$ perpendicular to the unit vertices $v_g$ of a regular simplex, with $\sum_g v_g=0$ and $\langle v_g,v_h\rangle=-1/(m-1)$ for $g\ne h$. For example normalize the centred coordinate vectors in $\mathbb R^m$ and take $a$ along the all-ones vector. Define

```math
 z_g^*=\sqrt p\,a+\sqrt{1-p}\,v_g .
```

Use stars for the associated quantities, including $`z^*=z_e^*`$. This is the geometry of the quantum pyramids of [Englert and Řeháček, Eqs. 3–5](https://arxiv.org/pdf/0905.0510). Each nonidentity vertex has the same inner product with $`z^*`$. Consequently each $`z_g^*-b^*`$ for $g\ne e$ is perpendicular to $`z^*`$ and to $`u^*`$, hence also to $`b^*`$. Thus $`R^*`$ lives on the orthogonal complement of $`P=\mathrm{span}\{z^*,b^*\}`$.

**Comparison theorem.** There is a single completely positive trace-preserving map sending $`\rho_0^*,\rho_1^*`$ to $\rho_0,\rho_1$ respectively. Indeed the two ordered vector pairs have Gram matrix

```math
 \begin{pmatrix}1&c\\c&d\end{pmatrix}.
```

There is therefore an isometry $V$ from $P$ onto $`\mathrm{span}\{z,b\}`$ taking the first pair to the second, including when the spans have dimension one. For $\Pi$ the projection onto $P$ take

```math
 \Phi(X)=V\Pi X\Pi V^\dagger+
     \mathrm{Tr}\big((I-\Pi)X\big)\,\sigma,
 \qquad
 \sigma=R/\tau\quad\text{if }\tau>0 .
```

When $\tau=0$ choose any output density matrix for $\sigma$. This channel measures the two subspaces. It retains the first outcome through $V$ and prepares $\sigma$ for the other. Applying it to the displayed decomposition proves the claim. In particular every measurement on the output can be performed on the source by first applying the channel. This is statistical comparison in the sense of [Buscemi](https://arxiv.org/abs/1004.3794). The channel depends on the target experiment. It need only reproduce the two preparations, with no promise for the individual shifts.

**Attainment with a classical control.** Prepare $`m^{-1/2}\sum_s|s\rangle z_s^*`$ on selector and memory. Its uniform-port probability is $p$. At the reported selector label $s$, apply a permutation of the simplex vertices on memory taking $`z_s^*`$ to $`z_e^*`$. In ordinary use the result is $`[z^*]`$. After reassignment every label carries $`\rho_1^*`$, which the permutation leaves invariant. Thus the symmetric pair is available even with block diagonal response effects. The channel proof and this construction together establish the same feasible set for the abstract orbit problem and the controlled-selector problem. All extremal geometry and the measurement construction below can be realized over the reals.

## 3. One test for an entire distribution

Given two probability vectors $r,q$ on the same reports, set $h_i=(m q_i-r_i)/(m-1)$. These are the proposed probabilities conditional on a nonidentity reassignment. **The pair is feasible exactly when**

```math
 \boxed{\quad
 \exists\,y_i\ \text{with}\ 0\le y_i\le h_i,\qquad
 \sum_i y_i=d,\qquad \sum_i\sqrt{r_i y_i}\ge |c| .
 \quad}
```

**Necessity.** Take $y_i=\langle b,M_i b\rangle$. The residual $R$ is positive, giving the upper limits $h_i$. Completeness gives the sum $d$. Apply Cauchy–Schwarz to $M_i^{1/2}z,M_i^{1/2}b$ and sum to bound $|\langle z,b\rangle|$.

**Sufficiency.** Work with the symmetric pair. Choose real numbers $w_i$ adding to $c$ with $|w_i|\le\sqrt{r_i y_i}$. Use $w_i=c\sqrt{r_i y_i}/\sum_j\sqrt{r_j y_j}$ when the denominator is positive and zero otherwise. The matrices

```math
 B_i=\begin{pmatrix} r_i&w_i\\w_i&y_i\end{pmatrix}
```

are positive semidefinite and add to the Gram matrix of $`z^*,b^*`$. Write $v=(\alpha,\beta)^{\mathsf T}$. They define effects on $P$ by giving the quadratic form on $`\alpha z^*+\beta b^*`$ the value $v^\dagger B_i v$. Every linear dependence is in the kernel of every $B_i$ since they are positive and sum to the Gram matrix. This makes the forms well defined, positive and summing to the squared norm.

On $P^\perp$ use scalar effects with weights

$$
 \frac{(m-1)(h_i-y_i)}{m\tau}
$$

when $\tau>0$. These are nonnegative and sum to one by the trace identity. For $\tau=0$ we have $y=h$ and may use any probability weights. Combining the two subspaces gives the desired $r,q$. The square-root inequality on the first subspace is the two-pure-input fidelity criterion for classical outputs applied to $z,b/\sqrt d$ with distributions $r,y/d$. See [Chefles, Jozsa and Winter, Lemma 1](https://arxiv.org/pdf/quant-ph/0307227).

**Computation.** Reject any negative $h_i$. To maximize the overlap, allocate $y_i=\min(h_i,\lambda r_i)$ on positive $r_i$, choosing $\lambda$ to reach total $d$ if possible. If those capacities sum to less than $d$, fill them all and place the rest on zero $r_i$. This rule follows by concavity. At any uncapped positive entry the derivative is $1/(2\sqrt\lambda)$ and at a positive capped entry it is at least as large. Moving mass away from the latter cannot help. Entries with zero capacity are fixed. Sorting by $h_i/r_i$ implements the rule.

**Binary reports.** For an event with ordinary probability $r$, the minimum reassigned probability is

```math
 L_m(p,r)=\frac r m+\frac{m-1}{m}
 \left(\max\{0,|c|\sqrt r-\sqrt{d-c^2}\sqrt{1-r}\}\right)^2.
```

The residual may be rejected entirely while minimizing. On $P$, the two-vector test gives the displayed square for minimum accepted mass of $`b^*`$. This follows by taking the least $y$ satisfying $\sqrt{ry}+\sqrt{(1-r)(d-y)}\ge|c|$ on $[0,d]$. Equivalently apply [Lewandowska et al., Theorem 1, Eq. 19](https://pmc.ncbi.nlm.nih.gov/articles/PMC7878518/) to $`z^*,b^*/\sqrt d`$ with type-I allowance $1-r$, scaling the accepting effect if necessary in the zero branch. Complementation gives the upper limit $1-L_m(p,1-r)$ and mixing fills the interval.

## 4. Three colours can disagree with every binary verdict

For $m=2$ we have $d=1$, $\tau=0$, $y=h=2q-r$ and $c=2p-1$. Take $p=4/5$ and propose

| Report | Ordinary $r$ | Reassigned $q$ | Flipped $h$ |
|---|---:|---:|---:|
| Red | $1/2$ | $1/4$ | $0$ |
| Amber | $1/2$ | $1/2$ | $1/2$ |
| Green | $0$ | $1/4$ | $1/2$ |

The overlap of $r,h$ after any binary grouping is at least $1/\sqrt2$. Each question passes since $1/\sqrt2>3/5$. For the full report only amber contributes, giving $1/2<3/5$. The proposed distributions cannot coexist. This persists with positive entries. Mixing each column with the uniform distribution at weight $3/500$ preserves the binary verdicts by convexity, while the joint overlap becomes $(499+2\sqrt{998})/1000<3/5$.

**Exactly when can this happen?** For $`0<p<1`$ and $p\ne1/m$ write $f=|c|/\sqrt d$, so $`0<f<1`$. Choose $`f^2<t<f`$, for example $t=2f^2/(1+f^2)$. Set

$$
 r=(1-t,t,0),\qquad h=(0,dt,1-dt),\qquad q=\frac{r+(m-1)h}{m}.
$$

Only the middle entry can contribute to the joint overlap and its maximum contribution is $t\sqrt d<|c|$. Yet grouping $r$ and the allowable allocation $y=(0,dt,d(1-t))$ into any event and its complement gives overlap $\sqrt{dt}$ or $\sqrt d$, both above $|c|$. Thus even all binary questions together miss the obstruction. Three reports are minimal since two reports already constitute one binary question. The general failure of binary testing to settle comparison for noncommuting state pairs is treated by [Jenčová, Theorem 6](https://arxiv.org/pdf/1110.4792).

At $p=1/m$ the condition reduces to $q_i\ge r_i/m$. At $p=0,1$ we have $c^2=d$ and equality in Cauchy–Schwarz forces $y_i=d r_i$. This gives $q_i\ge r_i/(m-1)$ at zero and $q=r$ at one. In all three exceptional cases the individual report bounds suffice. In particular both endpoints give $q=r$ for two selector values.

The [calculation](joint.py) checks the channel on explicit cyclic orbits, including targets where $R$ overlaps $z$. It compares binary feasibility with the interval by exact rational arithmetic, checks all eight events of the table and tests the general construction at several selector sizes. The proofs above are independent of these finite checks.
