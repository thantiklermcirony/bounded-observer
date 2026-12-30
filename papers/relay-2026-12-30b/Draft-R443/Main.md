# Both sides of a finite experiment

**Daniel John Murray · Bounded Observer R443 · 30 December 2026 · Written theorem for review**

[Guide](README.md) · [Single laboratory](Code.md) · [One closed unitary](Room.md) · [Finite list](Sample.md) · [Physical interpretation](Inside.md)

The question is how much memory a reversible device needs when the observer has to store every input, clock setting and record inside a finite laboratory. A reference device returns a system with some coherence missing, or gives a lasting warning. Can one private system with no resupply imitate it?

## 1 · Experiment

At horizon $N$ the target has a port with a fixed finite basis $i=1,\ldots,h$. On a quiet visit the dilation on a basis state is
$$
 |i\rangle\longmapsto \sqrt{p_{i,N}}|i\rangle |e_{i,N}\rangle,
 \qquad p_{i,N}=2^{-d_i/N},\qquad d_i\ge0 .
$$
Trace out this visit's ideal environment. The $e_{i,N}$ are unit vectors in a fixed finite space converging to $e_i$. The warning has effect $D_N=\mathrm{diag}(1-p_{i,N})$. On warning, the port is replaced by a fixed placeholder, the rest of the laboratory freezes and the warning time is retained. The target uses fresh environments only as a definition of the reference statistics.

For the matching bound assume the dephasing without the filter is a random diagonal unitary at each $N$. In other words its coherence coefficients satisfy
$$
 \langle e_{j,N}|e_{i,N}\rangle=\sum_\ell w_\ell v_{\ell i}\overline{v_{\ell j}},\qquad
 w_\ell\ge0,\quad\sum_\ell w_\ell=1,\quad |v_{\ell i}|=1 .
