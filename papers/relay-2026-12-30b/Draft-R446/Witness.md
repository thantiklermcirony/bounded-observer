# One rotating register can test many rare events

**Daniel John Murray · Bounded Observer R446 · Written lower bound for review**

[Main result](Main.md) · [Closed laboratory in R443](../Draft-R443/Room.md) · [Earlier support test](../Draft-R443/Code.md)

A phase flip changes no basis bit. It can still leave a trace in the relative phases of a superposition. One fixed permutation lets the observer expose many such traces using the same register to hold the alternatives and advance the experiment.

## 1 · Claim and cost

At each active visit the reference independently chooses the identity, a Pauli $Z$ or a warning with respective probabilities $r=1-p-q$, $p=p_N$ and $q=q_N$, all nonnegative. A warning discards the current port, puts zero in its place, marks the first warning time in a visible flag and freezes the laboratory. The flag starts at zero, meaning quiet. Let $E$ count the $Z$ events through the last quiet visit, plus one if a warning occurs by the horizon $N$.

Fix an integer $k\ge1$ and set

```math
 L=\max(2N,N^k),\qquad
 B=\max\{p^k,\tfrac12 q p^{k-1}\}.
```

Use $p^0=1$ also at $p=0$. There is **one laboratory permutation and one pure preparation** for which every closed simulator with independent pure private start and private dimension $m$ has worst terminal event error

```math
 \boxed{\displaystyle
 \epsilon_N\ \ge\
 \left[h-\sqrt{m\left((1-1/L)Bh+h^2/L\right)}\right]_+,
 \qquad h=\Pr(E\ge k).} \tag{1}
```

Here $`[x]_+=\max(x,0)`$. Only the final effect can depend on the simulator. The laboratory has $L$ labels and a qubit port, giving working dimension $2L$. The read-only flag adds a factor $N+1$ to visible dimension, so the entire room with the simulator has dimension $2L(N+1)m$. No separate clock, external reference or intermediate observation is used.

If $Np_N\to\lambda$ and $Nq_N\to\mu$ are finite, take any $C>\max(\lambda,\mu)$. For all sufficiently large $N$ the subtracted term in (1) is at most

```math
 \sqrt{1+C^k}\,\sqrt{m/N^k}.
```

Thus $m=o(N^k)$ leaves an error at least $h-o(1)$. At a fixed positive gap below $h$, the necessary private dimension is of order at least $N^k$. This lower bound gives no sharp constant when $m$ itself is proportional to $N^k$.

## 2 · One control with no separate time register

Choose signs $s_a=(-1)^{b_a}$ indexed by $a\in\mathbb Z/L\mathbb Z$. We select the table in Section 4. Start in the quiet flag with laboratory state
$$
 L^{-1/2}\sum_a |a,b_a\rangle .
$$
The label and port are initially correlated. Before each active device visit use the same permutation
$$
 |a,x\rangle\longmapsto |a+1,x\oplus b_a\oplus b_{a+1}\rangle ,
$$
where $\oplus$ is addition modulo two. This is reversible on every input. The port on the branch starting at $a$ equals $b_{a+j}$ just before visit $j$ if no warning has yet occurred. A $Z$ then multiplies that branch by $s_{a+j}$. The table specifies the fixed preparation and gate. As in the closed laboratory model, their description and synthesis costs are outside the dimension count.

For $`S\subseteq\{1,\ldots,N\}`$ write $\chi_S(a)=\prod_{j\in S}s_{a+j}$ with $\chi_\varnothing=1$. A quiet history with $Z$ at the positions $S$ has probability and normalized vector
$$
 w_{0,S}=p^{|S|}r^{N-|S|},\qquad
 |\psi_{0,S}\rangle=L^{-1/2}\sum_a \chi_S(a)|0,a+N,b_{a+N}\rangle ,
$$
with flag written first. A warning at $t$ after $Z$ events at $`S\subseteq\{1,\ldots,t-1\}`$ has probability

```math
 w_{t,S}=q\,p^{|S|}r^{t-1-|S|}.
```

