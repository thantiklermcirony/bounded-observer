# Two indistinguishable movies, two different costs of answering

**Daniel John Murray · Bounded Observer R524 · 31 December 2026 · Research draft**  
[From the founding law](Returns.md) · [Overview](README.md) · [Passive histories](Histories.md) · [Formal limits](Kernels.md) · [Tests](commands.py) · [Run](commands.txt)

## The simplest comparison

Two sealed devices each have a single visible bit. Read the bit, toss a fresh fair coin, send the result to the device, read again, and repeat. In the first device the latest reading must give the coin. In the second the **change** between the two readings must give the coin. With a fair initial display, both perfect devices produce exactly the same distribution of all visible histories. Every string is equally likely. Both convey every coin correctly to a reader who retains the last reading.

For 16 coins one specification requires at least **131,072 internal states**, while the other works forever with **two**. Both minima are attainable by reversible permutations, even with reversal-invariant preparations. The larger device needs 17 binary degrees of freedom at the optimum. An exponential number of states means a linear number of bits.

The contrast concerns a restricted receiver. Inputs can choose reversible steps. They cannot take old records away, supply reset states, change the meaning of the scale or choose a step based on the previous display. Reading the change requires the reader to have access to an earlier label. We have not charged that outside reader for storing a transcript. If a data bus can swap its value with the device, it carries away the previous label and the bound can fail. That failure identifies the physical assumption doing work.

## 1. Specify what crosses the boundary

Use $k\ge2$ labels in $\mathbb Z_k$. Read $Y_0$ once and call the state after this nonselective first reading $\rho$. All runs count. Each subsequent command $A_t$ is uniform and independent of the entire apparatus, previous choices and readings. It selects one of a fixed set of unitaries $U_a$ on a receiver of dimension $n$. Next read the same projectors $P_y$ by the Lüders rule. The classical version uses permutations and a deterministic label. For the entropy inequality allow a faithful state $\pi$ preserved by every step and commuting with every projector. The uniform reference $I/n$ always works here. No spatial arrangement, step duration or thermal bath is needed.

The absolute task is $Y_t=A_t$. Define errors $E_t=Y_t-A_t$ modulo $k$, their joint law $R$ over $T$ rounds, and $p=R(0^T)$. A single subnormalized error operation, averaging over the independent command, is

$$
F_e(X)=\frac1k\sum_a P_{a+e} U_a X U_a^\dagger P_{a+e}.
$$

It satisfies **$F_e(\pi)=\pi/k$ for every error**. Summing the operations preserves trace. At reference the whole error string is therefore uniform, even if individual pointer outputs have complicated correlations. This calculation also works for any channels preserving the same reference in place of the unitaries. The dimension claims below require that the uniform reference works.

## 2. A finite bound with errors

The transformation from the launch to the error distribution is a measurement channel. Monotonicity of relative entropy followed by grouping the all-correct word against the rest gives, in nats,

$$
D(\rho\Vert\pi)\ge T\log k-H(R)\ge D_{\rm bin}(p\Vert k^{-T}).
$$

Here $H$ is Shannon entropy with natural logarithms. If only mean symbol error $\epsilon$ is specified, subadditivity and concavity give the lower bound $T[\log k-h(\epsilon)-\epsilon\log(k-1)]$, with $h$ binary entropy. Neither independence of the errors nor successful decoding of each particular command history is assumed.

There is a stronger ceiling for a particular error word $w$. With $\pi=I/n$, put $`b=n\|\rho\|_\infty`$, where the norm is the largest eigenvalue. Since $\rho\le b\pi$ and each operation preserves order,

$$
F_{w_T}\cdots F_{w_1}(\rho)\le b k^{-T}\pi,\qquad
R(w)\le b k^{-T}.
$$

If the initial label is uniform, $\rho$ is block diagonal with each block of trace $1/k$. This gives $b\le n/k$ even with degenerate projectors. Thus at certainty $n\ge k^{T+1}$ with a uniform initial label, and $n\ge k^T$ if the initial label is unrestricted. These statements count the receiver, including every unobserved level affecting future steps. With a prescribed initial support rank $r$, exact operation also implies $n\ge rk^T$. At the last differing command of two histories the resulting subspaces are orthogonal. Subsequent common unitaries preserve their separation because certain projections are identities on the occupied supports.

