# Three false resonances and how to catch them

[Apparatus](Inside.md) · [Reproduce](Checks.md) · [Shorter window](Window.md)

## A false positive is possible

The primary register can be excited by any of four positive face frequencies. The other three produce resonances at ratios

$$
R=\sqrt{6/\lambda},\qquad \lambda=3+\sqrt3,\ 3,\ 3-\sqrt3 .
$$

A detector that merely sees conversion cannot identify the top face tone. Here is a fixed spatial test for all the alternatives. The argument is specific to the regular finite cell.

## Three extra ports

Let $f'$ be adjacent to $f$ across an edge meeting $i$. For each of the three lower positive $\lambda$ values add a separate device with the same apparatus and launch, changing only the contact vector to

$$
u_\lambda=\frac{|f\rangle+|f'\rangle}{\sqrt{2(2-\lambda/3)}}.
$$

The vectors need not have unit norm. They specify coefficients in the Hamiltonian. Their squared norms are at most $1/(1-1/\sqrt3)<3$, so the first block multiplier $`\|u\|`$ and the later multiplier $`(2/3)\|u\|^2`$ are both below 2 as required in [Inside](Inside.md).

Write $L=D^tD$, the honeycomb graph Laplacian. For its eigenvalue $\mu$, let the real projector have diagonal $w$ and nearest-neighbour entry $z$. Translations, exchange of the two sublattices, and cyclic permutations of the three lattice directions act on the side-three quotient, making these entries independent of site and edge. For instance the basis change sending $(1,0)$ to $(0,1)$ and $(0,1)$ to $(-1,-1)$ cycles the three unoriented edge families. From $L P_\mu=\mu P_\mu$ we obtain $3w-3z=\mu w$. Thus

```math
\|P_\mu u_\lambda\|^2=w\frac{2-\mu/3}{2-\lambda/3}.
```

The same relative factor holds for positive generator projections by the half-weight rule. Every extra port is blind to the top tone $\mu=6$. For $\mu=\lambda$ its squared overlap with the corresponding tone equals that of the primary port. Choose the normalized projected contact as the basis vector in each case so the overlap is real positive. This matches **both** the first and later transition coefficients.

## A uniform rejection bound

All registers are prepared independently in the same world, evolving as a tensor product at a common time. One group passes when the primary is marked and the three extra ports are blank. Accept the common-speed hypothesis only when four groups pass together. This uses 16 registers plus one common clock. The time of inspection and the Boolean combination of the bits are supplied operations. The clock does not itself trigger inspection. It is a Boolean reading of their simultaneous labels. No control depends on the unknown ratio.

For $R=1$ all extra ports have their nearest accessible one-pulse energy at least $1/2$ away from 6, hence mark with probability below $\eta^2$. The union bound on failure at a uniformly unknown inspection time in $[0,T]$ is

$$
4[(1/\sqrt d+\delta)^2+\eta^2]+12\eta^2 <0.0082.
$$

For $|R-1|\ge1/600$ the top tone is at least $1/100$ away. If every other tone is also at least $1/100$ away, a primary mark has probability at most $[(2+2/9)100\epsilon]^2$ by the energy bound alone.

Otherwise exactly one lower tone is within $1/100$. All other distinct one-pulse frequencies are then more than $1/2$ away. Indeed the smallest ratio of consecutive positive frequencies exceeds $1.12$, as follows by squaring the four entries in the table. Even $6.01/1.12<5.5$ and $5.99\cdot1.12>6.5$.

For the primary and its matching extra port retain the launch and the near tone on every other label. The two compressed Hamiltonians agree exactly, including detuning. Their initial vectors agree in the chosen bases. Hence at each $0\le t\le T$ their actual mark probabilities $p,p'$ differ by at most $4\delta+2\eta^2<0.004$. A group passes with probability at most

$$
p(1-p')\le p(1-p)+0.004\le0.254 .
$$

Four groups therefore give false acceptance probability below $0.254^4<0.0042$. Independence is conditional on inspection time. Taking the fourth power **before** averaging over the time is essential.

## What is actually recorded?

The mark bit is written by the same coupling that changes the pulse count. It remains accessible without measuring the whole wave. An internal clock with the same ideal register dynamics can record the phase of the run. The probability guarantee above counts every launch and uses no conditioning on a clock value. It assumes a fresh synchronized launch and the first inspection within one nominal period. Its average bound requires a uniform time distribution for the true match. [Window](Window.md) gives a shorter alternative, with its own timing condition.

If every register is simply left alone under the common-speed hypothesis, the ideal projected clock returns to the initial state up to phase after one period. The primary state outside the launch ray then has norm at most $\delta+\eta$. The extra ports have norm at most $\eta$ outside their launch ray. For $R=1/2$ the same energy argument confines each register to the launch ray up to small leakage because every other accessible energy is more than $1/2$ away. Thus this autonomous mechanism can come close to restoring its ready state in either case. It also loses the comparison. Copying it for later use needs additional storage.

A projection onto a label usually fails to commute with the full converting Hamiltonian. The separate [Lean record proof](Record.lean) concerns energy-preserving copies of commuting projections and a cyclic scheduled unitary. It cannot be invoked to give this apparatus a free nondisturbing external readout. A flip built into the contact Hamiltonian is covered by the isometric construction in [Inside](Inside.md).

The promise leaves a neighbourhood of equality undecided. No finite-precision experiment of this kind proves exact equality for an unknown continuously varying physical system. Near any fixed ratio, probabilities at a fixed finite deadline vary continuously.
