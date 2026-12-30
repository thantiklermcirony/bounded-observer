# An imperfect supply can serve many visitors

**Daniel John Murray · Bounded Observer R424 · 30 December 2026 · Written result for review**

[Supply and single-read law](Supply.md) · [Repeated-copy comparison](../Draft-R423/Readers.md) · [Physical machine](../Draft-R423/Flow.md)

When the two densities approach each other, producing a reliable flag takes longer. Does keeping the answer correct through repeated inspections cost another factor? For the ideal copies specified below, **the same time order suffices**, including the allowed changes to the launch.

## 1. Contract and quantitative claim

Use [Supply](Supply.md), including its fixed tag at $x=1-\lceil2\Delta R/(5p)\rceil$, with $`0\le q<p\le1`$, $\Delta=p-q$, $h=1/8$, $U=JT/2$, $R=hU/\pi$, $M=\lceil100U\rceil$. All times below are in units $\tau=Jt/2$. Each visitor copies the flag to a fresh isolated bit in the specified basis, then interprets its complement. Use any finite schedule in $[3U/4,U]$. All copies are ideal instantaneous operations. Error means **at least one** wrong copy. A classical rule choosing times from previous readings has the same first-error probability as its schedule along the all-correct branch, at fixed signal and fixed independent random seed.

Set
$$
 m=\Delta R,\qquad X=\Delta^2R,\qquad N_0=4096.
$$
If $U\ge2\cdot10^7$, $D\le m/10$ and $X\ge2\cdot10^6$, then
$$
 \Pr(\text{any error})\le 400 N_0^2 e^{-X/(4096\pi)}.
$$
This includes the adversary in Supply, who can change at most $\lfloor m/100\rfloor$ ordinary occupations after seeing the launch. For $`1/4\le q<p\le3/4`$ and $0<\epsilon\le2^{-40}$ the resulting optimum, over the same horizons and fixed tag positions as Supply, obeys

```math
 JT_{\min}=\Theta\!\left(\frac D\Delta+\frac{\log(1/\epsilon)}{\Delta^2}\right).
```

For sufficiency also take $X\ge4096\pi\log(400N_0^2/\epsilon)$. Necessity follows by allowing just one visitor.

Applying [the commutator bound](../Draft-R423/Readers.md) directly over the entire interval would bring in a factor of order $U^2$. This would spoil the stated uniform estimate for small $\Delta$. We use a succession of shorter intervals and only apply that bound at the last scale. The intermediate comparisons are mathematical vectors. No extra measurements are installed.

## 2. Work first with the unedited ensemble

Let $S$ be the independent unmarked initial occupation set, including the ordinary Bernoulli draw at $x$. Keep its classical label in a spectator. We can represent the ensemble by the unit vector

```math
 \Psi=\sum_S\sqrt{\Pr(S)}\,|S\rangle_{\rm ref}|S\rangle
```

on the spectator and the uncolored exterior space. Put $`r(S)=\#(S\cap[x,M])`$ on the spectator. Let $W_t$ be the one-particle propagator at dimensionless time $t$, $P_{\ge D}$ the projection onto $[D,M]$, $P_t=W_t^\dagger P_{\ge D} W_t$ and $C_t$ its particle count. Thus on a sector with $j$ particles, $C_t$ is the sum of $P_t$ acting on each of the $j$ factors. It is the final right count written in the interaction picture. Define the signed margin
$$
 Y_t=\sigma(C_t-r),\qquad
 \sigma=+1\text{ on the low band},\quad \sigma=-1\text{ on the high band}.
$$
A large positive margin favors the correct answer in either case. At every single time in the read window,

```math
 \big\|\mathbf1_{\{Y_t\notin[m/12,4m]\}}\Psi\big\|
 \le E_*:=2e^{-X/(8192\pi)}. \tag{1}
```