The warning visit carries no $Z$. Define for $`A\subseteq\{1,\ldots,t\}`$
$$
 |\psi_{t,A}\rangle=L^{-1/2}\sum_a\chi_A(a)|t,a+t,0\rangle,
 \qquad P_{t,A}=|\psi_{t,A}\rangle\langle\psi_{t,A}|.
$$
Use the same projection notation for the quiet vectors. Tracing out the incident port on warning multiplies the matrix element between labels from $a$ and $a'$ by

```math
 \mathbf 1_{\{b_{a+t}=b_{a'+t}\}}
 =\frac{1+s_{a+t}s_{a'+t}}2 .
```

The normalized warning output is therefore exactly $`(P_{t,S}+P_{t,S\cup\{t\}})/2`$. The second term accounts for the lost port coherence. It does not count as a further physical event.

## 3 · How much weight can the simulator cover?

Retain in the reference density matrix only histories with $E\ge k$, forming the positive operator

```math
 H=\sum_{|S|\ge k} w_{0,S}P_{0,S}
  +\sum_{t=1}^N\sum_{\substack{S\subseteq\{1,\ldots,t-1\}\\ |S|\ge k-1}}
   \frac{w_{t,S}}2 (P_{t,S}+P_{t,S\cup\{t\}}).
```

The first sum uses subsets of $`\{1,\ldots,N\}`$. Then $`\mathrm{Tr}\,H=h`$, and the full target state dominates $H$ in positive order. No event count has to be measured.

For a pure simulator launch the full joint state stays pure, so its visible support projection $P$ at tick $N$ has rank at most $m$ by Schmidt decomposition. This uses the absence of disposal throughout the run. Allow the simulator even coherent superpositions of flag values. The permitted effect $I-P$ has simulator probability zero and reference probability at least

```math
 \mathrm{Tr}((I-P)H)\ge h-\sqrt{m\,\mathrm{Tr}(H^2)}
```

by Hilbert–Schmidt Cauchy–Schwarz. A bound on this one purity will therefore work simultaneously for all $m$ and all proposed devices.

## 4 · Choosing the table once

Draw the $L$ signs independently and uniformly at design time. Different flags are orthogonal. Within a fixed flag $t$, two vectors indexed by different subsets $A,A'$ have inner product
$$
 L^{-1}\sum_a\chi_D(a),\qquad D=A\mathbin{\triangle}A'\ne\varnothing .
$$
This includes $t=0$ because the final port bit for a given label is common to all quiet histories. In the square of this sum, independence and zero mean give $\mathbb E[\chi_D(a)\chi_D(a')]=0$ unless $D+a=D+a'$ modulo $L$, in which case the product equals one.

**No nonzero shift preserves $D$.** Otherwise $D$ contains an entire orbit under some shift $s\not\equiv0\bmod L$. Such an orbit is a residue class modulo $\gcd(s,L)\le L/2$. The complement of the consecutive $N$ positions contains $L-N\ge L/2$ consecutive positions and meets every such class. This contradicts $`D\subseteq\{1,\ldots,N\}`$. Thus only $a=a'$ contributes, giving expected squared overlap $1/L$.

Write $\alpha_{t,A}$ for each retained projection weight in $H$ and $h_t=\sum_A\alpha_{t,A}$. Within any warning flag, sets containing $t$ and sets omitting it are disjoint, and each uniquely specifies the earlier positions. Hence no two terms carry the same index. Every quiet weight is at most $p^k$, and each split warning weight is at most $q p^{k-1}/2$. We obtain
$$
 \mathbb E\mathrm{Tr}(H^2)
 =(1-1/L)\sum_{t,A}\alpha_{t,A}^2+\frac1L\sum_t h_t^2
 \le (1-1/L)Bh+h^2/L .
$$
Fix a table at or below this mean. Equation (1) follows. The table may depend on $N,k,p,q$. The argument proves existence without assuming an efficient way to select or implement the table. The terminal effect may require a joint measurement on the entire laboratory and flag. A restriction to separate classical flag readings would require another argument.