**After saturation.** If $b=k^T$ and $p=1$, the subnormalized all-correct state has trace one and is bounded above by $\pi$. It equals $\pi$. Every subsequent error word of length $s$ then has probability exactly $k^{-s}$. More generally conditional on all first $T$ correct with $p>0$, a particular subsequent error word has probability at most $b/(p k^{T+s})$. These predictions average over the unknown earlier commands. Conditioning on their specific values can change everything. The result concerns the reader who sees only the success event and maintains the input protocol. [Input.lean](Input.lean) checks the order and saturation deductions from the common reference identity.

## 3. A receiver attaining the bounds

Take $T+1$ slots $x_0,\ldots,x_T$ modulo $k$. Read slot zero. Command $a$ acts by

$$
(x_0,x_1,\ldots,x_T)\mapsto(x_1+a,x_2,\ldots,x_T,x_0-a).
$$

Reversing the order of slots $1$ through $T$ while fixing zero defines $\theta$. Substitution gives $\theta U_a\theta=U_a^{-1}$. The slot sum is conserved. Both the full set of configurations and the subgroup with sum zero are invariant. Use the uniform reference in the chosen set. These permutations lift to unitaries with reversal given by conjugation followed by $\theta$.

For $1\le t\le T$, $Y_t=A_t+x_t^{\rm initial}$. Earlier commands have not yet reached the incoming slot again. Initialize slots $1,\ldots,T$ according to $R$. Take $x_0$ independently uniform for the full set, or fix it by the sum constraint for the smaller receiver. The initial relative entropy is exactly $T\log k-H(R)$. Choosing mass $p$ at zero and spreading the rest uniformly over all other words makes the binary bound exact. A product law with uniform nonzero errors at each slot attains the mean-error bound. Both choices are reversal-invariant. An arbitrary $R$ is implemented by this construction with an even launch if it is symmetric under reversal of the word. No necessity of that symmetry for other designs is claimed.

With all future slots blank the two dimensions are precisely $k^{T+1}$ and $k^T$. The error on round $T+1$ is $x_0^{\rm initial}-A_1$. This explains why conditioning on earlier commands matters. The label correlations that are invisible in the averaged state can be recovered by another reader with a longer record.

## 4. The relation that can be renewed

Ask instead for $Y_t=A_t-Y_{t-1}$. Each command is a reflection, its own inverse, on $k$ states. Reversal can fix every state. Start uniformly at reference. A reader recovers $A_t=Y_t+Y_{t-1}$ forever with no initial departure from reference. The visible record is i.i.d. uniform because each command gives a bijection from commands to next labels at fixed previous label. The absolute device has the identical law up to its design horizon. A reader who discards the commands and looks only at the labels cannot identify the rule, even with exact statistics. Recording the inputs or replaying chosen commands distinguishes them.

**Every intermediate size for product alphabets.** Fix $k$ labels in a finite abelian group and ask for $Y_t=A_t-f(Y_{t-1})$ with $f$ fixed. Every exact device again shows the same i.i.d. movie when launched with a uniform display. Let $m$ be the largest number of labels mapped to a single value by $f$. With all initial labels supported, exact performance requires

$$
n\ge k m^T.
$$

For each label $y$ form the span of all occupied supports ending at $y$ after $t$ commands, of dimension $r_t(y)$. Pick a value $z$ with $m$ preimages. The single command $a=y+z$ maps the direct sum of all those predecessor spans into the new span at $y$. Correct measurement has no effect on any of them. Unitarity therefore gives $r_{t+1}(y)\ge m\min_x r_t(x)$. Iterate from $r_0(x)\ge1$ and sum over orthogonal final sectors. This argument uses a fixed step for the chosen input across all pasts. An external controller able to supply the old label can invalidate it.

For $k=lm$ take the product $\mathbb Z_l\times\mathbb Z_m$ and $f(u,v)=(u,0)$. Reflect the first coordinate and overwrite the second using the full slot device. With a uniform initial pointer this attains $k m^T$ and costs exactly $T\log m$ in initial divergence, optimal by applying the error bound to the second coordinate while averaging over the independent first input. A singleton factor gives the limiting cases. The product construction respects a common physical reversal.

