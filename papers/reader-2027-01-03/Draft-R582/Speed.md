# The cost of guaranteeing a bit arrives

**R582 · Spectral cross-check and equality cases**  
[Transfer problem](Transfer.md) · [Independent integer search](speed.py) · [Results](speed.txt)

There is a price for asking a message to get through whatever the other cells contain. In the model below the difference between a guarantee at one spectator charge and a guarantee at every charge costs exactly $n-2$ sector widths. This counts possible occupations. It gives no separation in metres or limiting speed of light.

## 1. One family of comparisons

Take $n\ge2$ qubits, total excitation number $N$, a fixed Hamiltonian $H$ commuting with $N$ and full spectral bandwidth $B$. Set $\hbar=1$. Let $m\ge1$ be an integer. Require $\rho^{\otimes m}$, with $\rho=e^{-\beta N}/Z$ and $\beta>0$, to be passive for the sum of $m$ copies of $H$. This means arbitrary unitary rearrangement cannot lower the total mean energy of that preparation. The transfer trials use separately supplied inputs. The passivity requirement concerns the reference state.

The last qubit begins empty and the first occupied. The other $n-2$ qubits are spectators. Require the last qubit to be occupied after a time $T>0$ with probability at least $`0<p\le1`$. Let

$$
 \theta=2\arcsin\sqrt{p},\qquad w=\theta/T .
$$

All spectators means **every computational basis string**. The row for a single charge $j$ means only strings containing $j-1$ spectator excitations, $`1\le j<n`$. Even requiring just one specified string at that charge has the same optimal cost.

| Required guarantee | Minimum $BT$ |
|---|---:|
| One charge | $[n(m-1)+1]\theta$ |
| All spectators | $(nm-1)\theta$ |

For $n=2$ both answers are $(2m-1)\theta$. For $n=4$ and $m=3$, perfect arrival costs $9\pi$ or $11\pi$, respectively. At $p=1/2$ these budgets halve. If a classical zero must also remain zero with certainty, the same minima hold. Both constructions below meet that additional requirement.

## 2. A lower bound from the extremal energies

Write $[a_k,b_k]$ for the energy range of charge sector $k$, $W_k=b_k-a_k$, $W=\max_k W_k$. The end sectors are one-dimensional. In a tested sector take an initial basis vector $u$. A successful outcome is orthogonal to $u$. Center the sector's energies about their midpoint. When $TW_k\le\pi$, every spectral phase has real part at least $\cos(TW_k/2)$. The survival amplitude is a convex combination of phases up to a common phase, so

$$
 p\le1-|\langle u,e^{-iTH}u\rangle|^2\le \sin^2(TW_k/2).
$$

Thus $W_k\ge w$. If $TW_k>\pi$ this last conclusion already holds.

