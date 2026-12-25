# One alarm for a candidate energy law

**Daniel John Murray · The Bounded Observer · R157 · Research draft · 25 December 2026**

[Interactive experiment](index.html) · [Motion and geometry](Motion.md) · [Finite clock](Apparatus.md) · [Bench proposal](Bench.md) · [Observation cost](Limit.md) · [Proof file](Port.lean) · [Reproduce](Checks.md)

Can a small instrument inside a quantum model test the rule that relates energy to motion? Give it a single starting state and one light. Arrange the paths so that amplitudes arriving at the light cancel if the rule holds. The challenge is the converse. A defect might sit on an internal branch that the first comparison never visits.

**Result.** In a finite affine model there is one fixed Hermitian network whose alarm stays exactly dark on a time interval if and only if the proposed law holds everywhere the starting state can reach. All its couplings are linear combinations of the generators and the identity. In three dimensions it uses 105 ports, each carrying a copy of the internal state space. Only the port count is independent of internal dimension. The instrument needs coherent access to those couplings.

**A second result concerns the instrument itself.** If it travels under the proposed law, even a perfectly known average alarm reading cannot distinguish that law from a broad family of alternatives. The relative timing of three of its frequencies contains information the mean loses. In three dimensions six directions can then determine a candidate spatial quadratic form up to scale. Five more directions test the fit in our [numerical example](shell.txt). This gives a way to propose part of what the first test must take as input. Relating two instruments still requires a physical comparison.

These are conditional mathematical results with simulated examples. They leave open the origin of quantum evolution, the availability of the couplings, the choice of matter content and the identification of the physical law in nature.

## 1. What is being tested?

Use a finite-dimensional complex Hilbert space, a unit vector $\psi$ and Hermitian generators

$$
H(p)=B+\sum_{i=1}^d p_i A_i,\qquad d\ge 2 .
$$

Assume additive real settings with a chosen basis and units. No spatial dot product is built into those labels. Choose a **candidate** affine centre $\mu+\ell(p)$, a real symmetric positive definite matrix $G=(g_{ij})$ and real constants $b_i$. Write $D=B-\mu I$, $X_i=A_i-\ell(e_i)I$, $X(p)=\sum_i p_iX_i$, and $G(v,w)=v^TGw$. Choose common dimensionless units for the couplings. The reachable space $U$ is the span of every word in $D,X_i$ applied to $\psi$, including the empty word. It reduces the Hermitian generators.

Stack the following operator defects into one column $R$.

```math
R_{ii}=X_i^2-g_{ii}I,\quad R_{ij}=X_iX_j+X_jX_i-2g_{ij}I\quad(i<j),\quad
R_{i0}=X_iD+DX_i-2b_i I.
```

Our target is $`R|_U=0`$. Equivalently, with $z=G^{-1}b$ and $M=D-X(z)$, the centred generator is $X(p+z)+M$ on $U$, with $`\{X(p),X(q)\}=2G(p,q)I`$ and $`\{X(p),M\}=0`$. Expanding gives

$$
[H(p)-(\mu+\ell(p))I]^2=G(p+z,p+z)I+M^2.
$$

