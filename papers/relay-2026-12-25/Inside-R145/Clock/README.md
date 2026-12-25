# The clock, the moving record and the two pointers

**Daniel John Murray · R145 · Written derivation [D]**

[Study](../README.md) · [General clock proof](Clock.md) · [Two speeds](../Medium/README.md) · [Bound calculator](rates.py) · [Output](rates.txt) · [Small complete model](paired.py) · [Output](paired.txt)

Can the laboratory itself write the answer without anyone switching the detector on at the right moment? Yes in this family. Calibration is still required. The construction below gives one static device approaching the speed bound and a second device comparing two different returns in a single run.

## 1. A finite moving clock

Use $J=\hbar=1$. Let $T$ be the last planned write time. Choose odd $k$ and positions $0,\ldots,k$ with real hopping strengths

```math
g\sqrt{(j+1)(k-j)},\quad 0\le j<k,\qquad g=\pi/(4T).
```

No hop exceeds $g(k+1)/2$. Start at position zero. The free position at time $t$ has binomial distribution with parameters $k$ and $p(t)=\sin^2(gt)$. Indeed restrict $g\sum_{r=1}^k X_r$ to the symmetric subspace of k spins in the basis of normalized fixed-weight sums. Counting flips gives the displayed hoppings and the product of identical rotations gives the distribution. A single excitation on a path of $k+1$ spins implements the same matrix. This is an application of [perfect transfer chains](https://arxiv.org/abs/quant-ph/0309131).

Write at time $T_i=T$ or $T/2$ by decorating the bond entering position $\lceil k p(T_i)\rceil$ with the unitary of [the general clock proof](Clock.md). The apparatus never evaluates the time. Each threshold labels a set of positions on the written side. For $0\le t\le2T$, the free probability $q_i(t)$ of being on the wrong side of this cut satisfies

$$
\sqrt{q_i(t)}\le e^{-k(p(t)-p(T_i))^2}
 \le \exp[-k a^2(t-T_i)^2/(4T^2)].
$$

The first inequality is [Hoeffding's bound](https://doi.org/10.1080/01621459.1963.10500830) on the binomial law. The rounding points both tails in the required direction. For two gates take $a=\sin(\pi/8)$. Factor the sine-square difference into $\sin(g(t+T_i))\sin(g(t-T_i))$. The first factor is at least $a$ and the second has magnitude at least $|t-T_i|/(2T)$. For one gate at $T$, use $a=1$ from $|p(t)-1/2|=|\sin(\pi(t-T)/(2T))|/2$.

Hence the integral of each wrong-side amplitude through $2T$ is at most $2\sqrt\pi T/(a\sqrt k)$. At distance at least $rT$ from a scheduled time, with $r=2\sqrt{\log d/k}/a$, its wrong-side amplitude is at most $1/d$.

## 2. A sharp return with an internal write

Use the [R144 echo](https://github.com/thantiklermcirony/bounded-observer/tree/main/papers/relay-2026-12-25/Inside-R144/Echo), including its two possible ends, with the even encoding and bounded-range laboratory in [Clock.md](Clock.md). Use integer $w=\lceil3d^{4/5}\rceil$ and $k$ the smallest odd integer at least $d^{9/10}$. The alternating target changes slowly because adjacent differences of a smooth envelope are small. The free error $e$ and rate $\lambda$ obey the bounds in section 3 of Clock.md. The nominal return is $T=(2d+3+4w)/4$.

For every inspection in $[(1+r)T,2T]$ the probability of a wrong or blank pointer is at most

```math
\left(\sqrt e+1/d+2\sqrt\pi\,\lambda T/\sqrt k\right)^2 .
```

Here $\sqrt e=O(1/w+d/w^3)$ and $\lambda=O(1/w)$. The clock contribution is $O(d^{-1/4})$. The earliest guaranteed readout divided by distance tends to $1/2$. The window grows proportionally to distance and permits repeated inspections as quantified in Clock.md. The finite device can eventually undo the record.

To apply the [lower bound](../Budget/README.md), take an idle maximally mixed signal and an isolated pure lab bit. Swap its purity into the two equally sized eigenspaces of the launch involution using a lab unitary. These eigenspaces define the logical bit and a complementary factor. The swap can act on the seed block. Include the pure path clock and blank pointer in the initial state. The idle dynamics can omit the dressed clock coupling, a common local change. The idle signal stays maximally mixed. Even counting the entire path spin Hilbert space, the entropy deficit is $(k+2)\log2+\log3=o(d)$. The layout uses $O(w+k)$ lab sites. These facts place the whole construction in the class bounded in the other direction. No external pulse is needed after preparation. Planning the distance and programming the relative rates remain inputs.

## 3. Two records in the same run

Use the [four-component chain](../Medium/README.md) with the same choice of $w,k$. Give each mode its own inert lab generator $`c_{*i}`$. Use launch operators $`A_i=i c_{*i}\Gamma(x_i)`$ and readouts $`B_i=i c_{*i}\Gamma(b_i)`$ with the unit vectors specified there. The two launches commute and so do the two readouts because the relevant pairs of Majorana directions are disjoint and orthogonal. Prepare $(I+A_1)(I+A_2)/N$. This uses two bits. Both single-readout probabilities in free evolution are unchanged from the single-input calculation. In expanding the trace, every extra term contains an unmatched inert generator. The same construction works with two purity ancillas, and a joint seed containing both launches, both readouts, inert and boundary directions. Its dimension is bounded independently of distance.

Attach two qutrit pointers to the same clock. The two planned times are $T_1=(2d+3+4w)/(4/3)$ and $T_2=2T_1=T$. They use distinct thresholds for sufficiently large k. Let $U_i$ be the respective write gates. They commute and use different pointers. In clock position $x$ let $W_x$ be the product of gates passed by that position. Use the static Hamiltonian of Clock.md with this block-diagonal $W$. Only the two selected hops change. The path may be folded to place both near the seed. This is an engineering assumption about the laboratory.

In the rotated coordinates the signal and pointer Hamiltonian at position $x$ is $W_x^\dagger H W_x$. Compare with an ideal product of the free clock and the state propagated by $W_t^\dagger H W_t$ where $W_t$ includes the gates scheduled through time $t$. The latter state is continuous across each switch. For each position the norm of the difference of generators is at most the sum of $\lambda_i$ for which the two gate lists disagree. Toggle one factor at a time, using commutation of the gates and invariance under unitary conjugation. The resulting residual norm is at most $\sum_i\lambda_i\sqrt{q_i(t)}$ by the vector triangle inequality. Undoing the rotation on positions with the correct gate list gives the ideal sequence of physical writes separated by free evolution.

For fixed $i$, the rate satisfies $`\lambda_i\le8\pi\|C e_i\|/(\sqrt7 w)`$ by the derivative estimate in Clock.md and $Ae_i=0$ in the notation of the medium. The ideal two-write error is at most $4(e_1+e_2)$ by the sequential projection bound in Clock.md. Here $e_i\le R_i(T_i)^2/4$ from the medium. The ideal first gate writes the same statistics as the first projective measurement when the second acts on a separate pointer. The second reading need not commute with the first in the Heisenberg picture.

For $t$ between $T_1+rT$ and $T_2-rT$, the correct pattern is the first answer and a blank second pointer. Between $T_2+rT$ and $2T$ it is both correct signs. For either interval once nonempty the failure amplitude is bounded by

```math
2\sqrt{e_1+e_2}+\sqrt2/d+
\frac{2\sqrt\pi\,T}{a\sqrt k}(\lambda_1+\lambda_2).
```

Both probabilities of the intended pattern tend to one. By the two-inspection bound one can also inspect both intervals in the same run. The gate times were programmed. The independent evidence for the two distinct propagation times is the passive laboratory trace-distance bound in the medium paper. This distinction matters since a slow detector alone could give a misleading time.

## 4. How much has actually been tested?

The [rate table](rates.txt) uses analytic bounds. At a million links the one-pointer lower bound is 94.01% rounded down. At that distance the conservative two-pointer bound is still zero. The latter exceeds 97% at ten billion links. These rows are evaluations of inequalities, not simulations of those devices. No size optimality is claimed.

The [small replay](paired.txt) uses a one-layer laboratory, two exterior layers, two inert generators, two qutrits and five clock hops. It propagates all 32 occupied initial directions through a 6,912-dimensional Hamiltonian. It uses a delta launch at the first layer, the same local coordinates at return, and scheduled times 2.25 and 4.5. The sign convention is plus for the shorter chain. There is no broad wave here. The total variation distance between the full pointer distributions at time 9 is about 0.207. Both correct signs together occur only about 29% and 9% of the time respectively. This tiny implementation is a poor reader. The finite example checks the Hamiltonian construction and its limitations. It cannot validate the asymptotic estimate.

The model assumes specified unitary dynamics, engineered bonds and isolation, a shared preparation basis, a known scale of distance, and joint local gates. It does not explain the origin of those inputs in nature.
