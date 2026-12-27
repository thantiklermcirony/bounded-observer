# One random walk for three limits on a finite observer

[Guide](README.md) · [Stationary counterexample](Return.md) · [Source and tests](Source.md) · [Verification](Checks.md)

## What the apparatus has to do

The middle input of R282 singles out a particularly simple target before the energy filter. There are two possible pairs of fermionic modes. Each occupied pair uses energy four and two particles. Use one such pair as the unit of charge. The four occupation strings of a contact are 00, 01, 10 and 11, now **pair bits**, in contrast to the A and B port indices in [the source derivation](Source.md). The desired pure outgoing vector is

$$
 g(z)=(|00\rangle+z|01\rangle+z|10\rangle+z^2|11\rangle)/2,\qquad |z|=1 .
$$

A fresh input brings one unit. The net charge sent out is the number of ones minus one. The target gives steps $-1,0,1$ with weights $1,2,1$ divided by four. A contact may jointly process $n\ge1$ such inputs. For this version its step law is

$$
 k_n(d)=4^{-n}{2n\choose n+d},\qquad -n\le d\le n.
$$

Group size is operational. If the apparatus must release each output before it receives the next input use $n=1$. No uncounted energy-bearing drive, discarded particle or fresh reservoir is allowed. Count the entire apparatus between contacts. Assume its charges lie on a ladder, with arbitrary finite degeneracy, and allow arbitrary conserving isometries on the specified inputs, completed to unitaries in each sector. Neutral control, timed contacts and known preparation are allowed. The achievable bounds price energy width. Gate complexity, control cost and spatial locality remain separate.

## Three answers

Let $K_m$ have entries $k_n(i-j)$ on $m$ consecutive sites. Missing probability goes outside and is lost. Set $u_t=K_m^t\mathbf 1$, $h=\sum_{t\ge0} u_t$, $H=\max_j h_j$ and $B_m(t)=\mathbf 1^T u_t$. Set $B_0=0$. A central site $c$ maximizes every $u_t$. Extending by zero, each vector remains symmetric and unimodal under convolution. This follows by writing each nonnegative symmetric unimodal sequence as a positive sum of centered interval indicators and counting intersections. The series converges since a fixed long run of maximal jumps exits from every site with positive probability.

| Operational question | Apparatus | Sharp answer |
|---|---|---|
| Best squared fidelity to the specified pure product for $t$ contacts | $m$ levels | $F_t=u_t(c)$ |
| Least total variation between initial and final energy distributions for **one exact contact** | $m+2n$ levels | $\delta=1/H$ |
| Probability that ideal counts would still fit some device after $t$ contacts | $m$ levels | $B_m(t)-B_{m-1}(t)$ |

In particular the first two experiments obey the exact identity

$$
 \boxed{\displaystyle \delta\sum_{t=0}^{\infty}F_t=1.}
$$

The two ladders differ by the two margins of $n$ required for exact production. Each fidelity is optimized for its own horizon, with $F_0=1$. A single device attaining all optima is unnecessary. At $n=1,m=5$, the five-level fidelity falls from one at two outputs to $31/32$ at three, while every three-count history still fits. The lifetime sum is 18. The least population change for one exact output on seven levels is $1/18$. [Exact checks](bridge.txt)

## I · Pure output fidelity

Fix the final apparatus charge $j$. Read an occupation history backwards, adding its net steps to $j$. Every intermediate level must exist. With the desired product amplitudes, the squared norm on those allowed strings is exactly $u_t(j)$. For an arbitrary actual joint state, trace the apparatus in an energy basis. Each conditional output is supported on these strings, with any additional orthogonal modes contributing nothing to the target overlap. Cauchy–Schwarz bounds its contribution to squared fidelity by its weight times $u_t(j)$. Sum over all final labels. The statement includes initial mixtures by linearity.

To attain the bound choose final charge $c$. Let $`v_r(a)=(K_m^r)_{ac}`$. Start with battery amplitudes $\sqrt{v_t(a)/u_t(c)}$. With $r$ contacts left at charge $a$, give each individual string of step $d$ and target amplitude $\alpha$ the transition amplitude

$$
 \alpha\sqrt{v_{r-1}(a-d)/v_r(a)}
$$

to battery level $a-d$, with illegal terms zero. Use only columns with positive denominator. The recursion normalizes every column, and different columns occupy disjoint total charge sectors. The square roots cancel along a path. The final battery is $c$ and the output is the normalized legal projection of the target. Its squared fidelity is $u_t(c)$. Exact pure production consequently needs and suffices with a width of at least $2nt$ charge steps. [225 explicit preparations](bridge.py)

## II · Exact output, minimum change in the reference

