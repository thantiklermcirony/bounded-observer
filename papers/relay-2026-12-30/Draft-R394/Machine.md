# A reversible reader with a clock made of pairs

**Daniel John Murray · R394 · Construction for [Assembly](Assembly.md)**

[Program and graph check](machine.py) · [Output](machine.txt) · [Inspection bound check](assembly.py) · [Output](assembly.txt)

The program is a list of fixed matrix elements. Nothing outside the system chooses the next operation. All terms are Hermitian. Backward transitions are as important as forward ones.

## 1. A word operation that keeps every intermediate energy

Use the negative sign as bit one. A block has $s$ source bits, $c$ label bits and one flag, with the reader bits initially zero. Its energy up to a constant is
$$
 2G\sum_i a_i+2Gl f + J(1-f)\sum_i z_i .
$$
A routing site carries a payload $x$ consisting of an accumulator $h=0,\ldots,l$ at energy $2Gh$, a predicate bit and two zero-energy working bits. Use $l\ge1$. A command permutes the payload, possibly jointly with **one** external bit. The same commands can be used at many positions. A name includes a bit address if required. There are polynomially many names in $s$.

List the selected input words $a$ with their assigned output words $b$ and labels $z$ from division with remainder in [Assembly, section 3](Assembly.md). For each entry do the following.

1. Toggle the predicate on a match with $(a,0,0)$ of source, flag and label. Leave all scratch bits clear.
2. If the predicate is on, move from $a$ to $b$. Some bits must lose a one, others must gain one. Alternate one loss with one gain until the gains are exhausted, then take the $l$ extra losses. A loss at accumulator level $j$ is the transposition $(j,1)\leftrightarrow(j+1,0)$ on accumulator and addressed bit. A gain uses the inverse at the appropriate level. The accumulator stays in range and finishes at $l$ on the matching path. Each transposition includes the predicate as a control inside the routing site.
3. With this same control, exchange $(l,0)\leftrightarrow(0,1)$ on accumulator and flag. The label is still blank. Now toggle the required label bits under the predicate, with the flag up.
4. Toggle the predicate on a match with $(b,1,z)$ and clear scratch again.

Before one entry, each visited input is either untouched with zero flag or is a previous image with flag up. Earlier images cannot match the new image by injectivity. The second toggle therefore clears exactly the predicate set by the first. This is an induction on entries. The accumulator ends at zero and energy never changes along a visited path. The unselected words never fire. The transpositions are defined on the full space even when a state cannot occur from the specified input.

A many-bit match needs no many-site matrix element. Copy one test literal into a clean payload bit by XOR, including a negation on the payload for a zero literal. Write a chain of prefix ANDs into initially clear scratch bits by XOR. To extend a prefix, load the previous prefix and next literal into two payload bits, toggle a new scratch bit on their conjunction and undo the loads. XOR the final prefix into the predicate, then reverse the prefix computation. Negative literals never flip any source, label or flag. At most $w=s+c+1$ scratch bits are needed, shared across all blocks. Each test uses $O(s+c+1)$ commands. The program length $P=O((s+c+1)2^s)$ can be padded with identity commands to $P\ge2$. The proof charges the reader for this whole program.

## 2. Routing with at most two sites at a time

Let $m$ be the number of real blocks per module. Add empty stations for inspection. Each station has one routing site, called a port. A real port has waiting, done, received and handoff states $W,D,R,H$ with zero energy and no payload. It also has available states $N_x$ and entry and exit states $S_{a,x},E_{a,x}$ for command name $a$. All three carry the payload energy. Each empty station uses just seven states $W,D,R,H,N,S,E$, no payload and identity operations. All $P$ program cells have the alphabet idle, in, active, out, hold, restart and zero energy. Only the last uses hold and restart. Count all unused states.

An arrow adds the indicated partial isometry and its adjoint, with coefficient $\kappa$. All unmentioned sites are untouched. Symbol changes ensure disjoint initial and final subspaces, so each grouped arrow including its adjoint has norm one before scaling. Include the following terms once each.

