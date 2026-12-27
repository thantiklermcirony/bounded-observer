# Can a moving detector come back unchanged with a charged battery?

**Daniel John Murray · Bounded Observer · R247 · 27 December 2026 UTC · Draft for independent review**

[Start here](README.md) · [One extra bit](Tag.md) · [Vibrating apparatus](Crystal.md) · [Evidence](Evidence.md) · [Verification](Checks.md)

A moving detector can emit a wave and gain internal energy at the same time. Its motion pays for both. If all parts of the apparatus are restored and the radiation initially has its lowest laboratory energy, no energy remains to charge a battery. This conclusion holds with one propagation speed, two or many. The interesting question is how much of the payment an observer could miss.

We give the sharp answer for a class of finite exchange experiments. The maximum amount available depends on both energy and momentum. A small change in the reduced state can hide the entire payment. A single recorded bit can reveal it. The analysis uses one common translation chart with additive energies and momenta. The first result requires no spatial metric.

## 1 · Check the original bet first

In units of the fast limiting speed, take a body of mass 3 with $E(P)=\sqrt{9+P^2}$ and a slow mode with energy $|k|/2$. For a body initially at $P=4$, the group velocity is $4/5$. Emit a mode of momentum $11/4$. The reading of that mode in the initial moving coordinates is $11/8-(4/5)(11/4)=-33/40$. The laboratory account is

| Quantity | Before | After | Change |
|---|---:|---:|---:|
| Body momentum | 4 | 5/4 | −11/4 |
| Body energy | 5 | 13/4 | −7/4 |
| Slow mode energy | 0 | 11/8 | +11/8 |
| Stored energy | 0 | 3/8 | +3/8 |

The difference between $33/40$ and $3/8$ is the finite recoil correction $9/20$. The final velocity is $5/13$, below the slow speed. Restoring the original motion costs $7/4$. Recovering the mode supplies only $11/8$ of it.

For an explicit autonomous example add one charged donor of energy $3/8$. Use the basis labels (body momentum, mode occupation, battery, donor). The three configurations

$$
 a=(4,0,0,1),\quad b=(5/4,1,1,1),\quad c=(4,0,1,0)
$$

all have total energy $43/8$ and total momentum 4. Let $S$ cycle these labels in that order and act trivially elsewhere. With $\hbar=1$, the interaction $V=2\pi i(S-S^\dagger)/(3\sqrt{3}T)$ commutes with both free totals and $\exp(-iTV)=S$. The interaction has zero mean at entry and throughout this orbit. At $2T$ the motion and mode have returned, the battery is charged and the donor is empty. At $3T$ the donor has returned too and the battery is empty. [The matrix check](ladder.py) uses $T=10$. A stopped output or a timed intervention would require further controls.

More generally, charge all controls and donors to the body. If their joint energy is restored and interaction energy is unchanged, conservation gives $\Delta E_{\rm store}=-\Delta E_{\rm rest}\le0$ for the remaining systems starting at their minimum. This closes this particular proposed route to selecting a universal speed. R151 and R154 already established the underlying obstruction in other models. What follows asks how reliably the premise of restoration can be checked.

## 2 · A finite return test

A label $a=(E_a,P_a)$ gives the apparatus energy and momentum at the endpoints of a run. Assume the following.

1. The joint charges commute. The other inputs are blank in sharp charge states. The operation preserves the sums of the charges and all endpoint interaction energies are zero or included. The battery receives no momentum.
2. Every discharge of momentum $k$ into the remaining channels costs at least $h(k)$ in energy, where $h$ is nonnegative, continuous, positively homogeneous and subadditive. For instance $h(k)=\sup_{v\in K}v(k)$ for a compact convex set $K$ of velocity readings containing zero. It can be an anisotropic bound. Exact attainability is a separate condition.
3. A successful transition leaves at least $w>0$ in a storage level, and no transition borrows from it. The comparison is with the **unconditional** final body state. A random charged outcome is a specified event, not automatically an amount of useful work equal to its mean. Resetting a flag also has to be accounted for.

For the finite menu of body labels, define

$$
 b(a,b)=E_a-E_b-h(P_a-P_b),\qquad
 F(a)=\max_b b(a,b),\qquad B=\max_a F(a).
$$

**Theorem.** If $p$ is the probability of success and $\delta$ the trace distance between initial and final body states, then

