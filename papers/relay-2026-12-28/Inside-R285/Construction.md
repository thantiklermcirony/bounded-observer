# A sequential reader built from path counts

[Main theorem](Reader.md) · [Exact path checks](counted.txt) · [Schedules](schedule.txt) · [Unitary check](rotate.txt)

Take $1\le w=\min(W,D)$. We will store levels $0,\ldots,w$ and one extra neutral label at level zero. The idea is to make two coherent routes to the same public readout. One measures the incoming letters directly. The other concentrates the ideal probabilities onto reports that a finite source could produce. On those reports the ideal has a large, known ratio of amplitudes between routes. No normalized rival can supply that ratio throughout its entire direct output.

## 1. The final comparison fixes the design target

Start in a pure superposition with direct probability $a/(1+a)$ and converted probability $1/(1+a)$, $a=78$. Keep the routes orthogonal until the end. Each step measures one **common** outgoing letter, retaining the route label coherently. Never publish which route. We work on the paired subspace, with the [full code checks](Reader.md) understood.

For an ideal input and a particular public word, let $R_s$ be the converted probability of that word and stored charge $s$, divided by the direct ideal probability of the word, **before** weighting the arms. Direct always ends at charge zero. Conditional ideal amplitudes are nonnegative up to the shared phase power determined by output charge plus $s$. We arrange $R_0\ge a^2$ on every legal direct word. At charge zero for such words, accept the unit ray parallel to $(\sqrt a,\sqrt{R_0})$ in the two labels and flag its orthogonal complement. Other words and charges are inconclusive. This gives zero flags for every ideal phase.

For an arbitrary paired rival purify the state. On a given legal word let $x,y$ be the two unweighted residual vectors at charge zero, including the purifying system. With $r=\sqrt{R_0}$ the missed mass here is

```math
 \frac{\|a x+r y\|^2}{(1+a)(a+r^2)}
 \le \frac{2a}{(1+a)^2}\left(\|x\|^2+\|y\|^2\right).
```

Indeed $(1+a)(a^2+r^2)\le2a(a+r^2)$ since $(a-1)(r^2-a^2)\ge0$. All other outcomes have no direct amplitude and coefficient $1/(1+a)\le2a/(1+a)^2$. The two unweighted norm sums are each at most one. The total miss is at most $4a/(1+a)^2=312/6241<1/20$. This proof allows interference with arbitrary unobserved memories.

## 2. An exact ratio on every confined report

A letter has step $e\in(-1,0,0,1)$ in excess charge. The two zero steps are distinct. Fix a narrow interval $[0,m]$ and a wider one $[0,m+w]$, each started at $i$ in the narrow interval. Write $A_t(j)$ and $B_t(j)$ for the respective numbers of continuations of length $t$ from $j$. Start at one inside and zero outside, then apply the tridiagonal counting matrix with diagonal two and adjacent entries one, always zeroing the exterior.

Let $Y$ be current public position and $X=Y+s$ the input position, both started at $i$. With $t$ letters remaining, the next-letter probabilities under the two **uniform surviving path laws** are
$$
 p_e=B_{t-1}(X+e)/B_t(X),\qquad q_f=A_{t-1}(Y+f)/A_t(Y).
$$
Lay these distributions in step order along the unit interval. Let $C_{ef}$ be the intersection lengths of their cells. Given input letter $e$ assign output probabilities $Q(f\mid e)=C_{ef}/p_e$ for positive $p_e$. For an input exiting the wider interval copy the letter. The copy necessarily exits the narrow one because $0\le X-Y\le w$. After any narrow exit use identity for that plan.

**Why the charge never leaves the register.** The step kernel $K(i,j)$ with weights $1,2,1$ has nonnegative ordered two-by-two minors. If the off-diagonal product is positive, the two ordered rows and columns must be the same adjacent pair, giving determinant three. For nonnegative vectors with ordered cross products, multiplication by $K$ preserves that order. Expand the new cross product in pairs of columns. Each term is a kernel minor times the input cross product. This works with zeros.

