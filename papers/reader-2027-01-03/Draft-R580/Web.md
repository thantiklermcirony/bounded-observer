# A working observer on two different signal lines

**R580 · Autonomous transfer and a timing test within a finite network**  
[Walk and exact histories](web.py) · [Transcript](web.txt) · [Contact theorem](../Draft-R579/Contact.md) · [Earlier repair at rest](../R578-Exchange/Exchange.md)

A pulse leaves a station, exchanges its message at a second station, changes speed and returns. Both stations are physical parts of the system. An internal alarm compares the two travel times. The same closed, reversible rule keeps moving records between the two speeds for arbitrarily many laps, even in the presence of one specified type of permanent defect.

This resolves a necessity question. **Locality, unitarity, translation symmetry of the law, repeatable exchange and this form of record protection can all hold with unequal free propagation speeds.** The stronger conservation premise of the contact theorem does real work. An observer of this limited kind need not satisfy it.

## 1. A finite space of possible histories

Use sites of a periodic array with two commuting translations of orders $2L$ and 5. Take $L$ even and at least four. A tick is one application of a fixed unitary. Counting the first translation defines an axial separation. No physical length or metric is needed for the timing comparison. This **is** a chosen graph with two generators, a common discrete time and a rest frame. It tests a proposed inference from observation, without deriving the graph or modelling a web without preferred time.

At each site there are two species $v=1,2$ and two rails $z=0,1$ per species. A rail can be empty or carry a pulse with a three-bit word and two counters $u,t$ modulo $M=31$. Sites also have stationary marker labels and local storage. The marker label is a physical control in the initial state. Its value is preserved. With a single pulse the dynamics has three steps.

1. Increment $u$ for species 1 or $t$ for species 2. Translate along the first generator by $v(-1)^z$ sites.
2. Apply a Hadamard to the rail label, translate along the second generator by $v(-1)^z$, then apply the Hadamard again.
3. Apply the same collision rule to every column. It acts when there is one marker and one pulse there. The rule reads the marker, acts on the pulse and storage, and leaves the transverse coordinate unchanged.

These are local unitaries. Translations permute whole tracks. The two Hadamards act within the one-occupied-rail subspace per species and site, with identity on zero or two occupied rails. Counters advance only on occupied rails. The collision is a permutation described below. On any other marker or pulse count in a column take the identity there. This supplies an extension to a finite many-rail system. The computational checks use its invariant single-pulse sector. A column always contains five sites with cyclic diameter two. Collision range stays bounded as $L$ grows. Translating both the stored markers and the pulse commutes with every step. A particular marker configuration distinguishes locations. Translating only the pulse need not be a symmetry.

In the free region, suppress the independent counter permutations within each species. For the Fourier convention where a forward translation has multiplier $e^{ip}$, the two-rail block is

$$
 S_v(p)=\exp(i v p_y X)\exp(i v p_x Z).
$$

Here $X,Z$ are Pauli matrices. For continuous link phases, or on the translation cover, the infinitesimal generators at zero are $vZ,vX$. Their directional square is $v^2(h_x^2+h_y^2)I$. This follows from the specified gates. In particular the receiver has two independent axes. The finite torus itself has discrete Fourier labels. A derivative with respect to a continuous twist uses a family of comparison systems. The timing result below needs no derivative or continuum approximation.

## 2. The input, stations and record rule

Put A and B at opposite columns, writing them as 0 and $L$ for convenience. Each marker can occupy any of the five sites of its column. Prepare the pulse at A in species 1 with arbitrary rail state, uniform coherent amplitude over the five transverse sites and counters zero. Uniformity makes the transverse shift ineffective between the two Hadamards, so the pulse translates **exactly** by $v$ or $-v$ per tick on the two branches. This beam is localized to one column. It uses a prepared transverse mode, with no claim of point localization in an arbitrarily wide plane.

Each station changes $v$ to $3-v$, preserving the rail. It also exchanges a logical payload with the bit stored at the marker. Define a reversible encoding

$$
 E(m,s)=7m\ \mathrm{xor}\ e_s,\qquad(e_0,e_1,e_2,e_3)=(0,1,2,4).
$$

The integer $7m$ means the triple 000 or 111. Every three-bit word has a unique decoding $(m,s)$ by majority and the location of any minority bit. Station A stores a data bit $a$ and an alarm bit. B stores $b$ and a two-bit syndrome $r$. In decoded coordinates the data operations are

| Station | Record update |
|---|---|
| A | Swap $m$ and $a$. Keep $s$. Toggle the alarm if $u\ne 2t$ modulo 31. |
| B | Swap $m$ and $b$. Swap $s$ and $r$. |

Re-encode the outgoing word. All controls in the alarm remain unchanged during collision, so both station operations are involutions. A defect marker carrying $f$ flips the word by XOR with $e_f$ only on a species 1 pulse. Place identical defect markers at $L/2$ and $3L/2$. Each slow branch meets one. The fast branches pass them without disturbance. This restriction is intentional. A defect carrying $f=0$ has no effect.