```math
 \boxed{\quad p\ \le\ \lfloor B/w\rfloor\,\delta .\quad}
```

The same inequality holds with the smaller total variation distance on the resolved joint labels. In particular $`B<w`$ prohibits any success. One may include extra possible labels in a compact allowed menu for a conservative bound.

**Proof.** Subadditivity gives $b(a,c)\ge b(a,b)+b(b,c)$, hence $F(a)-F(b)\ge b(a,b)$. Also $0\le F\le B$ by the option to stay put. The integer score $r(a)=\lfloor F(a)/w\rfloor$ cannot increase and drops by at least one on success.

This does not require observing the initial label during the experiment. Input blocks with different joint charges remain in orthogonal total-charge blocks, and the final label and success measurements commute with those totals. Dephasing between distinct input labels therefore preserves the probabilities in question. Within a degenerate block keep its entire quantum state. This supplies a nonnegative table $f_{ab}$ of flows with the correct marginals. Writing $\mu,\nu$ for these marginals gives

```math
 p\le\sum_{ab}f_{ab}(r(a)-r(b))
 =\sum_a r(a)(\mu_a-\nu_a)
 \le \lfloor B/w\rfloor\sum_a(\mu_a-\nu_a)_+ .
```

The final sum is bounded by trace distance. [Lean](Record.lean) proves the finite flow inequality and its application to the momentum cost. The block argument and the interpretation of trace distance are on paper. The score uses a single predetermined function of the measured labels. A meter that cannot resolve it needs another test.

**What if a control can contribute?** If there is a shortfall of at most $d_{ab}$ against the required energy cost on each transition, the continuous score gives $pw\le B\delta+\sum f_{ab}d_{ab}$ for an appropriate branch-averaged nonnegative shortfall. Arbitrarily small shortfalls can cross a floor discontinuity. One must justify the integer bound separately. A bound on net switching work alone need not bound the sum of its positive parts. [The crystal calculation](Crystal.md) uses its own exact momentum test.

## 3 · Sharpness for a continuous dispersion

Take possible body labels on the graph $E=G(P)$ of any continuous function on a compact convex momentum domain. We may design a finite selection from this graph. Suppose radiation attaining $h(k)$ is available on the required ray, with simultaneous conserving swaps allowed. Let $L=\lfloor B/w\rfloor\ge1$.

Choose a maximizing pair of momenta $P,Q$. Along their segment write $D=P-Q$ and $f(t)=G(Q+tD)-t h(D)$ for $0\le t\le1$. Then $f(1)-f(0)=B$. Start at 1 and repeatedly choose a smaller parameter with value exactly $w$ lower. Continuity supplies all $L$ steps. There is no monotonicity assumption. Homogeneity makes the actual energy drop on each step exactly $w$ plus the radiation cost. This argument also applies to convex sets of joint labels by using the straight segment of labels.

Number the resulting levels $0,\ldots,L$ from bottom to top. Prepare the uniform mixture over $1,\ldots,L$. Within each distinct conserved block rotate the blank input at level $j$ to the paid output at level $j-1$ with probability $p$, leaving it unchanged on failure. The rotations extend to a unitary. After discarding the outputs only the occupations of levels 0 and $L$ change, by $p/L$ each. Thus $\delta=p/L$. The input mixture carries no retained reference label. [Remembering just its parity](Tag.md) changes the conclusion. Here parity means odd or even level index, even if the momenta are unevenly spaced.

For a fixed sparse menu, intermediate levels can be absent. For example take a single zero-momentum body with levels 0 and 10, and ask for at least 1. A successful change is perfectly visible on a successful-only deterministic run even though $B=10$. For arbitrary finite menus allowing all energy-decreasing transitions above the required cost, the longest realizable path gives the tighter count. If failures can move between labels, count paid edges on paths including free edges. Our numerical linear programs restrict failures to staying put. The [120 sparse cases](ladder.txt) retained this distinction.

**An equivalent single reading for convex windows.** For a compact convex set of joint labels and $h=h_K$, convex minimax on the difference body and $K$ gives

$$
 B=\min_{u\in K}\bigl[\max_a(E_a-u(P_a))-\min_a(E_a-u(P_a))\bigr].
$$