Indeed in the notation of Supply, $C_t-r$ has distribution $Q-N-B$. Here $N\le D-1$, $\mathbb E B\in[0.4m,0.41m]$, and $\mathbb E Q=\mu\Delta$ with $\mu\le\pi R$. In the low band $\mu\ge2R/3$, and in the high band $\mu\le R/5$. If both $Q,B$ are within $m/32$ of their means, the low margin is at least $(2/3-0.41-0.1-2/32)m>m/12$ and the high margin at least $(0.4-0.2-2/32)m>m/12$. Both are below $4m$. The moment estimate of Supply with $V\le1$ and $|s|=\Delta/(64\pi)$ bounds the combined probability of the four tails by $4e^{-X/(4096\pi)}$. Taking its square root gives (1).

## 3. A short-interval estimate that survives previous rotations

For a one-particle matrix $A$ write $\widehat A$ for the direct sum of its exterior powers, including the vacuum. Thus $e^{s C_t}=\widehat{e^{sP_t}}$. Let $\chi$ be $\Psi$ after any product of rotations $e^{i\theta Y_u}$. The spectator phases do not affect the reduced state. Each rotation on the particle side comes from a one-particle unitary. For a positive definite one-particle matrix $G$ we have
$$
 \langle\chi|\widehat G|\chi\rangle
 =\det(I-\Gamma+\Gamma G),\qquad \Gamma=qI+\Delta\Pi
$$
for some orthogonal projection $\Pi$. Before rotation, expand the determinant in its rows in the original site basis. This gives each principal minor of $G$ weighted by the product probability for that occupation set. The minor is exactly the diagonal matrix element of $\widehat G$. Conjugating by the accumulated one-particle unitary rotates the initial left projection into $\Pi$. The determinant also equals that of $I+\sqrt\Gamma(G-I)\sqrt\Gamma$ by exchanging the two matrix factors in $\det(I+AB)$. This matrix is positive definite. Its log determinant is at most $\mathrm{tr}(\Gamma(G-I))$ by $\log x\le x-1$.

For $\ell=|t'-t|$ and real $|s|\le1/8$, we claim

```math
 \boxed{\ \|e^{sY_{t'}}e^{-sY_t}\chi\|
 \le \exp\{(2|s|\Delta+9s^2)h\ell\}.\ } \tag{2}
```

