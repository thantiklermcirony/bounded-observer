# Two almost indistinguishable worlds

**R465 · Necessity for the [resource theorem](Main.md)**

## 1. The cost of a changed coupling

For a single extra port of displacement $v=Nq e_1$ and matrix $B_v=bP$, take $P$ the projector on the first component. The ordinary untwisted operator is unchanged, even for a probe on the edge. Compare $b$ with $b'$ on that same padded port. A winding operation replaces translation by a unitary $S$, possibly controlled by a memory. The change in the incidence is $(b-b')P(I-S)$ on the affected row of blocks, with norm at most $2|b-b'|$. The self-adjoint vertex-edge generator difference has the same norm. The two devices have the same port labels. A twist choice in superposition obeys the same bound.

By the integral identity for two unitary propagators, the one-step difference in operator norm is at most $2|b-b'|$, including for inverse steps. Controls independent of the world, tensoring auxiliary systems and controlled bypasses preserve this upper bound. Purify a finite adaptive protocol and keep outcome labels coherently. One more query increases the distance between the two unit vectors by at most the same amount, by adding and subtracting the intermediate vector with one state and the other query. By induction after $n$ queries the final distance is at most $2n|b-b'|$. Consequently the trace distance of any observed outputs is at most this value. Worst-case query budgets allow early stops to be padded by bypasses. For continuous-time interrogation the same estimate holds with total exposed time in tick units under a common exposure schedule.

A test correct with probability $2/3$ in each world needs output trace distance at least $1/3$, by comparing its probability of announcing the second world. Hence
$$
 n\ge\frac1{6|b-b'|}.
$$
This is the usual sequential discrimination argument. A stiffness difference of order $b^2$ against zero would give the wrong resource scale for access to the whole wave generator.

## 2. The long link

Use a fixed small positive scalar stiffness on each of $e_1,e_2,e_3$ to make the acoustic form strictly positive. Leave slack in both the moment and band bounds. Extra small scalar links on other visible steps can be included. Write $B_0>0$ for a reserved part of the moment budget. In the first world set $b'=0$. In the second choose
$$
 R=(B_0/(4\epsilon))^{1/\delta},\qquad
 q=\lfloor R/N\rfloor,\qquad b=2\sqrt\epsilon/(Nq).
$$
For sufficiently small $\epsilon$, $Nq\in[R/2,R]$. The added moment is $4\epsilon(Nq)^\delta\le B_0$ and the added generator norm tends to zero. The acoustic difference is exactly $4\epsilon p_1^2P$. Its traceless norm is $4\epsilon(1-1/d)\ge2\epsilon$. The two reconstruction balls of radius $\epsilon$ are disjoint. Thus reconstruction and the common-cone test both require order at least $\epsilon^{-1/2-1/\delta}$ queries.

**Only a second moment.** Fix any sufficiently small $\epsilon$ with $4\epsilon\le B_0$, and let $q$ tend to infinity while $b=2\sqrt\epsilon/(Nq)$. The gap in acoustic behaviour stays fixed but for every finite budget the discrimination bound eventually fails. This is failure of a uniform budget over the class. It does not say that a particular finite device can never be learned.

**One fixed modulus.** If every charged crossing can update a register only by addition of winding numbers modulo $m$, even repeated measurements and changes of linear combination cannot see $q=m$. The translation there is the identity at every call. If $Nm\le R$ then taking $b=2\sqrt\epsilon/(Nm)$ hides a permissible difference of size $4\epsilon$. This proves the order lower bound on the modulus for this access, including a product of counters all using that modulus. Changing moduli, accumulating extra phases during individual crossings, or observing a generator before its crossings are folded changes the premise.

## 3. A nearby pair at fixed range

For the second lower bound use one whole-period port at $v=Ne_1$. Choose a fixed small $`b_*>0`$ with slack. In one world take $`B_v=b_* I`$ so the first world has common geometry. In the other take $`B_v=b_* I+\eta P`$ with

```math
 \eta=\sqrt{b_*^2+4\epsilon/N^2}-b_*
 \le 2\epsilon/(N^2 b_*) .
```

This gives exactly the same acoustic difference as before at generator distance at most $2\eta$. Small $\epsilon$ preserves both promises. Hence order $1/\epsilon$ is also necessary, independently of $\delta$.

All pairs can be put in rooms with equal finite numbers of ports, identical inputs and the same untwisted dynamics. In particular a hidden port need not be a new accessible label. The first pair can be padded in both worlds. The tests are about channels at a specified cost, with no external inspection of parameter files. [The upper construction](Readout.md) needs more than a terminal scalar energy reading.
