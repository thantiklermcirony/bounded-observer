# Can an internal delay carry an unknown qubit?

**Daniel John Murray · Bounded Observer · R184 · Interventions and identification**  
[Guide](README.md) · [Autonomous comparison](Main.md) · [Checks](challenge.py) · [Transcript](challenge.txt)

A device gives the right answer for every delay printed on its dial. A table of answers might pass that test. What happens if the last tick is supplied in a quantum state the device was never told?

**Two adjacent order readings suffice to design a transfer.** If the two pulse orders agree perfectly after $d-1$ relative steps and reverse perfectly after $d$, one coherently controlled extra step can transfer any input qubit to the order register. The construction works for a mixed initial apparatus. A final correction removes information that would otherwise remain in the clock and erase the observed interference.

Four private inputs test this prediction against any strategy that first turns the input into a classical record. A second test uses a private reference and two separate readouts. A coherent quantum table can still imitate the entire endpoint experiment. Section 6 gives a stronger identification theorem if known operations can be inserted at specified internal positions.

These conclusions concern a programmed quantum apparatus. The earlier energy test in R183 concerned the entanglement of the two systems **before** the pulse. Here the question is whether an independently supplied quantum state can pass through the device.

## 1. The intervention

Use [Main §1](Main.md). Let $A,R$ be the two data systems with energy $H_0$, $W$ a relative step and $S$ a pulse commuting with $H_0$. Write

$$
 C_j=(W^j S+SW^j)/2,\qquad D_j=(W^j S-SW^j)/2,
 \qquad P_j=\mathrm{tr}(\rho D_j^\dagger D_j).
$$

Set $m=d-1$, $e=P_m$ and $f=1-P_d$. Only these two errors enter the transfer proof. Lower bounds on energy inferred from a **whole** timing pattern have their own assumptions.

Use an order bit $B$ starting in $|+\rangle$, a program qubit $C$ and a blank record bit $L$ in $|0\rangle$. These three registers have degenerate energy. The input to $C$ is independent of the initial data $\rho$ and can be entangled with a private reference $Q$ that the device never touches. Here $C$ without a subscript names the program. Use the following fixed links in sequence.

| Link | Action |
| --- | --- |
| 1 | Apply $S$ only for $B=0$. |
| 2 | Apply $W^m$. |
| 3 | Apply one extra $W$ only for $C=1$. |
| 4 | Apply $S$ only for $B=1$. |
| 5 | Apply the Hadamard to $B$. |
| 6 | Apply $W^{-1}$ only for $B=1$. |
| 7 | Apply the Hadamard to $C$. |
| 8 | Copy the computational value of $C$ to $L$ by a controlled bit flip. |
| 9 | Apply $Z$ to $B$ only for $C=1$. |

Link 3 is the program's only interaction with the data. The last three links implement a measurement of $C$ in the $X$ basis and a phase correction using one classical bit. Indeed after the copy the two possible values carry orthogonal records in $L$, which is never used again. Tracing out $C,L$ gives exactly the measured-and-corrected channel. The whole process can remain unitary. There is no direct transfer of the program qubit to $B$ in those links.

Every link preserves $H_0$. Put these nine gates in the static path Hamiltonian of [Main §2](Main.md), using nine links and ten marker positions. All links are fixed before the input arrives. In the smallest example $d=2$, link 2 uses one step. At arbitrary $d$ it can be expanded into $m$ copies by lengthening the path. At the last position the gate product has been applied, up to a common free data evolution which commutes with it and drops out on tracing the data. The inverse in link 6 is an allowed controlled phase gate. Its physical implementation must be supplied.

With nine links the mean marker cost in Main's units is $9g$. At $u=gt/\hbar$ the probability of completion is $\sin^{18}u$, independently of the input. At $u=\pi/2$ completion is certain in the model. Both the cost and the finite snapshot window matter. The data controls, launch preparation and subsequent readout are assumptions. The path is reversible and the last position is not an absorbing memory.

## 2. Why this transfers a quantum state

Purify $\rho$ to a unit vector $\psi$, leaving its purification register untouched. Write $T=W^m S\psi$. For computational input zero and one, the states of the order bit and data just after link 6 are respectively