The spectator factors cancel. Write $v=\sigma s$. The squared norm uses
$$
 G=e^{-vP_t}e^{2vP_{t'}}e^{-vP_t},\qquad
 G-I=(e^{2v}-1)e^{-vP_t}(P_{t'}-P_t)e^{-vP_t}.
$$
The difference $A=P_{t'}-P_t$ has trace zero and trace norm at most $2h\ell$. For the one-particle Hamiltonian $H$ the derivative of $P_t$ is the conjugate of $i[H,P_{\ge D}]$ with eigenvalues $\pm h$ and otherwise zero, as in Supply. Hence $|\mathrm{tr}(\Gamma A)|\le\Delta h\ell$ by splitting $A$ into its positive and negative parts. Also

```math
 \|e^{-vP_t}\Gamma e^{-vP_t}-\Gamma\|
 \le e^{1/8}(1+e^{1/8})|s|\le3|s| .
```

Using $|e^{2v}-1|\le3|s|$, the log of the squared norm is at most $3|s|(\Delta+6|s|)h\ell$. This proves (2). The count projections at different times need not commute.

## 4. A succession of safe margins

Divide the read window into $N_0$ equal intervals. Split each repeatedly into halves. Level $j$ has $N_0 2^j$ cells of length $\ell_j=U/(4N_0 2^j)$. Each cell uses its left endpoint as its comparison time. Stop at the largest integer $L\ge0$ for which $z_L\le1$, where
$$
 z_j=\Delta(3/2)^j,\qquad
 g_j=\frac m{400}(3/4)^j,\qquad X_j=X(9/8)^j .
$$
For a real interval $I$ let $I^{+g}$ expand it by $g$ at both ends. Use the nested margin intervals
$$
 I_0=[m/12,4m]^{+g_0},\qquad I_{j+1}=I_j^{+2g_j}.
$$
All $I_j^{+g_j}$ lie above $m/20$ and have length at most $5m$, by summing the geometric series. On $I_j=[a_j,b_j]$ let $f_j$ be one except for linear ramps of width $g_j$ at each end from zero to one and back. Extend by zero outside. In particular $f_{j+1}=1$ throughout $I_j^{+g_j}$.

For a cell with ancestors at times $t_0,\ldots,t_j$ including its own time $t_j$, use the comparison vector
$$
 v_j=f_j(Y_{t_j})\cdots f_0(Y_{t_0})\Psi.
$$
These are ordered products. At a root $`\|v_0-\Psi\|\le E_*`$ by (1). For every cell at level $j$ and every $t'$ in that cell we will use

```math
 \big\|\mathbf1_{\{Y_{t'}\notin I_j^{+g_j}\}}v_j\big\|
 \le E_j:=2B_j e^{-X_j/6400},\qquad
 B_j=\prod_{i=0}^j (45\cdot2^i). \tag{3}
```

In particular, a child differs from its parent by at most $E_j$.

**Proof of (3).** Each $f_i$ is a superposition of scalar phases $e^{i\theta y}$ with integrated absolute coefficient at most $\sqrt{5m/g_i}\le45\cdot2^i$. Indeed, convolve the indicator of the interval shortened by $g_i/2$ at each end with the uniform density on $[-g_i/2,g_i/2]$. Fourier inversion, Cauchy–Schwarz and the squared-integral identity for the Fourier transform give the product of the two ordinary $L^2$ norms as an upper bound. Multiplying $f_j$ by $e^{-s|y-b_j|}$ leaves this bound valid for $s>0$, since the latter factor is a phase average with density $s/(\pi(s^2+\theta^2))$ and a translation phase. The same holds at $a_j$.

For the upper tail let $`Q_+=\mathbf1_{\{Y_{t'}>b_j+g_j\}}`$ and $\widetilde f_j(y)=e^{-s|y-b_j|}f_j(y)$. For $s>0$ the exact ordered factorization is
$$
 Q_+ f_j(Y_{t_j})=
 Q_+e^{-s(Y_{t'}-b_j)}
 \big(e^{sY_{t'}}e^{-sY_{t_j}}\big)\widetilde f_j(Y_{t_j}).
$$
The first two factors together have norm at most $e^{-s g_j}$. Expand the damped cutoff and all earlier cutoffs into rotations and apply (2) to each term. The resulting bound on $`\|Q_+v_j\|`$ is

```math
 B_j \exp\{-s g_j+(2s\Delta+9s^2)h\ell_j\}.
```

Use the opposite tilt at $a_j$ for the lower tail. Take $s=z_j/8$. Since $h\ell_j\le R/(4096\cdot2^j)$,

```math
 (2\Delta+9s)h\ell_j\le(2+9/8)(400/4096)g_j<g_j/2 .
```

Now $sg_j/2=X_j/6400$. Adding both bounds proves (3). No joint classical trajectory for the counts has been assumed.

## 5. Put back the actual mark and the adversarial changes

For each spectator label $S$ let $S'$ be the actual launch set after forcing the mark at $x$ and making the allowed changes. On the particle factor apply a product $A_S$ of creation and annihilation operators for precisely those insertions and deletions, with phase chosen to send $|S\rangle$ to $|S'\rangle$. This is a contraction. Write $\mathcal A$ for the spectator-controlled product. It acts in the interaction picture. The vectors $\mathcal A v_j$ are comparisons only. The physical preparation simply starts from $S'$.

A creation operator has norm at most one because in a basis containing its normalized orbital it inserts an absent particle, up to sign, and kills occupied inputs. Its adjoint removes a particle. In the count basis at **any** time, the orbital splits into parts inside and outside $P_t$. Thus a creation changes count by zero or one, and an annihilation by zero or minus one. The corresponding rank change $r(S')-r(S)$ is assembled from shifts of the same sign for each edit. Consequently the signed margin with the new rank can move by at most $1+\lfloor m/100\rfloor$ in total. This is a statement about spectral support, valid for superpositions. For $m\ge100$, an original margin above $m/20$ therefore ends above two.

All $v_j$ preserve the original total particle number in each spectator component. After $\mathcal A$, the particle number there is $|S'|$. Evolve by $\widehat W_t$ and use the [ordered-position isometry](../Draft-R423/Flow.md) of rank $r(S')$ to install the mark and flag in that sector. These operations preserve norms. At a leaf endpoint $t_L$ the resulting vector from $\mathcal A v_L$ lies entirely in the correct flag subspace $P$. At any time within the leaf its wrong component has norm at most $E_L$ by (3) and contraction. Also the commutator with $P$ acts only at excess $K_D-r(S')$ equal to $-1$ or zero, with norm at most $h$. Its action on this vector has norm at most $hE_L$. Both bad components can come only from the tail in (3).

This argument permits different edits in every spectator component. It uses no independence assumption on the edited ensemble. A randomized edit rule follows by averaging over its seed.

## 6. Compare all the copies, then sum the costs

Use the [projected comparison](../Draft-R423/Readers.md) inside each leaf. At its start take the physical vector built from $\mathcal A v_L$ and tensor it with the ideal correct records so far and blanks for future visitors. Follow its uninspected evolution projected by $P$ until the end of the cell. At a copy the actual and comparison vectors undergo the same isometry. Between copies the projected vector has Schrödinger residual of norm at most $hE_L$. Integrating the residual and restoring the unprojected comparison at the end costs at most $(1+h\ell_L)E_L$ in vector norm. A copy exactly on a boundary can be assigned to either adjacent interval.

Move from leaf to leaf in time order. At a boundary pass through the common ancestor, undoing the comparisons for the old leaf and entering those for the new leaf. At the beginning and end of each root interval use $\Psi$ as the outside comparison. This is a triangle inequality at a fixed time with the same copy registers. Each tree edge is traversed at most twice. The transformations from interaction-picture vectors to physical comparisons are contractions, so none increases the charges from (1) or (3).

At the end the comparison has all records correct. Projecting onto any error and taking the norm gives

```math
 \sqrt{\Pr(\text{any error})}
 \le 2N_0 E_*+
 2N_0\sum_{j=0}^{L-1}2^{j+1}E_j+
 N_0 2^L(1+h\ell_L)E_L . \tag{4}
```

There is no dependence on the number of visitors.

For completeness, $z_L>2/3$ gives $h\ell_L\le X_L$. Also
$$
 \log(2^j B_j)\le 50(9/8)^j\le X_j/25600 .
$$
For the first inequality expand the logarithm as $(j+1)\log45+(j+j(j+1)/2)\log2$ and use $(9/8)^j\ge1+j/8+j(j-1)/128$. The second uses $X\ge2\cdot10^6$, which also gives $\log(1+X_j)\le X_j/25600$. Thus $2^j(1+X_j)E_j\le2e^{-X_j/12800}$. Summing using $X_j\ge X(1+j/8)$ gives $\sum_{j\ge0}e^{-X_j/12800}\le2 e^{-X/12800}$. The right side of (4) is at most $20N_0 e^{-X/(8192\pi)}$. Squaring proves the claim.

The statement charges the waiting time of the supplied static machine. It assumes a known density contrast, the ordered geometry, conservation of particle order and coherent evolution between inspections. Each visitor supplies a fresh isolated record and a specified basis copy. The number of external bits, the installation of gates of bounded strength, feedback into the chain and arbitrary invasive interventions are outside this bound. It is a written derivation, with no new laboratory or formal verification.
