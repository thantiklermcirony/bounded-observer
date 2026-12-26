# Can a fast record survive a large energy loss?

**Daniel John Murray · Bounded Observer · R196 · Finite quantum scattering model**

[Guide](README.md) · [Calculation](record.py) · [Results](record.txt)

An emitter loses 84% of its mean momentum. The surviving wave still travels at the original group velocity. A second device can absorb its bit with probability exceeding 99%. This is an explicit counterexample within the model below. It works because the carrier has linear dispersion and the emission can leave its internal label alone. Recording the label in the radiation can destroy a phase message while leaving the classical message intact.

Three questions must be answered separately. How likely is an emission? Where does the surviving signal go? What can a reader at the destination still distinguish? The first answer alone gives neither of the others.

## 1 · Count the missed signals

For equally likely messages define $`D=\|\rho_0-\rho_1\|_1/2`$ using the **whole** output available to the reader, including a blank for failure. The best probability of guessing correctly is $(1+D)/2$. This follows by projecting onto the positive eigenspace of $\rho_0-\rho_1$.

Suppose an accepted input $b=0,1$ preserves its basis label in a memory and leaves a possibly unnormalized joint state $|\phi_b\rangle$ of the remaining accessible degrees $R$ and the inaccessible environment $E$. More precisely the success map sends $|b\rangle$ to $|b\rangle|\phi_b\rangle$. Include any purification in $E$. Let $`\eta_b=\|\phi_b\|^2`$ and replace failures by one common blank. For a classical message the distinguishability is $\max(\eta_0,\eta_1)$, since a blank itself is informative if the two efficiencies differ.

Now encode the alternative messages $(|0\rangle\pm|1\rangle)/\sqrt2$. The blanks have equal probability. Put $`\sigma_b=\mathrm{tr}_R|\phi_b\rangle\langle\phi_b|`$. Then

```math
 D_{\rm phase}=\left\|\mathrm{tr}_E|\phi_0\rangle\langle\phi_1|\right\|_1,\qquad
 D_{\rm phase}^2+\frac14\|\sigma_0-\sigma_1\|_1^2
 \le\left(\frac{\eta_0+\eta_1}{2}\right)^2 .
```

The difference of the accepted outputs has the indicated matrix and its adjoint in opposite off-diagonal blocks. Its trace norm is twice the displayed norm. A unitary on $R$ applied to one accepted vector can make the two vectors' overlap equal in magnitude to that norm, by singular value decomposition. This alignment leaves both environment states unchanged. The trace norm of the difference of the two aligned projectors is $\sqrt{(\eta_0+\eta_1)^2-4D_{\rm phase}^2}$, from their two-dimensional span. Partial trace cannot increase that norm. This proves the bound and also $D_{\rm phase}\le\sqrt{\eta_0\eta_1}$.

This is a version of the familiar tradeoff between path information and interference. See [Englert, Physical Review Letters 77, 2154](https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.77.2154). Here the acceptance probabilities are retained explicitly. A measured energy loss imposes no positive lower bound on the environment's knowledge of the label.

## 2 · A recoil that leaves the pulse speed intact

Take a ring of circumference $2\pi$, $\hbar=1$ and positive integer momenta $n$ for a right-moving fast carrier with energy $3n$. Give it two degenerate internal states. Slow modes of either sign have energy equal to absolute momentum. These are supplied dispersions. Prepare a uniform wave packet over $n=P,\ldots,P+d-1$ with phases $e^{-inx_0}$. Take integers $P>r\ge d$ so that the shifted band lies above zero and is disjoint from the initial band.

With probability $w$, emit a pair of slow quanta with momenta $2r,-r$, and shift the carrier from $n$ to $n-r$. Use a coherent rotation on each orthogonal pair

$$
 |n,b;\mathrm{vac}\rangle,\qquad |n-r,b;2r,-r,e_b\rangle
$$

with cosine $\sqrt{1-w}$ and sine $\sqrt w$. The normalized state $e_b$ describes the radiation polarization. The action on the orthogonal complement is the identity. The two members have the same energy $3n$ and momentum $n$, including both signs of the radiation. Distinct $b$ remain orthogonal inside the carrier for every polarization choice.

