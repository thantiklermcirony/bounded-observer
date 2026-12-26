# When a moving record can pay for work without losing its message

**Daniel John Murray · R196 · Conditional finite dynamics and a limit**

[Guide](README.md) · [Replay](access.py) · [Results](access.txt) · Related studies include R195, Sparse.md on energy minima, and R194, Main.md on the controller bound.

Imagine a moving memory that can hand one packet of momentum at a time to a cheaper carrier. Can it charge a battery while keeping an unknown message intact? With the resonant links below **one fixed interaction of bounded strength transfers energy proportional to the initial momentum in a time proportional to that momentum**. There is a whole interval for the reading. The memory may be entangled with a second system.

This gives a way to replace the near-minimum premise of R195 with a condition on actual work access. A cheap carrier's existence alone does not supply that access. Even a connected diagram of permitted transitions can have states that never pay.

## 1 · A finite test for a dark state

Work at fixed total bare energy, momentum and all conserved charges. Include every battery and controller. Let $V$ embed the memory inputs into a block of dimension $D$, with the battery initially empty. Let $P$ project onto specified charged outputs. In fixed energy units the allowed time-independent Hermitian couplings in this block are $K_1,\ldots,K_b$. Suppose for now that these can be switched in any order, with arbitrary positive durations. Form

$$
 G=\sum_{|w|\le D-1} V^\dagger K_w^\dagger P K_w V ,
$$

where $K_w$ is a product in execution order and the empty product is the identity. Then $\ker G$ is **exactly** the set of inputs which cannot reach the output with positive probability.

For an input vector $x$, a zero quadratic form means every $PK_wVx$ vanishes on the tested words. The spans of all words through length $j$ applied to $Vx$ form an increasing family. When growth stops the span is invariant under every $K_i$. Starting with one vector it must have stabilized or filled the block by length $D-1$. The condition therefore covers all words and hence all products of exponentials. Conversely, a sequence of exponentials invisible for all positive durations has zero mixed derivatives at zero. Taking one derivative for each factor gives the corresponding word. Computing the sum requires only the recursion $B_0=P$, $B_{j+1}=P+\sum_i K_i^\dagger B_j K_i$, then $G=V^\dagger B_{D-1}V$.

With **no switching**, compute the test separately for each available generator and intersect the kernels. The distinction is real. One link $0\leftrightarrow1$ and another $1\leftrightarrow2$ each leave a launch at 0 unable to reach 2. Two consecutive pulses of duration $\pi/2$ at unit coupling take it there with certainty. Any cost of making the switch must be counted separately. The construction below needs just one generator during charging.

