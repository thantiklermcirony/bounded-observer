# Three contacts distinguish a sign that every pair misses

**Daniel John Murray · The Bounded Observer · R208 · 26 December 2026**

[Guide](README.md) · [Calculations](triangle.py) · [Output](triangle.txt) · [Interactive test](index.html)

There are two candidate internal Hamiltonians. Each has the same spectrum. Touch any two of the three calibrated transitions below and **every** experiment on those contacts has identical statistics in the two worlds. With all three, a time-independent apparatus can write the answer onto a stationary spin with arbitrarily high reliability. A second version reaches perfect discrimination at one particular time with finite registers.

## 1 · What the two candidates share

Use a four-level target with a unique ground state $|0\rangle$ and

$$
 H_s=2\sum_{j=1}^3 |j\rangle\langle j|
     +s(|2\rangle\langle1|+|1\rangle\langle2|),\qquad s=\pm1.
$$

The spectrum in either case is $0,1,2,3$. The three contacts, including their adjoints, are

$$
 A=|1\rangle\langle0|,\qquad B=|3\rangle\langle2|,\qquad C=|0\rangle\langle3|.
$$

They are ordinary transition couplings in a single small laboratory. Their real phases are calibrated. Equivalently a contact can grant the two Hermitian quadratures of its transition. We count different physical contacts. In the directed version of [Static](Static.md), one slot can couple to a transition with its Hermitian conjugate in the reverse direction.

The vacuum and the translates of $A|0\rangle$ and $`C^*|0\rangle`$ span the target. In particular $H_s|1\rangle=2|1\rangle+s|2\rangle$. The three-insertion condition of [World](World.md) applies. The ordered matrix element

$$
 \langle0|C B e^{-itH_s} A|0\rangle=-i s e^{-2it}\sin t
$$

already displays the difference. It is the relative sign around a closed sequence of transitions. The sign of an isolated matrix entry has no basis-independent meaning.

## 2 · Why two contacts fail exactly

Consider any proper subset of the three contacts. Use the graph with edges $01,12,23,30$ and delete all unused contact edges, retaining the unknown edge $12$. There is no cycle. Assign vertex signs $d_j$ with $d_0=1$, equal across each retained known edge and opposite across $12$. In a forest this is consistent. The diagonal unitary with these signs fixes the ground state, interchanges $H_+$ and $H_-$, and fixes every allowed contact and its adjoint.

Consequently evolution with arbitrary ancillary controls through those contacts is intertwined by this same unitary tensored with the identity on the apparatus. This remains true with time dependence, repeated queries, entangled auxiliary inputs, resets to the target ground state and adaptive measurement of apparatus outputs. No such experiment distinguishes the two candidates. The result assumes no other access to coherent target states or observables. If a third contact is brought in later, the experiment uses all three.

## 3 · A result that waits for the reader

Add a spin with two control states $r,a$ and a position register $j=0,1,\ldots$ on a half-line. The first few positions and the target are in one interaction region. The rest is an ordinary nearest-neighbor exit. In both spin sectors keep the entire target Hamiltonian $H_s$. Start in the product state

$$
 (|r\rangle+|a\rangle)|0_{\rm target}\rangle|0_{\rm position}\rangle/\sqrt2 .
$$

The spin label controls a small junction. It need only control terms adjacent to it. With the spin in $r$ the register has diagonal energy two and unit hopping on every adjacent edge. With spin $a$ give register sites 1 and 2 diagonal energy zero, all others two. Keep the common exit edges from $4$ onwards. Omit the reference edges from $0$ through $4$, and insert the following fixed terms and their adjoints in target times position order,

$$
 A\otimes|1\rangle\langle0|
 +B\otimes|2\rangle\langle1|
 +C\otimes|4\rangle\langle2| .
$$

All changes lie in the junction. Every target-dependent contact term is identical for the two unknown laws. The operators are bounded and self-adjoint after the adjoints are added. Both Hamiltonians are bounded below. In the active sector the sum of the three off-diagonal terms with adjoints has norm one since their endpoints in the product basis are disjoint. The diagonal register plus the free exit is nonnegative. A common constant shift by one suffices for positivity.

In $r$ the target stays at zero. In $a$ the accessible path in $(\text{target},\text{position})$ labels is exactly

$$
 (0,0)\ \to\ (1,1)\ \to\ (2,1)\ \to\ (3,2)\ \to\ (0,4)\ \to\ (0,5)\ \to\cdots .
$$

The links are reversible. Each diagonal energy on the path is two, and the successive hoppings are $1,s,1,1,1,\ldots$. Thus each branch is an ordinary half-line in the **stage number** after multiplying all active amplitudes from stage two onwards by $s$. The states at stages one through three of the active branch are orthogonal to every reference state. Stages zero and four onwards match their corresponding reference states exactly, apart from the sign.