**Sharpness for any function with arbitrary permutation steps.** Label the elements in each preimage separately by distinct integers $j(y)$ from $0$ to $m-1$. Use a display and $T$ base-$`m`$ slots, initially blank. On states whose first slot is zero specify $(y,0,x_2,\ldots,x_T)\mapsto(a-f(y),x_2,\ldots,x_T,j(y))$. Given the command, the new display reveals $f(y)$ and the appended index recovers $y$. This partial map is injective, so it extends to a permutation by bijectively matching the unused inputs and outputs. The first $T$ calls always see a blank and give the required answer. Thus $km^T$ is the exact minimum in the permutation and unrestricted unitary models. The extension need not have a common time reversal for every command.

## 5. A small experiment and a way to defeat it

Take an independently characterized receiver with at most 16 levels. Prepare a fair binary pointer after its initial reading. Send four fresh fair bits using the fixed operations. Under the model the chance of four perfect absolute replies is at most $16/2^5=1/2$. Preselect five separate trials of four commands each. With the null assumptions restored conditionally at every trial and whole-trial success inflation bounded by 0.01, the probability of five perfect trials is at most $0.51^5<0.035$. A 32-state device from section 3 is a positive control. A two-state reflection is a control for relational accuracy. Keep the decisions separate and include every timeout. This is a proposed test of the joint device assumptions. No physical data were collected.

The [checks](commands.py) deliberately break four assumptions. A reset can forget the old label. A repeated coin can be predicted after the first. Commands drawn from the initial hidden state can appear perfectly independent to a reader who sees only their string. A command-dependent scale can display success without changing the state. Thus statistical checks on the command string alone cannot establish the independence premise.

## 6. Put the outgoing records back into the count

Suppose round $t$ also brings in a blank register of dimension $b_t$. The receiver acts unitarily on itself and that register with the commanded step, then sends the register away permanently. The pointer remains on the receiver. Count all registers together, deferring their disposal by letting future steps act as identity on departed ones. This enlarged system has dimension $n\prod_t b_t$. The uniform reference identity still holds at each round, even for different unitaries at different rounds. Therefore

$$
p\le \frac{n\prod_{t=1}^T b_t}{k^{T+1}}
$$

for a fair initial display and initially independent blank registers. With mixed independent incoming registers $\sigma_t$ multiply the right hand side by $`\prod_t\|\sigma_t\|_\infty`$. The entropy inequality charges $\log b_t-S(\sigma_t)$ per incoming register in addition to $\log n-S(\rho)$, by additivity on a product. Maximally mixed inputs supply no such resource. If an input signal itself arrives in a pure distinguishable state indexed by $a$, include its carrier and represent its preparation by a command-controlled rotation of a blank. For other correlated sources this product calculation needs replacement.

This bound is sharp throughout a family. Split an absolute symbol into two factors of sizes $l,m$ with $k=lm$. Overwrite the first component in an internal $l^{T+1}$-state receiver. Swap the old second component into a fresh $m$-level blank at every round and set its new value from the command. For example $(v,z)\mapsto(a_v-z,a_v-v)$ is an involution for a second-component command $a_v$. With $z=0$ the outgoing signal carries the old value in a reversible code given the command. Thus $n=m l^{T+1}$ and $b_t=m$ give equality with the very same uniform pointer movie. For $m=k$ the receiver stays at size $k$ indefinitely as long as the stream of fresh carriers continues.

The receiver, the signal and the observer retaining earlier readings have different accounts. Calling all three one observer requires specifying what supplies the commands, what is kept, and which parts must be returned to their initial condition. Independent choice was granted here. Deriving it from a finite common source is a separate question.

## Context

Saving intermediate records in reversible computation has a long history, including [Bennett](https://ieeexplore.ieee.org/abstract/document/5391327). Exponential size bounds for one-way quantum automata and related encodings appear in [Ambainis et al.](https://arxiv.org/abs/quant-ph/9804043) and [Nayak](https://arxiv.org/abs/quant-ph/9904093). For the relative entropy inequality see [Müller-Hermes and Reeb](https://arxiv.org/abs/1512.06117). The task here requires repeated fixed readouts on fresh inputs. The comparison holds the entire passive law fixed and changes the rule for decoding an answer. No priority claim or conversion of relative entropy into heat is intended.
