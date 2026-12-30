# The cost of a warning that stays written

**Daniel John Murray · Bounded Observer R438 · 30 December 2026 · Written theorem for review**

[Guide](README.md) · [Exact rank proof](Flag.lean) · [Trace proof](Energy.lean) · [Models](flag.py) · [Transcript](flag.txt) · [Prior results](Context.md)

A comparison in [R437](../Draft-R437/Bell.md) can expose a wrong prediction. Suppose a finite observer wants the warning to remain readable. How much space must be set aside for a single red light? The crucial question is what the observer means by *remain*.

## Model and first event

Fix a finite Hilbert space split into quiet and red subspaces with complementary orthogonal projections $Q,R$. Write $D$ for total dimension and $d_R$ for red dimension. A launch isometry $J$ embeds an $h$-dimensional input into the quiet space. Use the **same** unitary $U$ each tick, including any internal clock. There is no reinitialization. A read consists only of projective measurement of the two subspaces, with the usual projected state afterwards. Assume an external inspector can choose whether to read at a tick. No feedback or independent restoration by the inspector is allowed. The cost measured is the size and initial order of the evolving system. Extra resources needed for an actual external measurement are outside this account.

The red amplitude from the first tick is $B=RUJ$. The first red effect is $B^\dagger B$ with rank $r$. Tick one counts among the $N\ge1$ guaranteed ticks.

## Exact retention

Require $U^j Bx$ to stay red for every $x$ and $`0\le j<N`$. This is also what perfect repeated retention conditional on the first red requires, because a certain projective outcome leaves the branch unchanged. Then
$$
 d_R\ge Nr,\qquad D\ge h+Nr .
$$

**Proof.** Write $UJx=q_x+Bx$ in quiet and red components. For $`1\le k<N`$,
$$
 \langle Bx,U^k By\rangle
 =\langle UJx,U^k By\rangle
 =\langle Jx,U^{k-1}By\rangle=0 .
$$
The first equality discards a quiet component against a red one. The second uses the isometry. The last uses retention again. Removing common powers proves pairwise orthogonality of the $N$ translates of the first red range. Each has dimension $r$. See [Flag438.redDimension](Flag.lean). The observer need never ask how old the warning is. Reversibility still forces the corresponding directions to be distinct.

**Attainment for a prescribed quiet contraction.** Let $M$ be any contraction on the $h$-dimensional input. Choose $B$ with $r$ output dimensions satisfying $B^\dagger B=I-M^\dagger M$ of rank $r$. Use the input as the entire quiet space, plus $N$ slots of dimension $r$ each, all red. Send $x$ to $Mx$ in quiet and $Bx$ in slot one. Shift slots $1,\ldots,N-1$ forward. Map the last slot isometrically onto the remaining orthogonal complement in the quiet plus first-slot space. The columns are orthonormal and fill the space. This unitary keeps all red histories through tick $N$, including those first signalled later, and gives quiet amplitude $M^j$ at every $j\le N$. It can be realized at integer ticks by a finite self-adjoint generator by choosing eigenphases. This construction supplies no bound on locality or control complexity.

This is the classical finite power dilation cost for a full quiet launch. [Context](Context.md) credits the prior theorem. The lower argument also permits extra unused quiet levels. It never needs a prescribed quiet amplitude beyond the first tick.

## Repeated inspection with error

Now inspect every tick. Let $C$ be the compression of $U$ from red to red. Let $F$ be the remaining block from unused quiet levels to red. Unitarity gives $BB^\dagger+FF^\dagger+CC^\dagger=I_R$. Write $`\|X\|_F^2=\mathrm{Tr}(XX^\dagger)`$ with **ordinary** trace. The finite identity is

```math
 \sum_{j=0}^{N-1}\|C^j B\|_F^2+
 \sum_{j=0}^{N-1}\|C^j F\|_F^2+
 \|C^N\|_F^2=d_R .
```

Conjugate the block identity by $C^j$, take the trace and telescope. [Energy438.count](Energy.lean) checks this equality in complex matrices.

For a uniform input, $`p=\|B\|_F^2/h`$ is the first red probability. The probability all the first $j+1$ checks are red is $`\|C^j B\|_F^2/h`$. These events are nested. If the probability of keeping the warning through tick $N$ conditional on first red is at least $1-\eta$ with $p>0$, then
$$
 d_R\ge Nhp(1-\eta),\qquad
 \Pr(\text{all }N\text{ red})\le d_R/(Nh).
$$
The first inequality is [Energy438.retained](Energy.lean) after inserting the operational interpretation. It holds even if only the average over uniform launch is guaranteed. The second gives a direct experimental upper bound under the stated resource limits. A successful measurement log can challenge a dimension promise, the assumed isolation or the measurement model.

## What the warning costs in initial order

Measure initial order by $\log_2 D-S(\rho)$ in bits, with von Neumann entropy in base two. Support on the launch space gives $S(\rho)\le\log_2 h$. Thus exact persistence costs at least $\log_2(1+Nr/h)$ bits. The unitary construction and uniform launch attain this for the prescribed contraction. For the uniform monitored problem the lower bound is $\log_2(1+Np(1-\eta))$. These are entropy deficits relative to the entire system. They do not count how many output bits a reader sees.

[R435](../Draft-R435/Window.md) priced a single inspection over a window. Here the test starts quiet, writes a warning, and must preserve it under a specified pattern of future reads without resets. The [one-look calculation](Looks.md) gives a different scaling under weaker requirements. The alternative demands cannot be interchanged.
