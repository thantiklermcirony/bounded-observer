# Which clock can see a nonlinear law?

**Daniel John Murray · The Bounded Observer · R189 · Finite operational comparison**

[Guide](README.md) · [Independent arithmetic](static.py)

Put the clock, memory, switches, probes and their interactions into one fixed positive matter energy $E$. Now change the generator from a common multiple of $E$ to

$$
f_A(E)=\sqrt{A^2+2AE}-A,\qquad A>0.
$$

Can a record **inside** that apparatus tell the difference? The answer depends on what constitutes an accessible record. This note gives an exact boundary, a way to cross it in a different model, and a sharp universal cost for a driven comparison. The cost can be computed on the shared-mean trajectory alone. All proofs here use finite matrices. The numerical checks illustrate them. These are conditional mathematical results.

## 1. A record can carry a history without carrying an absolute phase

Write $E=\sum_e eP_e$ using distinct eigenvalues. Define

$$
\Delta_E(\rho)=\sum_e P_e\rho P_e .
$$

This retains **all** matrix entries within a degenerate energy space. It never measures the energy of every part separately. A path, a clock reading and all stored outcomes can be correlated inside the same block.

Consider two models starting with the same density matrix, possibly with energy coherence. During a wait either model may multiply each energy block by an arbitrary scalar phase. The phases may depend on the preparation, the entire past record or the current state. This includes the R188 spectral law and any common mean rate. A classical outcome $j$ is written by a trace-nonincreasing completely positive map $\mathcal I_j$, with trace-preserving sum. Suppose

```math
\Delta_{E'_j}\mathcal I_j=\Delta_{E'_j}\mathcal I_j\Delta_E. \tag{1}
```

Here $`E'_j`$ labels the next stage. Every choice can depend on the earlier outcomes. The same instruments are used in both models. The last output may be a classical bit with trivial remaining system.

**Record theorem.** Under (1) the two models assign identical probabilities to every finite record. They agree on conditional records whenever the conditioning event has positive probability.

**Proof.** A wait preserves $\Delta_E(\rho)$ exactly. Along each history keep the state multiplied by that history's probability. Equality of its dephased version propagates through (1), including equality of the next probability by the trace. At a nonlinear wait use the normalized state of each nonzero branch and restore its weight. Induction proves the result. Zero-weight branches can be dropped. $\square$

One sufficient physical hypothesis for (1) is covariance of each recorded instrument,

```math
\mathcal I_j(e^{-isE}\rho e^{isE})=e^{-isE'_j}\mathcal I_j(\rho)e^{isE'_j}
\quad\text{for every }s .
```

Averaging both sides over $0\le s\le L$ and taking $L\to\infty$ proves (1), since unequal frequencies average to zero. A covariant clock whose **outcome label itself translates** need not satisfy this condition per label. A relative reading that is invariant under a joint translation is different. Appending a stationary ancillary state with additive energy is allowed. Appending a fresh phase reference coherent across energies can violate (1). A reference already included in $E$ is covered without any initial stationarity assumption.

The claim requires an operational restriction. Finite size, being inside a universe, or conserving only an expectation value does not imply (1). The statement also does not permit dropping an interaction from the charge while calling its control free.

### A working relational clock

Take $E=H_C+H_S$ on a tensor product with the identity factors understood. A state

$$
|\Psi_q\rangle=\sum_i b_i|q-\epsilon_i\rangle_C|\epsilon_i\rangle_S
$$

lies in one total-energy block. Projecting the clock onto a vector proportional to $\sum_i e^{-i(q-\epsilon_i)t}|q-\epsilon_i\rangle_C$ gives the conditional system vector proportional to $\sum_i b_i e^{-i\epsilon_i t}|\epsilon_i\rangle_S$ for distinct $\epsilon_i$. A finite clock can use commensurate energies and orthogonal Fourier readings. The joint probabilities on this block can be obtained with effects compressed to $P_q$. Every global $f(E)$ leaves the entire table unchanged. Recorded earlier readings can be additional registers in such a joint table. This conditional calculation alone does not implement repeated interventions at externally specified instants.