For one exact contact write $p$ for the incoming energy law and $q$ for the returned law, extended by zero. A pure detector marginal forces a product with everything else. Conservation in every total sector therefore requires

```math
 p=k_n*q.
```

The same necessity holds with orthogonal, physically readable commuting flags when the conditional detector products have the same charge law. Average their residual laws after applying the argument on the final state. For prescribed phases a pure coherent input with amplitudes $\sqrt p$ suffices. In each total charge sector map its input vector to the normalized component of the desired product and a battery with amplitudes $\sqrt q$. The squared norm of that component is exactly $p_i$. This is the pure-state shift criterion specialized to a specified residual system. [Gour and Spekkens, theorem 3](https://arxiv.org/pdf/0711.0043#page=14)

This construction is an existence statement for a chosen coherent input. Diagonal populations alone cannot turn a charge-diagonal state into the pure target. For sequential release use the intermediate laws $`k_r*q`$ in descending order $r=n,\ldots,0$, with $k_0$ a point mass. The means agree, and the battery loses variance $n/2$ in charge or $8n$ in energy. No finite battery can return exactly under this requirement.

With $L=m+2n$ levels from 0 to $L-1$, $q$ must be on $`S=\{n,\ldots,L-1-n\}`$, since both extreme jumps have positive weight. On $S$ use the walk above and extend $h$ by zero elsewhere. Since $(I-K_m)h=\mathbf1$,

```math
 1=(q-p)^T h\le H\,\mathrm{TV}(q,p).
```

Here total variation is half the sum of absolute differences. For equality take $g=(I-K_m)^{-1}e_c$, the expected visits to each site before exit from a central start. Symmetry gives $\sum g_j=H$. Put $q=g/H$. Inside $S$ the excess $q-p$ is exactly $e_c/H$, and outside it is nonpositive. This attains the bound. Conversely equality allows positive excess only at maxima of $h$ and negative excess only where $h=0$. All optimal returns are mixtures of the corresponding normalized visit columns.

For $n=1$, writing $D=L-1$, the lifetime on the interior is $2j(D-j)$, by substitution at every site and zero boundary values. The optimal return is proportional to $\min(j,c)(D-\max(j,c))$ with $c$ central in the full ladder. Thus

$$
 \delta=\frac{1}{2\lfloor D^2/4\rfloor}.
$$

For larger contacts jumps can pass beyond a boundary. The visit formula retains that effect. At $L=11$, the answers for $n=1,3,5$ are $1/50$, $1417/10304$ and $193/256$. [Exact elimination and independent linear programs](walk.py) · [Pure reference distance](Distance.md)

## III · What a count record can disprove

Let $D=m-1$. Record every net step with cumulative totals $s_0=0,s_1,\ldots,s_t$. The width is exceeded exactly when

$$
 W_t=\max_r s_r-\min_r s_r>D .
$$

Indeed a possible initial charge $a$ must satisfy $0\le a-s_r\le D$ for every $r$. These inequalities have exactly $`(D+1-W_t)_+`$ integer solutions. For any allowed path a finite neutral program can choose its initial level, then emit that path deterministically, with the program index distinguishing stages. Extend each legal column by charge sector. This tests the broad class with free initial state and controls. It does not assume a stationary initial state or Gaussian dynamics.

The test is optimal for zero false alarms against that class. A positive flag effect with zero expectation on every allowed basis history annihilates their span, including their coherent combinations. This argument permits joint measurements on the emitted systems with the stated charge accounting. Charge readout suffices. It applies at the actual contact resolution. If only block totals are retained, a forbidden intermediate excursion may disappear.

Averaging the multiplicity over the ideal record gives $B_m(t)$. Subtract the corresponding answer on one fewer level. Each fitting history now has weight one and every other history zero. Hence the survival probability in the table. For individual contacts the expected first violation time under the ideal law is

$$
 \sum_{t\ge0}(B_m(t)-B_{m-1}(t))=m(m+1).
$$

This follows by summing $2j(m+1-j)$ over $j=1,\ldots,m$ and taking a first difference. For a four-step battery range the mean is 30 observations. At 64 observations the probability of exposing that width under the ideal independent law is 95.125%. This number assumes perfect accounting. No experimental data enter it. [Exact count calculations](range.txt)

A missing event can invalidate a naive range test. For bounded cumulative errors use an interval $[\ell_r,u_r]$ for each true partial sum. A conservative certificate is $\max_r\ell_r-\min_r u_r>D$. For missing discrete steps one can instead propagate all feasible battery levels, retaining every allowed reading at each update. Any extra energy input must also be included. Without a calibrated width and error model a violation cannot identify its cause.
