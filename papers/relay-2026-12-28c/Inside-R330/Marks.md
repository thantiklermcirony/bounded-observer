# Let the energy difference write the record

**R330 · A finite autonomous comparison · Mathematical proof for review**

[Four arrangements](Four.md) · [Complete calculation](marks.py) · [Saved replay](marks.txt) · [Study guide](README.md)

One bit controls which of two arrangements is physically present. Neighbouring bits can move in sequence after that first bit changes. Will the act of keeping a record destroy the comparison? The following device includes the back reaction in its Hamiltonian.

**Result.** Use the two-copy fixed-number chain in [Four](Four.md). With a single inspection anywhere in a window whose end is twice its start, the model gives

| Hypothesis | Probability of seeing at least the first eight marks |
|---|---:|
| Natural ground contrast, including any common sum of separate endpoint prices | Below 0.35% at every time |
| Same excitations and ground states, with the two ground energies aligned | Above 96% throughout the window |

The measurement can be just the eighth bit. These are bounds under the model, not experimental frequencies. The device needs blank bits, a prepared ground state, known couplings and a sufficiently long coherent interval. It requires no intervention at a precise intermediate time. A switch bias counts as a physical change to the experiment.

## 1. One fixed generator

Take $N=32$ initially blank bits. Work in the sector of strings with the first $j$ bits on and the remaining bits off, $0\le j\le N$. A hop $j\leftrightarrow j+1$ flips bit $j+1$ if its left neighbour is on and its right neighbour is off, with fixed sentinels at the ends. Those conditional flips preserve this sector exactly. Give the hop matrix $J$ on this sector zero diagonal and entries

```math
 J_{j,j+1}=J_{j+1,j}=\frac{\sqrt{(j+1)(N-j)}}{N}.
```

Use the arm matrices $A,B$ of [Four](Four.md). For the aligned case replace $B$ by $B+\Delta_n I$. With $b_n$ the analytic floor determined by the chain length, put

```math
 g=\min\{b_n/20,1/(100N)\},\qquad
 H=|0\rangle\langle0|\otimes A+
   (I-|0\rangle\langle0|)\otimes B +gJ\otimes I .
```

Here $|0\rangle$ denotes the all-blank string. In the allowed sector its projector equals the first bit being off. Thus only that bit controls which right-end couplings are present. All other bits interact along the register through fixed local conditional flips. The launch is the blank string and the ground of $A$. There is no assumed operation mapping one arm's ground into the other.

## 2. The unimpeded motion

$J$ is the restriction of the sum of $N$ independent bit flips divided by $N$ to the symmetric subspace, in the basis of uniform states of each weight. Counting edges between consecutive weights gives the stated entries. This is a mathematical equivalence for calculating the motion of the unary register. It gives $`\|J\|=1`$ and, for $\theta=gt/N$ from a blank,

```math
 \Pr(j)=\binom Nj\sin^{2j}\theta\cos^{2(N-j)}\theta.
```

This weighted chain is an established perfect transfer construction. See [prior work](Prior.md). In the window $\pi/4\le\theta\le\pi/2$ the chance of fewer than eight marks in the ideal path is at most

```math
 r=2^{-32}\sum_{j=0}^{7}\binom{32}{j}=0.0010512008\ldots .
```

The binomial lower tail decreases as its success parameter increases, for example by coupling each bit to the same uniform random number across parameter values.

## 3. Why the natural energy contrast blocks the record

Write $D=H-gJ\otimes I$ and let $E_A$ be the first arm's ground energy. The launch has $`\|(H-E_AI)\psi\|=g/\sqrt N`$, which is conserved. Thus $`\|(D-E_AI)\psi\|\le g(1+1/\sqrt N)`$ at all times. Every nonblank sector has spectral distance at least $\Delta_n$ from $E_A$, since the B excitation gap is at least one and $0<\Delta_n<1/2$. Hence

```math
 \Pr(j\ge 1)\le
 \frac{g^2(1+1/\sqrt N)^2}{\Delta_n^2}
 \le \frac{(1+1/\sqrt{32})^2}{400}<0.0035.
```

This covers any time, even far outside the proposed read window. The bound concerns one inspection. Repeated projective probes change the dynamics.

## 4. Why the record travels when the grounds align

Now let $P$ select the ground vector in each position, $Q=I-P$, and subtract the common ground energy. The same conserved norm gives $`\|Q\psi\|\le 2g`$ by the unit gap. Integrating the projected evolution bounds the norm error of $P\psi$ against its evolution under $PHP$ by $2tg^2\le\pi N g$ in the window.

In the ground basis the projected Hamiltonian is $gJ$ with the first link multiplied by $s$, the magnitude of the ground overlap. The phase of the second ground can be chosen to make the overlap real and nonnegative. All other links are unchanged because the same ground state occurs at every later position. [Four](Four.md) proves $s\ge0.95$ independently of chain length.

Bound the first-link change by variation of constants using the ideal solution. Only amplitudes at positions 0 and 1 enter. The norm error through $\theta\le\pi/2$ is bounded by

```math
 \begin{aligned}
 &(1-s)\sqrt N\int_0^{\pi/2}
 \left(\cos^N z+\sqrt N\sin z\cos^{N-1}z\right)dz\\
 &\qquad\le(1-s)(\sqrt{\pi/2}+1).
 \end{aligned}
```

For the first integral use $\cos z\le e^{-z^2/2}$ by integrating $\tan z\ge z$. The second is an elementary derivative. The projector onto fewer than eight marks commutes with $P$. Its ground and excited parts are orthogonal, giving the full failure estimate

```math
 \Pr(j<8)\le
 \left(\sqrt r+(1-s)(1+\sqrt{\pi/2})+\pi N g\right)^2+(2g)^2
 <0.04 .
```

The bound includes amplitude lost to excited states and the distortion of the ground motion. There is no adiabatic assumption.

## 5. What it costs to see this

The read window is $[\pi N/(4g),\pi N/(2g)]$. For fixed $N$ it has the same exponential cost in chain length as the [single-switch lower bound](Four.md). Two sites per chain already give a window of about 320,768 to 641,535 inverse hopping units with the conservative choice of $g$. The marks can be inspected without switching anything part way through the experiment. Supplying the initial state, locating this window and making a final read remain operations for the observer. The record can later be erased by the same reversible dynamics.

The [numerical replay](marks.txt) includes all 100 internal states at each of 33 register positions. In 65 sampled times per setting the aligned probability of eight marks never fell below 0.99819. In the natural setting it stayed below 0.000003. This checks a short chain. The continuous-window claim uses the proof above. An experiment would need independently bounded calibration and preparation errors. With total launch trace distance $\epsilon$ and Hamiltonian error of operator norm at most $\eta$, each probability can change by at most $\epsilon+t\eta$ by contractivity and variation of constants. Long interrogation tightens the allowable Hamiltonian error. Neither noise immunity nor permanent memory follows.