| Sites | Forward action |
|---|---|
| Last program cell and port $j$ | $(\mathrm{hold},R_j)\to(\mathrm{restart},N_{j,0})$ |
| Last and first program cells | $(\mathrm{restart},\mathrm{idle})\to(\mathrm{idle},\mathrm{in})$ |
| Program cell $i$ and port $j$ | $(\mathrm{in},N_x)\to(\mathrm{active},S_{a_i,x})$ |
| Port $j$ alone or with its addressed bit | $S_{a,x}\to E_{a,x'}$ with that command's permutation on payload and possible addressed bit |
| Program cell $i$ and port $j$ | $(\mathrm{active},E_{a_i,x'})\to(\mathrm{out},N_{x'})$ |
| Program cells $i,i+1$ for $`i<P`$ | $(\mathrm{out},\mathrm{idle})\to(\mathrm{idle},\mathrm{in})$ |
| Last program cell and port $j$ | $(\mathrm{out},N_{j,0})\to(\mathrm{hold},H_j)$ |
| Ports $j,j+1$ if the latter exists | $(H_j,W_{j+1})\to(D_j,R_{j+1})$ |

Entry and exit sum over payloads. The permutation arrow appears **once per distinct command name per real port**, regardless of repetitions in the program. Empty ports collapse every name to the same identity, with just one $S\to E$ term. Using one permutation term per occurrence would give incorrect hopping amplitudes. Scratch is shared. A port only addresses its own block or that scratch. All other reader terms are the diagonal energies already specified.

Start with the last cell at hold, first port received and all others waiting. The remaining cells are idle. There is one non-idle cell, a prefix of done ports, one current port and a suffix of waiting ports. During an active instruction, the current port is either its entry or its exit. The only moves are to undo the entry or do the permutation, then to undo that permutation or leave the command. For an in or out cell only the incoming and outgoing arrows can act. At restart the payload is zero. At hold only the handoff and the appropriate terminal or starting arrow can act. The first received port has no predecessor, and the last handoff has no successor. Thus there is no branch even when the adjoints act.

Position is recoverable from the marked cell and port, including entry versus exit. At any fixed position, reversing the command prefix recovers the input. Consequently different inputs and positions name orthogonal basis states. On each path the reference diagonal energy is constant. The restriction of the static Hamiltonian is exactly a scalar plus $\kappa$ times path adjacency. Off the path the same matrix can couple states of unequal energy. Global commutation with the bare energy is unnecessary.

There are $4P+3$ vertices per station, counting received, restart, four stages per command and handoff. The last station ends at handoff. For $d$ stations, $m$ real, and $a$ distinct command names, an upper count of grouped coupling terms is
$$
 Q=d(2P+2)+P+(d-1)+ma+(d-m).
$$
This counts the wrap edge and links between cells. On the **entire** space the triangle inequality gives $`\|K_{\rm module}\|\le Q\kappa`$. The port dimension $4+8(1+2a)(l+1)$ has logarithm $O(\log s)$. The diagonal port energies are nonnegative, so their partition functions are bounded by their dimensions.

## 3. How much of the inspection window works?

Choose an integer $C\ge1$, $d=12Cm$, $p=m(4P+3)$ and $N=12Cp$. All positions $j\ge p$ counting from zero have the completed output. For scaled time $u=\kappa t\in[Cp/3,Cp]$, let $F_j$ be the amplitude from zero to $j$ at time $u$ on the infinite line with unit hopping,
$$
 F_j=\int_{-\pi}^{\pi} e^{-2iu\cos\theta} e^{ij\theta}\frac{d\theta}{2\pi}.
$$
The half-line amplitude from its endpoint is $F_j-F_{j+2}$ by odd reflection about $-1$. This difference has the required initial condition, solves the same nearest-neighbour equation and vanishes at $-1$. Integrating the derivative of the integrand for $F_{j+1}$ gives $|F_j-F_{j+2}|=(j+1)|F_{j+1}|/u$. Hence by unitarity
$$
 \sum_{j=0}^{p-1}|F_j-F_{j+2}|^2\le p^2/u^2\le9/C^2 .
$$
Cut the half-line after vertex $N-1$. Applied to the initial endpoint, all powers of adjacency of degree less than $N$ coincide. Both norms are at most two. Taylor expansion bounds the difference of state vectors by
$$
 2\sum_{r\ge N}(2u)^r/r!
 \le 2(2eu/N)^N/(1-2u/(N+1)).
$$
The probability difference is at most twice this norm. This proves the bound for **every** time in the window. Without a coast, a late read need not see the completed record. On a fixed finite path recurrence also rules out a permanent guarantee.

## 4. Context and failure modes

The construction uses the Hamiltonian history method. Related fixed Hamiltonian computations include Daniel Nagaj's [railroad-switch construction](https://arxiv.org/abs/0908.4219) and [two-local qubit computer](https://arxiv.org/abs/1002.0420). Here one must also maintain exact resonance along the chosen paths and account for the initialization, unused state space and whole operator norm. No priority is claimed.

All settings are ideal. Wrong clock energies, fabrication disorder, noise, a ban on large ports or a requirement to prepare the program by the same machine could defeat this construction. [The checks](machine.txt) exhaust small inputs and a separate small routing system, and [the clock samples](assembly.txt) probe the inspection bound. These are finite checks of parts of the written argument.