## 3. What the two stations can establish

Both rail branches reach B after exactly $L$ ticks, then A after another $L/2$. All controls and all ancillary changes along the two paths coincide. Thus the two rail amplitudes recombine coherently at each station. At the first return the clocks hold $(L,L/2)$ modulo 31 and A's alarm stays clear. The same comparison succeeds at every return. In a control with distances per tick both one, the clocks first hold $(L,L)$ and the alarm flips for $31\nmid L$. This is a physical comparison carried out in the model. A finite counter can alias other travel times. No experimenter is choosing the next rule or evaluating the alarm from a list of trajectories.

The data registers at the beginning of a lap are $(m,a,b)$. For the defect described above, at the end of the lap they are $(a,b,m)$. Information actually traverses both speed sectors. B receives the previous pulse value and A receives the previous B value. The logical evolution is a permutation of three **qubits** as well as of classical labels, since the remaining degrees of freedom evolve independently of their logical values on the specified inputs. Entanglement with a spectator is preserved. This exchanges records without cloning them.

**Why the fixed defect is tolerable.** Prepare $s=r=0$. On the invariant set where each syndrome is either 0 or $f$, a slow transit exchanges those two possibilities in the incoming word when $f\ne0$. It preserves the majority. B swaps the resulting syndrome into storage. Neither the fast transit nor A changes the syndrome. The pair $(s,r)$ consequently follows

$$
 (0,0)\to(0,f)\to(f,f)\to(f,0)\to(0,0).
$$

When $f=0$ both remain zero. No clean auxiliary bits are introduced between laps. The defect is reversible and repeats. A physical word may remain one flip away from the repetition code during flight. What stays exact is the decoded message. After 372 laps, a common multiple of 3, 4 and 31, all prepared variables return, including the clocks. The model cycles through a finite set of stored messages. It does not consume a stream of fresh unknown inputs forever.

**Negative controls.** Change the defect from lap to lap, still imposing at most one flip per slow passage. A previous error can combine with a different flip and change the majority. Among the 64 ordered choices over three laps, 24 first fail on the third. If the two branches encounter different fixed defects, B can retain perfectly distinguishing path information in its syndrome. Tracing it out can lose rail coherence already on the first transit. The construction establishes neither general noise tolerance nor irreversible self-maintenance.

## 4. Which conservation law fails?

The contact theorem requires an exchange commuting with an additive generator for each common direction. Translation covariance of the full law means something else. An exact spatial check illustrates this. Put a positive-rail species 1 pulse one column before B. Free motion followed by collision lands it at B in species 2. Collision followed by free motion lands it at B still in species 1. The two outputs are orthogonal.

There is also an internal obstruction if one tries to interpret the collision as a converter at fixed common momentum. Restrict to an occupied station. Order the pulse factors as species, rail, then all other registers. The local collision is $C=X\otimes I\otimes V$, where $V$ is the record permutation including the marker operations. The free directional operator on the first two factors is $B=\mathrm{diag}(1,2)\otimes T$, for $T=Z$ or $X$. A proposed supplementary finite charge $D$ on the other registers would give

$$
 C^\dagger(B\otimes I+I\otimes D)C-(B\otimes I+I\otimes D)
 = Z\otimes T\otimes I + I\otimes (V^\dagger D V-D).
$$

The normalized partial trace over the other registers is $Z\otimes T$, so no such $D$ can cancel the discrepancy. For the axial free spin blocks alone, the norm of the commutator with the species exchange is $2|\sin(p_x/2)|$. It vanishes at zero and fails immediately around zero. Even allowing a continuous family of converters through this prescribed zero-setting collision cannot restore the additive first-derivative condition from [R579](../Draft-R579/Contact.md).

Actual collisions are position controlled. They do not preserve a pulse momentum fibre just because the full dynamics respects joint translations. Reusing the same data also differs from supplying independent new inputs. The charge obstruction already occurs on the first use, even with a fresh message and no defect. These are genuine departures from the hypotheses of R579. Its deduction with simultaneous conservation is unaffected.

## 5. Reproduction and scope

Run the following from the directory containing this file with Python 3.11 and NumPy.

~~~text
python -B web.py
~~~

The [script](web.py) tests all 7,168 listed local label combinations, the spatial commutator, the inverse on an off-beam superposition and all 120 translations of one marked array. It propagates exact integer amplitudes with the known Hadamard denominator through 320 basis histories of twelve full laps each, then two 372-lap histories. It compares the internal alarm with equal speeds and counts the changing-defect failures. The final spin-matrix checks use floating point. [Recorded output](web.txt).

The web calculations that motivated this test had several possible propagation rules on one shared substrate. Here the signals exchange records directly and a finite device inside the system distinguishes their speeds. The two speeds are **free channel velocities**. The fastest possible message in the combined interacting network can use the fast channel. A single overall upper speed bound is compatible with the example. The construction leaves open whether stronger spacetime symmetry, continuous-time dynamics with a prescribed energy conservation law, or a particular physical observer model supplies the missing contact premise.