At the common lower end, $B_t/A_t$ is increasing in the cross-product sense. Initially the extra support is on the right. After each multiplication, truncation at the shared lower boundary and the two ordered upper boundaries preserves the order. Against the narrow interval shifted right by $w$, the wider law has extra support on the left and the order reverses. When $Y\le X\le Y+w$, multiplying the remaining survival counts by the ordered rows of $K$ preserves these two comparisons for the next positions. Normalizing preserves them too. Summing cross products across any cut gives the corresponding cumulative distribution inequalities. The same uniform quantile therefore gives
$$
 Y'\le X'\le Y'+w .
$$
Splitting a double step within its common destination does not change this fact. Thus the update $s'=s+e-f$ is admissible. All operations use the public prefix, remaining horizon and current register, without future data.

Iterating the coupling under the uniform wider input law gives the uniform narrow output law. On a surviving output word no non-surviving input path can contribute. Equivalently, give every incoming microletter weight one and propagate the values $R_s$ by $Q$, starting with $R_0=1$. Then on **each** surviving length-$`n`$ report,
$$
 \sum_s R_s=B_n(i)/A_n(i).
$$
The intermediate invariant with $t$ contacts left is $\sum_s R_s B_t(Y+s)=A_t(Y) B_n(i)/A_n(i)$. It follows directly by summing the joint cells over the input letter. This argument uses virtual counts under the ideal. It makes no probabilistic assumption about a rival.

## 3. Unknown start and implementation as a quantum operation

Choose integer slack $g\in[0,D]$ and $m=D+g$. A physical starting charge $a_0$ corresponds to the reflected position $i=D-a_0$ because the source loses the emitted excess. Group the possible starts $0,\ldots,D$ into consecutive groups of at most $g+1$ and take each group's largest start in the set $S$. A path legal from a start in a group stays in $[0,m]$ when started at that group's representative. Thus at least one plan works on every legal report. Average the ideal weights of all plans with initial weight $1/|S|$ each. After the prefix the total is at least
$$
 H=\min_{i\in S} B_n(i)/(|S| A_n(i)).
$$

**The average is compiled into one rotation.** All per-plan weights are computed classically from the public prefix. They must not be used to draw a classical route label. Let $R_s$ now denote their sum and $V_{fu}$ the next summed weights for public letter $f$ and stored charge $u$. On each fixed total-charge sector of register plus letter, the vectors with entries $\sqrt{R_s}$ over input pairs $(s,e)$ and $\sqrt{V_{fu}}$ over output pairs $(u,f)$ have equal norms. Each incoming weight is apportioned exactly once and $s+e=u+f$. The omitted common ideal letter factor is $1/2$. The phase factor is common within the sector, including the extra one charge per contact.

Choose a real orthogonal matrix taking the first vector to the second, using identity if both vanish. A reflection through their normalized sum works. Complete it sectorwise on the converted label. The direct label acts by identity. Measuring the common outgoing letter gives exactly the specified conditional ideal amplitudes by induction. For a rival the same instrument is a contraction on each record, which is all the comparison needs. The virtual plan labels cross no cut as quantum data. The total carried dimension is $w+2$ including both labels at zero. The reader can implement the following two half-contact operations sequentially while holding the current input only.

## 4. Returning amplitude to the comparison charge

Use $t\ge D+w$ additional contacts, reading their $2t$ bits separately. Let $M=t+D$. Write $y,z$ for public ones and zeros so far in this tail. Every legal tail has $z\le M$ throughout and $y\ge t-D$ at the end. Start with arbitrary ideal relative weights $`B_k^*`$ from the prefix.

Before each bit let $b_j=jR_j/(M-z+j)$ for $1\le j\le w$, $b_0=b_{w+1}=0$. Within sector $j$ rotate the ideal input weights $(R_{j-1},R_j)$ on $(j-1,1),(j,0)$ to $(R_{j-1}+b_j,R_j-b_j)$ in squared amplitudes. Use identity if $z>M$. Thus on a reported one $R_i$ gains $b_{i+1}$, on a zero it loses $b_i$. The operations are simultaneous across levels.

For every prefix with $z\le M$ Pascal's identity gives

```math
 R_j(y,z)=\sum_{k=j}^w B_k^*
 \frac{\binom{y}{k-j}\binom{M-z+j}{j}}{\binom{M+k}{k}} .
```

