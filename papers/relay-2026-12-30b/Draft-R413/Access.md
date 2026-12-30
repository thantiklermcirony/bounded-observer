# What earns the right to assume a contraction?

**Daniel John Murray · Bounded Observer R413 · 30 December 2026 · Written arguments for review**

[Earlier depth problem](../Draft-R412/Depth.md) · [Two travellers](https://github.com/thantiklermcirony/bounded-observer/blob/813471b14a834754a7b7d99a76dc447299d975b3/papers/relay-2026-12-30/Draft-R411/Pair.md) · [Synthetic checks](access.py) · [Transcript](access.txt)

A finite list of readings can fit inside the unit disk while already requiring a hidden gain greater than one. A different conclusion follows if **every** word can be read as a raw interference amplitude. This note gives a test for that distinction, an exact finite optimization for a particular future question, and the memory required to realize the experiment without resetting after each command.

## 1. A promise that follows from the measurement

Let a finite alphabet have a reversal $`s\mapsto s^*`$, including possible self-reversing letters. Use the free involutive monoid, with reversal reversing word order, and $d=W(1)>0$. Suppose the ordinary kernel $`W(u^*v)`$ is positive on every finite list. As in R412, quotient the complex word span by its zero vectors, let $\xi=[1]$, and define $T_s[v]=[sv]$. The operators on this common dense domain satisfy $`\langle T_{s^*}x,y\rangle=\langle x,T_sy\rangle`$. No norm bound or finite rank is assumed. Inner products are linear on the right.

**Theorem.** Write $`b=s^*s`$. With infinite norm allowed,

```math
 \|T_s\|=\sup_{v\ {\rm word}}\limsup_{j\to\infty}
          W(v^*b^jv)^{1/(2j)} . \tag{1}
```

In particular a global bound on raw complex returns, even by an unspecified finite constant, forces contraction of every letter.

**Proof.** Put $`B=T_{s^*}T_s`$. The moments are nonnegative by writing even powers as squared norms and odd powers as squared norms after applying $T_s$. If $T_s$ is bounded, its adjoint restricts to $`T_{s^*}`$, so the right side is at most its norm. For the reverse implication let the right side be a finite $g$. For each word vector $v$,
$`\|B^j[v]\|^2=W(v^*b^{2j}v)`$.
Consequently $`\limsup_j\|B^j x\|^{1/j}\le g^2`$ for every finite mixture $x$, by the triangle inequality. For unit $x$, symmetry and Cauchy–Schwarz give $`\|B^j x\|^2\le\|B^{2j}x\|`$. Iterate on dyadic powers to obtain $`\|Bx\|\le g^2`$, and then $`\|T_sx\|^2=\langle x,Bx\rangle\le g^2`$. This proves (1), including the unbounded case.

For a normalized interferometer reading $W(w)/d$, preparing one control branch idle and the other active gives the two signed means of Pauli $X,Y$ on separate fresh trials. Their complex combination is bounded by one. This removes a separate contraction axiom **if** a common calibration applies to arbitrary words and ordinary positivity is trusted. Conditioning on detector success, reweighting by a word-dependent gain, or measuring only selected words needs its own analysis. In particular, a finite table of probabilities cannot by itself establish the global premise.

**Failure control.** For a self-reversing letter take the launch spectral distribution with mass $1-p$ at 0 and $p$ at $M>1$. Its normalized moments are $W(1)=1$ and $W(x^j)=pM^j$ for $j>0$. It is positive. With $p=\epsilon M^{-h}$, $0<\epsilon<1$, it agrees with the zero letter within $\epsilon$ through depth $h$. The next error $\epsilon M$ is arbitrarily large. Even full exchange positivity alone permits amplification, since the one-dimensional scalar matrix $M$ defines a lawful trace. In contrast, a genuine inverse relation $`s^*s=ss^*=1`$ in the represented monoid forces unitarity already by ordinary positivity.

## 2. What can actually be checked at finite depth?

There are two useful questions. Can **any** ordinary positive contractive model match these noisy data? What is the largest possible value of a specified later reading across that class? Both have finite exact answers with no competing dimension bound.

Use one complex unknown $z_w$ for each word up to the proposed horizon, with $z_1=d$, $`z_{w^*}=\overline{z_w}`$. Repeated occurrences of a word use the same variable. For words of length at most $r$ write

```math
 G_r(u,v)=z_{u^*v},\qquad B_s(u,v)=z_{u^*sv}.
```

Only form matrices for which the displayed entries are available. In the odd test $B_s$ is indexed like $G_r$.

**Odd horizon $2r+1$.** The necessary and sufficient conditions are $G_r\succeq0$ and, for every letter,

```math
 \begin{pmatrix}G_r&B_s\\B_s^\dagger&G_r\end{pmatrix}\succeq0. \tag{2}
```

**Even horizon $2r$ with $r\ge1$.** They are $G_r\succeq0$ and, for every letter,

```math
 [z_{u^*v}-z_{u^*s^*sv}]_{|u|,|v|\le r-1}\succeq0 . \tag{3}
```

In either case the least Hilbert dimension for this **vector** representation of the specified table is $`\mathrm{rank}\,G_r`$.

**Odd proof.** Necessity follows from the contraction inequality on finite mixtures. For sufficiency realize $G_r$ by vectors $[u]$ spanning a space $H$. Positivity of the block matrix gives
$|a^\dagger B_s c|^2\le(a^\dagger G_r a)(c^\dagger G_r c)$.
Thus $B_s$ defines a well-defined contraction by $\langle[u],T_s[v]\rangle=B_s(u,v)$, even if $G_r$ is singular. Reversal gives the adjoint. On shorter columns $`|v|<r`$ this forces $T_s[v]=[sv]$ by pairing with a spanning set. Starting at $[1]$ produces every listed column. Split any queried word into $`u^*v`$ or $`u^*sv`$ to recover its scalar. Matrix products give a global extension.

**Even proof.** Necessity follows by computing the norm lost under $T_s$. For sufficiency let $D$ be the span of the columns of length at most $r-1$ in $H$. By (3), the prescribed column $[v]\mapsto[sv]$ gives a contraction $D\to H$. The prescription for $`s^*`$ supplies the first block row by taking adjoints. Their common corner agrees by word concatenation. In $D\oplus D^\perp$ we must complete

```math
 \begin{pmatrix}A&B\\ C&?\end{pmatrix},
 \qquad C^\dagger C\le I-A^\dagger A,\quad BB^\dagger\le I-AA^\dagger .
```

Put $D_A=(I-A^\dagger A)^{1/2}$. Write $C=F D_A$ and $B=D_{A^\dagger}E$ with contractions $F,E$. Indeed $D_A x\mapsto Cx$ is well-defined and contractive on the range, and can be made zero on its orthogonal complement. Do the same for $B^\dagger$. A completion is

```math
 \begin{pmatrix}I&0\\0&F\end{pmatrix}
 \begin{pmatrix}A&D_{A^\dagger}\\D_A&-A^\dagger\end{pmatrix}
 \begin{pmatrix}I&0\\0&E\end{pmatrix}.
```

The middle matrix is unitary by a singular value decomposition of $A$. The outside factors map between $H$ and $D\oplus D$. Use the adjoint completion for the reversed label. For a self-reversing letter $A=A^\dagger$, $B=C^\dagger$ and choosing $E=F^\dagger$ makes the completion self-adjoint. Splitting at the middle recovers each word. This is an application of classical norm-preserving matrix completion. [Davis, Kahan and Weinberger](https://doi.org/10.1137/0719029)

Both constructions attain the Gram rank, and any realization needs at least that many dimensions for its columns. No commutation, trace or other monoid relations have been imposed.

**Use with uncertainty.** Include every observed word and the desired longer word in the horizon. Impose closed error boxes on the real and imaginary parts of the observed variables. Maximize and minimize any fixed real linear reading, for instance the real part of the future return after a specified phase rotation. These are semidefinite programs. Every feasible assignment extends, so their extrema are exact for this class. They are attained whenever feasible because $|z_w|\le d$ by the proof and the constraints are closed. No guarantee of fast solution, reliable floating-point feasibility at a singular boundary, or coverage of the true values by a particular error box is assumed. The number of word variables may grow exponentially.

**Small sharp example.** Use self-reversing letters $x,y$, total one, zero first means, and second moments
$$
 W(x^2)=1/2,\qquad W(y^2)=W(xy)=W(yx)=1/4 .
$$
The exact possible interval for $W(xyx)$ is $[-7/16,7/16]$. Indeed let $u=T_x\xi$, $v=T_y\xi$, both perpendicular to $\xi$. Write
$`T_y=\begin{pmatrix}0&v^\dagger\\v&C\end{pmatrix}`$.
By taking the Schur complements of $I\pm T_y$, contraction is equivalent to
$-(I-vv^\dagger)\le C\le I-vv^\dagger$.
Thus $`|\langle u,Cu\rangle|\le\|u\|^2-|\langle v,u\rangle|^2=7/16`$. Use $u=(1/2,1/2)$, $v=(1/2,0)$ in the complement, take the bottom block of $T_x$ zero and set $C=\theta(I-vv^\dagger)$. Every $\theta\in[-1,1]$ works. At $\theta=2$ the ordinary positive model gives $7/8$. Every individual scalar through depth three still has modulus at most one, yet (2) fails. A test of the **joint** returns rejects a candidate that passes every individual size check.

## 3. Finite controls under a stronger structural promise

**Two travellers.** Under the [R411 decomposition](https://github.com/thantiklermcirony/bounded-observer/blob/813471b14a834754a7b7d99a76dc447299d975b3/papers/relay-2026-12-30/Draft-R411/Pair.md), which includes the full Law as a special case, every block density is at least identity. In the direct sum realization let $T_s$ denote the block matrices and $B=T_s^\dagger T_s$. Every present eigenvalue of $B$ carries mass at least one. Consequently for integer $q\ge1$,

```math
 \|T_s\|\le W(b^q)^{1/(2q)},\qquad
 \|I-B\|^2\le d-2W(b)+W(b^2),\qquad b=s^*s . \tag{4}
```

These follow by resolving $B$ spectrally and retaining its largest relevant summand. The second test detects departure from isometry with at most four letters. Zero forces unitarity in every finite block. Ordinary positivity alone only tests the launch vector in this second formula. For instance $T_s=\mathrm{diag}(1,M)$ with $M>1$, a second letter exchanging the coordinates, and launch in the first coordinate pass the zero test for both letters. After the exchange the gain is $M$.

An improved upper bound using the same four letters is

```math
 \|T_s\|^2\le \mu+\sqrt{(d-1)V},\qquad
 \mu=W(b)/d,\qquad V=W(b^2)/d-\mu^2 .
```

The normalized mass $p$ on the largest eigenvalue $\lambda$ satisfies $p\ge1/d$. If $p<1$, the rest of the spectrum contributes at least $p^2(\lambda-\mu)^2/(1-p)$ to the variance by Cauchy–Schwarz. Including the top mass gives the bound. If $p=1$, equality is immediate. Ordinary traces with one top eigenvalue and all others equal attain it. With uncertain readings maximize the bound over the allowed moment region. This estimate relies on the two-traveller premise for the model being bounded.

**A two-way energy test.** Suppose in finite dimension the action and its adjoint separately obey
$$
 T^\dagger Q T\le aQ,\qquad T Q T^\dagger\le bQ
$$
for one strictly positive quadratic resource $Q$ and nonnegative multipliers. Then $`\|T\|\le(ab)^{1/4}`$. Apply the two bounds to a pair of unit singular vectors $Tx=\sigma y$, $T^\dagger y=\sigma x$ for the largest singular value. The product cancels the positive costs of $x,y$. In particular both bounds with multiplier one force contraction. The first alone allows $Q=\mathrm{diag}(1,4)$ and $T=2|0\rangle\langle1|$, of norm two. A zero-cost direction also defeats the test, since arbitrarily amplifying it can cost nothing. This requires bounds on every vector and its reverse. An average work measurement on one state or a declaration of thermal equilibrium does not establish these inequalities.

**How to charge gain.** Given valid upper bounds $g_s\ge1$ for both models with $`g_{s^*}=g_s`$, divide each letter by $g_s$. An entry $`W(u^*v)`$ is divided by $g_u g_v$ where $g_w$ is the product along $w$. Entrywise calibration errors do not increase. Apply a contraction prediction bound in these units and multiply the answer's absolute error by $g_w$ for the queried word. Persistent gain can cost exponential accuracy.

## 4. Reversible laboratory, lossy commands

Suppose a finite $n$-dimensional space $H$ carries contractions $T_s$, with $`T_{s^*}=T_s^\dagger`$. An apparatus on $K$ uses a fixed isometric embedding $J:H\to K$ and one fixed unitary $U_s$ per command, with no intervening reset. Demand **operator** recovery
$$
 J^\dagger U_w J=T_w\qquad (|w|\le L),\qquad L\ge1. \tag{5}
$$
This is stronger than recovery of a single scalar on a specified launch. In particular, given $`\|\xi\|^2=d`$, a coherent comparison of $J\xi/\sqrt d$ against $U_wJ\xi/\sqrt d$ gives the raw complex mean $W(w)/d$ from the signed control readings. This uses phase control, a common launch, the idle arm and an externally supplied command sequence. No trials are discarded.

**Exact size.** Allow the reverse command to be programmed independently on $K$. Put $r=\max_s\mathrm{rank}(I-T_s^\dagger T_s)$. The least possible dimension of $K$ is
$$
 \boxed{n+Lr}. \tag{6}
$$
The one-operator construction is classical. See [Levy and Shalit, Theorem 1.3](https://arxiv.org/abs/1012.4514). The same auxiliary spaces serve all the letters here. We require no commutation or extra relations among their unitary implementations.

**Construction.** Complete each $T_s$ to a unitary $`\begin{pmatrix}T_s&B_s\\C_s&D_s\end{pmatrix}`$ on $H\oplus\mathbb C^r$ by completing each singular value below one with a two-dimensional rotation and padding unused coordinates by identity. Take $K=H\oplus(\mathbb C^r)^{\oplus L}$, with the natural embedding. For each command use
$$
 (x,z_1,\ldots,z_L)\longmapsto
 (T_s x+B_s z_L,\ C_s x+D_s z_L,\ z_1,\ldots,z_{L-1}).
$$
Each step is unitary, and the last input slot is zero on the first $L$ steps from $JH$. Thus any mixed sequence gives (5). In particular the squared norm that leaves the first component is exactly the lost probability. Control of the whole apparatus remains reversible.

**Lower bound with errors.** Take one letter with $T=T_s$, $U=U_s$. Consider the Gram matrix of the $L+1$ column blocks $J,UJ,\ldots,U^LJ$. Its $(i,j)$ block for $i\le j$ is $J^\dagger U^{j-i}J$. Replace those blocks by $T^{j-i}$ and the opposite blocks by adjoints to form the ideal Gram matrix $G$. On the right subtract each preceding original column block times $T$ from its successor. The transformation $F$ is identity with $-T$ on the first block superdiagonal, hence invertible with $`\|F\|\le1+\|T\|`$. Direct multiplication gives
$$
 F^\dagger G F=\mathrm{diag}(I,I-T^\dagger T,\ldots,I-T^\dagger T).
$$
At zero error the rank is $`n+L\,\mathrm{rank}(I-T^\dagger T)`$. The actual Gram rank cannot exceed $\dim K$. Taking the worst letter proves (6).

If each power compression through $L$ has operator-norm error at most $\epsilon$, the Gram error has norm at most $L\epsilon$ by the off-diagonal block row and column sums. The transformed error is at most $`\gamma=L\epsilon(1+\|T\|)^2`$. For $\gamma<1$ we still have

```math
 \dim K\ge n+L\,\#\{\text{eigenvalues of } I-T^\dagger T\text{ greater than }\gamma\}
```

counting multiplicity, since the transformed actual Gram is strictly positive on the indicated subspace. This statement requires control of the operator compressions. A single interference amplitude does not supply it.

**Control that fails.** If a laboratory instead uses $`U_{s^*}=U_s^\dagger`$ on the **whole** apparatus, then $`J^\dagger U_{s^*}U_sJ=I`$. For $L\ge2$ this forces $T_s^\dagger T_s=I$ in (5). The exact operator discrepancy at that pair is $`\|I-T_s^\dagger T_s\|`$. Reversing the entire apparatus can return precisely the amplitude that a measurement of leakage was meant to detect. With any nonzero defect, (6) also forbids a fixed finite laboratory of the specified kind from reproducing all horizons without refresh.

## 5. When the storage must conserve additive energy

Let a visible Hamiltonian have eigenspaces $H_e$ of dimension $n_e$ and require $K=H\otimes M$, $Jx=x\otimes|0\rangle$, where the initial memory vector has energy zero. Each unitary must commute with the sum Hamiltonian. No other restrictions on these gates are imposed. Then compression forces every $T_s$ to preserve $H_e$. Assuming this, put
$$
 r_e=\max_s\mathrm{rank}(I_{H_e}-T_{s,e}^\dagger T_{s,e})
$$
where $T_{s,e}$ is the restriction. Write $a_\eta$ for the multiplicity of memory energy $\eta$. The exact minimum register dimension is the minimum of $\sum_\eta a_\eta$ over finite nonnegative integer multiplicities satisfying
$$
 a_0\ge1,\qquad
 \sum_\eta a_\eta n_{e-\eta}\ge n_e+Lr_e\quad\text{for every visible energy }e . \tag{7}
$$
Missing multiplicities count as zero. Only differences of visible energies can help, and a memory required to start in a ground state uses only nonnegative differences.

**Proof.** The left side of each inequality is the dimension of total energy $e$. On that sector the embedding starts with $n_e$ directions and the lower bound (6) applies. Conversely embed the construction of section 4 in that same sector, keeping $JH_e$ fixed. Complete by identity on unused vectors and take the direct sum over energies. This gives one energy-conserving unitary per command simultaneously. The cost is register dimension. Initialization, coherent control, the work of restoring memory and gate durations are separate physical questions.

**Three versus five.** Take visible energies $0,0,1$ and one self-reversing command $\mathrm{diag}(1,1,0)$. For depth four only total energy one needs extra space. The condition is $a_0+2a_1\ge5$. A degenerate register at zero needs five levels. One level at zero and two at energy one suffice, and no two-level register works. Cycle the five joint states of energy one and leave the other sectors fixed. The excited visible amplitude is absent from the initial memory sector at steps one through four. It returns at step five. The forward command is the same at every step, and its full inverse would undo the loss immediately.

The [calculation](access.py) checks both extremal third moments, a rejected bounded prefix, the scalar controls, and 340 words in four noncommuting commands. It also checks the perturbed dimension bound and the conserved five-cycle. These are synthetic mathematical checks. No quantum hardware data, thermal cost or general priority claim is supplied.
