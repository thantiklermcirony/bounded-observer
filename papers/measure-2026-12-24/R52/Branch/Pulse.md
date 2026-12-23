# A three-pulse copy with a common area error

**R52 · Isolated readout calculation**  
[Expanding branch](README.md) · [Projector replay](pulse.py) · [Results](pulse.txt)

Two five-state pointers have 25 joint labels. Give the receiving register a distinct ready state $|r\rangle$ and one code state $|a\rangle$ per reported label. Include a code for blank pointers. With a common pulse-area error of at most 1.6%, the probability of remaining ready is **below $2.527\times10^{-10}$**. Conditional on successful transfer, all label amplitudes acquire exactly the same phase.

The broadband three-pulse mechanism is established composite-pulse work. See [Torosov and Vitanov, Physical Review A 83, 053420 (2011)](https://doi.org/10.1103/PhysRevA.83.053420) and their [three-pulse calculation](https://www.sussex.ac.uk/physics/iqt/ECTI/Files/Torosov.pdf). Here the question is how this cancellation acts on a coherent superposition of different pointer labels, including the scalar phase from a positive generator.

## Controlled projector

Let $\Pi_a$ be orthogonal projectors on the source with $\sum_a\Pi_a=I$. They may combine histories giving the same report. On the ordered pair $|r\rangle,|a\rangle$ set

```math
X_\phi=\begin{pmatrix}0&e^{-i\phi}\\e^{i\phi}&0\end{pmatrix},\qquad
P_{\phi,a}=(I_2-X_\phi)/2 .
```

Extend **the projector** by zero outside this pair. The controlled generator $\sum_a\Pi_a\otimes P_{\phi,a}$ is a projector, even though the receiving pairs share the same ready vector. Distinct source sectors do not interfere with one another during the ideal operation.

Each of three successive pulses has integrated area $\pi\alpha$, with the same real $\alpha=h_\star/h_{\rm ref}$ throughout that event, independent of label. In an active pair a pulse is
$$
e^{-i\pi\alpha P_{\phi,a}}=e^{-it}(cI_2+i s X_\phi),
\qquad t=\pi\alpha/2,\quad c=\cos t,\quad s=\sin t .
$$
Take phases $0,\phi,0$ with $\phi=2\pi/3$. The quadratic term in the product vanishes because $X_0X_\phi+I_2+X_\phi X_0=(1+2\cos\phi)I_2=0$. Using $X_0X_\phi X_0=X_{-\phi}$, the first column is

```math
\begin{pmatrix}A\\B\end{pmatrix}
=e^{-3it}\begin{pmatrix}c^3\\ i s(c^2-e^{-i\phi})\end{pmatrix}.
```

In particular $A=0,\ B=e^{-i\phi}$ at $\alpha=1$. The common phase is retained in this formula. The erasure probability is $|A|^2=c^6$, and $|B|^2=1-c^6$. No amplitude enters an incorrect code in this model.

## Error on the ready input

Write $R\psi=\psi\otimes|r\rangle$ and $W\psi=\sum_a\Pi_a\psi\otimes|a\rangle$. Both are isometries with orthogonal ranges. The exact sequence $U$ satisfies

```math
UR=A R+B W,\qquad
\|UR-\zeta W\|=\sqrt{2-2|B|}
=|c|^3\sqrt{\frac2{1+\sqrt{1-c^6}}},\qquad
\zeta=B/|B| .
```

The equality holds in operator norm, including an untouched entangled reference. The expression concerns the ready subspace only. If $|\alpha-1|\le0.016$, then $|c|\le0.008\pi<22/875$. Substituting this rational bound and $\sqrt{1-q}\ge1-q$ gives **operator error below $1.5895\times10^{-5}$**. If the success flag is read, the successful state is precisely $\zeta W\psi$.

## Cutoffs and limits

* If a conserved orthogonal sector controls $\alpha$, with initial weight $\nu$ outside the stated interval, the erasure probability is at most $(1-\nu)2.527\times10^{-10}+\nu$. Against the ideal copy with the corresponding sector-dependent phase, the squared norm error is at most $(1-\nu)(1.5895\times10^{-5})^2+2\nu$, choosing any phase where $B=0$. Orthogonality gives both bounds. A sector-dependent phase is generally **not** one global phase on a superposition. Ignoring it requires a separate estimate.
* If a temporal cutoff changes the three areas by $\Delta_1,\Delta_2,\Delta_3$ in radians, add at most $\sum_i|\Delta_i|$ to the operator error. This follows by telescoping the products and $`\|e^{-i\Delta P}-I\|\le|\Delta|`$. More generally a bounded generator perturbation contributes at most the integral of its operator norm by variation of constants.
* The common-error hypothesis matters. With perfect outer pulses and only the middle one 1.6% high, the erasure probability is $\sin^2(0.008\pi)\simeq0.000632$. The [direct replay](pulse.txt) tests this case as well as 8,025 equal-area controlled blocks.

This calculation assumes fixed source projectors and isolated pulse generators. Any motion of the source, a noncommuting rate operator, energy exchange or the implementation of pulse timing belongs to the coupled calculation.