There is also a trajectory interpretation. For a **fixed** launch let $\rho_g(t)=e^{-itg(E)}\rho e^{itg(E)}$ with injective $g$ on the occupied energies. For any effect, even one that fails to commute with $E$, a uniformly unlabelled long interval gives the same average as $\Delta_E\rho$. Thus a clock-conditioned frequency defined by the ratio of two averaged joint probabilities is independent of $g$ when the limiting denominator is positive. This includes $g(e)=ae$ for constant $a>0$. It excludes sampling at a marked density, taking the first crossing, and assigning different weights to different parts of the orbit.

For $r>1$ occupied energies and least occupied frequency gap $\gamma_g>0$, the trace distance of the average over length $L$ from $\Delta_E\rho$ is at most

$$
\frac{r-1}{L\gamma_g}.
$$

Indeed each off-diagonal integral has modulus at most $2/(L\gamma_g)$ after averaging. With $p_e=\mathrm{tr}(P_e\rho)$ the off-diagonal trace norm is at most $\sqrt{p_ep_{e'}}$ by factoring $\rho=\sqrt\rho\sqrt\rho$ and applying Cauchy–Schwarz. Sum the ordered pairs and use $(\sum\sqrt{p_e})^2\le r$. For one occupied energy the distance is zero. For two predicted distributions with total variation distance $\delta$, conditioning on the same event of positive probabilities $p,q$ costs at most $\delta/\max(p,q)$. To see this, sum the positive differences of the two conditional distributions, putting the larger denominator first. Rare events need explicit accounting.

### A permanent record from one actual launch

The same averaging argument tests a different objection. What if the internal memory can write the correct answer and then hold it, even though the memory projector fails to commute with the total energy?

Let the same binary read effect indicate the spectral answer. Suppose its probability stays above $1-\eta$ in the spectral model and below $\eta$ in the mean model over intervals of length $L$, with $\eta<1/2$. Even the starts of the two intervals may differ. Include **all** writing dynamics in the fixed energy from the common launch onward. The common launch gives identical dephased states, including all entries inside degenerate blocks. Matching only the populations of distinct energies would not suffice. Put

$$
C_g=\sum_{e\ne e'}\frac{\sqrt{p_ep_{e'}}}{|g(e)-g(e')|}.
$$

Then

$$
\boxed{L(1-2\eta)\le C_{f_A}+C_{ae}.}
$$

Indeed the time averages are separated by at least $1-2\eta$, while the preceding off-block estimate before replacing gaps by their minimum bounds their distances from the **same** dephased prediction by $C_g/L$ apiece. Here $g(e)=ae$ uses a constant positive rate. The argument requires no universal stability of the pointer on states other than these two launched trajectories. It needs no prior covariance assumption on the read.

There is even a bound independent of the number of levels. For $r>1$ let $\gamma$ be the smaller of the two least occupied frequency gaps. Average on each window using the sum of $n\ge2$ independent uniforms of length $L/n$, translated by the window start. The same stable separation still holds. The modulus at frequency difference $u$ is at most $(2n/(L|u|))^n$ by multiplying the individual averages. Order occupied frequencies and group pairs by index separation $k$. Their frequency difference is at least $k\gamma$, and $\sum_i\sqrt{p_i p_{i+k}}\le1$. The two orderings cancel the factor $1/2$ in trace distance. Using $\sum_{k\ge1} k^{-n}\le2$ gives

$$
1-2\eta\le 4\left(\frac{2n}{L\gamma}\right)^n,
\qquad
L\gamma\le\frac{8}{\sqrt{1-2\eta}}\quad(n=2).
$$

Thus a permanently different stable answer is impossible under these hypotheses. A finite window may be extremely long for small occupied gaps. If a ready flag selects readings with probability at least $`p_*>0`$ on average in both windows, the conditional version replaces $1-2\eta$ by $`p_*(1-2\eta)`$ using the preceding conditioning inequality, with the flag and reliability evaluated under the same averaging rule. A one-time externally triggered capture that changes the total energy falls outside this test.

### Equality of records and equality of orbits

Even a pure state on three occupied energies has different continuous trajectories under a strictly concave $f$ and under $E$, after allowing a change of clock rate. Equality of the rays on an interval starting at zero would require all occupied secant slopes to be the same. This follows by continuous lifting of the relative phases starting at zero. Two energies alone allow a constant change of rate. With a specified mean rate even two may disagree. The record theorem does not identify state vectors at a marked time.

For example, at fixed $T>0$ a single effect $M$ has the same probability for **every** launch under $f_A(E)$ and $`f'_A(\langle E\rangle)E`$ if and only if $[M,E]=0$. Sufficiency follows from dephasing. For necessity choose two eigenvectors with a nonzero off-block matrix entry, vary their relative input phase, and vary the upper population $p$ between zero and one. Equality for every input phase requires

```math
T\left[f_A(e')-f_A(e)-(e'-e)f'_A(e+p(e'-e))\right]\in2\pi\mathbb Z
```

for every $p$. Strict concavity precludes this. The conclusion assumes those launches are available. For one specified launch the exact difference is the sum of its off-block matrix elements paired with those of the effect and multiplied by the differences of their phase factors. Missing coherences, interference cancellations and phase wrapping can each erase a signal.

In the R188 fresh-probe test the apparatus energy reading commutes with the total energy. The transverse probe readings change probe energy without a compensating change in the apparatus. Dropping the apparatus energy reading still leaves the transverse axes. The fixed-density endpoint and accessible axes therefore matter. The record theorem preserves the conditional predictions at that endpoint and rules out inferring an entirely stationary internal implementation from them.

## 2. The exact surviving distinction inside an energy block

Let $G$ be the charge defining accessible effects. Allow arbitrary preparations in any one $G$ block and all effects commuting with $G$. For two fixed unitaries $U,V$ commuting with $G$, the largest possible total variation distance of a single read is

```math
D_*=\max_q\sqrt{1-d_q^2},\qquad
d_q=\mathrm{dist}\left(0,\mathrm{conv}\,\sigma(V_q^\dagger U_q)\right). \tag{2}
```

Subscripts denote restrictions to the $q$ block. In particular every record agrees exactly if and only if $V^\dagger U$ is **scalar on each block**. Merely commuting with the charge is insufficient.

**Proof.** In a block, a pure launch gives overlap $\langle\psi|V_q^\dagger U_q|\psi\rangle$, ranging over precisely the convex hull of eigenvalues by expansion in an eigenbasis. The difference of the two pure projectors has nonzero eigenvalues $\pm\sqrt{1-|\mathrm{overlap}|^2}$ when distinct. Its positive eigenspace gives an allowed effect. Convexity bounds mixed launches. Coherences between blocks cannot affect an invariant effect here. This proves (2). $\square$

This formula concerns fixed unitaries. A preparation-dependent mean rule needs its rate checked on the actual launch. For multiple independently accessible waits, the scalar condition at every wait suffices by section 1. Conversely, if each wait can be isolated and fully tested in a block, failure at one wait is detectable.

### One source versus two separately reduced sources

Take two cells with energies $0,d,2d$ each and use the endpoint charge $G=E_1+E_2$. Define

$$
|m\rangle=|11\rangle,\qquad |s\rangle=(|02\rangle+|20\rangle)/\sqrt2,\qquad
|\pm\rangle=(|m\rangle\pm|s\rangle)/\sqrt2 .
$$

Launch $|+\rangle$. The state has sharp total energy $2d$ and equal local means $d$. The common generator $f(G)$ leaves it unchanged as a ray for **any** $f$. The two local mean prescriptions also leave it unchanged when their rates agree, as they do for identical cells here. With **separate** generators $f_A(E_1)+f_A(E_2)$ the probability of the minus record is

$$
\Pr(-)=\sin^2(\theta/2),\qquad
\theta=T[2f_A(d)-f_A(0)-f_A(2d)] . \tag{3}
$$

At $\theta=\pi$ the records are perfectly distinct. The endpoint projector conserves $G$. A two-state zero-energy flag can store the answer by the unitary $P_-\otimes X+(I-P_-)\otimes I$. Preparation from $|m\rangle$ by a rotation in this same block also conserves $G$. Neither operation conserves the two separate energies. If the two local charges stay separately superselected, the result vanishes by section 1 with joint blocks. If the entire device and its switches always gravitate through just one fixed energy and one common function, the result also vanishes under (1). A physical transition between these descriptions would require its own dynamics. Equation (3) is a comparison of source composition laws, with a supplied common advance and endpoint access. It does not derive two independent gravitational constraints.

### How much imperfect access matters

Bundle an instrument's outcomes as orthogonal flags in its output. Let $\Delta'$ dephase the corresponding next charge on each flag. Define

```math
\varepsilon=\sup_\rho \tfrac12\| \Delta'\mathcal I(\rho)-\Delta'\mathcal I(\Delta_E\rho)\|_1 .
```

At each depth of an adaptive protocol take the maximum over histories. The final total variation distance between two arbitrary block-phase prescriptions is bounded by $2\sum_k\varepsilon_k$. Indeed a wait preserves each dephased state. For the next instrument insert the two dephased input states in the difference and use trace-distance contraction for the middle term. The two outer terms cost at most $\varepsilon_k$ each, averaged with their respective normalized history weights. This bound does not require any equality of the full states.

## 3. A sharp cost when the source can change

Suppose a physical model supplies a common evolution parameter $t$, a piecewise continuous positive semidefinite matter energy $E(t)$ and a final read. The two first-order equations, up to scalar phases, are

```math
i\dot U_s=f_A(E(t))U_s,\qquad
i\dot U_m=a(t)E(t)U_m,\qquad
a(t)=f'_A(\mu(t)),\qquad
\mu(t)=\mathrm{tr}(\rho_m(t)E(t)).
```

Here $\rho_j(t)=U_j(t)\rho_0 U_j(t)^\dagger$ with common launch $\rho_0$. The mean is evaluated on its **own** trajectory. No simultaneous diagonalization of the different $E(t)$ is assumed. These equations are inputs. Substituting a varying energy into a first-order square root does not in general solve a second-order wave equation.

At each $t$ take the distribution of energy in $\rho_m(t)$. Write $W(t)$ for the range of its occupied energies and $w(t)$ for the range of their $f_A$ values. A one-point distribution has both widths zero. Put

```math
B(t)=f_A(E(t))-a(t)E(t),\qquad
\ell=\int_0^T \mathrm{sd}_{\rho_m(t)} B(t)\,dt.
```

**Distinguishability theorem.** For any common final measurement the total variation distance $D$ satisfies

```math
\boxed{
\arcsin D \ \le\ \ell \ \le\
\int_0^T\frac{w(t)W(t)}{8A}\,dt
\ \le\ \int_0^T\frac{W(t)^2}{8A}\,dt .
} \tag{4}
```

Consequently perfect discrimination requires $`\int W^2\,dt/A\ge4\pi`$. The constant $4\pi$ is the infimum over these freely prescribed drives and readouts. This includes a cost for the spectral curvature. It excludes the engineering cost of realizing a drive, preparing the state and making the final measurement.

**Proof of the first inequality.** Purify $\rho_0$ by an inert copy and use the relative vector $(U_s^\dagger U_m\otimes I)|\Psi_0\rangle$. Its speed after projecting away the instantaneous phase is the standard deviation of $B$ in $\rho_m$, by direct differentiation. The angle $\arccos|\langle\Psi_0|\Psi(t)\rangle|$ is at most the length of this path. Indeed one can choose the phase along the path so that the derivative is perpendicular to the vector, then bound the derivative of the overlap modulus by the speed times the sine of the angle using Cauchy–Schwarz. Continuity handles the endpoints. The trace distance of the purifications is the sine of the final angle and bounds every measurement distance on the system. This proves the first inequality even for a mixed launch.

**Proof of the coefficient.** At a fixed instant treat the energy outcome as a real random variable $X$ in the mean state. Set

$$
Z=\sqrt{A^2+2AX},\qquad b=\sqrt{\mathbb E Z^2},\qquad
m=\mathbb E Z,\qquad v=\mathbb E(Z-m)^2.
$$

Then $a=A/b$ and $f_A(X)-aX$ differs from $-(Z-b)^2/(2b)$ by a constant. For an independent copy $Z'$ the range of $Z$ is $w$, so

$$
2\mathbb E(Z-m)^4+6v^2
=\mathbb E(Z-Z')^4
\le w^2\mathbb E(Z-Z')^2=2w^2v.
$$

Thus $\mathrm{Var}((Z-m)^2)\le w^2v-4v^2\le w^4/16$ and $v\le w^2/4$. As $b,m\ge A$ we have $b-m=v/(b+m)$. The triangle inequality for centered random variables gives

$$
\mathrm{sd}((Z-b)^2)
\le w^2/4+2(b-m)\sqrt v
\le (w^2/4)(1+w/(2A)).
$$

The endpoints obey $W=w(2Z_{\min}+w)/(2A)\ge w(1+w/(2A))$. Division by $2b$ proves (4). $\square$

For a fixed energy, (4) concerns a marked final reading with arbitrary effects. Under (1) the sharper bound is exactly zero. With a driven source the widths in (4) depend on the preparation. The range of the full instantaneous spectrum always gives a valid, potentially weaker, bound.

### A two-state drive attaining the limiting constant

Use Pauli matrices with $Z|0\rangle=|0\rangle$. Set $c=s=1/\sqrt2$, choose $W>0$ and define

```math
E_*=\frac W2(I+sX+cZ),\quad
a=f'_A(W(1+c)/2),\quad
\omega=f_A(W)-aW,\quad
K=aE_*+\frac{\omega c}{2}Z .
```

Supply the same rotating energy to both models,

```math
F(t)=e^{-itK},\qquad E(t)=F(t)E_*F(t)^\dagger .
```

Its eigenvalues are $0,W$. Launch $|0\rangle$. In the rotating frame the mean generator is $`aE_*-K=-\omega cZ/2`$. The launch remains on the same ray in this frame, hence the asserted mean and rate are self-consistent. The spectral generator there is

```math
f_A(E_*)-K=\frac{\omega}{2}(I+sX)
```

because $`E_*/W`$ is a projector. The two output rays are orthogonal at $T=\pi/(s|\omega|)$ for nonzero $\omega$. The single measurement onto $F(T)|0\rangle$ suffices. This whole evolution and the reading basis can be specified before launch. No knowledge of which model runs is used.

As $W/A\to0$,

$$
\omega=\frac{cW^2}{2A}+O(W^3/A^2),\qquad
\frac{TW^2}{A}\longrightarrow\frac{2\pi}{sc}=4\pi.
$$

This proves sharpness in the stated drive class. The state follows the full range on the mean path. One may assign the two logical levels the same charge before and after this interval if a switch and an endpoint reading are supplied. The moving axis of $E(t)$ is a physical resource. Including its controller in a larger **fixed** $E$ and imposing (1) on the record would return the problem to section 1.

## 4. What a physical proposal must supply

1. Specify the energy including every controller, and the joint charge respected by the actual preparation and readout.
2. Specify which event selects the record. A density crossing, a relative clock reading and a long-run conditional frequency are distinct operations.
3. If all waits are scalar on the accessible blocks and (1) holds, further internal programming cannot discriminate those waits.
4. For a proposed escape, identify a within-block relative phase, a change of accessible charge, or a measurable violation of (1). For the stated first-order comparison, check (4) on the prepared state before attempting a detailed detector design.

The distinction at issue is operational. A nonlinear energy law can alter the state at a marked density while leaving a whole class of internally available histories exactly unchanged. Establishing which records the physical world supplies remains a separate dynamical question.