Indeed the function $(\Delta E,\Delta P;u)\mapsto\Delta E-u(\Delta P)$ is affine in each argument. This uses [Sion's minimax theorem](https://doi.org/10.2140/pjm.1958.8.171). Convexifying a curved dispersion can introduce extra energy stores that are absent from the actual apparatus. The preceding graph result avoids this error.

## 4 · Exact cost of concealing the recoil

For this worked example only, choose an isotropic quadratic kinetic energy $G(P)=|P|^2/(2M)$ and restrict the motion at both endpoints by $|P-Mv|\le R$. The energy above the minimum of $E-v\cdot P$ is bounded by $\epsilon=R^2/(2M)$. Define the signed speed margin

```math
 d=\max_{|n|=1}\{v\cdot n-h(n)\}.
```

For $h(k)=c|k|$ it is $|v|-c$. For $h=h_K$ outside $K$ it is the distance to $K$ in these units. The general theorem had no such choice of norm.

For a transfer of length $t$ along $n$, put $x=P-Mv$. The available energy is $t(v\cdot n-h(n))+ t x\cdot n/M-t^2/(2M)$. Taking $x=Rn$ realizes the maximum for every $0\le t\le2R$. Maximizing the remaining parabola gives

```math
 B=\begin{cases}
 0 & Md\le -R,\\
 (R+Md)^2/(2M)& -R\le Md\le R,\\
 2Rd & Md\ge R .
 \end{cases}
```

If one fills the whole convex window between the kinetic graph and its tilted energy cap, the result is the same formula with $d$ replaced by $\max(0,d)$. For $d<0$, a vertical drop at the centre can pay $\epsilon$ from the extra store. No larger drop is possible since the momentum part contributes at most zero. On the bare shell this vertical drop does not exist.

For $Md\ge R$ the weaker continuous bound already gives

```math
 \boxed{\quad M\epsilon\,\delta^2\ \ge\ (pw)^2/(8d^2)\quad}\qquad(d>0).
```

The constant is attained at integer $2Rd/w$ with designed levels. Keeping the probability, payout and margin fixed while halving the allowed state change quadruples this continuous lower bound. In the designed class the exact minimum for $p>0$ and target distance at most $\delta>0$ is

$$
 \min M\epsilon=\frac{w^2}{8d^2}\left\lceil p/\delta\right\rceil^2 .
$$

Indeed the integer inequality requires at least $\lceil p/\delta\rceil$ paid steps. Choose $2Rd=w\lceil p/\delta\rceil$, take $M\ge R/d$ and use the construction of section 3. When $p/\delta$ is an integer the minimum quadruples exactly. With $p=1$ and $\delta$ decreasing from $2/3$ to $1/3$, the count increases from two to three steps and the minimum grows by a factor of $9/4$. No statement about the size of the universe follows from the laboratory mass.

**Fast massive comparison.** For $G(P)=\sqrt{m^2+|P|^2}$ and $h(k)=c|k|$ with $`0<c<1`$, restrict $|P|\le p$. A positive payout decreases radius and the most favourable transfer is collinear. The optimum final radius is $q=\min(p,mc/\sqrt{1-c^2})$. Hence $B=G(p)-cp-G(q)+cq$. At $m=3,p=4,c=1/2$ this is about 0.401924. Only one drop of 3/8 fits. The mode in section 1 is an exact example below this ceiling.

## 5 · What this settles for the two-speed rival

Cyclic conservation supplies no contradiction to the rival. A stronger requirement would forbid any fixed positive charge with probability tending to one while the freely moving body approaches its minimum of $E-v(P)$ and its own state change tends to zero. The crystal example shows how strongly that differs from paying to restore the body.

For $v\in K$, every allowed output has nonnegative energy after subtracting $v(k)$. Therefore the initial body excess and the mean change supplied by controls in that **same reading** bound the mean payout. For $v\notin K$, a negative-direction mode can fund an apparently unchanged return under the additional realizability assumptions of [Crystal](Crystal.md). This identifies a testable stability domain. Equating it to every direction of signal propagation requires further evidence.

Earlier work on [thermal catalysis](https://arxiv.org/abs/1405.3039) and [coherent energy reservoirs](https://arxiv.org/abs/1304.1060) gives important precedents for approximate return. The present account couples label changes to recoil, the output cost and an explicit observer record. See the [comparison with previous runs](Evidence.md). No claim of priority or experimental observation is made.