At the start only $k=j$ contributes. For the one update use $\frac{j+1}{r+j+1}\binom{r+j+1}{j+1}=\binom{r+j}j$ with $r=M-z$. The zero update reduces $r$ by one using the same identity. Consequently every legal report ends with
$$
 R_0\ \ge\ H\frac{\binom{t-D}w}{\binom{t+D+w}w}
 \ \ge\ H\left(1-\frac{w(2D+w)}{t+D+1}\right).
$$
The minimum ratio is at the largest starting charge by the successive-factor formula. In the ordering $\prod_{j=1}^w(t-D-w+j)/(t+D+j)$ each factor loses at most $(2D+w)/(t+D+1)$. This step avoids a final phase reference.

There is also a sharp result for this subproblem. Assume only a terminal count of at least $t-D$ public ones, start at $w$, and credit only the mass ending at charge zero, with no other charge exchange. Among the words with exactly $t-D$ ones, only inputs with $t-D-w$ ones can contribute. Their total available relative mass divided by the number of target words is $\binom{2t}{t-D-w}/\binom{2t}{t-D}$, exactly the first ratio above. The construction reaches it on every minimum-count word. A pathwise range promise or an extra charge sink is a different optimization.

## 5. The length of the record

For an interval of diameter $m$, set $l=m+2$ and $h(i)=\sin(\pi(i+1)/l)$. The normalized survival count $A_n(i)/4^n$ is at least $\lambda_m^n h(i)$ by positivity. The sine expansion gives, uniformly in the start, for $n\ge l^2$,
$$
 A_n(i)/4^n\le 2 h(i)\lambda_m^n
 \sum_{j\ge1}j\exp[-\pi^2(j^2-1)n/(4l^2)]<3h(i)\lambda_m^n .
$$
Use $|\sin(jx)|\le j\sin x$ on $[0,\pi]$, and integrate $\tan x\ge x$ for the eigenvalue ratio. For example, the tail starting at two is bounded by twice $e^{-3\pi^2/4}$ times a geometric sum with ratio $2e^{-5\pi^2/4}$. The wider sine at the same start is at least $l/(l+w)$ times the narrow sine by concavity.

For an order bound use $g=D$, one plan. Then $H\ge(\lambda_{m+w}/\lambda_m)^n/6$. The logarithmic gain per step is at least $\pi^2w/[2(l+w)^3]$ by differentiation. Taking $t=4w(2D+w)$ and $n$ at least the larger of $l^2$ and $2(l+w)^3\log(8a^2)/(\pi^2w)$ ensures $R_0\ge a^2$. This proves the claimed order including $W\ge D$.

For the sharper coefficient at $w=o(D)$ use $g=\lceil(D+1)/36\rceil-1$, so $|S|\le36$ and $l/L\to37/36$. Choose $t=L^2$. The clearing factor tends to one. Here $n/l^2\to\infty$, so the leading sine coefficient of the survival count is $(2/l)\cot(\pi/(2l))\to4/\pi$, with relative remainder tending uniformly to zero by the same sine sum. The ratio of wider and narrower sines is at least $1-o(1)$. Thus $H\ge(1-o(1))\exp[n(\pi^2/2+o(1))w/l^3]/36$. Taking any fixed coefficient strictly larger than $2(37/36)^3\log(36a^2)/\pi^2$ in front of $L^3/w$ suffices eventually. This is a limsup bound.

## 6. The worked example

For $D=4,w=1$, choose all five starts, no slack, $n=583,t=25$. At each start $21 B_{583}(i)\ge 30\cdot5\cdot78^2 A_{583}(i)$. The clearing factor is $21/30$. The [Lean file](Record.lean) checks all five integer comparisons in example608 using the three independent entries of each reflection-symmetric vector. The odd and even center recurrences are different. [schedule.py](schedule.py) independently computes the full vectors. The guaranteed ratio exceeds 6091.6. A three-dimensional reader suffices in 608 contacts. [rotate.py](rotate.py) constructs sector rotations, checks the full small instrument and propagates nine longer ideal records. It does not enumerate all 608-contact inputs.

The proof assumes exact controls, an unrestricted classical controller and separate access to the two paired bits during a contact. Its resource counts omit gate synthesis, controller memory, calibration, computation time, losses and reset costs.
