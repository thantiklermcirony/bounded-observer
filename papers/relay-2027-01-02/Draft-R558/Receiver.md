# Reading an initial size after the size can change

**R558 · A conditional instrument and a computer-assisted bound**

A ring starts with either 35 or 36 places. It can grow or shrink while the signal travels. Can a device at one place learn which size it started with?

**Result.** In the oriented model below, one terminal inspection at any fixed elapsed time $48\le t\le60$ succeeds with probability greater than 95% for either initial size, for every fixed $0.45\le m\le0.55$. Every blank is a failure. Every ready answer is correct in the ideal model. The result holds at any cap $C\ge48$ and without a cap.

[Integer program](arrival.py) · [All 22 rows](arrival.txt) · [Label check](check.py) · [Short receiver control](check.txt) · [Record theorem](Source.md)

## What is supplied

Mark one origin and give the ring an orientation. Put one distinguishable moving marker a step ahead with a blank register. Write $(x,y)$ for the directed gaps from origin to marker and back. Both are positive and $x+y\le C$ when capped. The initial basis state is $(1,L-1)$ with $L=35$ or $36$.

Use a time-independent real symmetric Hamiltonian with zero diagonal, $\hbar=1$ and these edges in both directions.

- Transfer one unit between positive gaps with weight 2.
- Toggle either gap between 1 and 2 with weight $m$, leaving the other fixed. This inserts or removes a place in a short gap. Omit moves outside the space.
- When $y=1$ connect to the first site of a 112-step receiver path with weight 2. Each internal link also has weight 2. The marker is parked while a receiver excitation moves. Its only route back is through the entry link. The rest of the ring retains $x$, so there is a distinct copy of this path in configuration space for every $x$.

The origin reads only ready or blank, and the carried symbol if ready. All 112 levels count as ready. Neither contact coupling nor readout needs to identify $x$. At cap 48 there are 1,128 active and 5,264 receiver configurations before the register. One bit describes only the payload.

This changes the question from the unmarked R556 pair. Here the hop strength 2 is an input. In the unmarked symmetric sector there were two ways for the endpoints to move. The device explicitly has an oriented anchor, an entry rule, a specified preparation and an elapsed-time window. A cap is a model boundary. The uncapped version needs no local test of global size. A microscopic implementation of these graph rules still needs justification.

## A counter that never needs to see the far end

With arithmetic modulo $q$, add $y_{\rm old}-y_{\rm new}$ on each active transition. A transfer has a known direction. Toggling the short return gap contributes $+1$ on removal and $-1$ on insertion. The other toggle contributes zero. Entry, exit and internal receiver motion contribute zero. These rules depend only on move type.

For the proof, set $f=y-1$ on active states and $f=0$ on the receiver. [Transport](Source.md) gives the same answer on every arrival,

$$
b=(L-2)\bmod q.
$$

Take $q=2$. A ready 1 means 35 and a ready 0 means 36 under the promise. There is no general length determination from parity. The property survives returns, recrossings and changes of size. It is exact even when readiness is unlikely.

**Miss a single kind of event and the argument fails.** Keep counting transfers and omit changes of the short return gap. The first receiver amplitude is at order $L-1$. One route uses $L-2$ transfers and a load. The other uses $L-3$ transfers, a removal at $y=2$ and a load. They end at distinct $x$ with weights $2^{L-1}$ and $2^{L-2}m$. The second now writes the wrong parity. Among early arrivals the limiting wrong fraction as $t\downarrow0$ is $m^2/(4+m^2)$, exactly $1/17$ at $m=1/2$. This gives no late-time estimate. [Direct checks](controls.py) include both rules.

## Certifying how often it is ready

Transport lets us drop the register from the probability calculation. First use cap 48. Let $H=A+mB$, with $B$ the unit-weight size changes and $A$ all other edges. Absolute row sums give $`\|A\|\le4`$, $`\|B\|\le2`$, $`\|H\|\le5.1`$. For either start $`\|H\psi_0\|=\sqrt{4+m^2}`$, so $`\|\psi''\|<11`$ at all times and $`\|B\psi''\|<22`$.