Conversely, comparing coefficients of the squared identity gives all defects. The mass operator squared commutes with every generator on $U$. Its eigenvalues determine the squared rest gaps. No particular multiplicities or masses follow. See the [R155 comparison theorem](https://github.com/thantiklermcirony/bounded-observer/blob/611d6ca45a2452edc14d56600434e4c4d5c3e44b/papers/relay-2026-12-25/Inside-R155/README.md) for different sufficient conditions and physical premises. R156 uses preparation histories and ideal moments up to order four. Here the output is a population. Estimating it is still an experiment with repeated preparations.

## 2. Wiring the instrument

Make a tree of the proper subsets $u$ of $`\{1,\ldots,d\}`$. The empty set is the root. Delete the largest element to find a parent. Attach a source port to each vertex. The source matrix $T$ has hopping $X_i$ in both directions on the edge that adds $i$ and a term $D$ at the root alone.

At every vertex add $d+2$ arm ports and $d(d+3)/2$ alarm ports. Define the two local maps

$$
P x=(x,Dx,X_1x,\ldots,X_dx),
$$

```math
K(r,s,a_1,\ldots,a_d)=
\left((X_i a_i-g_{ii}r)_i,\ (X_j a_i+X_i a_j-2g_{ij}r)_{i<j},\
(X_i s+D a_i-2b_i r)_i\right).
```

Use the same symbols for the direct sums over vertices. The full constant Hamiltonian and the two useful products are

```math
\mathcal H=\begin{pmatrix}T&P^\dagger&0\\P&0&K^\dagger\\0&K&0\end{pmatrix},
\qquad KP=\bigoplus_u R,\qquad P^\dagger P=\bigoplus_u (I+D^2+\sum_i X_i^2).
```

This uses $(2^d-1)(d+2)(d+3)/2$ ports. Start with only $\psi$ in the root source, denoted $o$. Let $Q$ project onto all alarm ports. Read the probability $`p(t)=\|Q e^{-it\mathcal H}o\|^2`$. A single binary question suffices at readout because the alarm ports are mutually orthogonal. Use fresh runs. Repeated projective monitoring during a run would change this calculation.

## 3. Why the last subset can be omitted

For $`u=\{i_1<\cdots<i_r\}`$ set $X_u=X_{i_r}\cdots X_{i_1}$. Call $X_uD^k\psi$ a test vector of grade $r+k$ when $u$ is proper and $k\ge0$. Let $W$ be their span. Suppose $R$ vanishes on $W$.

1. Every word of at most $d-1$ spatial letters applied to $D^k\psi$ belongs to $W$. Sort adjacent letters into decreasing order from left to right, replacing a repeated pair by its square. At a swap the additional term has two fewer letters. Use the rightmost offending pair so the suffix is already ordered and without repeats. Thus each use of a relation is on a vector in $W$. Induct on length and then inversions. Pushing $D$ through an ordered word uses $DX_i v=2b_i v-X_i Dv$ on its suffix. This gives $DW\subseteq W$.
2. Let $L$ include one more spatial layer, the span of all words of at most $d$ spatial letters on $D^k\psi$. For **each** $i$, $L=W+X_iW$. Sort a word of length $d$. Repetitions reduce the length. Otherwise every index occurs, and moving $i$ to the left leaves a shorter word behind it. The suffix at any swap has at most $d-2$ letters.
3. Now $X_i L\subseteq L$ by the square rule on $W$. The mixed rule on $W$ gives $DL\subseteq L$ from the same decomposition. Since $\psi\in L\subseteq U$, this proves $L=U$.
4. The square rule extends to $L$ because $X_i^2$ commutes with $X_i$. For $Y=D$ or $X_j$, the commutator $`[\{X_i,Y\},X_i]=YX_i^2-X_i^2Y`$ vanishes on $L$ by invariance. Hence the corresponding mixed rule extends from $W$ to $W+X_i W=L$ as well.

It is enough to reach these test vectors. We still need to show that a single source with many possible backtracks actually tests each one.

## 4. The first signal

Write $(x_n,a_n,q_n)=\mathcal H^n o$ for source, arm and alarm amplitudes. We have $q_0=q_1=0$. Whenever $q_n=0$, eliminating the arms gives

$$
x_{n+2}=T x_{n+1}+P^\dagger P x_n,\qquad q_{n+2}=KP x_n.
$$

Set $a=1+\sum_i g_{ii}$. Define scalar polynomials $F_{u,k}(t)$ as zero for $k<0$, then by increasing $k$ and within it increasing depth $r=|u|$. In the sum, $u+i$ ranges over the children.

```math
F_{u,k}=\mathbf 1_{u=\varnothing,k=0}
+\begin{cases} t F_{u,k-1}&u=\varnothing\\ F_{\mathrm{parent}(u),k}&u\ne\varnothing\end{cases}
+\sum_{u+i}g_{ii}F_{u+i,k-2}+(a+t^2)F_{u,k-2}.
```

For $k\ge0$ the degree is $k$. The coefficient $\gamma_{r,k}$ of $t^k$ is positive and depends only on $r,k$. At the root those coefficients start with $1,1$ and follow the Fibonacci recursion. At depth $r>0$ take the coefficient at depth $r-1$ and add the one two steps earlier at depth $r$. Consequently

$$
\gamma_{r,k}=[y^k]\frac{1}{(1-y-y^2)(1-y^2)^r}.
$$

**Claim.** If all test vectors below grade $n$ satisfy the rules, then the actual source at power $n$ and the alarm two powers later have components

$$
x_n(u)=X_u F_{u,n-r}(D)\psi,\qquad
q_{n+2}(u)=\gamma_{r,n-r} R X_u D^{n-r}\psi
$$

for $r\le n$, and both components vanish for $r>n$.

**Proof.** The first two source powers follow from the root initialization and $T$. Proceed by induction. The earlier alarm powers vanish by the claim at lower grades, so the elimination formula applies. A forward edge adds the next letter. A return from a child removes its last added letter by the square rule on the shorter suffix. The root can also wait one step with $D$. The two-step bounce through the arms replaces $P^\dagger P$ on the earlier source by $aI+D^2$.

For that bounce we need $D^2X_i v=X_i D^2v$. Subtract the mixed identity on $Dv$ from $D$ applied to the same identity on $v$. Both uses are valid. The bounce starts at grade at most $n-2$, and pushing one $D$ through any ordered suffix expresses $Dv$ using test vectors of grade at most one higher. Every relation used here is below grade $n$. The four contributions give exactly the polynomial recursion. Finally $KP$ kills the lower polynomial terms at every vertex by the lower-grade hypothesis. This proves the claim, including the initial alarm computation.

Thus no first failure can disappear through a cancellation between different vertices. If the first failed grade is $n$, the first nonzero alarm power is $m=n+2$ and

```math
p(t)=\frac{\|q_m\|^2}{(m!)^2}t^{2m}+O(t^{2m+1}).
```

The amplitude is analytic in time. Zero probability throughout any open interval, or zero mean for a sampling density positive there, implies every alarm power vanishes. By the claim and section 3 this is equivalent to the proposed law on $U$. Conversely all the rules on $U$ imply all alarm powers vanish and hence $p(t)=0$ everywhere. A zero at a single chosen time has no such implication.

## 5. A sharp bound and an arbitrarily faint defect

Let $s$ be the dimension of the span of $D^k\psi$, equivalently the number of distinct rest energies seen from $\psi$ at setting zero. The first $s$ powers span it by polynomial reduction. Since $r\le d-1$, **a failing law must first register by power $d+s$**. This is a bound on Taylor order for this network. It says nothing about a detector's noise floor.

Here is a family attaining the bound. Label basis states by a subset $S$ of the $d$ indices and a chain position $`0\le j<s`$. Start at the empty subset and position zero. Let $X_i$ toggle membership of $i$ with sign $`(-1)^{\#\{l\in S:l<i\}}`$. Let $\Pi$ multiply by $(-1)^{|S|}$, $J=2I+h A_{\rm path}$ with nearest-neighbour adjacency, and $f$ denote the full subset at position $s-1$. Take

```math
D=\Pi\otimes J+\delta |f\rangle\langle f|,\qquad
0<h\le1/2,\quad 0\le\delta<1,\qquad G=I,\quad b=0.
```

At zero shift the rules follow by the signs. The unshifted square is $I\otimes J^2+\sum_i p_i^2 I$, so the gap to zero stays at least $1-\delta$ even after the shift. The chain powers on the input span its $s$ positions because each step has a nonzero new leading entry. Toggling then reaches every basis state.

For positive shift only the mixed rules fail. They cannot be repaired by changing the affine centre. A tilt would leave a nonscalar spatial square. On a toggle edge away from the shifted state the mixed rule forces zero constant recentering and zero scalar term. An edge incident to $f$ then contradicts it. A proper subset test vector first encounters the defect when missing just one index and reaching the far end. This requires $r=d-1$, $k=s-1$. Each of the $d$ such vectors supplies one alarm of magnitude $\gamma_{d-1,s-1}\delta h^{s-1}$. Therefore

```math
m=d+s,\qquad \|q_m\|^2=d\gamma_{d-1,s-1}^2\delta^2 h^{2(s-1)}.
```

At $d=2,s=1,\delta=1/2$ the probability starts with $t^6/72$. [Exact sparse powers](check.txt) check 15 examples and their controls. For fixed $d,s>1$ and fixed positive defect, taking $h$ towards zero makes every finite-duration alarm arbitrarily small by continuity. At $h=0$ the defective site is unreachable. Thus a uniformly large operator defect on the cyclic space need not imply an accessible alarm. The [separate observation bound](Limit.md) treats a different menu, including adaptive ideal energy measurements.

## 6. What a finite reading can certify

Use $`H_*=\mathcal H/M_*`$ with a known positive $`M_*\ge\|\mathcal H\|`$. Time below is in these rescaled units. Let $`F(t)=Qe^{-itH_*}o`$. For an integer $L\ge1$ and step $a>0$ take a uniform random choice from the grid $0,a,\ldots,La$ in each fresh run. Its ideal click probability is $`\bar P=(L+1)^{-1}\sum_{j=0}^L\|F(ja)\|^2`$. For $1\le r\le L$,

```math
\|QH_*^r o\|\le
\frac{\sqrt{(L+1)\binom{2r}{r}\bar P}}{a^r}+\frac{ra}{2}.
```

Indeed the divided forward difference of order $r$ is the average of $F^{(r)}$ at the sum of $r$ uniform independent delays in $[0,a]$. This follows by applying the fundamental theorem of calculus once per difference. The next derivative has norm at most one, so replacing the average by the value at zero costs at most the mean delay. Bound the difference sum by Cauchy–Schwarz and $\sum_j\binom{r}{j}^2=\binom{2r}{r}$.

With independent identically distributed runs and a verified absolute probability bias at most $\epsilon$, zero clicks in $N$ runs give the one-sided $1-\alpha$ upper confidence limit $\min(1,1-\alpha^{1/N}+\epsilon)$ on $\bar P$, by inverting the probability of zero clicks. The bound controls the occupied input and the chosen powers. It may be vacuous.

In the other direction, suppose the first nonzero power is $m$ with $`A=\|QH_*^m o\|`$. The integral Taylor remainder has norm at most $t^{m+1}/(m+1)!$. For $`0<t\le(m+1)A/2`$, the click probability is at least $A^2t^{2m}/(4(m!)^2)$. A useful uniform design would need independent information about the order and strength.

## 7. What has to exist physically

* [Apparatus](Apparatus.md) gives a finite Hamiltonian clock with a finite readout window and a bias allowance. The hidden-spin example shows why changing momentum alone can be insufficient. Access to the whole generator as a controllable coupling is a substantive premise. There is no claim of permanent recording, free preparation or autonomous resetting.
* [Bench](Bench.md) reduces a particular 120-dimensional network to 11 levels for a pair of programmed examples. It compares a more sensitive pulse design. Simulating the two matrices tests the instrument design. Whether actual particles satisfy the law is a separate experiment.
* [Motion](Motion.md) explains how to compare gap ratios without matching two clock rates. It assumes access to labelled transitions, a common momentum within each preparation, and sufficiently stable readout.
* [Verification](Checks.md) separates formal algebra, written proofs, exact finite checks and floating calculations.

There is prior work on [interference between orders of operations](https://www.nature.com/articles/ncomms8913) and [dark states in quantum detection](https://arxiv.org/abs/1906.08112). The specific question here is how a single fixed linear network tests a family of generator identities on its entire cyclic space. The measurement schedules and hypotheses matter when comparing results.