On $m$ copies the individual eigenstate probabilities are strictly decreasing functions of total excitation number. Therefore every energy at a lower total charge must be at most every energy at a higher one. Otherwise exchanging two such eigenvectors extracts energy. Conversely this ordering suffices by rearrangement, since the squared moduli of a unitary form a doubly stochastic matrix. Ties within a charge sector carry equal probabilities. See [Alicki and Fannes](https://arxiv.org/abs/1211.1209) for passivity and [Salvia and Giovannetti](https://quantum-journal.org/papers/q-2020-05-28-274/) for finite-copy constraints.

Choose the other $m-1$ copies in a widest sector at their upper end on the lower-charge side, and at their lower end on the higher-charge side. Comparing sectors $k$ and $k+1$ on the remaining copy gives

$$
 g_k=a_{k+1}-b_k\ge(m-1)W .
$$

All gaps are nonnegative, hence

$$
 B=\sum_{k=0}^{n-1}g_k+\sum_{k=1}^{n-1}W_k .
$$

The first sum costs at least $n(m-1)w$. The second costs $w$ for each tested charge. This proves both lower bounds. The gap test alone does **not** characterize passivity. For $n=3,m=2$, sectors $[0,0],[1,2],[3,4],[100,100]$ satisfy the gap test. Charges $(3,0)$ give energy 100 while $(2,2)$ can have energy 6.

## 3. One known spectator charge

Let $\Pi_j$ be the projection onto sector $j$. On the endpoints let $P_+$ project onto $(|10\rangle+|01\rangle)/\sqrt2$, acting as the identity on spectator degrees of freedom. It annihilates $00$ and $11$. Use

$$
 H=w\big[(m-1)N+\mathbf 1_{N>j}+\Pi_j P_+\big].
$$

Every energy in units of $w$ equals $(m-1)k$ plus a bonus of zero or one. The bonus is zero below $j$, either value at $j$, and one above $j$. The bandwidth is exactly $[n(m-1)+1]w$. With $m$ copies, the bonus of a lower total charge can exceed that of a higher total charge by at most $m-1$. The only larger difference would be $m$ against zero. This would imply each lower-side charge is at least $j$ and each higher-side charge at most $j$, contradicting strict ordering of the totals. The base charge term covers the difference, proving passivity.

At the tested charge the two endpoint superpositions have an energy difference $w$. An initial $10$ therefore transfers to $01$ with probability $\sin^2(wT/2)=p$. An initial $00$ stays $00$. The sharp construction can depend on a global sector projector. No locality or implementation cost for detecting spectator charge has been imposed.

## 4. Every spectator charge

Use $P=P_++|11\rangle\langle11|$ on the endpoints with spectator identity, and $H=w(mN-P)$. Sector $k$ runs from $(mk-\mathbf 1_{k>0})w$ to $(mk-\mathbf 1_{k=n})w$. The possible subtraction across $m$ copies lies between zero and $m$. An increase of one in total charge pays for this entire range. Passivity follows. The same two-level transfer works for every spectator string, and the bandwidth is $(nm-1)w$.

Both constructions fail passivity on $m+1$ copies. The adjacent-gap argument with $m$ other copies would require gaps at least $mw$, whereas both constructions have gap $(m-1)w$. In particular no fixed finite bandwidth can serve every copy count at the prescribed positive speed and success probability.

## 5. What every optimal motion must do

If all spectators are covered and equality holds, each interior width must be exactly $w$ and each gap $(m-1)w$. Subtracting the lowest energy gives, for $`1\le k<n`$,

$$
 a_k=(mk-1)w,\qquad b_k=mkw,\qquad c_k=(mk-\tfrac12)w .
$$

In sector $k$ write $J_k=2(H-c_k I)/w$, restricted to this sector. For every tested basis vector $u$ equality in the survival estimate forces spectral support only at the two endpoints. Indeed the centered phase has strictly larger real part at every interior energy. Equality also forces zero imaginary part of the mean centered phase. Since $\sin(\theta/2)>0$, this puts equal weight at the endpoints. These conclusions include perfect transfer at $\theta=\pi$. Hence $J_k^2u=u$ and

$$
 e^{-iTH}u=e^{-iTc_k}\big[\cos(\theta/2)u-i\sin(\theta/2)J_ku\big].
$$

Since $\langle u,J_ku\rangle=0$, equality in the first probability inequality forces $J_ku$ to lie wholly in the receiver-occupied space. On the entire span of the tested basis vectors $J_k$ is an isometry, because it is Hermitian and its square is the identity there. It carries the image back to the source. Orthogonality between charges extends the receiver probability to **every coherent spectator superposition** with the sender occupied and receiver empty. The final spectator state and the behavior on unused inputs remain free. The same two-endpoint argument holds in the tested sector of the single-charge optimum, with midpoint $[(m-1)j+1/2]w$.

**A classical success can erase the phase of a qubit.** For $n=3$ change the endpoint projector in section 4 to use the symmetric vector for spectator zero and the antisymmetric vector for spectator one, retaining the $11$ term. This preserves every sector's spectrum and all the binary arrival probabilities. At $T=\pi/w$ the endpoint action within each charge is $I-2P$ times the charge phase. Relative to sending zero, the received one acquires opposite signs for the two spectator values. A uniformly mixed spectator cancels the entire off-diagonal term of an unknown qubit at the receiver. Thus the bit guarantee alone cannot certify coherent qubit transfer.

## 6. Independent integer check

The [script](speed.py) searches integer extremal energies directly. For each total charge on $m$ copies it forms the smallest lower sum and the largest upper sum over all multisets of individual charges. It checks ordering of consecutive totals without the width-gap formula. Interior multiplicities and nonextremal levels cannot change this test. Each interior charge has dimension at least two.

The first searches include unordered profiles and redundant additive shifts. Larger searches use just the necessary one-copy ordering and set the lowest energy to zero. All profiles up to one integer unit beyond the putative optimum are included at each grid scale shown in the [transcript](speed.txt). Across 21 parameter choices, 563,134 profiles were examined, counting shifts and repetitions between searches. Every minimum matched and each optimal endpoint profile was unique after removing the energy offset. This says nothing about uniqueness of the Hamiltonian.

The code also squares the integer matrix $2P$ in sparse form, obtains sector extrema from projection ranks, compares passivity at $m$ and $m+1$ for 176 constructions and checks the action on 2,040 tested basis inputs. It verifies the opposite spectator signs separately. The analytic proof supplies the continuum statement. The computations are consistency checks and contain no laboratory data.

## 7. Which spectators actually need testing?

For five cells and two-copy passivity, demanding success on just **two strings** can already cost the entire $9\theta$ budget. Choose one string with one occupied spectator and another with two. Move those two tests to zero and one occupied spectator and the cost falls to $8\theta$. This is a bandwidth witness. Passing the two tests need not guarantee transmission on any untested string.

**Interval theorem.** Require success for at least one specified computational basis input in each total charge $k=j,\dots,h$, with $`1\le j\le h<n`$. As before, the sender starts occupied and receiver empty, so the spectators supply $k-1$ excitations. The minimum is the same if every such string in those charges is required. Put $q=h-j$ and $d=1+(m-1)q$. Then

$$
 \boxed{\displaystyle \min BT=\theta\left[nm-1-
 \left\lfloor\frac{j-1}{d}\right\rfloor-
 \left\lfloor\frac{n-h-1}{d}\right\rfloor\right].}
$$

This includes both rows of section 1. For two adjacent charges $j,j+1$, $d=m$. Their price equals the full price exactly when $m\ge\max(j,n-j-1)$. Thus at sufficient passivity depth only two carefully chosen inputs are needed to witness the full lower bound.

**Lower bound.** Measure energy in units of $w$. Throughout the tested interval $b_{j+t}\ge a_j+mt+1$ for $0\le t\le q$ by the widths and gaps in section 2. In particular $b_h-a_j\ge mq+1$. We show the right tail satisfies

$$
 a_{h+x}-b_h\ \ge\ mx-1-\left\lfloor\frac{x-1}{d}\right\rfloor,
 \qquad 1\le x\le n-h .
$$

For $1\le x\le d$, write $x-1$ as the sum of $m-1$ integers $t_i$ in $[0,q]$. This is possible since $d-1=(m-1)q$, with empty sum allowed. Compare one copy at $b_h$ and $m-1$ at $b_{j+t_i}$ to one at $a_{h+x}$ and $m-1$ at $a_j$. The second total charge is one larger. Passivity gives

$$
 a_{h+x}-b_h\ \ge\ \sum_i (b_{j+t_i}-a_j)\ \ge\ m(x-1)+(m-1)=mx-1 .
$$

For $x>d$, compare one copy at $b_{h+x-d}$ and $m-1$ at $b_h$ to one at $a_{h+x}$ and $m-1$ at $a_j$. The total charge again increases by one, so

$$
 a_{h+x}\ge a_{h+x-d}+(m-1)(b_h-a_j)\ge a_{h+x-d}+md-1 .
$$

Iteration proves the tail bound. Reflect the charge labels $k\mapsto n-k$ and negate energies, preserving the order condition because both comparisons reverse. The corresponding left bound is $a_j-b_0\ge mj-1-\lfloor(j-1)/d\rfloor$. Adding both tails to $b_h-a_j\ge mq+1$ proves the formula from below.

**Attainment.** Write $t=k-j$. The following entries define $H/w$ on each charge sector, up to a common additive constant. Scalar entries stand for multiples of the identity. Use the projector $P_+$ of section 3.

```math
 E(t)=
 \begin{cases}
 mt+\lceil -t/d\rceil,&t<0,\\
 mt I+P_+,&0\le t\le q,\\
 mt-\lfloor(t-q-1)/d\rfloor,&t>q .
 \end{cases}
```

All tested sectors have the required transfer on every eligible string. Subtracting the empty sector energy from the full sector energy and multiplying by $T$ gives the proposed optimum. It remains to prove $m$-copy passivity for this construction.

For any eigenvalue $e$ of $E(t)$ define the integer $R=de-(md-1)t$. For $t<0$, this is the remainder of $t$ modulo $d$, between $0$ and $d-1$. On the tested sectors it equals $t$ or $t+d$. For $t>q$ it is between $q+1$ and $q+d$. Therefore $0\le R\le d+q$ everywhere.

Compare any two $m$-copy eigenvectors whose total charge increases by one. Let $\Delta$ denote the lower-charge sum minus the higher-charge sum. If $\Delta e>0$, integrality forces

$$
 \Delta R=d\Delta e+(md-1)\ \ge\ (m+1)d-1.
$$

The maximum possible $m(d+q)$ exceeds this threshold by only $q$. Thus **every** lower-side term has $R\ge d$ and every higher-side term has $R\le q$. The first condition implies $t\ge R-d$ by the three cases above, and the second implies $t\le R$. Consequently $\Delta t\ge\Delta R-md\ge d-1\ge0$, contradicting $\Delta t=-1$. This proves ordering for consecutive totals and hence for all totals. The real-valued lower bound used no grid assumption. Integrality was useful only to verify the attaining example.

**Gaps between tested charges matter.** For even $n$, requiring just every odd charge gives the exact smaller cost $n(m-1/2)\theta$ by the width and gap lower bound and

$$
 H/w=(m-1/2)N+\mathbf 1_{N\ \mathrm{odd}}(P_+-I/2).
$$

For consecutive total charges across two $m$-tuples the combined number of odd entries is odd, at most $2m-1$. Their possible shifts of $1/2$ each are covered by the slope $m-1/2$. This proves passivity. For $n=4,m=2$ the two charges $1,3$ cost $6\theta$, while $1,2$ cost $7\theta$. The interval theorem leaves arbitrary disconnected sets open.

The last [checks](speed.txt) test 1,100 interval constructions, 30 odd-charge constructions and nine separate integer searches over 115,391 additional profiles. All matched these bounds.