```math
 |0\rangle a+|1\rangle c,\qquad |0\rangle h+|1\rangle b,
 \qquad
 \begin{aligned}
 a&=C_m\psi,& c&=W^{-1}D_m\psi,\\
 b&=W^{-1}D_d\psi,&h&=C_d\psi .
 \end{aligned}
 \tag{1}
```

The two branches still retain their program labels. Since $C_j+D_j=W^j S$,

```math
 \begin{aligned}
 \|a\|^2&=1-e,&\|a-T\|^2&=e,& \mathrm{Re}\,\langle T,a\rangle&=1-e,\\
 \|b\|^2&=1-f,&\|b-T\|^2&=f,& \mathrm{Re}\,\langle T,b\rangle&=1-f .
 \end{aligned}
 \tag{2}
```

For $e=f=0$ the data are exactly $T$ in both branches. Without link 6 they would be $T$ and $WT$, which can be orthogonal. Reading the order correctly in the computational basis would then leave the phase of a superposition inaccessible at that output.

For the general case take an arbitrary normalized pure input on $Q,C$,

```math
 |r_0\rangle|0\rangle+|r_1\rangle|1\rangle,\qquad
 t_i=\|r_i\|^2,\quad t_0+t_1=1 .
```

The two vectors $r_i$ need not be orthogonal. Conditioned on the copied bit $z=0,1$, the final unnormalized vector on $Q,B$ and the data is

$$
 \frac1{\sqrt2}\left[
 |r_0\rangle|0\rangle a+|r_1\rangle|1\rangle b
 +(-1)^z\big(|r_0\rangle|1\rangle c+|r_1\rangle|0\rangle h\big)\right].
$$

The two values of $z$ cancel interference between the first and second groups on tracing the records. Project onto the desired input with $B$ in place of $C$. The first group contributes $`\|t_0a+t_1 b\|^2`$ to the success probability. The second contributes a nonnegative quantity. Thus the overlap probability with the target obeys

$$
 \boxed{\mathcal F\ \ge\ (1-t_0 e-t_1 f)^2
                 \ \ge\ (1-\max(e,f))^2 .}
 \tag{3}
$$

Use the real part along the common unit vector $T$ in (2). This holds with any untouched reference, including one purifying an arbitrary input. At zero errors the channel from $C$ to $B$ is exactly the identity.

This is a **model implication**. It requires the phase convention in the controlled step and its undo. Multiplying the $C=1$ alternative at link 3 by $-1$ leaves both ordinary order probabilities unchanged but turns a perfect transfer into the phase flip $Z$. The intervention can expose that failure.

## 3. Four private inputs versus a classical memory

Prepare one of $|0\rangle,|1\rangle,|+\rangle,|-\rangle$ uniformly in secret. Supply only this qubit. After the device has delivered $B$ to a trusted receiver, measure $B$ in the preparation basis and score a pass for the correct sign. No basis information or label is available to the device before it commits the output. Missed or invalid outputs are losses.