An exact hidden charge forbids access when the input and target occupy disjoint invariant sectors. Destructive interference can hide that split. Couple each of two input sites to a third output site with equal amplitude. The sum reaches the output, while the difference is annihilated by the generator. Both input sites have direct links to the output. The replay finds a rank-one $G$ on this two-dimensional input. Invariant subspaces are a standard tool for analyzing quantum walks, as in [Novo and collaborators](https://arxiv.org/abs/1412.7209).

A nonzero word certifies only a transition amplitude somewhere. It supplies no lower bound on the amount of energy, the observation rate or the survival of the message.

## 2 · A restricted interaction that does suffice

Fix a direction $v$. Let the record have conserved charge $a$, momentum $lv$ and energy

$$
 E_l=ls+\epsilon_l,\qquad
 |\epsilon_l|\le R_n \quad(n/2\le l\le n).
$$

Its logical states have the same energy. Assume an actual neutral packet carrying momentum $kv$ at cost $e$, with $k$ a fixed positive integer. If $\Delta=ks-e>0$, set $m=\lfloor n/(2k)\rfloor\ge8$. Consider the following **access assumption**. There are orthogonal configurations labelled by the number $j=0,\ldots,m$ of packets released. In each configuration the memory still exists at momentum $(n-jk)v$, and $j$ neutral packets coexist at total cost $je$. A battery cell has fixed gap $h>0$. Put

$$
 b_j=\lfloor j\Delta/h\rfloor,\qquad
 c_j=2R_n+\epsilon_n-\epsilon_{n-jk}+j\Delta-hb_j .
$$

The first $b_j$ of $b_m$ cells are excited. A momentum-free compensator occupies a specified level of energy $0\le c_j<4R_n+h$. Its starting energy is $2R_n$. These levels and the interaction links are physical resources to be supplied. The bare total energy is constant,

$$
 E_{n-jk}+je+hb_j+c_j=E_n+2R_n.
$$

Momentum is exactly $nv$. Every forward link adds one neutral packet and changes at most $\lceil\Delta/h\rceil$ cells. In the exactly linear case with $h=\Delta$ and $R_n=0$ each link charges one cell and no compensator is needed. For a massive positive branch $E_l=\gamma l+\sqrt{M^2+q l^2}$ with $q>0$, one can use $s=\gamma+\sqrt q$ and $R_n=M^2/(n\sqrt q)$ by rationalizing the square root.

On this invariant list require only the neighboring matrix elements

$$
 K=J\sum_{j=0}^{m-1} (|j+1\rangle\langle j|+|j\rangle\langle j+1|)\otimes I_{\rm memory},\qquad J>0 .
$$

Take $\hbar=1$. The full Hamiltonian on the list is the bare energy plus $2JI+K$. The interaction has norm at most $2J$ and is positive after the shift. Its unshifted mean at launch is zero with variance $J^2$. The bare energy, total momentum and logical state remain unchanged under the evolution. The position label describes an entire configuration. A nearest-neighbor link in this list is an assumption about reactions. No claim of spatial locality follows.

## 3 · Finite observation time

Start at $j=0$. Every time in the window $m/4\le Jt\le m/3$ obeys

$$
 \mathbb E j\ge m/10,\qquad
 \Pr(j\ge m/8)\ge 1/16,\qquad
 \mathbb E(hb_j)\ge m\Delta/10-h.
$$

**Proof.** Drop the identity on the message. Put $X|j\rangle=(j+1)|j\rangle$. Multiplying the tridiagonal matrices gives

$$
 -[K,[K,X^2]]=8J^2I-2K^2-4J^2(m+2)|m\rangle\langle m|.
$$

Only the far endpoint contributes a correction to the launch acceleration, since $\langle K^2\rangle=J^2$ throughout. Write $\tau=Jt$. The amplitude at $m$ is at most $\tau^m/m!$. To see this, restrict the Schrödinger equation to the tail beginning at site $r$. The homogeneous propagator on that tail is unitary. Its only input comes from site $r-1$, so the tail norm starting from zero is at most the integral of the preceding tail norm in dimensionless time. Iterate from the full norm one.

The initial derivative of $\langle X^2\rangle$ vanishes. Integrating the acceleration twice gives

$$
 \mathbb E[j(j+2)]\ge \tau^2\left(3-
 \frac{4(m+2)}{(2m+1)(2m+2)}
 \left(\frac{\tau^m}{m!}\right)^2\right)
 \ge 2\tau^2\ge m^2/8 .
$$

Here $m!\ge(m/\mathrm e)^m$, $\tau\le m/3$, and the prefactor of the squared amplitude bound is at most one. Since $j(j+2)\le(m+2)j$, the mean bound follows. On $`j<m/8`$ use $j(j+2)\le m^2/64+m/4$, and elsewhere use $m^2+2m$. The high probability is at least $(7m-16)/(63m+112)\ge1/16$ for $m\ge8$. Rounding the battery down loses less than $h$.

This bound survives timing uncertainty supported on the stated interval. If a detector can distinguish at least $\lfloor m\Delta/(8h)\rfloor>0$ charged cells, the probability of zero such readings in 47 independent complete launches is at most $(15/16)^{47}<0.05$. The threshold and the model must be specified in advance. False negatives, uncontrolled launch times and unobserved branches need their own allowances.

## 4 · Can the battery actually deliver work?

On the battery the possible strings are prefixes of excited cells, with all remaining cells empty. For an admitted **endpoint** operation, run left to right and flip cell $i$ when cell $i+1$ is excited. Each prefix of length $b>0$ becomes a single excitation at $b$. The empty string is fixed. This one reversible unitary lowers the battery's mean energy by at least $\mathbb E(hb_j)-h$.

An explicit energy-conserving version starts a receiving ladder at zero with step $h$ and $b_m+1$ levels. On neighboring cells and the ladder swap $|11,l\rangle$ with $|01,l+1\rangle$ whenever $`0\le l<b_m`$, fixing unmatched states. The same sweep delivers $h\max(b-1,0)$ on every prefix. The final level is random. The bound concerns mean delivery with an identified output, and does not guarantee a perfectly sharp work value. No entropy bath or resetting operation has been used in that sweep.

The charging dynamics and the later sweep are different operations. To interpret delivery as usable work assume the battery can be released from the coupling at the reading and that the sweep is available. Charge any cost of isolation, controls, starting resources and other required steps. Removing $K$ instantaneously would have zero mean interaction energy on the ideal state. This alone does not supply a physical switch. Without endpoint access the result in section 3 concerns stored energy only.

On an initially empty battery a strictly positive accepted transfer changes its upper tail at the first cell from zero to one conditional on success. This is compatible with R194's ordered-transfer bound with reversed energy order. Reversible hops inside the evolution can go either way. Applying that bound to every microscopic hop would be invalid.

## 5 · How a low work budget reaches the R195 minimum

Let $W_n\ge0$ bound mean net delivery by the admitted protocols retaining the message. Let $L_n$ bound all their necessary debits, including any charged reserve or preparation costs. Under the access assumption for this packet,

$$
 s\le \frac{e}{k}+\frac{10(W_n+L_n+2h)}{mk}.
$$

Indeed if $\Delta>0$ the sweep gives at least $m\Delta/10-2h-L_n$ in mean net delivery. If $\Delta\le0$ the displayed inequality holds directly. In particular a finite upper budget can refute a proposed speed together with the proposed links.

For the limiting inference assume $R_n=o(n)$ and the composition and stationary charge conditions of R195. Suppose for every fixed $k$ there are actual neutral packets approaching $F_0(kv)$ in cost, with the access assumption whenever cheaper than $ks$. For each fixed packet require arbitrarily large working lists with $J$ bounded away from zero and $W_n+L_n=o(n)$. The resource premise includes room, many initially empty cells and the finely matched compensation levels. It can fail.

As $mk/n\to 1/2$, take the large-list limit at fixed packet first. Then take the neutral infimum and finally the infimum over $k$. This gives $s\le\inf_k F_0(kv)/k=H(v)$. The actual memory packets have $E_n\ge F_a(nv)$ and $F_a(nv)/n\to H(v)$, so $s=H(v)$ and $E_n-F_a(nv)=o(n)$. It suffices to have access along any family of fixed packet types whose cost ratios approach $H(v)$. Repeating on the opposite directions and pair sums provides the minimum input for R195's sector comparison. The hypothesis here needs a whole segment of moving memory states, a stronger spectral availability condition than isolated visits.

**A connected counterexample.** Weaken only the first link to $J/m^2$. The norm in the tail is now at most $Jt/m^2$. Through $Jt=m/3$ the mean step count is at most $1/(9m)$, even with a fixed positive $\Delta$. The transition graph is still connected and there is no permanently dark launch. A low observed yield with these links cannot certify a minimum.

[The calculation](access.txt) checks the acceleration identity, the time window, an entangled memory, the reversible delivery and the failures. At $n=128$ with $E_l=\sqrt{1+4l^2}$, $k=e=1$, $h=3/4$ and $Jt=16$, the simulated mean battery energy is about 25.92 and the ladder receives 25.17 before the separately required debits. These are dimensionless model values.
