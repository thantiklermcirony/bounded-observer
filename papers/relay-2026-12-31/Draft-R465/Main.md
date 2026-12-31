# How long does a finite observer need to learn a wave cone?

**Daniel John Murray · The Bounded Observer · R465 · Written theorem for review**

[The winding register](Register.md) · [Upper bound](Readout.md) · [Lower bound](Limit.md) · [Formal scope](Formal.md)

The [earlier cone test](../Draft-R464/Finite.md) assumed that seven displacements continue unchanged in a larger world. A weak interaction winding many times around the room can evade that test. Here we allow **arbitrarily long displacements**. A quantitative restriction on their total weight suffices for finite reconstruction. We find matching upper and lower powers of the accuracy, including the cost of deciding whether all the components share one long-wave geometry.

## Model

Use three periodic integer labels of period $N\ge4$, a fixed number $d\ge2$ of real components per vertex and finitely many edge ports per vertex. The upper bounds on calls are uniform in the number of ports. Unused ports can have zero couplings. In the cover a port $a$ has displacement $v_a\in\mathbb Z^3$ and real matrix $B_a$ independent of vertex. Put

```math
 A_a=B_a^\mathsf T B_a,\quad t_a=\mathrm{tr}\,A_a,\quad
 (Cf)_{x,a}=B_a(f_x-f_{x+v_a}),\quad
 D=\begin{pmatrix}0&C^*\\C&0\end{pmatrix}.
```

Represent each bond once. Zero displacement contributes nothing. The internal kinetic coordinates are calibrated. These incidences specify a continuation to larger rooms. The displacements and coefficients are unknown.

One query is one tick $U=e^{-iD}$ on the room with a winding register as specified below. Assume all frequencies on the cover are bounded by known $0<\Omega<\pi$, including all twists used. Count total calls, including inverse calls and any parallel copies. Allow coherent preparation and readout, otherwise arbitrary known controls, and independent repetitions. A call can attach a reversible counter that updates by the actual number of boundary crossings. It does not reveal the coupling list. The lower bound even permits arbitrary coherent choices of twists and intermediate observations. Port labels do not reveal the unknown displacements.

The target is the entire matrix quadratic form
$$
 Q(p)=\sum_a(p\cdot v_a)^2 A_a
 =\lim_{h\to0}\frac{2\sum_a(1-\cos(hp\cdot v_a))A_a}{h^2}.
$$
The phase pairing uses translation labels. No lengths or angles of physical edges enter. For numerical guarantees use $`\|Q\|_*=\sup_{\|p\|_2=1}\|Q(p)\|_{\rm op}`$. This coordinate norm specifies the accuracy. A common acoustic cone requires $Q(p)=(p^\mathsf T Gp) I_d$ with $G>0$. Its connection to the [four-sign rule](../Draft-R464/Finite.md) concerns the scaling limit. Assume strict acoustic positivity when interpreting agreement as a nondegenerate cone.

## Resource theorem

Fix $\delta>0$ and $B>0$. Supply the bound

```math
 \sum_a \|v_a\|_2^{\,2+\delta} t_a\le B.
```

It limits the weight allowed far from a source. For fixed parameters and small $\epsilon>0$ the worst-case number of queries to estimate $Q$ within $\epsilon$ with probability at least $2/3$ is

```math
 \boxed{\displaystyle \Theta\left(\epsilon^{-\max\{1,\ 1/2+1/\delta\}}\right).}
```

Under the strict acoustic positivity promise, the same order holds for distinguishing a common cone from $`\|Q^\circ\|_*\ge\epsilon`$ where $Q^\circ=Q-\mathrm{tr}(Q)I_d/d$. Indeed removing the trace costs at most a factor two in operator norm, so reconstruction to $\epsilon/8$ suffices. The hard pairs below have a common cone in one world and a split in the other. Even if the whole ordinary untwisted device is known, the lower bound holds.

| Supplied bound | Cost of halving the error, asymptotic power |
|---|---:|
| Second moment alone | No uniform finite query bound |
| Moment of order 2.5 | $2^{5/2}$ |
| Third moment | $2^{3/2}$ |
| Fourth or higher moment | $2$ |

The case of a fourth moment has no logarithmic loss in this query model. Only the worst-case **power** is asserted. Constants depend on the fixed parameters. No claim is made about wall time or total circuit size. The upper construction has a finite spatial counter with $m=O(\epsilon^{-1/\delta})$ positions reused for each direction, plus the work space of the coherent estimation circuit. This order of $m$ is necessary if every boundary crossing is recorded only modulo the same $m$. The [programmable phase extension](Digits.md) treats a different access model. A small list of phases can require high precision.

## Why this is about observers

A counter observing one link cannot distinguish a short step from a longer step ending at the same site after complete circuits of the room. The winding register records the missing part of the path. [Register](Register.md) shows that a second moment of the origin of an edge recovers the acoustic coefficients. The observer gets the finite wave step rather than direct access to its generator. [Readout](Readout.md) recovers the relevant second moments by interference of integer powers and proves the cost bound. [Limit](Limit.md) tests even an observer able to change controls between readings.

For a pair of specified alternatives, the [echo test](Echo.md) uses a calibrated sign reversal and a single final bit.

The experiment needs a physically marked boundary, a translation law, coherent control of the wave and its records, and a quantitative restriction on distant couplings. Erasing the winding, losing the bandwidth guarantee, or allowing a different continuation alters the answer. The results locate exactly what the model charges for one inference. They do not imply that nature supplies a winding meter, selects one common cone or obeys this incidence dynamics.
