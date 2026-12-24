[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R103/Detector/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# A three-state detector at the meeting point

[R103](../README.md) · [Calculation](../../../../papers/observation-2026-12-24/Inside-R103/Detector/check.py) · [Results](../../../../papers/observation-2026-12-24/Inside-R103/Detector/results.txt) · [Earlier interference test](https://github.com/thantiklermcirony/bounded-observer/blob/971555ab80befa53dc4dec4a5db85d62d68847a5/papers/return-2026-12-24/R101/Link/README.md)

A signal approaches a recoiling detector from two coherent directions. Can the collision itself write an exit label while preserving the clock? **Yes, in an equal-time one-dimensional model with a local contact condition.** The same condition works for all positive masses, incident relative momenta above zero and common boosts. The detector has three degenerate internal states and a continuous translational degree of freedom. The experiment needs no external switching pulse.

There is a cost to this answer. The contact acts on joint collision channels. Its response away from the operating point differs measurably from that of the spin-independent mixer in R102. A bound below actually excludes that entire fringe for the example with recoil mass 2. Also, exactly balancing the incoming beams on every energy and momentum shell may require a correlation between mass and laboratory momentum.

## 1. A local Hamiltonian with a boundary condition

Take distinguishable particles of positive masses $m,M$ on a line. The pointer travels with the second particle. In units $c=\hbar=1$ let $X,Z$ be Pauli matrices. In the chirality basis the free one-particle Hamiltonian is $pZ+mX$. Let $r=x_1-x_2$ and $R=(x_1+x_2)/2$. At total momentum $P$ conjugate to $R$, away from $r=0$ use

$$
H_P=-i(Z_1-Z_2)\partial_r +\tfrac{P}{2}(Z_1+Z_2)+mX_1+MX_2.
$$

All free terms act trivially on the pointer. Components $+-$ and $-+$ carry relative current with velocities $+2,-2$. At coincidence use the incoming and outgoing columns

$$
q=(\psi_{+-}(0^-),\psi_{-+}(0^+)),\qquad
p=(\psi_{+-}(0^+),\psi_{-+}(0^-)).
$$

Each entry has three pointer components. Set **$p=Uq$** for one constant six-dimensional unitary. The condition is pointwise at the same $R$ and time. It does not connect different collision locations.

For each $P$, take the two propagating components in $H^1$ separately on either half-line, with the above traces. The remaining two components have zero relative derivative coefficient and can be arbitrary square-integrable functions. Integration by parts gives the boundary form proportional to the difference of outgoing and incoming inner products. The graph of $U$ annihilates it and is maximal. Indeed, testing a vector in the adjoint domain against compactly supported functions gives the same half-line regularity. Testing against arbitrary incoming traces then forces the same boundary equation. The kinetic operator is self-adjoint. All remaining terms at fixed $P$ are bounded Hermitian perturbations. The direct integral over $P$ gives a time-independent dynamics conserving total momentum. Asymptotic free energies agree on the two sides of an elastic collision.

This construction uses the signed Dirac operator. We exhibit scattering states entirely in the positive incoming and outgoing branches. We do not claim a Hamiltonian bounded below on its full domain, preservation of the free positive spectral projection at intermediate times, or a local quantum field theory. For contact conditions in a different, multi-time massless setting see [Lienert](https://arxiv.org/abs/1411.2833) and [Lienert and Nickel](https://arxiv.org/abs/1502.00917). Our argument only concerns the equal-time operator given here.

## 2. Why a mass-independent contact can work

In the pair center-of-momentum frame take momenta $\pm k,\mp k$ for $k>0$. Put $\xi=\mathrm{asinh}(k/m)$ and $\eta=\mathrm{asinh}(k/M)$. With common boost rapidity $h$ the two momentum assignments have rapidities $u=h\pm\xi,\ v=h\mp\eta$. Their total energy and momentum are

$$
(W\cosh h,W\sinh h),\qquad W=\sqrt{m^2+k^2}+\sqrt{M^2+k^2}.
$$

A normalized positive-energy spinor of rapidity $u$ is $(e^{u/2},e^{-u/2})^T/\sqrt{2\cosh u}$. Take its tensor product with the spinor of rapidity $v$. Divide by $\sqrt{|\tanh u-\tanh v|}$ for unit relative flux. The two opposite chirality amplitudes are then $(A,B)$ for the first assignment and $(B,A)$ for the second, where

$$
A=\frac{e^{(\xi+\eta)/2}}{2\sqrt{\sinh(\xi+\eta)}},\qquad
B=\frac{e^{-(\xi+\eta)/2}}{2\sqrt{\sinh(\xi+\eta)}},\qquad
z=B/A=e^{-\xi-\eta}.
$$

The common boost cancels. At these energies no free mixed-sign channel has the same four-momentum. The squared norm of a difference of future mass-shell vectors is at most $(m-M)^2$, whereas $W^2>(m+M)^2$.

Order incoming and outgoing rays by sign of relative velocity. With direction swap $J=X\otimes I_3$, an incoming column $a$ and outgoing column $b$ give $q=Aa+BJb$ and $p=Ab+BJa$. Therefore

$$
b=S(z)a,\qquad S(z)=(I-zUJ)^{-1}(U-zJ).
$$

The inverse exists since $`0<z<1`$. Equivalently $JS(z)=(I-zV)^{-1}(V-zI)$ for the unitary $V=JU$. The scalar transform has modulus one on the unit circle, so relative flux is conserved. In particular, **if $V^2=I$ then $S(z)=U$ for every shell**. Conversely if the full scattering matrix is constant on an open interval of $z$, comparing constant and linear coefficients gives $S=U$ and $UJU=J$. This is a characterization within this boundary model.

The scattering formula also gives wave packets. On each half-line superpose the incoming and outgoing positive-energy plane waves just constructed, with smooth compact amplitudes in total momentum and total energy away from zero relative velocity. The unit-flux factors supply the Jacobian from relative momentum to energy at fixed total momentum. Each solution obeys the same contact equation. At large positive times the incoming terms on their incoming half-lines vanish in norm, and conversely at large negative times for the outgoing terms. For example the relative phase derivative in the momentum integral is $r-t(v_1-v_2)$, bounded away from zero by $|r|+c|t|$ on the wrong half-line for a fixed support with $|v_1-v_2|\ge c>0$. Repeated integration by parts gives the stated decay. This constructs the required incoming-to-outgoing states without assuming completeness for other sectors.

## 3. Writing a record with no timed controls

Use pointer states ready, plus and minus. Let $C$ embed a two-component direction vector in the ready channels. Let $D$ embed it in the channels with pointer equal to outgoing direction. The ranges of $C,D,JD$ are orthogonal and exhaust the six channels. Take

$$
T=(I+iX)/\sqrt2,\qquad
V=JDT C^\dagger+C T^\dagger D^\dagger J+D D^\dagger,\qquad U=JV.
$$

$V$ exchanges the copies $C$ and $JDT$ and fixes the range of $D$. Thus $V$ is a Hermitian involution. Consequently $S(z)C=DT$ for every mass and momentum. Either output direction writes its own label on the second particle. With no subsequent collisions the separated free dynamics leaves that internal label unchanged. The calculation allows that label to be read or dephased. It supplies no thermodynamic reset or fundamental irreversible evolution.

For incoming relative amplitudes $(1,e^{i\delta})/\sqrt2$, the plus and minus probabilities are $(1\mp\sin\delta)/2$. With equal real inputs each outgoing coefficient is **$(1+i)/2$**, independent of all masses. The fixed factor $i$ in the boundary law sets the phase convention. No separate phase plate is needed at this operating point. This remains a specified coupling and input preparation. The construction does not select that coupling from boundedness. In fact replacing $T$ by any two-dimensional unitary still gives a valid contact, an explicit freedom in the dynamics.

## 4. The complete eight-level code and finite packets

Let the signal carry one of the masses $m_j=2,\ldots,9$. In each logical state put the other seven masses in seven distinguishable spectator slots in a specified order. Use the same recoil mass $M=2$ in all cases. The collision pair momenta are $+k,-k$ or $-k,+k$. Give each spectator momentum $+k$ in **both** alternatives. Hence the total energy and momentum are

$$
L_0=\sum_{m=2}^{9}\sqrt{m^2+k^2}+\sqrt{M^2+k^2},\qquad P_{\rm all}=7k .
$$

Reversing all the spectators with the arms would give away the path and spoil this argument. Any fixed pattern of spectator signs also works at the central point if it is independent of the logical label and the arm.

The sharp-momentum example alone is delocalized. A joint packet can make the claim exact with square-integrable states. Use coordinates $L$ for the entire energy, $P$ for the pair momentum and $p_1,\ldots,p_7$ for the spectator momenta. In logical sector $j$, with spectator masses $m_{j\ell}$, set

$$
F_j=L-\sum_{\ell=1}^{7}\sqrt{m_{j\ell}^2+p_\ell^2}.
$$

At $(L_0,0,k,\ldots,k)$ every $F_j$ exceeds $\sqrt{P^2+(m_j+M)^2}$. For $k^2=65/3$ the smallest margin is more than 4 at mass 9. Each of the eight square roots entering the inequality is 1-Lipschitz in its momentum. Thus changing all nine coordinates independently by up to $1/4$ can cost at most $9/4$ in margin. A common open box exists. In each sector solve $W_j=\sqrt{F_j^2-P^2}$ for the unique positive relative momentum in Section 2 and take $h_j=\mathrm{atanh}(P/F_j)$. The solution is smooth because the derivative of the pair rest energy with respect to positive relative momentum is strictly positive. Use energy-normalized scattering states with the same normalized smooth envelope supported inside that box for every $j$. At fixed spectator momenta the change $dF_j=dL$ gives a common spectral measure. The implicit label dependence of the laboratory momenta is a preparation resource.

In these coordinates the energy is $L$ and momentum is $P+\sum p_\ell$, both independent of the logical index. Common time and space translations therefore act on the envelope alone. The collision acts identically on the two arm amplitudes in every fiber. With equal inputs, each output branch gives the same scalar $(1+i)/2$ times the logical identification of incoming to outgoing sectors. This holds even for a logical input entangled with a reference. The original eight-level mean cosine **0.9156464080** is retained if the reader can address the joint code. The logical Fourier measurement is permitted by these conservation laws because it can act inside each common fiber. Implementing that joint measurement by local collisions is a further problem. Dropping the spectator systems or the recoil can invalidate the claim.

The envelope localizes the bodies in the wave-packet sense, without compact spatial support or deterministic collision time. Free evolution of the whole system preserves the relative clock phase already written in this degenerate code. To make the clock indicate a changing time one still needs a relative evolution, for example a specified physical delay on the signal. Conservation alone supplies no tick.

## 5. Two constraints that exclude stronger interpretations

### A common independent momentum packet cannot always give unit visibility

Fix $M$ and consider two different signal masses. Suppose both use the same probability density of laboratory momenta, with no mass-dependent adjustment. For the two incident amplitudes to have equal modulus at almost every pair energy and momentum, the conditional distribution of first-particle momentum $x$ at fixed pair momentum $P$ must be invariant under the elastic reflection $R_m$ exchanging the two roots of

$$
f_m(x)=\sqrt{m^2+x^2}+\sqrt{M^2+(P-x)^2}.
$$

This follows by changing variables separately on the two monotone branches, including the relative flux factor. The strict convexity and growth of $f_m$ make $R_m$ a continuous decreasing bijection, fixing only the minimum at $x=mP/(m+M)$.

For $P\ne0$ the two reflections cannot agree anywhere. A shared fixed point is impossible from the minima. If they send $x$ to the same distinct $y$, subtract the two energy equalities. The difference of the two signal energies is strictly monotone in $|x|$, so $y=-x$. Equality of the companion energies now gives $Px=0$, a contradiction. Hence the composition of the reflections is an increasing bijection with no fixed point. Its iterates carry a half-open interval between consecutive iterates of any point into disjoint intervals covering the real line. An invariant probability measure would assign them all the same mass, which is impossible. A square-integrable laboratory packet cannot be concentrated at exactly $P=0$.

This rules out simultaneously balanced beams on every shell with a common momentum distribution. Equal exit counts at one phase do not by themselves imply visibility. The correlated prescription in Section 4 avoids the obstruction. If the recoil mass matches the signal mass in each sector, elastic reflection simply swaps momenta, so the fixed-recoil hypothesis matters.

### The complete bare-spin fringe can fail even with a perfect quadrature reading

For any single momentum-independent contact of Section 2, including any finite number of degenerate pointer levels, let $`0<z,t<1`$ be two chiral ratios. A common input and a common output effect on the flux-normalized direction and pointer labels obey

```math
|\Pr_z-\Pr_t|\le\|S(z)-S(t)\|\le\frac{2|z-t|}{1-zt}.
```

The first bound follows for pure inputs by bounding their output trace distance by their vector distance, then by convexity for mixed states. For the second diagonalize $V=JU$. For an eigenvalue $\lambda=e^{i\theta}$ the two scalar transforms differ in modulus by

```math
\frac{2|z-t|\,|\sin\theta|}{|1-z\lambda|\,|1-t\lambda|}.
```

The squared denominator equals $(1-zt)^2\sin^2\theta+((1+zt)\cos\theta-z-t)^2$. This proves the bound and also allows an untouched ancilla. The preparation, boundary condition and outcome rule must be independent of the mass label in these channel coordinates.

Take $k^2=65/3$, recoil $M=2$ and compare signal masses 2 and 9. With $E=\sqrt{77/3}$ their energies are $E,2E$. The ratios are $z=4/(E+k)^2$ and $t=18/((E+k)(2E+k))$. Substitution gives the upper bound **$1/6$**. The spin-independent real-port probabilities of R102, $(1+m/\sqrt{m^2+k^2})/2$, instead require an absolute difference $5/(4E)=0.2467318856\ldots$. Thus a common contact of this class cannot reproduce that measurement at the two masses, whatever the pointer size. Energy-dependent contact dynamics, a pointer with its own transition energies, or mass-dependent preparation can escape the argument.

## 6. A separate readout using ordered encounters

A different encoding uses one carrier of each mass in a fixed stream. The location of one excitation among eight degenerate internal tags names the signal. The mass and momentum state of each stream is independent of the tag. A delay conditional on the tag can encode the angle. This differs from the port experiment of Section 4. No automatic conversion between encodings is assumed.

All streams can have equal central velocity. Take $p_j=m_j u$, $E_j=m_j\sqrt{1+u^2}$. Their common speed for $u>0$ is $u/\sqrt{1+u^2}$. At fixed $u$ these energies are equally spaced, so a phase applied at a different rate to the tagged carrier would write a uniformly spaced angle. The joint free evolution alone cannot write it. A faster probe overtakes separated streams in a prescribed order. Equal central velocities do not prevent packet spreading.

**Assume the evolution factors into eight isolated two-body scattering events**, each entered in the same relative direction. A common transmitting contact executes any unitary $G$ on the tag and probe registers in that direction. Indeed $U=\mathrm{diag}(G,G^\dagger)$ in relative directions has $(JU)^2=I$. The reverse encounter executes the inverse. Each two-body event leaves the incoming momenta unchanged, preserves positive energy on the external lines and acts coherently on the tags.

Give the probe eight empty two-state slots and a counter initially zero. At every crossing swap the carrier tag with the slot numbered by the counter, increment modulo eight and on rollover apply a fixed Fourier transform to the one-excitation subspace of the slots. Extend the transform by the identity on all remaining sectors. The same reversible gate works at every encounter. After eight events all external tags are blank, the counter is zero and the slots contain the Fourier output. A different apparatus setting keeps the slots in the original basis and reports whether the first slot is occupied. An exchanged pair of encounters changes the reading map.

This circuit depends on ordered-collision factorization. A derivation of that factorization from one many-particle Hamiltonian with finite packets, crossed histories and possible simultaneous contacts remains open. A single timing score cannot certify that the intended order occurred.

## 7. What was checked

Run `python -B check.py` with NumPy. The [replay](../../../../papers/observation-2026-12-24/Inside-R103/Detector/results.txt) checks spinors, fluxes, energy and momentum assignments, the boundary equation, exit probabilities, the shared spectral neighborhood, the finite code, the contact bound, reflection examples and conditional gate sequence. The proofs in this chapter are written mathematics. These are model calculations with no laboratory data. They establish that a local scattering record is compatible with the code under explicit assumptions. A universal propagation law, choice of the interaction, fabrication of the correlated state and a reusable local reader all remain separate questions.