Write $p_j(t)$ for the free probability at stage $j$ and $R(t)=1-\sum_{j=0}^3 p_j(t)$. In the original spin basis the measured swap $X=|r\rangle\langle a|+|a\rangle\langle r|$ has

$$
 \langle X\rangle_s=p_0(t)+s R(t),\qquad
 P_{\rm correct}=\frac{1+R(t)}2
$$

for equal priors and the policy that the measured sign names the candidate. Every event is used. The excitation can leave while the spin keeps the phase comparison.

The sine transform of the half-line gives amplitude

```math
 a_j(t)=\frac{2}{\pi}\int_0^\pi \sin p\sin((j+1)p)e^{-2it(1+\cos p)}\,dp
 =e^{-2it}(-i)^j\frac{j+1}{t}J_{j+1}(2t).
```

Use the product-to-sum identity, [the integral for integer Bessel functions](https://dlmf.nist.gov/10.9#E2) and [the recurrence](https://dlmf.nist.gov/10.6#E1). Take continuous values at zero. Since each Bessel function has magnitude at most one,

$$
 P_{\rm correct}\ge 1-\frac{15}{t^2}.
$$

It is at least 99% for **every** $t\ge40$ in the half-line model. Time is in inverse hopping units with $\hbar=1$. The memory is asymptotically stable for this input.

### A finite exit

Keep sites $0$ through $N-1$ with $N\ge5$. In each reduced chain remove the common diagonal phase. Walks of length below $N$ from zero cannot use the first omitted link. Since each adjacency norm is at most two, the state error up to $t_{\max}$ is at most

$$
 2\sum_{j\ge N}\frac{(2t_{\max})^j}{j!}
 \le \frac{2(2t_{\max})^N}{N!}\frac1{1-2t_{\max}/(N+1)}
$$

when $N+1>2t_{\max}$. This bounds the probability error for any effect on normalized states by the pure-state trace distance bound. Taking $N=512$ and $40\le t\le80$ gives an error below $10^{-30}$ and success greater than 99%. A finite exit can reflect the excitation back. The bound is for the stated time window.

## 4 · An exact finite-time alternative

Take three three-state registers as in [Static](Static.md), now with a custom choice of energies. The incoming-to-finished transitions drive $A,B,C$ with strengths $2/\sqrt6,1,2/\sqrt6$ and finished-minus-incoming energy differences $-2,0,2$. Add the adjoint terms. Take incoming and idle energies zero before adding an irrelevant common constant for positivity. Start at target zero with the first register in $(|o\rangle+|i\rangle)/\sqrt2$ and the others incoming. The idle branch stays put. On the active branch the invariant path is

$$
 (0,iii),\ (1,fii),\ (2,fii),\ (3,ffi),\ (0,fff).
$$

The diagonals are all zero. In scaled time $u=t/\sqrt6$ the four edge weights are $2,s\sqrt6,\sqrt6,2$. For $c=\cos u$ and $v=\sin u$ the exact amplitudes starting at stage zero are

$$
 (c^4,-2ivc^3,-s\sqrt6 v^2 c^2,2isv^3 c,s v^4).
$$

Direct differentiation gives the five Schrödinger equations. The magnitudes squared sum to one by the binomial identity. The unsigned path is an engineered perfect transfer chain of the kind studied by [Christandl and collaborators](https://arxiv.org/abs/quant-ph/0309131). Here the target's unknown link supplies the relative sign.

Measure the idle-to-finished swap on the first register and incoming-to-finished swaps on the last two, assigning a fair sign in each unused level. The product of signs has expectation $s\sin^4 u$ because only the reference and stage four have a nonzero mutual matrix element. Decide by that product. Success is $(1+\sin^4 u)/2$ for either candidate. It reaches one at $u=\pi/2$ and falls back to one half at $u=\pi$. Thus the finite gadget provides a strong readout with a timing requirement, while the exit in §3 permits a long wait.

## 5 · Scope of the result

[Cycle.lean](Cycle.lean) checks the differential equations and the sign arithmetic. [triangle.py](triangle.py) evolves the full register Hamiltonian and separately the spin and exit model, including the target, without assuming the five-stage reduction. It also checks the sign changes for every proper contact subset.

A difference that is a choice of phase for an isolated system becomes observable relative to a calibrated closed set of contacts. The graph, coupling magnitudes, target basis access and prepared state are model inputs. No external pulse, law-dependent calibration or measurement of the target was used. This is a designed quantum laboratory. It does not establish that a fundamental field produces these devices on its own.