$$
This includes complete dephasing in any dimension by averaging diagonal Fourier phases. It includes **every such qubit** because any point in the complex unit disk is a convex combination of two antipodal phases. We take finite mixtures. See [Schur multipliers and mixed unitary maps](https://arxiv.org/abs/1807.06491) for the general distinction.

The examiner has a working laboratory including the port, a visible time flag of dimension $N+1$ initially zero and one fixed laboratory unitary applied before every quiet-input visit. The flag controls stopping and cannot be rewritten by the examiner. Initial laboratory state and final binary effect are arbitrary. The final effect can mix flag times. It can be read after any chosen visit. No control, system or disposal enters from outside during a run.

Give the simulator a catalogue of $J_N$ such laboratory designs, with $\ln J_N$ polynomially bounded. Let $D$ be the largest working dimension and assume $\limsup N^{-1}\log_2 D\le b$. All schedules encoded by the examiner use its own space. One simulator must work for all listed designs, all their inputs, all terminal visits and all final tests. It can depend on the catalogue, target and horizon. The error is the supremum absolute probability discrepancy, equivalently the supremum trace distance on laboratory and flag.

The simulator starts pure and independent. It uses a fixed joint unitary on port, visible flag and private memory, repeated with no replenishment or measurement. The examiner and simulator controls compose to one unitary for the whole room. The hidden dimension $m_N$ includes its clock, records and any private program. In particular, the working port is charged only once.

## 2 · The result

For a probability vector $z$ on port labels put
$$
 H(z)=S\left(\sum_i z_i|e_i\rangle\langle e_i|\right),\qquad
 d(z)=\sum_i z_i d_i
$$
with entropy in bits. For a fixed $0<\epsilon<1$ let

```math
 R_\epsilon=\max_{0\le x\le1,\,z}\{xH(z):xd(z)\le-\log_2\epsilon\}.
```

Then the optimal worst-catalogue rate of private log dimension is

```math
 \boxed{\displaystyle a_*=\min\{b,R_\epsilon\}.}
```

Every allowed catalogue sequence admits error at most $\epsilon$ eventually at any higher rate. One design per horizon suffices to exclude any strictly lower rate, even for limiting error at most $\epsilon$. With the examiner at capacity the **whole room** costs rate $`b+a_*`$ in this factorization. A component chosen in advance from a catalogue is installed before a run. The cost of a coherent register choosing among the entire catalogue would need to be counted if that were allowed.

For constants $d_i=d>0$, this reduces to $`\min\{b,(\max_z H(z))\min(1,-\log_2(\epsilon)/d)\}`$. For complete dephasing of a qubit, $\max H=1$. For a qubit with overlap magnitude $c$, the corresponding quantity is the binary entropy of $(1+c)/2$, by diagonalizing a mixture of two pure states and maximizing its determinant at balanced weights.

## 3 · Why both upper bounds hold

**Storage.** Average over the complete list of random diagonal unitaries at every step. Every fixed script is a physical instrument, including the warning, even when each next laboratory input depends coherently on earlier outputs. The unconditional final state of the reference is their mean. [Sample](Sample.md) gives a list of size at most a polynomial in $N$ times $D+1+\ln J_N$ for error $1/(N+1)$. [Room](Room.md) implements its uniform mixture from one pure vector with polynomial overhead. This costs rate at most $b$.

**Survival and entropy.** Without any cap on the examiner, [the earlier bound](../Draft-R442/Main.md) suffices at any rate above $R_\epsilon$. Indeed $N D_N$ converges to $(\ln 2)\mathrm{diag}(d_i)$ and the limiting environment sees only the diagonal of the input. The diagonal can be any $z$. To remove the intermediate flag measurements in that construction, keep the quiet word labels private as before. On the first warning send the input through the parent-specific red map to a private slot identified by its parent, time and age. Return a fixed port placeholder and write the time on the visible flag. Advance the private age and freeze everything else on later calls. Only quiet states can produce new red entries.

These columns are isometries on the required input sectors and their outputs are orthogonal between different parents or between new entrants and older ages. In particular different first-warning times and the quiet branch have orthogonal private labels at every terminal visit. Tracing the private system is exactly equivalent to the original flag tests even under coherent final measurements. The direct sum of the private quiet labels and private red slots fits in at most the total device dimension used by [the first-crossing construction](../Draft-R441/Main.md). Tensoring with the port and visible flag changes rates by zero. Unused columns are completed once to a unitary.

## 4 · Why a smaller device can fail

If $R<\min(b,R_\epsilon)$, choose $x,z$ with $xH(z)>R$ and $2^{-xd(z)}>\epsilon$. If necessary, slightly reduce the maximizing prefix fraction to get strict slack. Choose a label rate strictly between $R$ and $\min(b,xH(z))$. [Code](Code.md) constructs one reversible laboratory using that many label bits per visit in the limit. At the chosen prefix the ideal quiet weight tends to $2^{-xd(z)}$, and every subspace of rank at most $2^{NR}$ carries vanishing quiet weight.

The examiner starts pure in this test. In any replacement the entire room remains pure. Projection onto the quiet flag followed by tracing the private memory therefore gives a subnormalized laboratory operator of rank at most $m_N$. Test for quiet and the orthogonal complement of its support. The alternative gives zero and the reference eventually gives more than $\epsilon$. This proves the lower bound, without using the random-unitary condition. A smaller design can be padded by a spectator to reach rate $b$. The separation uses a terminal effect chosen for the proposed device. It does not estimate that effect from a single observed trajectory.

At any interior size $`0<R<\min(b,\max H)`$ the sharp limiting worst error for dimension $\lfloor2^{NR}\rfloor$ is $2^{-C(R)}$, with $C(R)=\min_{xH(z)\ge R}xd(z)$ for $0\le x\le1$. The upper follows from the corresponding [unrestricted result](../Draft-R442/Main.md) with slack for polynomial overhead. For the lower, choose an input and fraction at any slightly higher rate still below $b$, then use continuity of the convex cost in the interior. The simultaneous design in [Code](Code.md) permits the same laboratory sequence for the range of lower bounds. Endpoint errors can depend on subexponential overhead.