Use the eleven anchors $m_0=j/100$ for $j=45,\ldots,55$. Fix one of them and write $\psi$ for the exact anchor motion. Let $Q$ project onto the active states and $R$ onto the two sites $(1,47),(47,1)$. We bound

```math
u=\sup_{48\le t\le60}\|Q\psi(t)\|,\quad
I=\int_0^{60}\|B\psi(t)\|\,dt,\quad
F=\int_0^{60}\|R\psi(t)\|\,dt.
```

Embed this trajectory by zero into any larger cap or the countable space. The two omitted outward moves have distinct endpoints and weight $m$. The residual of the embedded equation therefore has norm bounded by $`|m-m_0|\|B\psi\|+m\|R\psi\|`$. Integration against the exact unitary propagator and choice of nearest anchor give

$$
\Pr(\text{blank at }t)\le (u+I/200+0.55F)^2 .
$$

The argument uses the full integral to 60 for every time in the window. It does not sample a few caps and extrapolate.

### How to audit the integers

[The program](arrival.py) uses signed 64-bit arrays and Python rational comparisons. Decimal printing does not enter a decision.

1. Set $h=1/12$, $S=2^{50}$ and use integer coordinates in units of $1/S$. Use a degree-12 exponential series per step. Form real matrix terms by multiplying by $100A+jB$ and flooring after division by $1200k$ at order $k$. Restore powers of $-i$ by signs and exchanges.
2. There are 6,392 complex coordinates per input. A flooring contributes less than $120/S$ in vector norm. Its propagation to higher terms has ratio at most $0.425$. The unit-input Taylor remainder is at most $0.425^{13}/13!$ by the integral remainder for a unitary. Doubling this for inputs of norm below two gives per-step error at most
$$
e=2(0.425)^{13}/13!+12(120/S)(40/23).
$$
Exact evolution preserves prior errors. Since $721e<10^{-7}=\eta$, induction keeps all 721 grid states within $\eta$ and their norms below two. Within a step, scale order $k$ by the fractional time to power $k$. The same bound gives error below $2\eta$.
3. Each input has norm at most $1+\eta$. Each next stored term has norm at most $0.425$ times the previous norm plus $120/S$. Their sum of norms is below two. Sparse product sums are bounded by $510(2S)<2^{63}$. Boundary absolute sums stay below $4S$ per real column per step and are rescaled before accumulation. For norms round component magnitudes up in units of $1/U$, $U=2^{22}$. Each scaled component is checked below $4U$ and $6392(4U)^2<2^{63}$. Combine the two column sums as Python integers. Integer square root plus one gives an upper norm.
4. Use the largest active grid bound over the window plus $\eta+11h^2/8$ for $u$. For $I$ take the trapezoid sum of upper norms plus $60(2\eta+22h^2/12)$. These follow by linearly interpolating the **vectors**. For second derivative bound $M$, error at offset $s$ is at most $Ms(h-s)/2$. Convexity bounds the norm of the interpolant. For $F$ sum absolute real and imaginary boundary components of all Taylor terms on each step, multiply by $h$ and add $60(2\eta)$. Omitting fractional powers only increases that upper bound.

All 22 rational comparisons are below $1/20$. The largest printed upper estimate is 0.04791742, rounded to eight places, at anchor 0.55 for 36. These are deterministic bounds in an ideal model. [Independent floating-point calculations](check.txt) check a direct labelled implementation on nine small cases. At $m=0.55$, $L=35$, $t=48$, the long path gives about 97.10% readiness. Shortening it to 12 levels gives about 13.41%. With the long path at time 72 readiness is already down to about 48.55%.

The window is a single terminal observation. Repeated observations change the experiment. [Escape](Escape.md) addresses why enlarging a receiver in only one direction can still fail.

[Back to the guide](README.md)