For every $n$ in the band the emitted state is the same at fixed $b$. After emission the freely propagating carrier wave differs from the initial freely propagating wave by $e^{-ir(x-3t)}$. The intensity and velocity of the envelope are unchanged. Replacing a constant recoil by one that resolves the input momentum could spoil this identity. A massive curved dispersion would also change the velocities. The example supplies a finite loss, with no claim of unlimited further emission from a fixed energy budget.

## 3 · Where the energy goes at the receiver

Use two additional slow reference pulses with initial momenta $a,-b'$ and energies $a,b'$. The right pulse carries a degenerate memory initially blank. For an incoming residual fast momentum $k$, absorption shifts the slow momenta to

$$
 a+2k,\qquad -(b'+k).
$$

These changes take exactly the fast energy $3k$ and momentum $k$. The detector's internal states store the received label and the band $m=0,1$ for unshifted and shifted arrivals respectively. If the carrier has a conserved count, assign it to the filled register. The previously emitted pair is untouched.

Fix the final reference magnitudes $A,B$. For each band $m$ and bit $b$ let the bright state be

$$
 |x\rangle=\frac{1}{\sqrt d}\sum_{k=P-mr}^{P+d-1-mr}
 |k,b;\ A-2k,-(B-k);\ \mathrm{blank}\rangle .
$$

Let $|y\rangle$ have no carrier, references $A,-B$ and register $(m,b)$. Every term has energy $A+B$ and momentum $A-B$. Rotate $x$ into $y$ and $y$ into $-x$, leaving all orthogonal combinations alone. All these pairs are mutually orthogonal, including different bands. The absorbing register is a transfer of the bit. The original particle disappears. Reflected components count as failures.

For $M=P+d-1$ prepare the reference magnitudes uniformly over $2M,\ldots,2M+L-1$ and $M,\ldots,M+L-1$. Include all final and reverse modes in the finite spaces. In occupied blocks all required indices are nonnegative. Program the pulse phases as

$$
 e^{-ia(x_D-t_D)},\qquad e^{ib'(x_D+t_D)} .
$$

The two pulses would cross at $x_D,t_D$ under their free dynamics. They supply a relative position and timing reference. Put $\varphi=x_D-x_0-3t_D$ and $h(j)=\max(1-|j|/L,0)$. Conditional on the completion of the scattering sequence, the probability of a hit in either given branch is

$$
 \eta(\varphi)=\frac{1}{d^2}\sum_{j=1-d}^{d-1}(d-|j|)h(2j)h(j)e^{ij\varphi}.
$$

Indeed two amplitudes with fast momenta differing by $j$ can feed the same final references only if the initial right magnitudes differ by $2j$ and the initial left magnitudes differ by $j$. The overlap fractions of their allowed ranges give the two factors. Their phase difference is $j\varphi$ up to sign. The uniform preparation and bright projection give $1/d^2$. The displaced band has the same differences. The acceptance peak therefore follows the fast velocity **even after the loss**.

At alignment and $L\ge2(d-1)$, summing the first two moments of $|j|$ gives

$$
 \eta(0)=1-\frac{d^2-1}{dL}+\frac{d^2-1}{3L^2}.
$$

Uniform ignorance of the relative phase reduces the mean hit probability to $1/d$. The price for large acceptance is a broad, coherent reference preparation.

## 4 · One autonomous controller

Denote the emission and detection rotations by $S$ and $T$. Each commutes with the full free energy $H_f$ and momentum. Add a three-position marker that carries no momentum. With $g>0$ take

```math
 H=I_3\otimes H_f+2g I-\sqrt2 g
 \begin{pmatrix}
 0&S^\dagger&0\\ S&0&T^\dagger\\0&T&0
 \end{pmatrix}.
```

Conjugation by the site-dependent products $I,S,TS$ reduces the marker part to a scalar three-site chain with eigenvalues $0,2g,4g$. Its initial mean energy is $2g$ and variance $2g^2$. The final site has amplitude $`-e^{-2igt}\sin^2(gt)\,TS`$ apart from free evolution. Thus the controller completes with probability $Y=\sin^4(gt)$, independently of the input. A single simultaneous query of the marker and receiver counts every nonterminal outcome as blank. This choice charges timing uncertainty, including possible returns. The marker construction follows the [earlier autonomous comparison](https://github.com/thantiklermcirony/bounded-observer/blob/98faa37e79fc2d4ddd2ff3c7ed511071f7431e7e/papers/relay-2026-12-25/Inside-R184/Main.md).

With $\gamma=\langle e_0|e_1\rangle$, the full register distinguishes the two codes by

$$
 D_{\rm bit}=Y\eta,\qquad D_{\rm phase}=Y\eta(1-w+w|\gamma|).
$$

The two received band labels are orthogonal, so their contributions to the trace norm add. Within the shifted band the off-diagonal memory entry is multiplied by the radiation overlap up to complex conjugation. Unknown and unequal propagation phases or restricted access to the band labels could reduce the recovered contrast.

For $d=16$, $P=64$, $r=60$, $L=1600$, $w=1$ and a completed run the mean fast momentum falls from $71.5$ to $11.5$. The initial mean carrier energy is $214.5$, the emitted pair takes $180$, and the residual carrier brings a mean $34.5$ to the absorber. This is the incoming mean before selecting hits. Each absorbed momentum component $k$ transfers energy $3k$ to the pulses. The pulses initially carry mean energy $1836$, in addition to the marker. At alignment $\eta=0.99007227$, giving best classical success $0.99503613$ with blanks counted. At offset $2\pi/16$ the yield falls to $0.00306874$. Identical radiation preserves the full received phase contrast. Orthogonal radiation destroys it completely.

## 5 · How much locality is built in?

The exact model uses engineered resonant scattering matrices. A check on the absorption rule starts from a spatial contact on the ring, within finite momentum bands. Write a right-moving annihilation mode as $e^{ipx}$ and a left-moving one as $e^{-ipx}$ for magnitude $p$. Use a common-position product of fast annihilation, right-pulse conversion from blank to filled, and left-pulse density. Integrating over $dx/(2\pi)$ gives the momentum condition for the transition to a filled state with magnitudes $c,d'$,

$$
 c-d'=k+a-b' .
$$

Give every such matrix element value $i/\sqrt d$ and include the Hermitian adjoint. The resonant part also obeys $c+d'=3k+a+b'$. Thus $c=a+2k$, $d'=b'+k$. In each complete shell the resonant generator is $i(|y\rangle\langle x|-|x\rangle\langle y|)$, giving the chosen detector rotation at interaction angle $\pi/2$.

For fixed finite cutoffs let the bare contact be $V$, with free-energy differences $\omega$ and blocks $V_\omega$. For $H_f+\epsilon V$ in the interaction picture at time $\tau/\epsilon$, the operator error relative to $\exp(-i\tau V_0)$ is at most

```math
 \epsilon\left(\sum_{\omega\ne0}\frac{2\|V_\omega\|}{|\omega|}\right)
 \big(1+\tau(\|V\|+\|V_0\|)\big).
```

In the scaled time the omitted oscillatory generator has primitive $\epsilon\sum_{\omega\ne0}(e^{i\omega\tau/\epsilon}-1)V_\omega/(i\omega)$. Integrate the evolution difference by parts once. The primitive vanishes initially. Derivatives of the two unitary factors cost at most $`\|V\|`$ and $`\|V_0\|`$. The [replay](record.txt) checks a single-band contact, including off-resonant modes, with operator errors about $0.1431,0.01431,0.001431$ as the coupling decreases by factors of ten.

Finite band projections limit spatial locality. This last approximation checks one absorption vertex, with the longer interaction time explicitly supplied. It does not derive a local realization of the complete controller. The velocity here is that of a freely propagating band envelope, confirmed by a relative alignment response. No sharp causal front, outside light cone or permanent macroscopic observer follows. Preparing the references, registering a final query and resetting the device are additional physical tasks.

The result places a condition on any argument from radiation to the loss of a fast observer. Such an argument must bound the distinguishability of the transmitted record under the allowed encoding, recoil, references and arrival window. A rate of energy loss alone leaves that question open.