We allow the rival any measurement of the supplied input, arbitrary classical information processing and preparation of an output depending on that classical result. It may use private randomness and a table of any size. Side information correlated with each fresh choice is excluded. More generally the bound covers any channel whose action on half of a maximally entangled pair gives a separable state. See [Horodecki, Shor and Ruskai on entanglement-breaking channels](https://arxiv.org/abs/quant-ph/0302031). For a measurement followed by preparation, conditioning on the classical result gives a mixture of products directly.

For a channel $\mathcal N$ let $\Gamma$ be its output on the second half of $|\Phi\rangle=(|00\rangle+|11\rangle)/\sqrt2$. The mean pass probability is

$$
 p_4=\frac12+\frac{\langle X\otimes X+Z\otimes Z\rangle_\Gamma}{4}.
 \tag{4}
$$

Measuring the first half in one of these real bases prepares the corresponding state on the second with uniform sign. For a product, the correlation sum is a dot product of two vectors of length at most one by the Bloch sphere bound. Mixing preserves the upper bound. Therefore **every such classical strategy has $p_4\le3/4$**. Measuring in the computational basis and preparing the answer attains equality. If the device can refuse to respond, replacing each refusal by a fixed qubit cannot reduce its score.

For (1)–(3), at completion $p_4\ge(1-\max(e,f))^2$. The perfect apparatus succeeds with certainty. The reference pair is just a way of deriving (4). The four-input version can be run without one. A fixed launch program can represent the secret preparation, but any correlated labels or auxiliary wires accessible to the rival invalidate this test.

### What passes through the extra step?

There is a more specific consequence if the wiring in §1 is trusted. Let $\sigma$ be the state of $A,R,B$ immediately before link 3. The two computational programs then give $\sigma$ and $W\sigma W^\dagger$. The order test at link 5 is a fixed measurement with correct probabilities $1-e,1-f$. Hence

```math
 \tfrac12\|W\sigma W^\dagger-\sigma\|_1
 =\tfrac12\|[W,\sigma]\|_1\ge 1-e-f.
```

Even if each local marginal of the clock and reference is constant, their joint state with the order register has to respond.

In a finite apparatus let $W=\sum_k w_k E_k$ be the decomposition into distinct phases, including any degeneracies. Completely dephasing the data between these eigenspaces just before or after link 3 makes the resulting channel entanglement breaking. Indeed the dephased input is a mixture of blocks $E_k\sigma E_k$. Within a block the controlled step acts only by the phase $\mathrm{diag}(1,w_k)$ on $C$. The only remaining information sent from the program is the recorded classical bit. Dephasing after the controlled step gives the same result by commutation. This gives a concrete failure mechanism even when the table of ordinary predictions looks convincing. It concerns coherences across the **relative step** sectors, which can belong to one total-energy eigenspace.

## 4. A second test using two independent records

To relax trust in the final measurement bases, prepare $|\Phi\rangle$ on a private qubit $Q$ and the program $C$. Isolate $Q$ from the apparatus after launch. Keep $Q$ at one station and deliver $B$ to another. Choose independent uniform settings $x,y$ after distribution. Produce separate signs $a,b$ and compare the stored values only later. Score a win when $ab=(-1)^{xy}$.

A local table can specify both signs for both local settings in advance, using arbitrary shared randomness independent of the new settings. The product of its four answers $a_x b_y$ is $+1$ whereas the four required signs multiply to $-1$. The win probability is therefore at most $3/4$. This is the [Clauser–Horne–Shimony–Holt comparison](https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.23.880) expressed as a game.

For the predicted score choose $Z,X$ on $Q$ and $(Z+X)/\sqrt2,(Z-X)/\sqrt2$ on $B$. Let $F=\langle\Phi|\Gamma|\Phi\rangle$. Then

```math
 \begin{aligned}
 p_{\rm win}
 &=\tfrac12+\frac{\langle Z\otimes Z+X\otimes X\rangle_\Gamma}{4\sqrt2}\\
 &\ge \tfrac12+\frac{2F-1}{2\sqrt2},
 \qquad F\ge \big(1-(e+f)/2\big)^2 .
 \end{aligned}
 \tag{5}
```

Indeed $Z\otimes Z+X\otimes X$ has eigenvalue 2 on $\Phi$, $-2$ on the antisymmetric state and zero on the other two Bell states. The last estimate follows from (3). The perfect win probability is about $0.85355$.

This comparison requires independent choices and exclusion of communication between stations after settings are chosen and before both records are secured. One shared marker passing the settings in sequence could communicate them and would fail that requirement. Each station can instead have its own local readout, a setting-controlled basis rotation and a bit copied to a fresh degenerate register. These local operations can use separate paths of the kind in [Main](Main.md). Their launch, isolation and independent setting choices are additional resources. The nine-link construction proves no spatial separation or freedom of the settings. Nor does the game by itself exclude a quantum source supplying entangled outputs through a different route.

## 5. A finite comparison with completion charged

For a planning example use $d=2$ and the data state $v_1$ and pulse of [Main §4](Main.md). Each system has three levels. The occupied complementary-energy space has dimension three. Thus $e=f=0$ in the ideal case. To allow errors inside the same coherent gate model use the weaker premises $e,f\le0.01$ and $|gt/\hbar-\pi/2|\le1/50$. The completion probability is at least $1-9/2500$, since $1-(1-x)^9\le9x$ and $\sin^2(1/50)\le1/2500$. Count all failures to complete as losses. Equations (3) and (5) give unconditional success probabilities above $0.976$ and $0.836$ respectively. No extra readout or phase errors are included.

Preselect one of the following tests. Choose fresh settings independently. Each trial must meet the relevant null bound or alternative bound conditional on the preceding records for the corresponding tail statement.

| Test | Required wins | Null tail below | Power above at the quoted lower rate |
| --- | ---: | ---: | ---: |
| Four private inputs | 31 of 32 | 0.00118 | 0.821 |
| Separate Bell records | 322 of 400 | 0.00556 | 0.956 |

For $k$ wins out of $N$ the upper tail at rate $p$ is $\sum_{j=k}^N\binom Nj p^j(1-p)^{N-j}$. Use $p=3/4$ for each null. The bound still works with history-dependent strategies satisfying the conditional rate bound, by drawing each conditional success from a fresh uniform number and comparing with a constant threshold on the same number. For power, use the reverse domination. Missing records count as losses. The bounds concern the two specified rivals and do not assign a probability to a theory of nature.

## 6. When are the individual gates identifiable?

There are three different levels of ambiguity.

**A coherent shortcut.** At the fixed perfect preparation a gate that initializes $B$ to zero and copies the computational value of $C$ into it coherently, followed by links 7–9, also transfers any qubit. It needs no relative clock at all. A control that retains only the classical value of $C$ fails the four-input test. A coherent controlled flip succeeds. Only an independent check of the wiring can exclude this direct quantum bypass.

**An exact table even on superpositions.** Use the explicit basis of [Main §4](Main.md), in which $Wv_b=v_{b+1}$ and $Sv_b=s_b v_b$ with $s_0=-1$ and all other $s_b=1$. On a computational program value $i$, put $j=m+i$. On the occupied energy shell the full first five links have the action

$$
 |i\rangle_C |\chi\rangle_B v_b
 \longmapsto
 |i\rangle_C\big[\mathsf H\mathrm{diag}(s_b,s_{b+j})|\chi\rangle_B\big]
 v_{b+j}
$$

with indices modulo $d+1$ and Hadamard $\mathsf H$. A single gate can implement that table by a permutation and phases, padding the path with identity gates. Extend by the intended action on other energy sectors. This produces the same output even for arbitrary superpositions of $i,b$ and orders. It can cost a more complicated local matrix. Boundary measurements alone cannot distinguish factorizations with the same gate product in this path model.

More generally, replacing $G_j$ by $T_jG_jT_{j-1}^\dagger$ with energy-preserving $T_j$ and $T_0=T_N=I$ conjugates the static Hamiltonian by $\sum_j|j\rangle\langle j|\otimes T_j$. It acts identically at the two ends. Here $N$ is the number of links. Even coherent boundary access at many times, with controls confined to the endpoints and a boundary launch, cannot see this change of internal basis.

**Two extra operations at one accessible position remove that ambiguity there.** The following is a separate, stronger access model. Work on a known $D$-dimensional energy eigenspace including all registers that participate, with $D\ge2$. Assume a fixed left and right factor in the end-to-end unitary

```math
 U_\Gamma=L_{\rm out}\,\Gamma\,R_{\rm in}.
 \tag{6}
```

The only change supplied at the selected interior position is an independently calibrated gate $\Gamma$. This can be a dedicated link in the static path. Insert identity links at every position to be tested in the baseline so that all schedules have the same length. Replace just one of them per intervention. Assume arbitrary inputs and output tomography within the shell so each endpoint **unitary channel** is known. In finite dimension the basis states and the real and imaginary equal superpositions of each pair determine a linear channel by polarization. If two unitaries give the same channel their ratio commutes with every rank-one projection, hence is scalar. There is no need to observe a global phase.

In addition to $\Gamma=I$, use the two gates

```math
 U=\mathrm{diag}(e^{i\pi j/D})_{j=0}^{D-1},
 \qquad V=I+(i-1)|s\rangle\langle s|,
 \quad |s\rangle=D^{-1/2}\sum_j |j\rangle .
```

They are energy preserving inside the shell. Both traces are nonzero by a geometric sum for $U$ and $`\mathrm{tr}\,V=D-1+i`$. The relative endpoint products $U_\Gamma U_I^\dagger$ give $L_{\rm out}\Gamma L_{\rm out}^\dagger$ up to phase. Match the trace to $`\mathrm{tr}\,\Gamma`$ to fix that phase. Two candidate output factors must then differ on the right by a unitary commuting with both gates. Commuting with $U$ forces it to be diagonal. Every off-diagonal entry of $V$ is nonzero, so all diagonal entries must agree. This recovers both factors up to scalar phases. One added unitary cannot suffice in general since its commutant always contains a nonscalar unitary. That unitary and its inverse can be inserted on the two sides invisibly.

Consequently access to each of the $N-1$ interior positions identifies all $N$ individual gates projectively, by comparing neighboring recovered suffixes. This uses $1+2(N-1)$ different intervention configurations with full tomography per configuration. The number counts configurations, and the number of preparations and readings required within each can be much larger. Conditioning matters as well.

### A finite error bound for the stronger experiment

Use normalized Frobenius norm $`\|A\|_2^2=\mathrm{tr}(A^\dagger A)/D`$. Suppose for each of the three settings two unitary candidates agree to $\epsilon$ in this norm after the best scalar phase choice. This assumes an error on unitary representatives. Inferring it from finite counts is a separate step.

Write $`Z=L_{\rm out}^\dagger L'_{\rm out}`$. Comparing each relative endpoint product costs at most $2\epsilon$ up to a phase $\zeta$. Taking the trace bounds $`|1-\zeta|\le 2D\epsilon/|\mathrm{tr}\,\Gamma|`$ by Cauchy–Schwarz. Therefore

```math
 \|[Z,\Gamma]\|_2\le u_\Gamma=2\epsilon\left(1+\frac{D}{|\mathrm{tr}\,\Gamma|}\right).
```

Let $\Delta$ be the diagonal part of $Z$ in the chosen basis, $z=\mathrm{tr}(Z)/D$ and $h=u_U/[2\sin(\pi/(2D))]$. The minimum separation of distinct diagonal entries of $U$ gives $`\|Z-\Delta\|_2\le h`$. Direct summation over pairs using $|V_{jk}|=\sqrt2/D$ for $j\ne k$ gives

```math
 \frac{2}{\sqrt D}\|\Delta-zI\|_2
 =\|[\Delta,V]\|_2\le u_V+2h .
```

The squared distance from $Z$ to its best scalar phase is $`2(1-|z|)\le2(1-|z|^2)=2\|Z-zI\|_2^2`$. Orthogonality of the diagonal and off-diagonal parts thus gives

```math
 \min_{|\lambda|=1}\|Z-\lambda I\|_2
 \le \sqrt{2h^2+\tfrac D2(u_V+2h)^2}.
```

The input factor incurs at most this bound plus the baseline error. The bound can be vacuous at large dimension. No such identification is inferred if the inserted operation is untrusted, the other factors can change with it, memory can move outside the specified space, or the tested positions do not cover the path. Even the stronger test fixes gate actions on a chosen shell and tensor convention. Different microscopic mechanisms can implement the same actions.

## 7. Replay and limits

Run `python challenge.py` with standard Python 3 and assertions enabled. The [script](challenge.py) checks the binomial comparisons using exact rational arithmetic and enumerates the deterministic local tables. It separately evolves the three-level example numerically, including both records, the private reference and the history amplitudes. It compares interventions that erase coherence, omit the undo, change the branch phase or bypass the clock by a quantum gate. It checks the marker equation at four sample times and the interior gate identification on a finite example. The [transcript](challenge.txt) distinguishes the numerical checks from the analytic results.

An observation of entanglement transfer would reject a specified classical explanation. It would leave open the calibration, physical implementation and uniqueness of internal dynamics beyond the tested interventions. These are predictions within ordinary quantum mechanics. No apparatus was run.
